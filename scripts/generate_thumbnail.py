#!/usr/bin/env python3
"""
Thumbnail Generator for YouTube Videos
Generates thumbnail prompts based on video topic and niche
"""

import json
import sys
from pathlib import Path
from datetime import datetime

class ThumbnailGenerator:
    def __init__(self):
        self.templates_dir = Path("templates")
        self.output_dir = Path("outputs/thumbnails")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load niche config for color schemes
        with open("configs/niches.json", 'r') as f:
            niches = json.load(f)
            self.niche_colors = {n["name"]: self._extract_colors(n["name"]) for n in niches["niches"]}
    
    def _extract_colors(self, niche_name):
        """Extract color scheme based on niche"""
        color_map = {
            "AI News & Tools": "Blue/Purple tech gradients",
            "True Crime Documentaries": "Dark reds, blacks, dramatic shadows",
            "Finance & Investing": "Green/Gold, professional, trustworthy",
            "History & Biographies": "Sepia, vintage, nostalgic",
            "Health & Wellness": "Calm blues, greens, natural"
        }
        return color_map.get(niche_name, "high contrast, bold colors")
    
    def generate_canva_prompt(self, scene_description, emotion="dramatic", style="cinematic", niche=None):
        """Generate Canva Magic Media prompt"""
        color_scheme = self.niche_colors.get(niche, "high contrast, bold colors") if niche else "high contrast, bold colors"
        prompt = f"{scene_description}, {emotion}, {style}, {color_scheme}, engaging"
        return prompt
    
    def generate_midjourney_prompt(self, scene_description, niche=None):
        """Generate Midjourney prompt for thumbnail"""
        color_scheme = self.niche_colors.get(niche, "high contrast") if niche else "high contrast"
        prompt = f"{scene_description}, thumbnail design, bold text overlay, {color_scheme}, engaging, click-worthy"
        return prompt
    
    def create_thumbnail_spec(self, video_title, topic, niche=None, main_text=None, subtitle=None):
        """Create complete thumbnail specification"""
        # Extract key scene from title/topic
        scene_description = self._extract_scene_from_topic(topic, video_title)
        
        main_title = main_text or self._extract_title_text(video_title)
        
        spec = {
            "video_title": video_title,
            "topic": topic,
            "niche": niche,
            "generated": datetime.now().isoformat(),
            "text_overlay": {
                "main_title": main_title,
                "subtitle": subtitle,
                "max_words": 5
            },
            "prompts": {
                "canva": self.generate_canva_prompt(scene_description, niche=niche),
                "midjourney": self.generate_midjourney_prompt(scene_description, niche=niche)
            },
            "design_principles": {
                "bold_readable_text": True,
                "high_contrast": True,
                "engaging_faces_or_scenes": True,
                "clear_focal_point": True,
                "minimal_text": "3-7 words max"
            },
            "color_scheme": self.niche_colors.get(niche, "high contrast, bold colors") if niche else "high contrast, bold colors"
        }
        
        return spec
    
    def _extract_scene_from_topic(self, topic, title):
        """Extract a visual scene description from topic/title"""
        # Simple extraction - can be enhanced
        keywords = ["rise", "fall", "mystery", "case", "story", "explained", "review"]
        for keyword in keywords:
            if keyword.lower() in topic.lower() or keyword.lower() in title.lower():
                if "rise" in keyword.lower() or "fall" in keyword.lower():
                    return f"Dramatic scene showing {topic}, cinematic composition"
                elif "mystery" in keyword.lower() or "case" in keyword.lower():
                    return f"Mysterious dark scene related to {topic}, dramatic lighting"
        
        return f"Engaging scene related to {topic}, professional composition"
    
    def _extract_title_text(self, title):
        """Extract 3-5 word title for thumbnail"""
        words = title.split()[:5]
        return " ".join(words)
    
    def save_thumbnail_spec(self, spec):
        """Save thumbnail specification to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_title = "".join(c for c in spec["video_title"] if c.isalnum() or c in (' ', '-', '_')).strip()[:50]
        filename = f"{timestamp}_{safe_title.replace(' ', '_')}_thumbnail.json"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(spec, f, indent=2)
        
        # Create human-readable version
        txt_filename = f"{timestamp}_{safe_title.replace(' ', '_')}_thumbnail.txt"
        txt_filepath = self.output_dir / txt_filename
        
        with open(txt_filepath, 'w') as f:
            f.write("THUMBNAIL SPECIFICATION\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Video Title: {spec['video_title']}\n")
            f.write(f"Topic: {spec['topic']}\n")
            f.write(f"Niche: {spec.get('niche', 'Not specified')}\n\n")
            
            f.write("TEXT OVERLAY:\n")
            f.write(f"  Main Title: {spec['text_overlay']['main_title']}\n")
            if spec['text_overlay']['subtitle']:
                f.write(f"  Subtitle: {spec['text_overlay']['subtitle']}\n")
            f.write("\n")
            
            f.write("CANVA PROMPT:\n")
            f.write(f"  {spec['prompts']['canva']}\n\n")
            
            f.write("MIDJOURNEY PROMPT:\n")
            f.write(f"  {spec['prompts']['midjourney']}\n\n")
            
            f.write("COLOR SCHEME:\n")
            f.write(f"  {spec['color_scheme']}\n")
        
        return filepath, txt_filepath

def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_thumbnail.py <video_title> <topic> [niche] [main_text]")
        print("Example: python generate_thumbnail.py 'What Happened to Blackberry?' 'Blackberry company history' 'History & Biographies'")
        sys.exit(1)
    
    video_title = sys.argv[1]
    topic = sys.argv[2]
    niche = sys.argv[3] if len(sys.argv) > 3 else None
    main_text = sys.argv[4] if len(sys.argv) > 4 else None
    
    generator = ThumbnailGenerator()
    spec = generator.create_thumbnail_spec(video_title, topic, niche, main_text)
    json_path, txt_path = generator.save_thumbnail_spec(spec)
    
    print(f"✅ Thumbnail specification generated!")
    print(f"   JSON: {json_path}")
    print(f"   Summary: {txt_path}")
    print("\n📋 Next steps:")
    print("1. Use Canva prompt with Canva Magic Media")
    print("2. Or use Midjourney prompt with Midjourney")
    print("3. Add text overlay: " + spec['text_overlay']['main_title'])
    print("4. Save final thumbnail to outputs/thumbnails/")

if __name__ == "__main__":
    main()
