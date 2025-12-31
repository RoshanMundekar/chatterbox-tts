# utils.py

import os
import json
import re
from datetime import datetime
from groq import Groq

# Create client once (important for performance)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# LLM output logging file
LLM_LOG_FILE = "llm_outputs.txt"


def log_llm_output(function_name: str, prompt: str, user_input: str, output: str):
    """
    Logs LLM outputs to a text file for debugging.
    Appends timestamp, function name, inputs, and outputs.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    separator = "="*80
    
    with open(LLM_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"\n{separator}\n")
        f.write(f"TIMESTAMP: {timestamp}\n")
        f.write(f"FUNCTION: {function_name}\n")
        f.write(f"{separator}\n\n")
        
        f.write(f"SYSTEM PROMPT (first 200 chars):\n")
        f.write(f"{prompt[:200]}...\n\n")
        
        f.write(f"USER INPUT:\n")
        f.write(f"{user_input}\n\n")
        
        f.write(f"LLM OUTPUT:\n")
        f.write(f"{output}\n")
        f.write(f"\n{separator}\n\n")


def extract_json(text: str):
    """
    Extracts JSON from text that might contain markdown code blocks.
    Handles ```json...``` formatting and plain JSON (objects or arrays).
    """
    # Try to find JSON within markdown code blocks (objects or arrays)
    code_block_pattern = r'```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```'
    match = re.search(code_block_pattern, text, re.DOTALL)
    
    if match:
        json_str = match.group(1)
    else:
        # Try to find JSON object or array directly
        # Try array first (more specific)
        array_pattern = r'\[.*\]'
        match = re.search(array_pattern, text, re.DOTALL)
        if match:
            json_str = match.group(0)
        else:
            # Try object
            object_pattern = r'\{.*\}'
            match = re.search(object_pattern, text, re.DOTALL)
            if match:
                json_str = match.group(0)
            else:
                json_str = text
    
    return json.loads(json_str)


def call_llm(prompt: str, user_input: str) -> str:
    """
    Calls Groq LLM with a system prompt + user input.
    Returns raw text output.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # faster model with separate rate limit
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input},
        ],
        temperature=0.2,  # LOW randomness (important)
    )

    output = response.choices[0].message.content
    
    # Log the output to file
    log_llm_output("call_llm", prompt, user_input, output)
    
    return output


def call_llm_json(prompt: str, user_input: str) -> str:
    """
    Calls Groq LLM with JSON mode enforced and temperature=0 for deterministic output.
    Use this for structured data generation.
    """
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # faster model with separate rate limit
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input},
        ],
        temperature=0,  # Maximum determinism
        response_format={"type": "json_object"},
    )

    output = response.choices[0].message.content
    
    # Log the output to file
    log_llm_output("call_llm_json", prompt, user_input, output)
    
    return output


def call_llm_text(prompt: str, user_input: str) -> str:
    """
    Calls Groq LLM without JSON mode for free-form text output.
    """
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # faster model with separate rate limit
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input},
        ],
        temperature=0.3,
    )

    output = response.choices[0].message.content
    
    # Log the output to file
    log_llm_output("call_llm_text", prompt, user_input, output)
    
    return output


def parse_scene_plan(text: str) -> list:
    """
    Parses text-based scene plan into a list of scene dictionaries.
    
    Updated to handle rich visual elements:
    - Teaching Goal
    - Equation (LaTeX)
    - Diagram description
    - Code snippet
    - Animation instructions
    - Key Points
    """
    scenes = []
    current_scene = {}
    current_section = None  # Track which section we're in
    key_points = []
    
    lines = text.strip().split('\n')
    
    for line in lines:
        line_stripped = line.strip()
        
        if line_stripped.startswith('SCENE '):
            # Save previous scene if it exists
            if current_scene:
                if key_points:
                    current_scene['key_points'] = key_points
                scenes.append(current_scene)
            # Start new scene
            try:
                scene_id = int(line_stripped.split('SCENE ')[1])
                current_scene = {'scene_id': scene_id}
                key_points = []
                current_section = None
            except:
                current_scene = {'scene_id': len(scenes) + 1}
        
        elif line_stripped.startswith('Title:'):
            current_scene['title'] = line_stripped.split('Title:', 1)[1].strip()
            current_section = None
        
        elif line_stripped.startswith('Duration:'):
            duration_text = line_stripped.split('Duration:', 1)[1].strip()
            try:
                duration = int(''.join(filter(str.isdigit, duration_text)))
                current_scene['duration_sec'] = duration
            except:
                current_scene['duration_sec'] = 20
            current_section = None
        
        elif line_stripped.startswith('Teaching Goal:'):
            current_scene['teaching_goal'] = line_stripped.split('Teaching Goal:', 1)[1].strip()
            current_section = None
        
        elif line_stripped.startswith('Visual Elements:'):
            current_section = 'visuals'
        
        elif current_section == 'visuals':
            if line_stripped.startswith('Equation:'):
                eq = line_stripped.split('Equation:', 1)[1].strip()
                current_scene['equation'] = None if eq.lower() in ['none', ''] else eq
            
            elif line_stripped.startswith('Diagram:'):
                diag = line_stripped.split('Diagram:', 1)[1].strip()
                current_scene['diagram'] = None if diag.lower() in ['none', ''] else diag
            
            elif line_stripped.startswith('Code:'):
                code = line_stripped.split('Code:', 1)[1].strip()
                current_scene['code'] = None if code.lower() in ['none', ''] else code
            
            elif line_stripped.startswith('Animation:'):
                anim = line_stripped.split('Animation:', 1)[1].strip()
                current_scene['animation'] = anim if anim else None
            
            elif line_stripped.startswith('Key Points:'):
                current_section = 'key_points'
            
        elif current_section == 'key_points':
            if line_stripped.startswith('- '):
                key_points.append(line_stripped[2:])
        
        # Fallback: old format compatibility
        elif line_stripped.startswith('Description:'):
            current_scene['description'] = line_stripped.split('Description:', 1)[1].strip()
            current_section = None
    
    # Don't forget the last scene
    if current_scene:
        if key_points:
            current_scene['key_points'] = key_points
        scenes.append(current_scene)
    
    return scenes


def generate_manim_code(scene_plan: list, topic: str) -> str:
    """
    Generates RICH educational Manim Python code from enhanced scene plan.
    
    Handles:
    - Mathematical equations (MathTex)
    - Visual diagrams (Shapes, arrows, labels)
    - Code snippets (Code object with syntax highlighting)
    - Animations (step-by-step visual processes)
    - Key points (bullet lists)
    
    Args:
        scene_plan: List of scene dicts from parse_scene_plan()
        topic: Video topic for class naming
        
    Returns:
        Complete Manim Python script with rich educational content
    """
    # Sanitize topic for class name
    class_name = ''.join(word.capitalize() for word in topic.split()[:3])
    class_name = ''.join(c for c in class_name if c.isalnum())
    if not class_name:
        class_name = "Video"
    class_name += "Scene"
    
    # Start building the script
    code = f"""from manim import *

class {class_name}(Scene):
    def construct(self):
        # Auto-generated educational video from scene plan
        
"""
    
    # Generate code for each scene
    for i, scene in enumerate(scene_plan):
        scene_id = scene.get('scene_id', i + 1)
        title = scene.get('title', f'Scene {scene_id}')
        teaching_goal = scene.get('teaching_goal', '')
        duration = scene.get('duration_sec', 20)
        
        equation = scene.get('equation')
        diagram = scene.get('diagram')
        code_snippet = scene.get('code')
        animation_desc = scene.get('animation', '')
        key_points = scene.get('key_points', [])
        
        code += f"        # ===== Scene {scene_id}: {title} =====\n"
        code += f"        # Teaching Goal: {teaching_goal}\n\n"
        
        # 1. Scene Title
        title_var = f"title_{scene_id}"
        safe_title = title.replace('"', '\\"')
        code += f"        {title_var} = Text(\"{safe_title}\", font_size=42)\n"
        code += f"        {title_var}.to_edge(UP)\n"
        code += f"        self.play(Write({title_var}), run_time=1.5)\n"
        code += f"        self.wait(0.5)\n\n"
        
        # 2. Equation (if provided)
        if equation:
            eq_var = f"eq_{scene_id}"
            # Clean equation: remove parenthetical descriptions and extra text
            # Extract only the LaTeX formula (stuff between $ signs or actual LaTeX)
            clean_eq = equation.strip()
            
            # Remove parenthetical descriptions like "(gradient boosting equation)"
            import re
            clean_eq = re.sub(r'\s*\([^)]*\)\s*$', '', clean_eq)
            
            # If equation has $ signs, extract what's between them
            if '$' in clean_eq:
                # Extract content between $ ... $ or $$ ... $$
                match = re.search(r'\$\$?(.*?)\$\$?', clean_eq)
                if match:
                    clean_eq = match.group(1).strip()
            
            # Escape for f-string
            safe_eq = clean_eq.replace('\\', '\\\\').replace('"', '\\"')
            code += f"        # Mathematical Equation\n"
            code += f"        {eq_var} = MathTex(r\"{safe_eq}\", font_size=36)\n"
            code += f"        {eq_var}.next_to({title_var}, DOWN, buff=1)\n"
            code += f"        self.play(Write({eq_var}), run_time=2)\n"
            code += f"        self.wait(1.5)\n\n"
        
        # 3. Key Points (bullet list)
        if key_points:
            code += f"        # Key Teaching Points\n"
            code += f"        key_points_{scene_id} = VGroup(\n"
            for point in key_points[:4]:  # Max 4 points to fit on screen
                safe_point = point.replace('"', '\\"')
                code += f"            Text(\"• {safe_point}\", font_size=24),\n"
            code += f"        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)\n"
            
            if equation:
                code += f"        key_points_{scene_id}.next_to(eq_{scene_id}, DOWN, buff=0.8)\n"
            else:
                code += f"        key_points_{scene_id}.next_to({title_var}, DOWN, buff=1)\n"
            
            code += f"        self.play(FadeIn(key_points_{scene_id}, shift=RIGHT), run_time=1.5)\n"
            code += f"        self.wait(2)\n\n"
        
        # 4. Code Snippet (if provided)
        if code_snippet and code_snippet.lower() != 'none':
            code_var = f"code_{scene_id}"
            
            # Clean code snippet
            clean_code = code_snippet.strip()
            # Remove backticks (markdown code blocks) if present
            import re
            match = re.search(r'```(?:\w+)?\n?(.*?)```', clean_code, re.DOTALL)
            if match:
                clean_code = match.group(1).strip()
            else:
                clean_code = clean_code.replace('`', '')
            
            # Remove parenthetical descriptions at end like "(example code)"
            clean_code = re.sub(r'\s*\([^)]*\)\s*$', '', clean_code)
            
            # Escape for f-string
            safe_code = clean_code.replace('\\', '\\\\').replace('"', '\\"')
            
            code += f"        # Code Example\n"
            code += f"        {code_var} = Code(\n"
            code += f"            code_string=\"\"\"{safe_code}\"\"\",\n"
            code += f"            language=\"python\",\n"
            code += f"        ).scale(0.7)\n"
            code += f"        {code_var}.to_edge(DOWN, buff=0.5)\n"
            code += f"        self.play(FadeIn({code_var}), run_time=1.5)\n"
            code += f"        self.wait(2)\n\n"
        
        # 5. Diagram (simple visual representation)
        if diagram and diagram.lower() != 'none':
            diag_var = f"diagram_{scene_id}"
            code += f"        # Visual Diagram: {diagram[:50]}...\n"
            code += f"        # Creating simple visual representation\n"
            code += f"        {diag_var} = VGroup(\n"
            code += f"            Square(side_length=1.5).set_fill(BLUE, opacity=0.5),\n"
            code += f"            Arrow(LEFT, RIGHT).shift(DOWN*0.5),\n"
            code += f"            Square(side_length=1.5).set_fill(GREEN, opacity=0.5).shift(RIGHT*3)\n"
            code += f"        )\n"
            code += f"        {diag_var}.shift(DOWN*0.5)\n"
            code += f"        self.play(Create({diag_var}), run_time=2)\n"
            code += f"        self.wait(1.5)\n\n"
         
        # Wait for remaining duration
        elements_time = 2 + (2 if equation else 0) + (2 if key_points else 0) + (2 if code_snippet else 0) + (2 if diagram else 0)
        remaining = max(1, duration - elements_time)
        code += f"        self.wait({remaining})\n\n"
        
        # Clear scene between scenes (except last)
        if i < len(scene_plan) - 1:
            code += f"        # Clear screen for next scene\n"
            code += f"        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)\n"
            code += f"        self.wait(0.5)\n\n"
    
    # Final wait and fade
    code += "        # End of video\n"
    code += "        self.wait(2)\n"
    code += "        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)\n"
    
    return code


def extract_code(text: str) -> str:
    """
    Extracts Python code from a string, handling markdown code blocks.
    """
    if not text:
        return ""
    
    # Look for markdown code blocks
    import re
    pattern = r"```(?:python)?\n(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
        
    # If no code block, assume the whole text is code (or close to it)
    # But clean up any leading/trailing backticks just in case
    return text.strip().replace("`", "")


# =============================================================================
# TTS (Text-to-Speech) Integration - Resemble AI
# =============================================================================

def parse_narrations(scene_plan_text: str) -> list:
    """
    Extract NARRATION blocks from scene plan text.
    
    Args:
        scene_plan_text: Raw scene plan output from LLM
    
    Returns:
        List of narration strings (one per scene)
    """
    narrations = []
    lines = scene_plan_text.strip().split('\n')
    
    current_narration = []
    in_narration_block = False
    
    for line in lines:
        stripped = line.strip()
        
        # Start of narration block
        if stripped.startswith('NARRATION:'):
            in_narration_block = True
            # Get text after "NARRATION:"
            narration_start = stripped.split('NARRATION:', 1)[1].strip()
            if narration_start:
                current_narration.append(narration_start)
        
        # End of narration block (when we hit another section)
        elif in_narration_block and (
            stripped.startswith('KEY_CONTENT:') or
            stripped.startswith('EQUATIONS:') or
            stripped.startswith('VISUAL:') or
            stripped.startswith('---')
        ):
            if current_narration:
                narrations.append(' '.join(current_narration))
                current_narration = []
            in_narration_block = False
        
        # Continue collecting narration lines
        elif in_narration_block and stripped and not stripped.startswith('Scene '):
            # Skip instruction lines
            if not any(skip in stripped for skip in [
                'Write naturally', 'Avoid abbreviations', 'Keep each narration',
                'MANDATORY', '[MANDATORY'
            ]):
                current_narration.append(stripped)
    
    # Don't forget last narration
    if current_narration:
        narrations.append(' '.join(current_narration))
    
    return narrations


def hash_narration(text: str) -> str:
    """
    Create hash of narration text for cache validation.
    
    Args:
        text: Narration text
    
    Returns:
        Hash string
    """
    import hashlib
    return hashlib.md5(text.encode('utf-8')).hexdigest()


def get_audio_duration(audio_path: str) -> float:
    """
    Get duration of audio file in seconds.
    
    Args:
        audio_path: Path to .wav file
    
    Returns:
        Duration in seconds
    """
    try:
        # Try torchaudio first (more compatible with generated audio)
        import torchaudio
        waveform, sample_rate = torchaudio.load(audio_path)
        duration = waveform.shape[1] / sample_rate
        return duration
    except Exception as e1:
        try:
            # Fallback to wave module
            import wave
            with wave.open(audio_path, 'r') as wav_file:
                frames = wav_file.getnframes()
                rate = wav_file.getframerate()
                duration = frames / float(rate)
            return duration
        except Exception as e2:
            print(f"[WARNING] Could not read audio duration: {e1}")
            return 20.0  # Default fallback


def generate_audio(narration_text: str, output_path: str, max_retries: int = 3) -> str:
    """
    Generate audio file from narration text using AI Chatterbox TTS (local).
    
    Args:
        narration_text: Text to convert to speech
        output_path: Path where .wav file should be saved
        max_retries: Number of retry attempts on failure
    
    Returns:
        Path to generated audio file
    
    Raises:
        Exception: If TTS fails after all retries
    """
    import time
    import torch
    import torchaudio
    
    # Lazy load Chatterbox model (singleton pattern)
    global _chatterbox_model, _chatterbox_loaded
    
    if '_chatterbox_model' not in globals():
        _chatterbox_model = None
        _chatterbox_loaded = False
    
    # Retry logic
    last_exception = None
    for attempt in range(max_retries):
        try:
            print(f"[TTS] Attempt {attempt + 1}/{max_retries}: Generating audio...")
            
            # Load model on first use (lazy loading)
            if not _chatterbox_loaded:
                print("[TTS] Loading AI Chatterbox model (first time only)...")
                try:
                    from chatterbox.tts import ChatterboxTTS
                    
                    # Use GPU if available
                    device = "cuda" if torch.cuda.is_available() else "cpu"
                    print(f"[TTS] Using device: {device}")
                    
                    _chatterbox_model = ChatterboxTTS.from_pretrained(device=device)
                    _chatterbox_loaded = True
                    print("[TTS] Model loaded successfully!")
                    
                except ImportError:
                    raise ImportError(
                        "AI Chatterbox not installed. Run: pip install chatterbox-tts"
                    )
            
            # Generate speech
            wav = _chatterbox_model.generate(narration_text)
            
            # Convert to PCM-16 format for Manim compatibility
            # Chatterbox outputs float32, but Manim needs PCM-16
            import scipy.io.wavfile as wavfile
            import numpy as np
            
            # Convert tensor to numpy
            wav_numpy = wav.cpu().numpy().squeeze()
            
            # Normalize and convert to int16
            wav_normalized = wav_numpy / np.max(np.abs(wav_numpy)) if np.max(np.abs(wav_numpy)) > 0 else wav_numpy
            wav_int16 = (wav_normalized * 32767).astype(np.int16)
            
            # Save as PCM-16 WAV
            wavfile.write(output_path, _chatterbox_model.sr, wav_int16)
            
            print(f"[TTS] Success! Audio saved to: {output_path}")
            return output_path
        
        except Exception as e:
            last_exception = e
            print(f"[TTS] Attempt {attempt + 1} failed: {e}")
            
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                print(f"[TTS] Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
    
    # All retries failed
    raise Exception(
        f"TTS generation failed after {max_retries} attempts. "
        f"Last error: {last_exception}"
    )


# =============================================================================
# END OF UTILS
# =============================================================================

