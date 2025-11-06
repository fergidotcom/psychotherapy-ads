# Psychotherapy Ads - Automated PDF Generation

**Automated PDF generation system for Dr. Joe Ferguson's psychotherapy practice advertisements.**

## Goal

Create a fully automated system where:

```
Title + 250 words of copy → Press button → Perfect print-ready PDF
```

**NO GRAPHIC DESIGNER REQUIRED**

## Project Status

🔨 **In Development** - Building automated PDF generation system

⚠️ **Current `generate_ad.py` has WRONG dimensions** (4.75" × 5.625" - needs to be 5.0" × 9.25")

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Generate ad from text file
python generate_ad.py --input working/draft.txt --output output/ad.pdf
```

## Documentation

📘 **[COMPREHENSIVE_FORMAT_ANALYSIS.md](COMPREHENSIVE_FORMAT_ANALYSIS.md)** - THE DEFINITIVE SPECIFICATION
- Complete analysis of 66+ published ads from 5+ years
- Exact dimensions: 5.0" × 9.25" (360 × 666 points)
- Typography, layout, spacing specifications
- Quality control checklist

📄 **[CLAUDE.md](CLAUDE.md)** - Project context and workflow

📦 **[250716PersonalCounselingEssaysAndAds.pdf](250716PersonalCounselingEssaysAndAds.pdf)** - Reference collection (62 pages, 66+ actual published ads)

## Ad Format Specifications

### Structure
- **Black header bar** with white title text (Helvetica-Bold, 48-72pt)
- **White body with black border** containing:
  - Grayscale headshot photo (left, ~1.4" × 1.9")
  - Name "JOE FERGUSON, PhD" in Times-BoldItalic (22-24pt)
  - Credentials (2 lines, Times-Roman, 9-10pt)
  - Essay text with **drop cap** on first letter (Times-Bold, 42-48pt)
  - Body text justified (Times-Roman, 10-11pt, 250-450 words)
  - Always ends with "Trust me. Call me."
- **Black footer bar** with white contact information (4 lines)

### Critical Specifications
- **Dimensions:** 5.0" × 9.25" (NOT 4.75" × 5.625")
- **Resolution:** 300 DPI minimum
- **Black border:** 1-2pt stroke around white body (critical, often forgotten)
- **Text alignment:** Justified (flush left and right)
- **Drop cap:** 3-4 lines tall, text wraps around right side
- **Format:** Print-ready PDF for Pasatiempo (Santa Fe New Mexican)

## What Needs to Be Built

The existing `generate_ad.py` script needs a **complete rewrite** based on the specifications in `COMPREHENSIVE_FORMAT_ANALYSIS.md`:

**Critical Issues:**
1. ❌ Wrong dimensions (4.75" × 5.625" instead of 5.0" × 9.25")
2. ❌ Missing black border around white body
3. ❌ Drop cap not properly integrated
4. ❌ Text not justified

**Required Features:**
1. ✅ Correct dimensions: 5.0" × 9.25"
2. ✅ Black border around white body (1-2pt)
3. ✅ Drop cap with proper text wrapping
4. ✅ Justified text alignment
5. ✅ Grayscale headshot conversion
6. ✅ Automatic font sizing for header
7. ✅ 300 DPI output

## Practice Information

**Dr. Joe Ferguson, PhD**
- PhD Clinical Psychology, Fielding University
- MBA, Wharton School of Business
- NM LICENSE 1401 / CA LICENSE 22260

**Concise Personal Counseling**
- $225 per 70-minute session
- Walking Distance From St. John's College (Santa Fe, NM)
- (505) 913-7159 | DrJoe@Fergi.com | www.Fergi.com

## Directory Structure

```
PsychotherapyAds/
├── README.md                              # This file
├── COMPREHENSIVE_FORMAT_ANALYSIS.md       # ⭐ DEFINITIVE SPECS
├── CLAUDE.md                              # Project documentation
├── 250716PersonalCounselingEssaysAndAds.pdf  # Reference (66+ ads)
├── generate_ad.py                         # PDF generator (NEEDS REWRITE)
├── requirements.txt                       # Python dependencies
├── ad_config.yaml                         # Configuration
├── assets/                                # Images and fonts
│   └── headshot.jpg                      # Dr. Ferguson's photo
├── templates/                             # Input templates
│   ├── ad_input_template.txt             # Template for new ads
│   └── standard_ad_template.md           # Standard format
├── working/                               # Active development
│   ├── drafts/                           # Work-in-progress
│   │   └── test-ad.txt                   # Test input
│   └── review/                           # Ready for review
└── output/                                # Generated PDFs
    ├── proofs/                           # Test renders
    └── published/                        # Final PDFs
```

## Success Criteria

✅ Generated PDF indistinguishable from original published ads
✅ Print at actual size - looks IDENTICAL to source PDFs
✅ Newspaper accepts without revision
✅ Process takes < 5 minutes from draft to PDF
✅ No graphic designer involvement required

## Technical Implementation

- **Technology:** ReportLab (Python PDF generation library)
- **Most complex feature:** Drop cap with text wrapping around photo
- **Critical detail:** Black border around white body (often missed)
- **Text alignment:** Justified text in body section
- **Image processing:** Convert headshot to grayscale

## Reference Materials

The `250716PersonalCounselingEssaysAndAds.pdf` contains 66+ actual published ads spanning 5+ years. Use this to:
- Verify output matches originals
- Compare typography and spacing
- Check border and layout elements
- Ensure pixel-perfect replication

## Contributing

See `COMPREHENSIVE_FORMAT_ANALYSIS.md` for complete specifications.

**The format is SACRED.** Every element has been tested over 5+ years and 66+ ads. Do not innovate - replicate exactly.

---

**Created:** November 2025
**Status:** Development Phase
**Purpose:** Automated ad production for Pasatiempo (Santa Fe New Mexican)
