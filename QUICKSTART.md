# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Create Your First Project

```bash
python3 scripts/workflow_manager.py create "Your Video Topic" "Niche Name" "Video Title"
```

**Example:**
```bash
python3 scripts/workflow_manager.py create "The rise and fall of Blackberry" "History & Biographies" "What Happened to Blackberry?"
```

This creates a project file and generates a workflow guide.

### Step 2: Generate Script Prompt

```bash
python3 scripts/generate_script.py "Your Topic" 1500 documentary-style
```

**Example:**
```bash
python3 scripts/generate_script.py "The rise and fall of Blackberry" 1500 documentary-style
```

**What to do:**
1. Copy the generated prompt
2. Paste it into ChatGPT Plus or Claude
3. Save the generated script to `outputs/scripts/your_script.txt`

### Step 3: Generate Visual Prompts

```bash
python3 scripts/generate_visuals.py outputs/scripts/your_script.txt
```

**What to do:**
1. Use the image prompts with **Midjourney**
2. Use the video prompts with **Runway Gen-2** or **Pika**
3. Download generated visuals to `outputs/visuals/`

### Step 4: Generate Thumbnail

```bash
python3 scripts/generate_thumbnail.py "Video Title" "Topic" "Niche"
```

**Example:**
```bash
python3 scripts/generate_thumbnail.py "What Happened to Blackberry?" "The rise and fall of Blackberry" "History & Biographies"
```

**What to do:**
1. Use the Canva prompt with **Canva Magic Media**
2. Or use the Midjourney prompt with **Midjourney**
3. Add text overlay
4. Save to `outputs/thumbnails/`

### Step 5: Generate Voiceover

**Using ElevenLabs:**
1. Go to ElevenLabs.io
2. Select "Deep Narration" voice
3. Upload your script from `outputs/scripts/`
4. Generate and download
5. Save to `outputs/voiceovers/`

### Step 6: Edit Video

**Using CapCut Desktop:**
1. Import voiceover from `outputs/voiceovers/`
2. Import visuals from `outputs/visuals/`
3. Match visuals to script timing
4. Add Ken Burns effects to static images (slow zoom)
5. Add background music
6. Export to `outputs/final_videos/`

### Step 7: Upload to YouTube

**Before uploading:**
1. ✅ Complete compliance checklist: `docs/compliance_checklist.md`
2. ✅ Prepare metadata (title, description, tags)
3. ✅ Check "Altered Content" box in YouTube Studio (REQUIRED for AI content)

**Upload:**
1. Go to YouTube Studio
2. Upload your video from `outputs/final_videos/`
3. Fill in metadata
4. ✅ **IMPORTANT**: Check "Altered Content" disclosure
5. Set category and tags
6. Publish!

## 📋 Complete Example Workflow

See the example script at: `outputs/scripts/example_blackberry_script.txt`

This shows a complete script with:
- Hook (first 10 seconds)
- Clear sections
- Visual cues marked as `[VISUAL CUE: description]`
- Conclusion with CTA

## 🎯 Available Niches

Choose from these high-CPM niches:

1. **AI News & Tools** - `"AI News & Tools"`
2. **True Crime Documentaries** - `"True Crime Documentaries"`
3. **Finance & Investing** - `"Finance & Investing"`
4. **History & Biographies** - `"History & Biographies"`
5. **Health & Wellness** - `"Health & Wellness"`

## ⚠️ Critical Reminders

1. **AI Disclosure**: Always check "Altered Content" in YouTube Studio
2. **Value Add**: Don't just copy-paste Wikipedia—add unique angles
3. **Copyright**: Don't generate copyrighted characters
4. **Quality**: Professional editing and production required

## 🛠️ Troubleshooting

**Script not generating?**
- Make sure Python 3 is installed
- Check that templates are in `templates/` directory

**Visual prompts empty?**
- Make sure your script includes `[VISUAL CUE: description]` markers
- See example script for format

**Need help?**
- Check `README.md` for detailed documentation
- Review `docs/compliance_checklist.md` before upload

## 📊 Track Your Progress

```bash
# Check project status
python3 scripts/workflow_manager.py status <project_id>

# Update a phase
python3 scripts/workflow_manager.py update <project_id> script completed outputs/scripts/your_script.txt

# Generate workflow guide
python3 scripts/workflow_manager.py guide <project_id>
```

---

**Ready to create your first video?** Start with Step 1 above! 🎬
