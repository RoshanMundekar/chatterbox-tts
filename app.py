import datetime
from flask import Flask, render_template, request, jsonify, send_from_directory
import threading
import time
import os
import io
import sys
from flow import build_flow

app = Flask(__name__, static_folder='medias')

# Global State to track generation progress
# In a real production app, use Redis or a database.
generation_state = {
    "is_running": False,
    "status": "idle", # idle, running, completed, error
    "logs": [],
    "current_step_index": 0,
    "video_url": None,
    "metadata": {}
}

# Redirect stdout to capture logs
class LoggerWriter:
    def __init__(self, logs_list):
        self.logs = logs_list
        self.terminal = sys.stdout

    def write(self, message):
        self.terminal.write(message)
        if message.strip():
            self.logs.append(message.strip())
            # Also log to debug file
            try:
                with open("debug_trace.txt", "a", encoding="utf-8") as f:
                    f.write(message)
            except:
                pass

    def flush(self):
        self.terminal.flush()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    topic = data.get('topic')
    
    if not topic:
        return jsonify({"error": "No topic provided"}), 400
        
    if generation_state["is_running"]:
        return jsonify({"error": "A generation is already in progress"}), 429
        
    # Reset state
    generation_state["is_running"] = True
    generation_state["status"] = "running"
    generation_state["logs"] = []
    generation_state["current_step_index"] = 0
    generation_state["video_url"] = None
    generation_state["metadata"] = data
    
    # Cleanup old videos to avoid false positives
    import shutil
    old_video_dir = os.path.join("medias", "videos", "generated_video")
    if os.path.exists(old_video_dir):
        try:
             shutil.rmtree(old_video_dir)
             print(f"Cleaned up old video directory: {old_video_dir}")
        except Exception as e:
             print(f"Warning: Could not clean up old videos: {e}")

    # Start thread
    thread = threading.Thread(target=run_agent_flow, args=(topic,))
    thread.start()
    
    return jsonify({"message": "Generation started", "topic": topic})

@app.route('/api/status', methods=['GET'])
def status():
    return jsonify(generation_state)

@app.route('/video/<path:filename>')
def serve_video(filename):
    return send_from_directory('medias/videos/generated_video', filename)

def run_agent_flow(topic):
    # Capture stdout
    original_stdout = sys.stdout
    sys.stdout = LoggerWriter(generation_state["logs"])
    
    try:
        generation_state["logs"].append(f"Starting flow for topic: {topic}")
        
        # Progress callback to update global state
        def on_progress(step_name, step_index):
            generation_state["current_step_index"] = step_index
            msg = f"STEP UPDATE: {step_name}"
            generation_state["logs"].append(msg)
            # Find a way to log to file too
            try:
                with open("debug_trace.txt", "a", encoding="utf-8") as f:
                     f.write(f"{datetime.now().strftime('%H:%M:%S')} - {msg}\n")
            except:
                pass
            
        shared = {
            "user_query": topic,
            "on_progress": on_progress,
            "auto_approve": True # Enable non-blocking mode for Web UI
        } 
        
        # Initialize debug log
        with open("debug_trace.txt", "a", encoding="utf-8") as f:
            f.write(f"\n{'='*50}\nNEW RUN: {topic}\n{'='*50}\n") 
        
        # Build flow
        flow = build_flow()
        flow.run(shared)
        
        generation_state["status"] = "completed"
        generation_state["current_step_index"] = 5
        
        # Find the generated video file recursively in medias/videos
        # Manim output structure varies by quality setting (-ql=480p15, -qm=720p30, etc)
        video_base_dir = os.path.join("medias", "videos", "generated_video")
        video_url = None
        
        if os.path.exists(video_base_dir):
            for root, dirs, files in os.walk(video_base_dir):
                for f in files:
                    if f.endswith(".mp4"):
                         # Found a video!
                         full_path = os.path.join(root, f)
                         # Assuming the latest one is what we want if multiple exist
                         relative_path = os.path.relpath(full_path, "medias/videos/generated_video")
                         video_url = f"/video/{relative_path.replace(os.path.sep, '/')}"
                         break
                if video_url:
                    break
        
        if video_url:
            generation_state["video_url"] = video_url
            generation_state["logs"].append(f"Video ready at: {video_url}")
        else:
             generation_state["logs"].append("No video file found in output directory.")
        
    except Exception as e:
        generation_state["status"] = "error"
        generation_state["error"] = str(e)
        import traceback
        error_msg = f"ERROR: {str(e)}"
        generation_state["logs"].append(error_msg)
        traceback.print_exc()
        
        # Log to file
        try:
            with open("debug_trace.txt", "a", encoding="utf-8") as f:
                f.write(f"\n{error_msg}\n")
                traceback.print_exc(file=f)
        except:
            pass
        
    finally:
        generation_state["is_running"] = False
        sys.stdout = original_stdout

if __name__ == '__main__':
    # Disable reloader because writing 'generated_video.py' causes Flask to restart
    # and kill the background generation thread.
    app.run(debug=True, port=5000, use_reloader=False)
