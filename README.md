# Faceless YouTube Channel Development System

An automated production system for creating profitable, AI-powered YouTube videos with strict adherence to 2026 platform policies.

## 🎯 Overview

This system automates the production pipeline for faceless YouTube channels, from topic selection to final video upload, using AI tools while maintaining quality and compliance.

## 📁 Project Structure

```
youtube_channel/
├── configs/              # Configuration files
│   ├── ai_tools.json     # AI tool settings and prompts
│   └── niches.json       # Niche definitions and strategies
├── templates/            # Prompt templates
│   ├── script_prompt_template.txt
│   ├── visual_prompt_template.txt
│   └── thumbnail_prompt_template.txt
├── scripts/             # Automation scripts
│   ├── generate_script.py
│   ├── generate_visuals.py
│   ├── generate_thumbnail.py
│   ├── workflow_manager.py
│   └── tech_history_example.py
├── outputs/             # Generated content
│   ├── scripts/
│   ├── voiceovers/
│   ├── visuals/
│   ├── thumbnails/
│   └── final_videos/
├── docs/                # Documentation
│   └── compliance_checklist.md
└── README.md
```

## 🚀 Quick Start

### 1. Create a New Project

```bash
python scripts/workflow_manager.py create "Your Topic" "Niche Name" "Video Title"
```

Example:
```bash
python scripts/workflow_manager.py create "The rise and fall of Blackberry" "History & Biographies" "What Happened to Blackberry?"
```

### 2. Generate Script Prompt

```bash
python scripts/generate_script.py "Your Topic" 1500 documentary-style
```

Copy the generated prompt to ChatGPT/Claude, then save the script to `outputs/scripts/`.

### 3. Generate Visual Prompts

```bash
python scripts/generate_visuals.py outputs/scripts/your_script.txt
```

Use the generated prompts with:
- **Midjourney** for images
- **Runway Gen-2** or **Pika** for video clips

### 4. Generate Thumbnail Specification

```bash
python scripts/generate_thumbnail.py "Video Title" "Topic" "Niche"
```

Use the prompts with **Canva Magic Media** or **Midjourney**.

### 5. Generate Voiceover

Use **ElevenLabs** with "Deep Narration" voice:
- Input: Your script from `outputs/scripts/`
- Output: Save to `outputs/voiceovers/`

### 6. Edit Video

Use **CapCut Desktop** (or InVideo AI/Pictory):
- Match visuals to voiceover
- Add Ken Burns effects to static images
- Add background music
- Export to `outputs/final_videos/`

### 7. Upload & Compliance

Before uploading:
1. Complete the compliance checklist (`docs/compliance_checklist.md`)
2. ✅ Check "Altered Content" box in YouTube Studio (required for AI content)
3. Prepare metadata (title, description, tags)

## 📋 Available Niches

1. **AI News & Tools** - High CPM, very high affiliate potential
2. **True Crime Documentaries** - High CPM, high retention
3. **Finance & Investing** - Very high CPM, highest ad revenue
4. **History & Biographies** - Medium CPM, animated storytelling
5. **Health & Wellness** - High CPM, calm narration style

## 🛠️ AI Tool Stack

| Phase | Primary Tool | Alternatives |
|-------|-------------|--------------|
| Scripting | ChatGPT Plus | Claude, Jasper |
| Voiceover | ElevenLabs | Murf.ai, Speechify |
| Images | Midjourney | - |
| Video Clips | Runway Gen-2 | Pika |
| Editing | CapCut Desktop | InVideo AI, Pictory |
| Thumbnails | Canva Magic Media | Midjourney |

## ⚠️ Critical Compliance (2026)

### AI Content Disclosure
- **MUST** check "Altered Content" box in YouTube Studio
- Required for realistic AI-generated content
- Failure can lead to demonetization

### Copyright
- Do NOT generate copyrighted characters
- Create original content
- Use licensed/royalty-free assets

### Value Add Requirement
- Do NOT just copy-paste Wikipedia
- Add unique angles, editing, curation
- Professional production quality required

## 📊 Workflow Management

### Check Project Status
```bash
python scripts/workflow_manager.py status <project_id>
```

### Update Phase Status
```bash
python scripts/workflow_manager.py update <project_id> <phase> <status> [file_path]
```

### Generate Workflow Guide
```bash
python scripts/workflow_manager.py guide <project_id>
```

## 💰 Monetization Strategy

1. **Ad Revenue (AdSense)**
   - Requires: 1,000 subscribers + 4,000 watch hours
   - Highest revenue: Finance & Investing niche

2. **Affiliate Marketing**
   - Place links in video descriptions
   - Best for: AI News & Tools, Finance niches

3. **Sponsorships**
   - Available after gaining traction
   - 60-second shout-outs

4. **Digital Products**
   - Sell guides/courses related to niche
   - Example: "Investment Checklist" for finance channel

## 📝 Example Workflow

See `scripts/tech_history_example.py` for a complete example of the "What Happened to Blackberry?" video workflow.

Run it with:
```bash
python scripts/tech_history_example.py
```

## 🔧 Configuration

Edit `configs/ai_tools.json` to customize:
- AI tool preferences
- Prompt templates
- Default settings

Edit `configs/niches.json` to:
- Add new niches
- Modify niche strategies
- Update content examples

## 📚 Documentation

- **Compliance Checklist**: `docs/compliance_checklist.md`
- **Plan**: `plan.md`
- **Templates**: `templates/` directory

## 🎬 Production Tips

1. **Scripts**: Always include `[VISUAL CUE: description]` markers for visual generation
2. **Voiceovers**: Use "Deep Narration" or clone your own voice for authenticity
3. **Visuals**: Apply Ken Burns effects to static images to keep them dynamic
4. **Thumbnails**: Keep text to 3-7 words, use high contrast
5. **Editing**: Match visuals to script timing, add smooth transitions

## ⚡ Next Steps

1. Choose your niche from `configs/niches.json`
2. Create your first project using `workflow_manager.py`
3. Follow the generated workflow guide
4. Complete compliance checklist before upload
5. Track your progress and iterate

## 📞 Support

For issues or questions:
1. Check the compliance checklist
2. Review the workflow guide for your project
3. Ensure all AI tools are properly configured

---

**Remember**: Quality and compliance are key. Always add value, disclose AI content, and create original, engaging videos.
