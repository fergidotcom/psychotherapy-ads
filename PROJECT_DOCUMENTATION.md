# Psychotherapy Ads - Complete Project Documentation

**Created:** November 4, 2025
**Purpose:** Generate print-ready PDFs for Santa Fe New Mexican Pasatiempo ads
**Status:** Production Ready

---

## What This Project Does

Converts your ad title and essay text into print-ready PDF files that meet Santa Fe New Mexican Pasatiempo specifications.

**Input:** Title + Text (250-260 words)
**Output:** Print-ready PDF (4.75" × 5.625", 300 DPI, CMYK)

---

## Essential Files

### For Claude Code

When working with this project, Claude Code needs these two files:

1. **CLAUDE.md** - Complete project documentation and context
2. **HOW_TO_USE.md** - User guide for generating ads

### Core Scripts

1. **generate_ad.py** - Main PDF generation script (Python/ReportLab)
2. **requirements.txt** - Python dependencies (reportlab, Pillow)

### Documentation

1. **README.md** - Project overview
2. **HOW_TO_USE.md** - Step-by-step usage guide
3. **PASATIEMPO_SPECS.md** - Santa Fe New Mexican technical specifications
4. **PROJECT_DOCUMENTATION.md** - This file (complete documentation)
5. **QUICKSTART.md** - 3-step quick reference

### Templates

1. **templates/draft-template.txt** - Basic ad template

---

## Directory Structure

```
PsychotherapyAds/
│
├── Core Scripts
│   ├── generate_ad.py              # PDF generator (main script)
│   └── requirements.txt            # Python dependencies
│
├── Documentation (for Claude Code)
│   ├── CLAUDE.md                   # ⭐ Primary project context
│   ├── HOW_TO_USE.md              # ⭐ User guide
│   ├── README.md                   # Overview
│   ├── PASATIEMPO_SPECS.md        # Technical specs
│   ├── PROJECT_DOCUMENTATION.md   # This file
│   └── QUICKSTART.md              # Quick reference
│
├── Templates
│   └── templates/draft-template.txt
│
├── Working Directories
│   ├── working/                    # Your ad drafts go here
│   │   ├── bitcoin.txt            # Example
│   │   └── test-ad.txt            # Test example
│   │
│   ├── output/                     # Generated PDFs appear here
│   │   ├── Bitcoin-v3.pdf         # Latest version
│   │   └── test-ad.pdf            # Test output
│   │
│   ├── assets/                     # Optional headshot photo
│   │   └── headshot.jpg           # (place your photo here)
│   │
│   └── archive/                    # Old ads (if needed)
│
└── Configuration
    └── .claude/                    # Claude Code project marker
```

---

## Technical Specifications

### Pasatiempo Quarter-Page Ad

**Dimensions:**
- Width: 4.75 inches
- Height: 5.625 inches
- Format: Tabloid quarter-page (modular)

**Print Specifications:**
- Resolution: 300 DPI
- Color Mode: CMYK
- File Format: PDF
- Margins: None (full bleed)

**NOTE:** This is the **tabloid quarter-page**, not the newspaper "quarter-fold" (which is 5.0" × 9.25").

### Layout Breakdown

```
┌─────────────────────────────────────┐
│  [BLACK HEADER - 0.65"]              │
│  White Title Text (28pt Helvetica Bold)
├─────────────────────────────────────┤
│  [WHITE BODY - 4.225"]               │
│                                      │
│  JOE FERGUSON, PhD (11pt italic)     │
│  Credentials (7.5pt)                 │
│                                      │
│  Essay Text (9pt Times Roman)        │
│  Drop cap first letter (36pt)        │
│  ~250-260 words maximum              │
│                                      │
├─────────────────────────────────────┤
│  [BLACK FOOTER - 0.75"]              │
│  Concise Personal Counseling         │
│  Contact information (7pt)           │
│  License numbers (6pt)               │
└─────────────────────────────────────┘

Total: 4.75" × 5.625"
```

---

## How It Works

### PDF Generation Process

1. **Parse Input:**
   - Read title and text from input file
   - Separate title from body text

2. **Create Canvas:**
   - Set dimensions: 4.75" × 5.625"
   - Set resolution: 300 DPI
   - Initialize CMYK color mode

3. **Draw Header:**
   - Black background (0.65" tall)
   - White title text (28pt, centered)
   - Auto-wrap long titles

4. **Draw Body:**
   - White background
   - Name and credentials (top right)
   - Essay text with drop cap
   - Text wrapping and flow

5. **Draw Footer:**
   - Black background (0.75" tall)
   - White contact information
   - License numbers and "ADVERTISEMENT"

6. **Save PDF:**
   - Export to specified output path
   - Embed fonts and images
   - Optimize for print

### Technology Stack

**Language:** Python 3
**PDF Library:** ReportLab 4.0+
**Image Processing:** Pillow 10.0+

**Why ReportLab:**
- Industry-standard PDF generation
- Precise control over layout
- CMYK color support
- Font embedding
- Production-quality output

---

## Word Count Capacity

**Maximum recommended:** 250-260 words

**Why this limit:**
The layout has these constraints:
- Total height: 5.625"
- Header: 0.65"
- Footer: 0.75"
- Body: 4.225" (available for text)

Body area includes:
- Name and credentials: ~0.5"
- Essay text: ~3.7" (available)

At 9pt font with 10.5pt line height:
- Each line: ~10.5 points = 0.146"
- Available lines: ~25 lines
- Words per line: ~10-12
- **Total capacity: ~250-260 words**

**Essays longer than 260 words will be cut off at the bottom.**

---

## Usage Workflow

### 1. Draft Your Ad

Write in any text editor:

```
Your Ad Title

Your essay here. First paragraph introduces the topic with a compelling hook...

Second paragraph develops the psychological or scientific concept...

Third paragraph applies it practically to everyday life...

Trust me. Call me.
```

Save to: `working/your-topic.txt`

### 2. Check Word Count

```bash
wc -w working/your-topic.txt
```

Should be ~250-260 words or less.

### 3. Generate PDF

```bash
python3 generate_ad.py --input working/your-topic.txt --output output/your-topic.pdf
```

### 4. Review Output

```bash
open output/your-topic.pdf
```

Check:
- All text appears (not cut off)
- Title displays correctly
- Footer information is accurate

### 5. Submit to Pasatiempo

Email or upload PDF by Monday 5:00 PM.

---

## Contact Information (Automated in Footer)

The script automatically includes:

**Name & Credentials:**
- JOE FERGUSON, PhD
- PhD Clinical Psychology, Fielding University
- MBA, Wharton School of Business

**Service & Rate:**
- Concise Personal Counseling
- $225 per 70-minute session
- Walking Distance From St. John's College

**Contact:**
- (505) 913-7159
- DrJoe@Fergi.com
- www.Fergi.com

**Licenses:**
- NM LICENSE 1401 / CA LICENSE 22260

To update this information, edit the `CONTACT_INFO` dictionary in `generate_ad.py`.

---

## Submission Details

### Santa Fe New Mexican - Pasatiempo

**Publication Schedule:**
- Frequency: Every Friday
- Circulation: 25,282
- Format: Tabloid, stitch & trim

**Deadlines:**
- Space Reserve: Monday 5:00 PM
- Ad Copy: Monday 5:00 PM
- Publication: Friday

**Submission:**
- Format: PDF (4.75" × 5.625")
- Method: Email or upload
- Contact: Wendy Ortega
- Phone: 505-995-3852
- Website: santafenewmexican.com/advertising/

---

## Development History

### November 4, 2025 - Project Created

**Initial Setup:**
1. Created project structure in Fergi workspace
2. Researched Pasatiempo specifications
3. Developed generate_ad.py PDF script
4. Created documentation files

**Key Decisions:**
- Used ReportLab for PDF generation (precise control)
- Tabloid quarter-page: 4.75" × 5.625" (not newspaper quarter-fold)
- Python script for automation (eliminate manual design)
- Simple text file input format

**Iterations:**
- v1: Incorrect dimensions (5.0" × 9.25" - too tall)
- v2: Correct dimensions (4.75" × 5.625")
- v3: Optimized spacing and font sizes

**Status:** Production ready, tested with Bitcoin ad example

---

## Troubleshooting

### Text Gets Cut Off

**Cause:** Essay is too long (>260 words)

**Solution:**
1. Check word count: `wc -w working/your-ad.txt`
2. Edit to reduce to 250-260 words
3. Regenerate PDF

### Module Not Found

**Cause:** Python dependencies not installed

**Solution:**
```bash
pip3 install reportlab Pillow
```

### File Not Found

**Cause:** Incorrect path or file doesn't exist

**Solution:**
```bash
# Check file exists
ls working/your-ad.txt

# Use correct path
python3 generate_ad.py --input working/your-ad.txt --output output/your-ad.pdf
```

### PDF Won't Open

**Cause:** Error during generation

**Solution:**
- Check input file format (Title\n\nText)
- Ensure no special characters in title
- Try test example first:
  ```bash
  python3 generate_ad.py --input working/test-ad.txt --output output/test.pdf
  ```

---

## Optional: Adding Headshot Photo

The layout includes space for a headshot photo in the left column (currently placeholder).

**To add your photo:**

1. Prepare image:
   - Format: JPG or PNG
   - Recommended size: 1.4" × 1.9" at 300 DPI (420 × 570 pixels)
   - Good quality headshot

2. Save to project:
   ```bash
   cp /path/to/your/photo.jpg assets/headshot.jpg
   ```

3. Generate ad (automatically includes photo):
   ```bash
   python3 generate_ad.py --input working/your-ad.txt --output output/your-ad.pdf
   ```

The script will automatically detect and include the headshot if `assets/headshot.jpg` exists.

---

## Future Enhancements (Optional)

**Possible improvements:**
- Word count checker with warnings
- Automatic text truncation with "..."
- Batch processing multiple ads
- A/B testing variations
- Template management system
- Archive tracking with performance notes

**Current priority:** Keep it simple - title + text → PDF.

---

## Project Integration

### Fergi Workspace

This project is part of the Fergi workspace ecosystem:

**Location:** `/Users/joeferguson/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds`

**Project Switcher:**
```bash
start_claude  # or: sc
# Select [6] Psychotherapy Ads
```

**Related Projects:**
- Fergi Master (workspace management)
- Reference Refinement (academic research)
- FergiDotCom Website (personal site)

### Source Material

**Canonical ads:** `~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`
- 65 published ads
- Reference for style and format
- Examples: Full Spectrum, Hug Your AI, Anxiety and Stress

---

## Quick Reference Commands

```bash
# Navigate to project
cd ~/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds

# Check word count
wc -w working/your-ad.txt

# Generate PDF
python3 generate_ad.py --input working/your-ad.txt --output output/your-ad.pdf

# View PDF
open output/your-ad.pdf

# Test with example
python3 generate_ad.py --input working/test-ad.txt --output output/test.pdf
```

---

## Support

**For questions or issues:**
1. Check HOW_TO_USE.md for common solutions
2. Review PASATIEMPO_SPECS.md for technical details
3. Test with working/test-ad.txt example
4. Use Claude Code in this project for assistance

---

**Project Status:** ✅ Production Ready
**Last Updated:** November 4, 2025
**Version:** 1.0
