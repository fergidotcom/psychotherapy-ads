# Quick Start - Generate Your Ad

## 1. Write Your Ad

Create a text file in `working/` folder:

```
Your Ad Title

Your essay text here (350-450 words).

Multiple paragraphs are fine...

End with: Trust me. Call me.
```

## 2. Generate PDF

```bash
python3 generate_ad.py --input working/your-ad.txt --output output/your-ad.pdf
```

## 3. Submit to Pasatiempo

- **Deadline:** Monday 5:00 PM
- **Contact:** Wendy Ortega, 505-995-3852
- **Email/upload** the PDF from `output/` folder

---

## Example

```bash
# See the test example
python3 generate_ad.py --input working/test-ad.txt --output output/test.pdf
open output/test.pdf
```

---

## That's It!

Your PDF will be **5.0" × 9.25"** (quarter-page), **300 DPI**, ready to submit.
