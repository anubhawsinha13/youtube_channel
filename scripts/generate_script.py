#!/usr/bin/env python3
"""
Script Generator for YouTube Videos
Generates prompts and manages script creation workflow
"""

import json
import os
from datetime import datetime
from pathlib import Path

class ScriptGenerator:
    def __init__(self, config_path="configs/ai_tools.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.templates_dir = Path("templates")
        self.output_dir = Path("outputs/scripts")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_prompt(self, topic, word_count=1500, style="documentary-style", tone="engaging", audience="general"):
        """Generate a script prompt for AI tools"""
        template_path = self.templates_dir / "script_prompt_template.txt"
        
        with open(template_path, 'r') as f:
            template = f.read()
        
        prompt = template.format(
            WORD_COUNT=word_count,
            TOPIC=topic,
            STYLE=style,
            TONE=tone,
            AUDIENCE=audience
        )
        
        return prompt
    
    def save_prompt(self, topic, prompt):
        """Save generated prompt to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_')).strip()[:50]
        filename = f"{timestamp}_{safe_topic.replace(' ', '_')}_prompt.txt"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w') as f:
            f.write(f"TOPIC: {topic}\n")
            f.write(f"GENERATED: {datetime.now().isoformat()}\n")
            f.write("=" * 60 + "\n\n")
            f.write(prompt)
        
        return filepath
    
    def create_script_metadata(self, topic, script_content):
        """Create metadata file for a generated script"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_')).strip()[:50]
        
        metadata = {
            "topic": topic,
            "created": datetime.now().isoformat(),
            "word_count": len(script_content.split()),
            "script_file": f"{timestamp}_{safe_topic.replace(' ', '_')}_script.txt",
            "status": "draft"
        }
        
        metadata_path = self.output_dir / f"{timestamp}_{safe_topic.replace(' ', '_')}_metadata.json"
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        script_path = self.output_dir / metadata["script_file"]
        with open(script_path, 'w') as f:
            f.write(script_content)
        
        return metadata_path, script_path

def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python generate_script.py <topic> [word_count] [style]")
        print("Example: python generate_script.py 'The Rise and Fall of Blackberry' 1500 documentary-style")
        sys.exit(1)
    
    topic = sys.argv[1]
    word_count = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    style = sys.argv[3] if len(sys.argv) > 3 else "documentary-style"
    
    generator = ScriptGenerator()
    prompt = generator.generate_prompt(topic, word_count, style)
    prompt_path = generator.save_prompt(topic, prompt)
    
    print(f"✅ Prompt generated and saved to: {prompt_path}")
    print("\n" + "=" * 60)
    print("PROMPT:")
    print("=" * 60)
    print(prompt)
    print("\n" + "=" * 60)
    print("\n📋 Next steps:")
    print("1. Copy this prompt to ChatGPT/Claude/Jasper")
    print("2. Paste the generated script back into a file in outputs/scripts/")
    print("3. Use the script with generate_visuals.py to create visual prompts")

if __name__ == "__main__":
    main()
