# Psychotherapy Ads - Setup Complete

**Date:** November 5, 2025
**Status:** ✅ Production Ready

---

## What Was Done

### 1. ✅ Infrastructure Integration
- Added `@~/.claude/global-infrastructure.md` import to CLAUDE.md
- Project now follows three-Claude infrastructure pattern
- Shares deployment, API, and storage patterns with all Fergi projects

### 2. ✅ Project Switcher Integration
- Already integrated into `claude-project-switcher.sh`
- Position #6 in switcher menu
- Accessible via: `start_claude` and select option 6

### 3. ✅ Verified PDF Generation
- ReportLab 4.4.4 installed and working
- Test generation successful: `output/test-nov5.pdf` (3.6K)
- Output format: 4.75" × 5.625" (Pasatiempo tabloid quarter-page, 300 DPI)

### 4. ✅ Documentation Updated
- START_HERE_PROJECTS.md now includes Psychotherapy Ads
- Listed as project #4 in main documentation
- Quick start commands provided

---

## Project Overview

### Purpose
Generate print-ready PDFs for Santa Fe New Mexican Pasatiempo magazine ads (quarter-page format).

### Key Features
- **Automated PDF generation** from text copy (title + essay)
- **Professional layout** with header, body, and footer
- **Contact info** automatically included
- **One-command workflow** from draft to PDF

### Specifications
- **Dimensions:** 4.75" × 5.625" (tabloid quarter-page)
- **Resolution:** 300 DPI
- **Color Mode:** CMYK
- **Submission Deadline:** Monday 5:00 PM for Friday publication

---

## Directory Structure

```
PsychotherapyAds/
├── .claude/                    # Claude Code configuration
├── CLAUDE.md                   # Project documentation (✅ updated)
├── README.md                   # Quick reference
├── PASATIEMPO_SPECS.md        # Ad specifications
├── generate_ad.py             # ⭐ Main script
├── requirements.txt           # Python dependencies
├── working/                   # Draft ads
│   ├── test-ad.txt           # Example ad
│   └── bitcoin.txt           # Sample ad
├── output/                    # Generated PDFs
│   └── test-nov5.pdf         # ✅ Test output
├── assets/                    # Production assets
│   └── headshot.jpg          # (optional)
└── templates/                 # Ad templates
```

---

## How to Use

### Basic Workflow

1. **Write your ad text** in a file:
   ```
   Your Ad Title

   Your essay text (350-450 words). First paragraph...

   Final thought. Trust me. Call me.
   ```

2. **Generate PDF:**
   ```bash
   cd ~/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds
   python3 generate_ad.py --input working/your-draft.txt --output output/your-ad.pdf
   ```

3. **Submit to Pasatiempo** by Monday 5:00 PM

### Using Project Switcher

```bash
start_claude
# Select option 6: Psychotherapy Ads
```

---

## Source Material

**Existing Ads:** `~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`
- 66 published PDFs
- Topics include: AI, anxiety, depression, mindfulness, neuroscience, etc.
- All follow consistent format and style

**Sample Ads:**
- A Reading.pdf
- Anxiety and Stress.pdf
- Full Spectrum.pdf
- Hug Your AI.pdf
- Metacognition.pdf
- Mind Wandering.pdf
- Your Multiplicity.pdf

---

## Contact Information (Auto-included in PDFs)

**Practitioner:** Joe Ferguson, PhD
**Credentials:**
- PhD Clinical Psychology, Fielding University
- MBA, Wharton School of Business

**Service:** Concise Personal Counseling
**Rate:** $225 per 70-minute session
**Location:** Walking Distance From St. John's College
**Contact:**
- Phone: (505) 913-7159
- Email: DrJoe@Fergi.com
- Website: www.Fergi.com
- Licenses: NM LICENSE 1401 / CA LICENSE 22260

---

## Publication Details

**Santa Fe New Mexican - Pasatiempo**
- Frequency: Every Friday
- Circulation: 25,282
- Format: Tabloid, stitch & trim
- Ad Type: Quarter-page modular

**Contact:**
- Retail Sales Manager: Wendy Ortega
- Phone: 505-995-3852
- Website: santafenewmexican.com/advertising/

**Deadlines:**
- Space Reserve: Monday, 5:00 PM
- Ad Copy: Monday, 5:00 PM
- Publication: Friday

---

## Next Steps

### To Generate Your First Ad:

1. **Write ad copy** in `working/my-new-ad.txt`
2. **Generate PDF:** `python3 generate_ad.py --input working/my-new-ad.txt --output output/my-new-ad.pdf`
3. **Review:** `open output/my-new-ad.pdf`
4. **Submit to Pasatiempo** (by Monday 5 PM)

### To Study Existing Ads:

```bash
# List all existing ads
ls ~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/

# View a specific ad (Claude can read PDFs)
cat ~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/"Full Spectrum.pdf"
```

---

## Technical Details

### Dependencies
- Python 3
- ReportLab 4.4.4 (✅ installed)
- Pillow (for image handling)

### Install Dependencies
```bash
pip3 install reportlab Pillow
```

### Script Options
```bash
# From text file
python3 generate_ad.py --input working/draft.txt --output output/ad.pdf

# From command line
python3 generate_ad.py --title "My Title" --text "My essay text..." --output output/ad.pdf
```

---

## Infrastructure Integration

This project follows the Fergi three-Claude development workflow:

1. **Claude.ai Regular** (Browser) - Planning and coordination
2. **Claude Code CLI** (Local) - Testing and quick updates
3. **Claude Code Web** ($1000 credit) - Bulk generation

**Shared Infrastructure:**
- Paul's Server: SSH access for deployment (if needed)
- GitHub: Version control (@fergidotcom account)
- Dropbox: Data storage and backup
- APIs: Anthropic Claude API (for content generation)

See `FERGI_INFRASTRUCTURE_GUIDE.md` for complete details.

---

## Quality Checklist

Before submitting to Pasatiempo:

### Dimensions
- [ ] PDF is exactly 4.75" × 5.625"
- [ ] 300 DPI resolution
- [ ] CMYK color mode

### Content
- [ ] Title clear and readable
- [ ] Essay: 350-450 words
- [ ] Ends with "Trust me. Call me."
- [ ] All contact info correct

### Technical
- [ ] Fonts embedded
- [ ] File size < 5 MB
- [ ] Opens correctly in Adobe Reader

### Submission
- [ ] Submitted by Monday 5 PM
- [ ] Confirmation received

---

## Summary

✅ **Project is production ready!**

All systems tested and working:
- Infrastructure integration complete
- Project switcher configured
- PDF generation working
- Documentation updated
- Example ads available

**Ready to generate ads for Pasatiempo!**

---

**Project Location:** `/Users/joeferguson/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds`
**Setup Date:** November 5, 2025
**Status:** Complete and operational
