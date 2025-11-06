# Santa Fe New Mexican Pasatiempo Ad Specifications

**Publication:** Santa Fe New Mexican - Pasatiempo Arts & Culture Supplement
**Frequency:** Published every Friday
**Circulation:** 25,282
**Format:** Tabloid, stitch & trim

---

## Quarter-Page Ad Specifications

### Dimensions (CRITICAL - TABLOID FORMAT)

**Pasatiempo Tabloid Quarter-Page:**
- **Width:** **4.75 inches**
- **Height:** **5.625 inches**
- **Format:** Tabloid/Magazine modular size

**NOTE:** The newspaper "Quarter-fold" (3 columns × 9.25" high) is different from the tabloid/magazine quarter-page used in Pasatiempo.

**Column Width Reference (for newspaper, not tabloid):**
- 1 column = 1.556 inches
- 2 columns = 3.25 inches
- 3 columns = 5.0 inches

### Layout Requirements

- **NO WHITE MARGINS** - The ENTIRE document must be the listed size (4.75" × 5.625")
- No outside edge margins allowed
- Full bleed to dimensions specified

---

## Submission Requirements

### Deadlines
- **Space Reserve:** Monday, 5:00 PM
- **Ad Copy Deadline:** Monday, 5:00 PM
- **Publication Date:** Friday

### Format Requirements
- **Modular sizes only** (no custom dimensions)
- PDF format (standard for print advertising)
- High resolution (typically 300 DPI for print, though not explicitly stated)
- CMYK color mode (standard for print, though not explicitly stated)

### File Specifications (Industry Standard)
While not explicitly stated on website, standard print requirements:
- **Resolution:** 300 DPI minimum
- **Color Mode:** CMYK
- **File Type:** PDF/X-1a or PDF/X-4 preferred
- **Fonts:** Embedded or outlined
- **Images:** High resolution, CMYK

---

## Ad Design Layout (Dr. Ferguson's Format)

### Current Layout Analysis

Based on canonical ads in `~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`:

**Visual Structure:**

```
┌─────────────────────────────────────┐
│  [BLACK HEADER]                      │ ~1.5"
│  WHITE TEXT TITLE                    │
├──────────────┬──────────────────────┤
│              │ JOE FERGUSON, PhD     │ ~6.5"
│  [HEADSHOT]  │ Credentials           │
│   Photo      │                       │
│   ~2" ×3"    │ Essay Text            │
│              │ (350-450 words)       │
│              │ Drop cap first letter │
│              │                       │
│              │ "Trust me. Call me."  │
├──────────────┴──────────────────────┤
│  [BLACK FOOTER]                      │ ~1.25"
│  Concise Personal Counseling         │
│  Contact Info & License              │
└─────────────────────────────────────┘

Total Height: 9.25 inches
Total Width: 5.0 inches
```

### Typography Specifications

**Header (Black background):**
- Title text: Large, bold, white
- Sans-serif typeface

**Body:**
- Byline: "JOE FERGUSON, PhD" (italicized)
- Credentials: Regular weight
- Body text: Readable serif font, ~10-11pt
- Drop cap: First letter of essay, decorative

**Footer (Black background):**
- White text on black
- Multiple lines of contact information
- License numbers and "ADVERTISEMENT" designation

---

## PDF Generation Specifications

### Target Output
- **Dimensions:** Exactly 5.0" wide × 9.25" high
- **Resolution:** 300 DPI
- **Color Mode:** CMYK
- **Margins:** None (full bleed to edge)
- **File Size:** Optimized for email/upload

### Layout Components

**1. Header Section (Black bar):**
- Height: ~1.5 inches
- Background: Solid black (CMYK: 0, 0, 0, 100)
- Text: White (CMYK: 0, 0, 0, 0), large bold title

**2. Main Content Area:**
- Height: ~6.5 inches
- Background: White
- Left column: Headshot photo (~2" wide × 3" tall)
- Right column: Text content (~2.75" wide)

**3. Footer Section (Black bar):**
- Height: ~1.25 inches
- Background: Solid black
- Text: White, multi-line contact info

### Image Requirements

**Headshot Photo:**
- Format: JPEG or TIFF
- Resolution: 300 DPI
- Color mode: CMYK
- Dimensions: Approximately 2" × 3" (600 × 900 pixels at 300 DPI)
- Location: `assets/headshot.jpg`

---

## Production Workflow

### Manual Process (Current)
1. Write ad copy in Apple Pages
2. Design layout manually in Pages
3. Export to PDF
4. Submit to Santa Fe New Mexican by Monday 5 PM

### Automated Process (Goal)

**One-Command PDF Generation:**
```bash
# Write ad copy in Markdown
vim working/drafts/new-topic.md

# Generate production PDF
python generate_ad.py working/drafts/new-topic.md \
  --output output/published/New-Topic-Pasatiempo.pdf \
  --format pasatiempo

# Result: Print-ready 5.0" × 9.25" PDF at 300 DPI
```

**Automation Benefits:**
- ✅ Consistent layout across all ads
- ✅ Guaranteed correct dimensions
- ✅ No manual design work required
- ✅ Rapid iteration and A/B testing
- ✅ Easy to update contact info globally
- ✅ Focus on content, not layout

---

## Technical Implementation Plan

### PDF Generation Library: ReportLab (Python)

**Why ReportLab:**
- Industry-standard Python PDF library
- Precise control over layout, typography, images
- Programmatic design ensures consistency
- Can generate CMYK color PDFs
- Supports embedding fonts and images
- Production-ready output

**Core Script:** `generate_ad.py`

```python
# Pseudocode structure
def generate_pasatiempo_ad(markdown_file, output_pdf):
    # Parse markdown content
    # Set up PDF canvas (5.0" × 9.25", 300 DPI)
    # Draw header (black background, white title text)
    # Embed headshot photo
    # Render essay text with drop cap
    # Draw footer (black bar, contact info)
    # Save as CMYK PDF
```

### Configuration: `ad_config.yaml`

```yaml
pasatiempo:
  width: 5.0  # inches
  height: 9.25  # inches
  dpi: 300
  color_mode: CMYK

  header:
    height: 1.5  # inches
    background: [0, 0, 0, 100]  # CMYK black
    text_color: [0, 0, 0, 0]  # CMYK white
    font: Helvetica-Bold
    font_size: 36

  body:
    headshot_width: 2.0  # inches
    headshot_height: 3.0  # inches
    text_width: 2.75  # inches
    font: Times-Roman
    font_size: 10.5
    drop_cap_size: 48

  footer:
    height: 1.25  # inches
    background: [0, 0, 0, 100]  # CMYK black
    text_color: [0, 0, 0, 0]  # CMYK white
    font: Helvetica
    font_size: 9
```

---

## Contact Information (Santa Fe New Mexican)

**Advertising Department:**
- Retail Sales Manager: Wendy Ortega
- Phone: 505-995-3852
- Website: santafenewmexican.com/advertising/

**Online Resources:**
- Specs & Sizes: santafenewmexican.com/advertising/specs_and_sizes/
- Rates: santafenewmexican.com/advertising/rates/
- Deadlines: santafenewmexican.com/advertising/deadlines/

---

## Quality Assurance Checklist

Before submitting to Pasatiempo:

### Dimensions
- [ ] PDF is exactly 5.0" × 9.25" (no margins)
- [ ] 300 DPI resolution confirmed
- [ ] CMYK color mode (not RGB)

### Content
- [ ] Title clear and readable in header
- [ ] Headshot properly positioned and sized
- [ ] Essay text: 350-450 words
- [ ] Drop cap on first letter
- [ ] Ends with "Trust me. Call me."
- [ ] All contact info correct and current

### Technical
- [ ] Fonts embedded or outlined
- [ ] Images at 300 DPI
- [ ] File size reasonable (<5 MB)
- [ ] PDF opens correctly in Adobe Reader

### Submission
- [ ] Submitted by Monday 5 PM deadline
- [ ] Space reserved with publication
- [ ] Confirmation received from ad department

---

**Last Updated:** November 4, 2025
**Next Action:** Develop `generate_ad.py` script for automated PDF production
