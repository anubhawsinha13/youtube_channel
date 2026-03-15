#!/usr/bin/env python3
"""
Visual Generator for YouTube Videos
Extracts visual cues from scripts and generates prompts for image/video generation
"""

import re
import json
from pathlib import Path
from datetime import datetime

class VisualGenerator:
    def __init__(self):
        self.templates_dir = Path("templates")
        self.output_dir = Path("outputs/visuals")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def extract_visual_cues(self, script_content):
        """Extract [VISUAL CUE] markers from script"""
        pattern = r'\[VISUAL CUE[:\s]+([^\]]+)\]'
        cues = re.findall(pattern, script_content, re.IGNORECASE)
        return cues
    
    def generate_image_prompts(self, visual_cues, mood="cinematic", color_palette="muted colors"):
        """Generate Midjourney-style prompts for images"""
        prompts = []
        template = "{description}, stylized, high quality, cinematic, {mood}, {color_palette}"
        
        for i, cue in enumerate(visual_cues, 1):
            prompt = template.format(
                description=cue.strip(),
                mood=mood,
                color_palette=color_palette
            )
            prompts.append({
                "scene_number": i,
                "description": cue.strip(),
                "type": "image",
                "tool": "Midjourney",
                "prompt": prompt
            })
        
        return prompts
    
    def generate_video_prompts(self, visual_cues, camera_movement="slow pan", mood="dramatic"):
        """Generate Runway Gen-2/Pika prompts for video clips"""
        prompts = []
        template = "{description}, cinematic, high quality, {camera_movement}, {mood}"
        
        for i, cue in enumerate(visual_cues, 1):
            prompt = template.format(
                description=cue.strip(),
                camera_movement=camera_movement,
                mood=mood
            )
            prompts.append({
                "scene_number": i,
                "description": cue.strip(),
                "type": "video",
                "tool": "Runway Gen-2",
                "prompt": prompt
            })
        
        return prompts
    
    def generate_stock_footage_keywords(self, topic, scene_types):
        """Generate keywords for stock footage search"""
        keywords = []
        for scene_type in scene_types:
            keyword = f"{topic} {scene_type}"
            keywords.append({
                "keyword": keyword,
                "sources": ["InVideo", "Pexels", "Pixabay"]
            })
        return keywords
    
    def process_script(self, script_path):
        """Process a script file and generate all visual prompts"""
        with open(script_path, 'r') as f:
            script_content = f.read()
        
        visual_cues = self.extract_visual_cues(script_content)
        
        if not visual_cues:
            print("⚠️  No [VISUAL CUE] markers found in script.")
            print("   Add markers like: [VISUAL CUE: description] in your script")
            return None
        
        image_prompts = self.generate_image_prompts(visual_cues)
        video_prompts = self.generate_video_prompts(visual_cues)
        
        output = {
            "script_file": str(script_path),
            "generated": datetime.now().isoformat(),
            "total_scenes": len(visual_cues),
            "image_prompts": image_prompts,
            "video_prompts": video_prompts
        }
        
        # Save output
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"{timestamp}_visual_prompts.json"
        
        with open(output_file, 'w') as f:
            json.dump(output, f, indent=2)
        
        # Create human-readable summary
        summary_file = self.output_dir / f"{timestamp}_visual_prompts.txt"
        with open(summary_file, 'w') as f:
            f.write("VISUAL GENERATION PROMPTS\n")
            f.write("=" * 60 + "\n\n")
            
            f.write("IMAGE PROMPTS (Midjourney):\n")
            f.write("-" * 60 + "\n")
            for item in image_prompts:
                f.write(f"\nScene {item['scene_number']}: {item['description']}\n")
                f.write(f"Prompt: {item['prompt']}\n")
            
            f.write("\n\nVIDEO PROMPTS (Runway Gen-2):\n")
            f.write("-" * 60 + "\n")
            for item in video_prompts:
                f.write(f"\nScene {item['scene_number']}: {item['description']}\n")
                f.write(f"Prompt: {item['prompt']}\n")
        
        return output_file, summary_file

def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python generate_visuals.py <script_file>")
        print("Example: python generate_visuals.py outputs/scripts/20240101_blackberry_script.txt")
        sys.exit(1)
    
    script_path = Path(sys.argv[1])
    
    if not script_path.exists():
        print(f"❌ Error: Script file not found: {script_path}")
        sys.exit(1)
    
    generator = VisualGenerator()
    output_file, summary_file = generator.process_script(script_path)
    
    print(f"✅ Visual prompts generated!")
    print(f"   JSON: {output_file}")
    print(f"   Summary: {summary_file}")
    print("\n📋 Next steps:")
    print("1. Use image prompts with Midjourney")
    print("2. Use video prompts with Runway Gen-2 or Pika")
    print("3. Download generated visuals to outputs/visuals/")

if __name__ == "__main__":
    main()
