# nodes.py

from pocketflow import Node
from utils import call_llm, extract_json, call_llm_json, call_llm_text, parse_scene_plan, generate_manim_code, extract_code
from prompts import INITIAL_PROMPT, VALIDATOR_PROMPT, SCENE_PLANNER_PROMPT, MANIM_CODER_PROMPT, CODE_VALIDATOR_PROMPT
import json
import os



class BaseAppNode(Node):
    def prep(self, shared):
        return shared

    def post(self, shared, prep_res, exec_res):
        return exec_res


class UserInputNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(InitialLLMNode(), "next")

    def exec(self, shared):
        if "user_query" not in shared:
            shared["user_query"] = input("Enter video topic: ")
        
        print(f"[UserInputNode] User query: {shared['user_query']}")
        return "next"


class InitialLLMNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(ScenePlannerNode(), "next")

    def exec(self, shared):
        if "on_progress" in shared:
            shared["on_progress"]("Scene Planning (Consulting LLM...)", 1)
            
        user_query = shared["user_query"]

        raw_output = call_llm(INITIAL_PROMPT, user_query)

        try:
            draft_output = extract_json(raw_output)
        except json.JSONDecodeError:
            raise ValueError(
                f"InitialLLMNode JSON parse failed:\n{raw_output}"
            )

        shared["draft_output"] = draft_output
        print("[InitialLLMNode] Draft generated via LLM")
        
        if "on_progress" in shared:
            shared["on_progress"]("Scene Planning", 1)
            
        return "next"


class ScenePlannerNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(VoiceOverNode(), "next")  # Changed from ReviewNode

    def exec(self, shared):
        if "on_progress" in shared:
            shared["on_progress"]("Generating Narrations...", 2)
            
        draft = shared["draft_output"]

        # Call LLM with SCENE_PLANNER_PROMPT to get narrative descriptions
        raw_output = call_llm(
            SCENE_PLANNER_PROMPT,
            json.dumps(draft, indent=2)
        )

        # Store as plain text (no JSON parsing - it's narrative format)
        shared["scene_plan"] = raw_output
        
        # Parse narrations for TTS
        from utils import parse_narrations
        narrations = parse_narrations(raw_output)
        shared["narrations"] = narrations
        
        print(f"[ScenePlannerNode] Scene plan generated via LLM")
        print(f"[ScenePlannerNode] Parsed {len(narrations)} narration blocks")

        if "on_progress" in shared:
            shared["on_progress"]("Voice Generation", 2)

        return "next"


class VoiceOverNode(BaseAppNode):
    """
    Generate voice-over audio files from scene narrations using TTS.
    Caches audio files to avoid regeneration unless narration text changes.
    """
    def __init__(self):
        super().__init__()
        self.next(ReviewNode(), "next")
    
    def exec(self, shared):
        from utils import generate_audio, hash_narration
        
        if "on_progress" in shared:
            shared["on_progress"]("Generating Voiceovers...", 3)
        
        narrations = shared.get("narrations", [])
        
        if not narrations:
            print("[VoiceOverNode] WARNING: No narrations found! Skipping TTS generation.")
            shared["voice_over_files"] = []
            return "next"
        
        # Create audio directory
        audio_dir = "audio"
        os.makedirs(audio_dir, exist_ok=True)
        
        audio_files = []
        
        print(f"\n{'='*70}")
        print("🎙️  VOICE-OVER GENERATION")
        print(f"{'='*70}")
        print(f"Generating {len(narrations)} audio files using Resemble AI TTS...\n")
        
        for i, narration in enumerate(narrations, 1):
            audio_path = os.path.join(audio_dir, f"scene_{i}.wav")
            cache_file = os.path.join(audio_dir, f".cache_scene_{i}.txt")
            
            narration_hash = hash_narration(narration)
            
            # Check if audio already exists and narration hasn't changed
            if os.path.exists(audio_path) and os.path.exists(cache_file):
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_hash = f.read().strip()
                
                if cached_hash == narration_hash:
                    print(f"✅ Scene {i}: Using cached audio ({audio_path})")
                    audio_files.append(audio_path)
                    continue
                else:
                    print(f"🔄 Scene {i}: Narration changed, regenerating audio...")
            else:
                print(f"🎤 Scene {i}: Generating new audio...")
            
            # Display narration text
            print(f"   Text: \"{narration[:80]}{'...' if len(narration) > 80 else ''}\"")
            
            try:
                # Generate audio with retry logic
                generate_audio(narration, audio_path, max_retries=3)
                
                # Save cache
                with open(cache_file, 'w', encoding='utf-8') as f:
                    f.write(narration_hash)
                
                audio_files.append(audio_path)
                print(f"   ✓ Saved to: {audio_path}\n")
                
            except Exception as e:
                print(f"   ✗ ERROR: {e}\n")
                # Continue with other scenes even if one fails
                audio_files.append(None)
        
        shared["voice_over_files"] = audio_files
        
        # Summary
        successful = sum(1 for f in audio_files if f is not None)
        print(f"{'='*70}")
        print(f"Voice-over generation complete: {successful}/{len(narrations)} files generated")
        print(f"{'='*70}\n")
        
        if "on_progress" in shared:
            shared["on_progress"]("Review", 2) # Still step 2 (review) or move to 3? Let's say 3 is coding.
            # ReviewNode is next. 
            
        return "next"


class ReviewNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(ManimCoderNode(), "approved")
        self.next(self, "iterate")  # Self-loop for improvements
    
    def exec(self, shared):
        from datetime import datetime
        scene_plan = shared["scene_plan"]  # Changed from final_output

        if "on_progress" in shared:
            shared["on_progress"]("Reviewing Plan...", 3)
        
        # Display plan to user
        self._display_plan(scene_plan)
        
        # Get user input
        # Check for auto-approve flag (from Web UI)
        if shared.get("auto_approve", False):
            print("\n⚡ [ReviewNode] Auto-approving plan (Web Mode)")
            choice = 'a'
        else:
            print("\nOptions:")
            print("  [a] Approve and continue to code generation")
            print("  [i] Request improvements (you can add your feedback)")
            print("  [q] Quit")
            choice = input("\nYour choice: ").strip().lower()
        
        if choice == 'a':
            print("\n✅ [ReviewNode] Plan approved by user")
            if "on_progress" in shared:
                shared["on_progress"]("Manim Coding", 3)
            return "approved"
        
        elif choice == 'i':
            print("\n" + "="*70)
            print("💬 PROVIDE YOUR IMPROVEMENTS")
            print("="*70)
            print("Enter your feedback/improvements below.")
            print("(Be specific about what you want to add or change)")
            print("-"*70)
            
            feedback = input("\nYour feedback: ").strip()
            
            if not feedback:
                print("⚠️  No feedback provided. Returning to review.")
                return "iterate"
            
            # Log user feedback
            with open("llm_outputs.txt", "a", encoding="utf-8") as f:
                f.write(f"\n{'='*80}\n")
                f.write(f"TIMESTAMP: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"USER FEEDBACK (Human-in-the-Loop)\n")
                f.write(f"{'='*80}\n\n")
                f.write(f"{feedback}\n")
                f.write(f"\n{'='*80}\n\n")
            
            print("\n🔄 Re-running LLM with your feedback...")
            
            # COMPACTION: Summarize previous plan instead of appending raw feedback
            # This keeps context clean and focused (Context Engineering principle)
            plan_summary = f"Previous plan had {len(shared['scene_plan'])} characters covering these sections."
            
            compacted_prompt = f"""{SCENE_PLANNER_PROMPT}

## REVISION CONTEXT (Compacted)
{plan_summary}

## USER FEEDBACK (Priority)
{feedback}

Apply the user's feedback while maintaining all previous content structure.
"""
            
            improved_plan = call_llm(
                compacted_prompt,
                json.dumps(shared["draft_output"], indent=2)
            )
            
            # Update with new narrative plan (plain text, no JSON parsing)
            shared["scene_plan"] = improved_plan
            print("\n✨ [ReviewNode] Scene plan updated based on your feedback!\n")
            
            return "iterate"  # Loop back to review again
        
        elif choice == 'q':
            print("\n👋 [ReviewNode] User quit review")
            exit(0)
        
        else:
            print("\n⚠️  Invalid choice. Please try again.")
            return "iterate"
    
    def _display_plan(self, scene_plan):
        print("\n" + "="*70)
        print("📋 SCENE PLAN REVIEW")
        print("="*70)
        print(scene_plan)  # Simple text display of narrative plan
        print("\n" + "="*70)


def sync_audio_with_video(code: str, audio_files: list) -> str:
    """
    Synchronize scene durations with audio durations.
    Adds appropriate wait() times before FadeOut to match audio length.
    """
    import re
    from utils import get_audio_duration
    
    if not audio_files:
        print("[AudioSync] No audio files provided, skipping sync")
        return code
    
    # Get durations for all audio files
    audio_durations = []
    for audio_path in audio_files:
        if audio_path and os.path.exists(audio_path):
            duration = get_audio_duration(audio_path)
            audio_durations.append(duration)
            print(f"[AudioSync] {audio_path}: {duration:.1f}s")
        else:
            audio_durations.append(15.0)
    
    lines = code.split('\n')
    new_lines = []
    current_scene = 0
    animation_time = 0.0
    
    for line in lines:
        # Detect scene start
        if 'self.add_sound(' in line and 'scene_' in line:
            match = re.search(r'scene_(\d+)', line)
            if match:
                current_scene = int(match.group(1))
                animation_time = 0.0
        
        # Track animation durations
        run_time_match = re.search(r'run_time\s*=\s*([\d.]+)', line)
        if run_time_match:
            animation_time += float(run_time_match.group(1))
        
        # Track wait times
        wait_match = re.search(r'self\.wait\(([\d.]+)\)', line)
        if wait_match:
            wait_time = float(wait_match.group(1))
            animation_time += wait_time
        
        # Before FadeOut, add sync wait if needed
        if 'FadeOut' in line and 'self.mobjects' in line:
            if current_scene > 0 and current_scene <= len(audio_durations):
                audio_duration = audio_durations[current_scene - 1]
                extra_wait = max(0.5, audio_duration - animation_time + 0.5)
                
                if extra_wait > 0.5:
                    indent = len(line) - len(line.lstrip())
                    wait_line = ' ' * indent + f'self.wait({extra_wait:.1f})  # Sync: audio={audio_duration:.1f}s'
                    new_lines.append(wait_line)
                    print(f"[AudioSync] Scene {current_scene}: +{extra_wait:.1f}s wait")
        
        new_lines.append(line)
    
    return '\n'.join(new_lines)


def fix_text_overflow(code):
    """
    Post-process generated Manim code to fix text overflow issues
    and AGGRESSIVELY REMOVE all useless visual elements.
    """
    import re
    
    # =========================================================
    # CRITICAL: Convert Unicode to LaTeX commands in MathTex
    # LLM sometimes outputs Unicode (β, ε) instead of LaTeX (\beta, \epsilon)
    # =========================================================
    
    # Unicode to LaTeX mapping for common Greek letters and math symbols
    unicode_to_latex = {
        'α': r'\alpha',
        'β': r'\beta',
        'γ': r'\gamma',
        'δ': r'\delta',
        'ε': r'\epsilon',
        'ζ': r'\zeta',
        'η': r'\eta',
        'θ': r'\theta',
        'λ': r'\lambda',
        'μ': r'\mu',
        'π': r'\pi',
        'ρ': r'\rho',
        'σ': r'\sigma',
        'τ': r'\tau',
        'φ': r'\phi',
        'χ': r'\chi',
        'ψ': r'\psi',
        'ω': r'\omega',
        'Γ': r'\Gamma',
        'Δ': r'\Delta',
        'Θ': r'\Theta',
        'Λ': r'\Lambda',
        'Σ': r'\Sigma',
        'Φ': r'\Phi',
        'Ψ': r'\Psi',
        'Ω': r'\Omega',
        '²': r'^2',
        '³': r'^3',
        '±': r'\pm',
        '×': r'\times',
        '÷': r'\div',
        '≠': r'\neq',
        '≤': r'\leq',
        '≥': r'\geq',
        '∞': r'\infty',
        '∑': r'\sum',
        '∏': r'\prod',
        '∫': r'\int',
        '√': r'\sqrt',
        '∂': r'\partial',
        '∇': r'\nabla',
        'ŷ': r'\hat{y}',
        'ȳ': r'\bar{y}',
        'x̂': r'\hat{x}',
        'x̄': r'\bar{x}',
    }
    
    
    # Find all MathTex strings and replace Unicode with LaTeX
    def replace_unicode_in_mathtex(match):
        mathtex_content = match.group(1)
        for unicode_char, latex_cmd in unicode_to_latex.items():
            mathtex_content = mathtex_content.replace(unicode_char, latex_cmd)
        return f'MathTex(r"{mathtex_content}"'
    
    # Pattern to match MathTex("...") or MathTex(r"...") content - more robust
    # This handles both regular strings and raw strings
    code = re.sub(r'MathTex\(r?"([^"]*)"', replace_unicode_in_mathtex, code)
    
    # Also handle single quotes in case LLM uses them
    def replace_unicode_in_mathtex_single(match):
        mathtex_content = match.group(1)
        for unicode_char, latex_cmd in unicode_to_latex.items():
            mathtex_content = mathtex_content.replace(unicode_char, latex_cmd)
        return f"MathTex(r'{mathtex_content}'"
    
    code = re.sub(r"MathTex\(r?'([^']*)'", replace_unicode_in_mathtex_single, code)
    
    
    # Fix definition boxes: ensure width=13
    code = re.sub(
        r'RoundedRectangle\(width=\d+',
        'RoundedRectangle(width=13',
        code
    )
    
    # Ensure scale_to_fit_width on definitions
    pattern = r'(definition\s*=\s*Text\([^)]+\))\.move_to\(definition_box\)'
    replacement = r'\1.scale_to_fit_width(12).move_to(definition_box)'
    code = re.sub(pattern, replacement, code)
    
    # =========================================================
    # FIX TEXT OVERFLOW: Ensure all text fits within frame
    # =========================================================
    
    # Fix titles: ensure they fit within frame (max width 13)
    code = re.sub(
        r'(title[_\d]*\s*=\s*Text\([^)]+\))\.to_edge\(UP',
        r'\1.scale_to_fit_width(13).to_edge(UP',
        code
    )
    
    # Fix key_points: reduce font size to prevent overflow
    code = re.sub(
        r'Text\("•[^"]+",\s*font_size=22\)',
        lambda m: m.group(0).replace('font_size=22', 'font_size=18'),
        code
    )
    code = re.sub(
        r'Text\("•[^"]+",\s*font_size=24\)',
        lambda m: m.group(0).replace('font_size=24', 'font_size=18'),
        code
    )
    
    # Fix example text: ensure it fits within frame
    code = re.sub(
        r'(example[_\d]*\s*=\s*Text\([^)]+\))\.next_to',
        r'\1.scale_to_fit_width(12).next_to',
        code
    )
    
    # Fix MathTex equations: reduce font size and add scaling
    code = re.sub(
        r'MathTex\(([^)]+),\s*font_size=36\)',
        r'MathTex(\1, font_size=30)',
        code
    )
    
    # Ensure equations have scale if they're at the bottom
    code = re.sub(
        r'(MathTex\([^)]+\))\.to_edge\(DOWN',
        r'\1.scale_to_fit_width(12).to_edge(DOWN',
        code
    )
    
    # NOTE: Removed .next_to() scaling for MathTex as it breaks VGroup structures
    # The font_size reduction to 30 should be sufficient
    
    # Fix wrong scale_to_fit_width sizes
    code = re.sub(
    r'^\s*self\.play\(Create\((?!key_points|definition|title|definition_box|eq_group|eq|equation|MathTex)[^)]+\)\)'
,
    '',
    code,
    flags=re.MULTILINE
)
    
    # =========================================================
    # AGGRESSIVELY REMOVE ALL USELESS VISUAL ELEMENTS
    # =========================================================
    
    # List of variable names commonly used for useless diagrams
    useless_vars = [
        'diagram', 'visual', 'neural_network', 'timeline', 'flowchart',
        'network', 'graph_visual', 'illustration', 'icon', 'shape',
        'circles', 'lines', 'arrows', 'nodes', 'connections',
        'library_diagram', 'brain_diagram', 'process_diagram'
    ]
    
    for var in useless_vars:
        # Remove variable assignment lines (single line)
        code = re.sub(
            rf'^\s*{var}\s*=\s*.+$\n?',
            '',
            code,
            flags=re.MULTILINE
        )
        
        # Remove multi-line VGroup definitions
        code = re.sub(
            rf'\s*{var}\s*=\s*VGroup\([^)]*\n(?:[^)]*\n)*[^)]*\)[^\n]*\n?',
            '\n',
            code,
            flags=re.DOTALL
        )
        
        # Remove self.play calls referencing this variable
        code = re.sub(
            rf'^\s*self\.play\([^)]*{var}[^)]*\)\s*$\n?',
            '',
            code,
            flags=re.MULTILINE
        )
    
    # Remove ANY line containing Line( - these create the crossing lines
    # code = re.sub(r'^.*\bLine\s*\([^)]*\).*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove ANY line containing Circle( for decoration
    # code = re.sub(r'^.*\bCircle\s*\(radius=[^)]*\)(?!.*definition).*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove standalone Circle, Square, Triangle, Dot creations
    # code = re.sub(r'^\s*(Circle|Square|Triangle|Dot)\([^)]*\),?\s*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove ShowCreation - it's deprecated, and if it slips through
    code = re.sub(r'\bShowCreation\b', 'Create', code)
    
    # Remove self.play(Create(...)) for non-standard objects (keep key_points, definition, title, definition_box)
    # This catches: self.play(Create(neural_network)), self.play(Create(diagram)), etc.
    # Relaxed to allow diagrams
    # code = re.sub(
    #    r'^\s*self\.play\(Create\((?!key_points|definition|title|definition_box|axes|graph)[^)]+\)\)\s*$\n?',
    #    '',
    #    code,
    #    flags=re.MULTILINE
    # )
    
    # Remove helper method definitions (def scene_1, def scene_2, etc.)
    code = re.sub(r'^\s*def\s+scene_\d+\(self\):.*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove calls to helper methods (self.scene_1(), self.scene_2(), etc.)
    code = re.sub(r'^\s*self\.scene_\d+\(\)\s*$\n?', '', code, flags=re.MULTILINE)
    
    # Clean up multiple blank lines
    code = re.sub(r'\n\s*\n\s*\n+', '\n\n', code)
    
    # Clean up orphaned commas in VGroups
    code = re.sub(r',\s*\)', ')', code)
    
    # =========================================================
    # FIX VGROUP SELF-REFERENCE BUG
    # LLM sometimes generates equations[0] inside the VGroup definition
    # BEFORE equations is defined, causing UnboundLocalError
    # =========================================================
    
    # Pattern: MathTex(...).next_to(equations[0], ...) inside VGroup
    # Fix: Remove the .next_to(equations[0]...) and use arrange instead
    code = re.sub(
        r'(MathTex\([^)]+\)[^,\n]*?)\.next_to\(equations\[\d+\][^)]*\)',
        r'\1',
        code
    )
    
    # Also fix any VGroup with internal next_to referencing itself
    code = re.sub(
        r'\.next_to\((equations|eq_group|formula)\[\d+\][^)]*\)',
        '',
        code
    )
    
    # =========================================================
    # CRITICAL: Ensure import and class name are correct
    # (LLM sometimes forgets these)
    # =========================================================
    
    # Ensure 'from manim import *' is at the top
    if 'from manim import' not in code:
        code = 'from manim import *\n\n' + code
    
    # Fix ALL class names to VideoScene (LLM uses Scene1, NLP_Scene_1, ML_Scene_2, etc.)
    # Match any class that extends Scene
    code = re.sub(r'class\s+\w+\s*\(Scene\)', 'class VideoScene(Scene)', code)
    
    # =========================================================
    # CRITICAL: Merge multiple VideoScene classes into one
    # LLM often generates separate classes instead of one construct()
    # =========================================================
    
    # Check if there are multiple class definitions
    class_matches = list(re.finditer(r'class\s+VideoScene\s*\(Scene\)\s*:\s*\n\s*def\s+construct\s*\(\s*self\s*\)\s*:', code))
    
    if len(class_matches) > 1:
        # Extract all construct() method bodies
        construct_bodies = []
        
        for i, match in enumerate(class_matches):
            start = match.end()
            
            # Find the end of this construct method (next class or end of file)
            if i + 1 < len(class_matches):
                end = class_matches[i + 1].start()
            else:
                end = len(code)
            
            # Extract the body (everything between this construct and next class)
            body = code[start:end].strip()
            
            # Remove any trailing class definition remnants
            body = re.sub(r'\n\s*class\s+.*$', '', body, flags=re.DOTALL)
            
            # Normalize indentation: ensure each line has 8-space indent
            normalized_lines = []
            for line in body.split('\n'):
                stripped = line.lstrip()
                if stripped:  # Non-empty line
                    normalized_lines.append('        ' + stripped)
                else:
                    normalized_lines.append('')  # Keep blank lines
            
            body = '\n'.join(normalized_lines)
            
            # Add scene comment
            construct_bodies.append(f'\n        # ===== Scene {i + 1} =====\n{body}')
        
        # Build the merged class
        merged_code = '''from manim import *

class VideoScene(Scene):
    def construct(self):'''
        
        for body in construct_bodies:
            merged_code += body
        
        code = merged_code
    
    return code



class ManimCoderNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(RenderNode(), "next")

    def exec(self, shared):
        if "on_progress" in shared:
             shared["on_progress"]("Writing Code (This takes 30s+)...", 4)
             
        scene_plan = shared["scene_plan"]
        scene_plan_text = scene_plan
        
        # Step 1: Generate initial code
        print("[ManimCoderNode] Step 1: Generating Manim code via LLM...")
        raw_output = call_llm_text(
            MANIM_CODER_PROMPT,
            f"Scene Plan:\n{scene_plan_text}"
        )
        
        # Extract the python code
        code = extract_code(raw_output)
        print(f"[ManimCoderNode] Initial code: {len(code.split(chr(10)))} lines")
        
        # Step 2: Validating and fixing code via LLM
        print(f"[ManimCoderNode] Step 2: Validating and fixing code via LLM...")
        
        # Initial cleanup
        from utils import extract_code as utils_extract_code
        
        # Robust Syntax Check Loop
        import ast
        max_syntax_retries = 3
        
        for attempt in range(max_syntax_retries):
            try:
                # check syntax
                ast.parse(code)
                print(f"[ManimCoderNode] Syntax check passed on attempt {attempt+1}")
                break
            except SyntaxError as e:
                print(f"[ManimCoderNode] ❌ Syntax Error on attempt {attempt+1}: {e}")
                if attempt == max_syntax_retries - 1:
                    print("[ManimCoderNode] Max retries reached, proceeding with broken code")
                    break
                    
                print(f"[ManimCoderNode] Requesting LLM fix...")
                
                fix_prompt = f"""
                The Python code you generated has a Syntax Error: {e}
                
                Offending line {e.lineno}:
                {e.text}
                
                Please FIX the code. Return ONLY the full valid Python code.
                """
                
                messages = [
                    {"role": "system", "content": MANIM_CODER_PROMPT},
                    {"role": "user", "content": f"Here is the code with errors:\n\n{code}\n\n{fix_prompt}"}
                ]
                
                new_raw = call_llm(messages, model="gemini-2.0-flash-exp")
                code = extract_code(new_raw)
        
        validated_code = code
        print(f"[ManimCoderNode] Validated code: {len(validated_code.split(chr(10)))} lines")
        
        # Step 3: Apply post-processing fixes (regex cleanup)
        print("[ManimCoderNode] Step 3: Applying regex cleanup...")
        manim_code = fix_text_overflow(validated_code)
        
        # Step 4: Sync audio durations with scene timing
        print("[ManimCoderNode] Step 4: Syncing audio with video timing...")
        audio_files = shared.get("voice_over_files", [])
        manim_code = sync_audio_with_video(manim_code, audio_files)
        
        # Print the generated code to terminal for debugging
        print("\n" + "="*70)
        print("FINAL MANIM CODE")
        print("="*70)
        print(manim_code)
        print("="*70 + "\n")
        
        # Save to file
        output_filename = "generated_video.py"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(manim_code)
        
        shared["manim_code"] = manim_code
        shared["output_file"] = output_filename
        
        lines = len(manim_code.split('\n'))
        print(f"[ManimCoderNode] Generated {lines} lines of Manim code")
        print(f"[ManimCoderNode] Saved to {output_filename}")
        
        if "on_progress" in shared:
             shared["on_progress"]("Rendering (This may take time)", 4)
             
        return "next"


class RenderNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(OutputNode(), "next")
        
    def exec(self, shared):
        import subprocess
        import sys
        import shutil
        import os
        
        # Inject known FFmpeg path dynamically
        ffmpeg_dir = r"C:\Users\Admin\anaconda3\envs\tts\Lib\site-packages\static_ffmpeg\bin\win32"
        if os.path.exists(ffmpeg_dir):
            os.environ["PATH"] += os.pathsep + ffmpeg_dir
            print(f"✅ Injected FFmpeg path: {ffmpeg_dir}")
        else:
            print(f"⚠️ Could not find FFmpeg at expected path: {ffmpeg_dir}")

        output_file = shared.get("output_file", "generated_video.py")
        
        print(f"\n{'='*70}")
        print("🎥RENDERING VIDEO")
        print(f"{'='*70}")
        
        # Check for ffprobe (required for audio)
        if not shutil.which("ffprobe"):
            print("⚠️  ffprobe not found! Audio processing will promote a crash.")
            print("⚠️  Disabling audio in generated script to ensure video renders...")
            
            try:
                with open(output_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Comment out self.add_sound lines
                new_content = ""
                for line in content.splitlines():
                    if "self.add_sound" in line:
                        new_content += f"        # {line.strip()} # Disabled due to missing ffprobe\n"
                    else:
                        new_content += line + "\n"
                        
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                    
                print("✅ Audio disabled in script. Video will be silent but WILL generate.")
            except Exception as e:
                print(f"❌ Failed to strip audio: {e}")
        
        # Command: python -m manim -ql --media_dir ./medias -o video generated_video.py VideoScene
        cmd = [sys.executable, "-m", "manim", "-ql", "--media_dir", "./medias", "-o", "generated_video", output_file, "VideoScene"]
        
        print(f"Running command: {' '.join(cmd)}")
        
        if "on_progress" in shared:
            shared["on_progress"]("Rendering Video...", 4)
            
        try:
            # Run process and capture output
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding='utf-8', 
                errors='replace' # Handle special chars in Manim output
            )
            
            # Streaming output to logs
            for line in process.stdout:
                line = line.strip()
                if line:
                    print(f"[Manim] {line}")
                    # Optional: report specific progress percentages if parsed
            
            process.wait()
            
            if process.returncode == 0:
                print("\n✅ Rendering successful!")
                return "next"
            else:
                print(f"\n❌ Rendering failed with code {process.returncode}")
                # Raise error so app.py correctly reports failure
                raise Exception(f"Manim rendering failed with exit code {process.returncode}. Check logs for details.")
                
        except Exception as e:
            print(f"❌ Error executing Manim: {e}")
            return "next"


class OutputNode(BaseAppNode):
    def exec(self, shared):
        # Use draft_output for JSON content info (topic, audience, intent)
        output = shared.get("draft_output", {})
        
        print("\n" + "="*60)
        print("VIDEO CONTENT PLAN")
        print("="*60)
        
        print(f"\nTOPIC: {output.get('topic', 'N/A')}")
        print(f"\nTARGET AUDIENCE: {output.get('audience', 'N/A')}")
        print(f"\nINTENT: {output.get('intent', 'N/A')}")
        
        print("\nCONTENT OUTLINE:")
        print("-" * 60)
        
        outline = output.get('outline', {})
        for section_name, section_data in outline.items():
            print(f"\n{section_name}")
            
            if isinstance(section_data, dict):
                description = section_data.get('description', '')
                if description:
                    print(f"  > {description}")
                
                subtopics = section_data.get('subtopics', [])
                if subtopics:
                    for subtopic in subtopics:
                        print(f"    - {subtopic}")
            else:
                print(f"  > {section_data}")
        
        print("\n" + "="*60)
        
        # Display scene plan if available
        scene_plan = shared.get("scene_plan")
        if scene_plan:
            print("\nMANIM SCENE PLAN")
            print("="*60)
            
            if isinstance(scene_plan, list):
                for scene in scene_plan:
                    scene_id = scene.get('scene_id', '?')
                    title = scene.get('title', 'Untitled')
                    duration = scene.get('duration_sec', 0)
                    description = scene.get('description', '')
                    
                    print(f"\n[Scene {scene_id}] {title} ({duration}s)")
                    if description:
                        print(f"  {description}")
                        
            print("\n" + "="*60 + "\n")
        else:
            print("\n")
        
        # Display generated code info if available
        output_file = shared.get("output_file")
        if output_file:
            manim_code = shared.get("manim_code", "")
            lines = len(manim_code.split('\n'))
            
            print("GENERATED MANIM CODE")
            print("="*60)
            print(f"File: {output_file}")
            print(f"Lines: {lines}")
            print(f"Size: {len(manim_code)} characters")
            print("\nTo render:")
            print(f"  manim -pql --media_dir ./medias -o video {output_file}")
            print("="*60 + "\n")
        
        return None
