#!/usr/bin/env python3
"""
Example Workflow: Tech History Channel
Demonstrates the complete workflow for "What Happened to Blackberry?" video
"""

import subprocess
import sys
from pathlib import Path

def run_example():
    """Run the complete example workflow"""
    print("=" * 60)
    print("TECH HISTORY CHANNEL - EXAMPLE WORKFLOW")
    print("=" * 60)
    print("\nThis example demonstrates the workflow for:")
    print("Video: 'What Happened to Blackberry?'")
    print("Niche: History & Biographies")
    print("\n" + "=" * 60 + "\n")
    
    # Step 1: Create project
    print("Step 1: Creating project...")
    result = subprocess.run([
        sys.executable, "scripts/workflow_manager.py", "create",
        "The rise and fall of Blackberry company",
        "History & Biographies",
        "What Happened to Blackberry?"
    ], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print("Error:", result.stderr)
        return
    
    # Extract project ID from output (simplified - in real use, parse JSON)
    project_id = "example_blackberry"  # Would be extracted from output
    
    # Step 2: Generate script prompt
    print("\nStep 2: Generating script prompt...")
    result = subprocess.run([
        sys.executable, "scripts/generate_script.py",
        "The rise and fall of Blackberry company",
        "1500",
        "documentary-style"
    ], capture_output=True, text=True)
    print(result.stdout)
    
    # Step 3: Generate thumbnail prompt
    print("\nStep 3: Generating thumbnail specification...")
    result = subprocess.run([
        sys.executable, "scripts/generate_thumbnail.py",
        "What Happened to Blackberry?",
        "The rise and fall of Blackberry company",
        "History & Biographies"
    ], capture_output=True, text=True)
    print(result.stdout)
    
    print("\n" + "=" * 60)
    print("EXAMPLE WORKFLOW COMPLETE")
    print("=" * 60)
    print("\nNext steps (manual):")
    print("1. Use the generated script prompt with ChatGPT/Claude")
    print("2. Save the script to outputs/scripts/")
    print("3. Run: python scripts/generate_visuals.py <script_file>")
    print("4. Generate visuals using Midjourney and Runway Gen-2")
    print("5. Generate voiceover using ElevenLabs")
    print("6. Edit in CapCut Desktop")
    print("7. Upload to YouTube with 'Altered Content' disclosure")

if __name__ == "__main__":
    run_example()
