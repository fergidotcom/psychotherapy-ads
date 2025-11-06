# How to Generate Pasatiempo Ads

## Quick Start

### 1. Write Your Ad

Create a text file in `working/` folder with this format:

```
Your Ad Title

Your essay text (250-260 words maximum for best fit).

First paragraph introduces topic...

Second paragraph develops concept...

Third paragraph applies practically...

Trust me. Call me.
```

**Important:** Keep essays to **250-260 words** to fit the layout. Longer text will be cut off.

### 2. Generate PDF

```bash
cd ~/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds
python3 generate_ad.py --input working/your-ad.txt --output output/your-ad.pdf
```

### 3. Review PDF

```bash
open output/your-ad.pdf
```

Check that:
- All text appears (not cut off)
- Dimensions are 4.75" × 5.625"
- Header, body, and footer look correct

### 4. Submit to Pasatiempo

- **Deadline:** Monday 5:00 PM
- **Contact:** Wendy Ortega, 505-995-3852
- **Email/upload** the PDF

---

## File Format

Your text file must have:

```
Line 1: Ad title
Line 2: [blank line]
Lines 3+: Essay text
```

**Example:** See `working/bitcoin.txt`

---

## Word Count Guidelines

**Maximum recommended:** 250-260 words

**Why:** The layout (4.75" × 5.625" with header, footer, credentials) has limited space. Longer essays will be cut off at the bottom.

**Check word count:**
```bash
wc -w working/your-ad.txt
```

---

## Command Line Options

### From text file (recommended):
```bash
python3 generate_ad.py --input working/my-ad.txt --output output/my-ad.pdf
```

### Direct command line:
```bash
python3 generate_ad.py \
  --title "Your Title" \
  --text "Your essay text..." \
  --output output/my-ad.pdf
```

### With headshot (optional):
```bash
# Place photo at assets/headshot.jpg
python3 generate_ad.py --input working/my-ad.txt --headshot assets/headshot.jpg --output output/my-ad.pdf
```

---

## Output Specifications

Generated PDFs include:

### Layout
- **Dimensions:** 4.75" wide × 5.625" high (Pasatiempo tabloid quarter-page)
- **Resolution:** 300 DPI
- **Color Mode:** CMYK (print-ready)
- **Format:** PDF

### Design
- **Header:** Black bar with white title text
- **Body:** White background with:
  - Your name: JOE FERGUSON, PhD (italics)
  - Credentials: PhD Clinical Psychology, MBA Wharton
  - Essay text with drop cap first letter
- **Footer:** Black bar with white contact info

### Contact Info (Automated)
- Concise Personal Counseling
- $225 per 70-minute session
- Walking Distance From St. John's College
- (505) 913-7159
- DrJoe@Fergi.com
- www.Fergi.com
- NM LICENSE 1401 / CA LICENSE 22260

---

## Troubleshooting

### Text is cut off
**Problem:** Essay is too long for available space.

**Solution:** Reduce to 250-260 words or less.

### Dependencies not installed
**Problem:** `ModuleNotFoundError: No module named 'reportlab'`

**Solution:**
```bash
pip3 install reportlab Pillow
```

### File not found
**Problem:** `Error: Input file not found`

**Solution:** Check file path is correct:
```bash
ls working/your-ad.txt
```

---

## Examples

### Example 1: Basic usage
```bash
# Create draft
cat > working/test.txt << 'EOF'
Test Title

This is my essay text. It introduces a topic. Then it develops the concept. Finally it applies it. Trust me. Call me.
EOF

# Generate PDF
python3 generate_ad.py --input working/test.txt --output output/test.pdf

# View result
open output/test.pdf
```

### Example 2: Check before generating
```bash
# Count words (should be ~250-260)
wc -w working/my-ad.txt

# Generate
python3 generate_ad.py --input working/my-ad.txt --output output/my-ad.pdf
```

---

## Pasatiempo Submission Details

**Publication:** Santa Fe New Mexican - Pasatiempo (arts & culture supplement)

**Schedule:**
- Publishes: Every Friday
- Deadline: Monday 5:00 PM (space reserve and ad copy)

**Format:**
- Quarter-page tabloid: 4.75" × 5.625"
- Modular sizes only
- 300 DPI, CMYK

**Contact:**
- Retail Sales Manager: Wendy Ortega
- Phone: 505-995-3852
- Website: santafenewmexican.com/advertising/

---

## Files and Directories

```
PsychotherapyAds/
├── generate_ad.py          # PDF generation script
├── requirements.txt        # Python dependencies
├── HOW_TO_USE.md          # This file
├── README.md              # Project overview
├── PASATIEMPO_SPECS.md    # Technical specifications
│
├── working/               # Your ad drafts
├── output/                # Generated PDFs
├── assets/                # Optional headshot photo
└── templates/             # Draft template
```

---

**Last Updated:** November 4, 2025
