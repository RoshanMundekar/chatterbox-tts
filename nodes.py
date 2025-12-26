# nodes.py

from pocketflow import Node
from utils import call_llm, extract_json, call_llm_json, call_llm_text, parse_scene_plan, generate_manim_code, extract_code
from prompts import INITIAL_PROMPT, VALIDATOR_PROMPT, SCENE_PLANNER_PROMPT, MANIM_CODER_PROMPT, CODE_VALIDATOR_PROMPT
import json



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
        shared["user_query"] = input("Enter video topic: ")

        print("[UserInputNode] User query stored")
        return "next"


class InitialLLMNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(ScenePlannerNode(), "next")

    def exec(self, shared):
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
        return "next"


class ScenePlannerNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(ReviewNode(), "next")

    def exec(self, shared):
        draft = shared["draft_output"]

        # Call LLM with SCENE_PLANNER_PROMPT to get narrative descriptions
        raw_output = call_llm(
            SCENE_PLANNER_PROMPT,
            json.dumps(draft, indent=2)
        )

        # Store as plain text (no JSON parsing - it's narrative format)
        shared["scene_plan"] = raw_output
        print("[ScenePlannerNode] Scene plan generated via LLM")
        return "next"



class ReviewNode(BaseAppNode):
    def __init__(self):
        super().__init__()
        self.next(ManimCoderNode(), "approved")
        self.next(self, "iterate")  # Self-loop for improvements
    
    def exec(self, shared):
        from datetime import datetime
        scene_plan = shared["scene_plan"]  # Changed from final_output
        
        # Display plan to user
        self._display_plan(scene_plan)
        
        # Get user input
        print("\nOptions:")
        print("  [a] Approve and continue to code generation")
        print("  [i] Request improvements (you can add your feedback)")
        print("  [q] Quit")
        
        choice = input("\nYour choice: ").strip().lower()
        
        if choice == 'a':
            print("\n✅ [ReviewNode] Plan approved by user")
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



def fix_text_overflow(code):
    """
    Post-process generated Manim code to fix text overflow issues
    and AGGRESSIVELY REMOVE all useless visual elements.
    """
    import re
    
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
    
    # Fix wrong scale_to_fit_width sizes
    code = re.sub(r'\.scale_to_fit_width\(\d+\)', '.scale_to_fit_width(12)', code)
    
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
    code = re.sub(r'^.*\bLine\s*\([^)]*\).*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove ANY line containing Circle( for decoration
    code = re.sub(r'^.*\bCircle\s*\(radius=[^)]*\)(?!.*definition).*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove standalone Circle, Square, Triangle, Dot creations
    code = re.sub(r'^\s*(Circle|Square|Triangle|Dot)\([^)]*\),?\s*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove ShowCreation - it's deprecated, and if it slips through
    code = re.sub(r'\bShowCreation\b', 'Create', code)
    
    # Remove self.play(Create(...)) for non-standard objects (keep key_points, definition, title, definition_box)
    # This catches: self.play(Create(neural_network)), self.play(Create(diagram)), etc.
    code = re.sub(
        r'^\s*self\.play\(Create\((?!key_points|definition|title|definition_box|axes|graph)[^)]+\)\)\s*$\n?',
        '',
        code,
        flags=re.MULTILINE
    )
    
    # Remove helper method definitions (def scene_1, def scene_2, etc.)
    code = re.sub(r'^\s*def\s+scene_\d+\(self\):.*$\n?', '', code, flags=re.MULTILINE)
    
    # Remove calls to helper methods (self.scene_1(), self.scene_2(), etc.)
    code = re.sub(r'^\s*self\.scene_\d+\(\)\s*$\n?', '', code, flags=re.MULTILINE)
    
    # Clean up multiple blank lines
    code = re.sub(r'\n\s*\n\s*\n+', '\n\n', code)
    
    # Clean up orphaned commas in VGroups
    code = re.sub(r',\s*\)', ')', code)
    
    # =========================================================
    # CRITICAL: Ensure import and class name are correct
    # (LLM sometimes forgets these)
    # =========================================================
    
    # Ensure 'from manim import *' is at the top
    if 'from manim import' not in code:
        code = 'from manim import *\n\n' + code
    
    # Fix class name to VideoScene (LLM sometimes uses Scene1, Scene2, etc.)
    code = re.sub(r'class\s+Scene\d*\s*\(Scene\)', 'class VideoScene(Scene)', code)
    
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
        self.next(OutputNode(), "next")

    def exec(self, shared):
        scene_plan = shared["scene_plan"]
        
        # Scene plan is already plain text
        scene_plan_text = scene_plan
        
        # Step 1: Generate initial code
        print("[ManimCoderNode] Step 1: Generating Manim code via LLM...")
        raw_output = call_llm_text(
            MANIM_CODER_PROMPT,
            f"Scene Plan:\n{scene_plan_text}"
        )
        
        # Extract the python code
        initial_code = extract_code(raw_output)
        print(f"[ManimCoderNode] Initial code: {len(initial_code.split(chr(10)))} lines")
        
        # Step 2: VALIDATE AND FIX the code using a second LLM call
        print("[ManimCoderNode] Step 2: Validating and fixing code via LLM...")
        validation_output = call_llm_text(
            CODE_VALIDATOR_PROMPT,
            initial_code
        )
        
        # Extract the validated code
        validated_code = extract_code(validation_output)
        
        # If validation returned empty or very short code, use initial code
        if len(validated_code.strip()) < 100:
            print("[ManimCoderNode] Warning: Validation returned empty code, using initial code")
            validated_code = initial_code
        else:
            print(f"[ManimCoderNode] Validated code: {len(validated_code.split(chr(10)))} lines")
        
        # Step 3: Apply post-processing fixes (regex cleanup)
        print("[ManimCoderNode] Step 3: Applying regex cleanup...")
        manim_code = fix_text_overflow(validated_code)
        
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
            print(f"  manim -pql {output_file}")
            print("="*60 + "\n")
        
        return None
