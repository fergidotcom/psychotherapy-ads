# Quick Start - Psychotherapy Ads

**Setup Date:** November 5, 2025
**Status:** ✅ Ready to Use

---

## Launch with Project Switcher

### Method 1: Use the `sc` command

```bash
sc
```

Then select **option 6** for Psychotherapy Ads.

### Method 2: Use `start_claude`

```bash
start_claude
```

Then select **option 6** for Psychotherapy Ads.

---

## What You'll See

```
══════════════════════════════════════════════════
  Select a Claude Code Project
══════════════════════════════════════════════════

  [1] Fergi Master
      Master workspace & project management

  [2] Reference Refinement
      Academic reference management with AI

  [3] FergiDotCom Website
      Personal website project

  [4] Cooking
      Recipe collection & management

  [5] Family Archive
      Family history documentation

  [6] Psychotherapy Ads
      Santa Fe practice ad generation & management

══════════════════════════════════════════════════

Enter project number (1-6) or press Enter to cancel:
```

**Enter 6** to launch Psychotherapy Ads project.

---

## Generate Your First Ad

Once in the project:

```bash
# 1. Write your ad text
vim working/my-new-ad.txt

# 2. Generate PDF
python3 generate_ad.py --input working/my-new-ad.txt --output output/my-new-ad.pdf

# 3. View result
open output/my-new-ad.pdf
```

---

## Ad Text Format

Your text file should contain:

```
Your Ad Title

Your essay text (350-450 words).

First paragraph introduces the concept...

Second paragraph develops the idea...

Final paragraph wraps up. Trust me. Call me.
```

**Example:** See `working/test-ad.txt`

---

## Output Specifications

Generated PDFs are ready for Pasatiempo submission:
- **Dimensions:** 4.75" × 5.625" (tabloid quarter-page)
- **Resolution:** 300 DPI
- **Color Mode:** CMYK
- **Format:** Print-ready PDF

---

## Submission Deadline

**Santa Fe New Mexican - Pasatiempo**
- Deadline: Monday 5:00 PM
- Publication: Friday
- Contact: Wendy Ortega, 505-995-3852

---

## Need Help?

See these files for more information:
- `README.md` - Quick reference
- `HOW_TO_USE.md` - Detailed instructions
- `CLAUDE.md` - Full project documentation
- `PASATIEMPO_SPECS.md` - Technical specifications
- `SETUP_COMPLETE_NOV5.md` - Setup summary

---

## Source Material

**66 existing ads at:**
`~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`

Study these for style, tone, and format before creating new ads.

---

**Ready to create ads! 🚀**
