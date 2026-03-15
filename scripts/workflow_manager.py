#!/usr/bin/env python3
"""
Workflow Manager for YouTube Video Production
Orchestrates the entire production pipeline from topic to final video
"""

import json
import os
from pathlib import Path
from datetime import datetime

class WorkflowManager:
    def __init__(self):
        self.project_dir = Path(".")
        self.output_dir = Path("outputs")
        self.config_dir = Path("configs")
        
    def create_project(self, topic, niche, video_title=None):
        """Create a new video project"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_')).strip()[:50]
        project_id = f"{timestamp}_{safe_topic.replace(' ', '_')}"
        
        project = {
            "project_id": project_id,
            "topic": topic,
            "niche": niche,
            "video_title": video_title or topic,
            "created": datetime.now().isoformat(),
            "status": "planning",
            "phases": {
                "script": {"status": "pending", "file": None},
                "voiceover": {"status": "pending", "file": None},
                "visuals": {"status": "pending", "files": []},
                "thumbnail": {"status": "pending", "file": None},
                "editing": {"status": "pending", "file": None},
                "upload": {"status": "pending", "youtube_url": None}
            },
            "compliance": {
                "ai_disclosure": False,
                "copyright_check": False,
                "value_add_verified": False,
                "metadata_prepared": False
            }
        }
        
        # Save project file
        project_file = self.output_dir / f"{project_id}_project.json"
        with open(project_file, 'w') as f:
            json.dump(project, f, indent=2)
        
        return project, project_file
    
    def update_phase(self, project_file, phase, status, file_path=None):
        """Update a phase in the project"""
        with open(project_file, 'r') as f:
            project = json.load(f)
        
        if phase in project["phases"]:
            project["phases"][phase]["status"] = status
            if file_path:
                if phase == "visuals":
                    if "files" not in project["phases"][phase]:
                        project["phases"][phase]["files"] = []
                    project["phases"][phase]["files"].append(str(file_path))
                else:
                    project["phases"][phase]["file"] = str(file_path)
        
        with open(project_file, 'w') as f:
            json.dump(project, f, indent=2)
        
        return project
    
    def check_compliance(self, project_file):
        """Check compliance status for a project"""
        with open(project_file, 'r') as f:
            project = json.load(f)
        
        checklist_path = Path("docs/compliance_checklist.md")
        print("\n" + "=" * 60)
        print("COMPLIANCE CHECKLIST")
        print("=" * 60)
        
        for key, value in project["compliance"].items():
            status = "✅" if value else "❌"
            print(f"{status} {key.replace('_', ' ').title()}: {value}")
        
        print("\n" + "=" * 60)
        print("PROJECT STATUS")
        print("=" * 60)
        
        for phase, info in project["phases"].items():
            status_icon = "✅" if info["status"] == "completed" else "⏳" if info["status"] == "in_progress" else "❌"
            print(f"{status_icon} {phase.title()}: {info['status']}")
        
        return project["compliance"]
    
    def generate_workflow_guide(self, project_file):
        """Generate a step-by-step workflow guide for the project"""
        with open(project_file, 'r') as f:
            project = json.load(f)
        
        guide = f"""
# Workflow Guide: {project['video_title']}

## Project Information
- **Topic**: {project['topic']}
- **Niche**: {project['niche']}
- **Project ID**: {project['project_id']}
- **Created**: {project['created']}

## Production Workflow

### Phase 1: Script Generation
```bash
python scripts/generate_script.py "{project['topic']}" 1500 documentary-style
```
1. Copy the generated prompt to ChatGPT/Claude
2. Save the script to: outputs/scripts/{project['project_id']}_script.txt
3. Update project: python scripts/workflow_manager.py update {project['project_id']} script completed

### Phase 2: Visual Generation
```bash
python scripts/generate_visuals.py outputs/scripts/{project['project_id']}_script.txt
```
1. Use image prompts with Midjourney
2. Use video prompts with Runway Gen-2 or Pika
3. Download visuals to: outputs/visuals/
4. Update project when complete

### Phase 3: Voiceover Generation
1. Use ElevenLabs with "Deep Narration" voice
2. Input: outputs/scripts/{project['project_id']}_script.txt
3. Save to: outputs/voiceovers/{project['project_id']}_voiceover.mp3
4. Update project when complete

### Phase 4: Thumbnail Generation
```bash
python scripts/generate_thumbnail.py "{project['video_title']}" "{project['topic']}" "{project['niche']}"
```
1. Use Canva Magic Media or Midjourney with generated prompts
2. Add text overlay
3. Save to: outputs/thumbnails/{project['project_id']}_thumbnail.png
4. Update project when complete

### Phase 5: Video Editing
1. Import to CapCut Desktop (or InVideo AI/Pictory)
2. Match visuals to voiceover
3. Add Ken Burns effects to static images
4. Add background music
5. Export to: outputs/final_videos/{project['project_id']}_final.mp4

### Phase 6: Upload & Compliance
1. Complete compliance checklist (docs/compliance_checklist.md)
2. Prepare metadata (title, description, tags)
3. Upload to YouTube
4. ✅ Check "Altered Content" box (required for AI content)
5. Set appropriate category and tags

## Next Steps
Run: python scripts/workflow_manager.py status {project['project_id']}
"""
        
        guide_path = self.output_dir / f"{project['project_id']}_workflow.md"
        with open(guide_path, 'w') as f:
            f.write(guide)
        
        return guide_path

def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python workflow_manager.py create <topic> <niche> [video_title]")
        print("  python workflow_manager.py status <project_id>")
        print("  python workflow_manager.py update <project_id> <phase> <status> [file_path]")
        print("  python workflow_manager.py guide <project_id>")
        sys.exit(1)
    
    manager = WorkflowManager()
    command = sys.argv[1]
    
    if command == "create":
        if len(sys.argv) < 4:
            print("Usage: python workflow_manager.py create <topic> <niche> [video_title]")
            sys.exit(1)
        topic = sys.argv[2]
        niche = sys.argv[3]
        video_title = sys.argv[4] if len(sys.argv) > 4 else None
        project, project_file = manager.create_project(topic, niche, video_title)
        print(f"✅ Project created: {project['project_id']}")
        print(f"   Project file: {project_file}")
        guide_path = manager.generate_workflow_guide(project_file)
        print(f"   Workflow guide: {guide_path}")
    
    elif command == "status":
        if len(sys.argv) < 3:
            print("Usage: python workflow_manager.py status <project_id>")
            sys.exit(1)
        project_id = sys.argv[2]
        project_file = Path(f"outputs/{project_id}_project.json")
        if not project_file.exists():
            print(f"❌ Project not found: {project_file}")
            sys.exit(1)
        manager.check_compliance(project_file)
    
    elif command == "update":
        if len(sys.argv) < 5:
            print("Usage: python workflow_manager.py update <project_id> <phase> <status> [file_path]")
            sys.exit(1)
        project_id = sys.argv[2]
        phase = sys.argv[3]
        status = sys.argv[4]
        file_path = sys.argv[5] if len(sys.argv) > 5 else None
        project_file = Path(f"outputs/{project_id}_project.json")
        if not project_file.exists():
            print(f"❌ Project not found: {project_file}")
            sys.exit(1)
        manager.update_phase(project_file, phase, status, file_path)
        print(f"✅ Updated {phase} to {status}")
    
    elif command == "guide":
        if len(sys.argv) < 3:
            print("Usage: python workflow_manager.py guide <project_id>")
            sys.exit(1)
        project_id = sys.argv[2]
        project_file = Path(f"outputs/{project_id}_project.json")
        if not project_file.exists():
            print(f"❌ Project not found: {project_file}")
            sys.exit(1)
        guide_path = manager.generate_workflow_guide(project_file)
        print(f"✅ Workflow guide generated: {guide_path}")

if __name__ == "__main__":
    main()
