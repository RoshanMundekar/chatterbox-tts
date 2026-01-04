import sys
import os
import threading
import time
from datetime import datetime

# Add current directory to path
sys.path.append(os.getcwd())

from flow import build_flow

def run_debug_flow(topic):
    log_file = "debug_trace.txt"
    
    def log(msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        line = f"[{timestamp}] {msg}"
        print(line)
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    # Clear previous log
    with open(log_file, "w", encoding="utf-8") as f:
        f.write(f"DEBUG TRACE START - Topic: {topic}\n")

    log("Initializing Flow...")

    # Mock shared state with a progress callback
    def on_progress(step_name, step_index):
        log(f"PROGRESS UPDATE: Step {step_index} - {step_name}")

    shared = {
        "user_query": topic,
        "on_progress": on_progress
    }

    try:
        log("Building Flow...")
        flow = build_flow()
        
        log("Starting Flow Execution...")
        # Check if nodes.py has been patched to use on_progress yet
        # If not, this might only log what we see here. 
        # But this script is also to verify IF the flow runs at all.
        
        flow.run(shared)
        
        log("Flow Execution Completed Successfully.")
        
        # Check outputs
        if "output_file" in shared:
            log(f"Generated Code File: {shared['output_file']}")
        
        if "voice_over_files" in shared:
            log(f"Generated Audio Files: {len(shared['voice_over_files'])}")

    except Exception as e:
        log(f"CRITICAL ERROR: {str(e)}")
        import traceback
        traceback.print_exc(file=sys.stdout)
        with open(log_file, "a", encoding="utf-8") as f:
            traceback.print_exc(file=f)

if __name__ == "__main__":
    topic = input("Enter topic for debug run (or press Enter for default 'Photosynthesis'): ").strip()
    if not topic:
        topic = "Photosynthesis"
    
    run_debug_flow(topic)
