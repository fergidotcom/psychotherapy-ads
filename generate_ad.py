#!/usr/bin/env python3
"""
Psychotherapy Ad Generator
Converts title + text → Print-ready PDF for Santa Fe New Mexican Pasatiempo

Usage:
    python generate_ad.py --title "Your Title" --text "Your essay text..." --output ad.pdf
    python generate_ad.py --input draft.txt --output ad.pdf
"""

import argparse
import sys
from pathlib import Path
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import portrait
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white, CMYKColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.utils import ImageReader
import textwrap

# Pasatiempo specifications (TABLOID QUARTER-PAGE)
PAGE_WIDTH = 4.75 * inch  # 4.75 inches
PAGE_HEIGHT = 5.625 * inch  # 5.625 inches
DPI = 300

# Layout dimensions (in inches, converted to points)
HEADER_HEIGHT = 0.65 * inch  # Smaller header for square format
FOOTER_HEIGHT = 0.75 * inch  # Smaller footer
BODY_HEIGHT = PAGE_HEIGHT - HEADER_HEIGHT - FOOTER_HEIGHT  # ~4.225 inches

HEADSHOT_WIDTH = 1.4 * inch
HEADSHOT_HEIGHT = 1.9 * inch
TEXT_COLUMN_WIDTH = PAGE_WIDTH - HEADSHOT_WIDTH - (3 * 0.1 * inch)  # Remaining width

# Margins within sections
MARGIN = 0.1 * inch

# Colors (CMYK)
BLACK_CMYK = CMYKColor(0, 0, 0, 1)  # 100% black
WHITE_CMYK = CMYKColor(0, 0, 0, 0)  # White

# Contact information
CONTACT_INFO = {
    "name": "JOE FERGUSON, PhD",
    "credentials": ["PhD Clinical Psychology, Fielding University",
                   "MBA, Wharton School of Business"],
    "service": "Concise Personal Counseling",
    "rate": "$225 per 70-minute session ~ Walking Distance From St. John's College",
    "contact": "(505) 913-7159 ~ DrJoe@Fergi.com ~ www.Fergi.com",
    "license_left": "NM LICENSE 1401 / CA LICENSE 22260",
    "license_right": "ADVERTISEMENT"
}


def wrap_text_to_width(text, font_name, font_size, max_width, canvas_obj):
    """Wrap text to fit within specified width."""
    words = text.split()
    lines = []
    current_line = []

    for word in words:
        test_line = ' '.join(current_line + [word])
        width = canvas_obj.stringWidth(test_line, font_name, font_size)

        if width <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]

    if current_line:
        lines.append(' '.join(current_line))

    return lines


def draw_header(c, title):
    """Draw black header bar with white title text."""
    # Black background
    c.setFillColor(BLACK_CMYK)
    c.rect(0, PAGE_HEIGHT - HEADER_HEIGHT, PAGE_WIDTH, HEADER_HEIGHT, fill=1, stroke=0)

    # White title text (large, bold, centered)
    c.setFillColor(WHITE_CMYK)
    c.setFont("Helvetica-Bold", 28)

    # Wrap title if needed
    max_title_width = PAGE_WIDTH - (2 * MARGIN)
    title_lines = wrap_text_to_width(title, "Helvetica-Bold", 28, max_title_width, c)

    # Center title vertically in header
    line_height = 32  # Points between lines
    total_height = len(title_lines) * line_height
    start_y = PAGE_HEIGHT - (HEADER_HEIGHT / 2) + (total_height / 2) - 10

    for line in title_lines:
        text_width = c.stringWidth(line, "Helvetica-Bold", 28)
        x = (PAGE_WIDTH - text_width) / 2
        c.drawString(x, start_y, line)
        start_y -= line_height


def draw_headshot(c, headshot_path):
    """Draw headshot photo in left column."""
    x = MARGIN
    y = PAGE_HEIGHT - HEADER_HEIGHT - MARGIN - HEADSHOT_HEIGHT

    try:
        img = ImageReader(headshot_path)
        c.drawImage(img, x, y, width=HEADSHOT_WIDTH, height=HEADSHOT_HEIGHT,
                   preserveAspectRatio=True, anchor='c')
    except Exception as e:
        # Draw placeholder if image not found
        c.setStrokeColor(black)
        c.setFillColor(white)
        c.rect(x, y, HEADSHOT_WIDTH, HEADSHOT_HEIGHT, fill=1, stroke=1)
        c.setFillColor(black)
        c.setFont("Helvetica", 10)
        c.drawCentredString(x + HEADSHOT_WIDTH/2, y + HEADSHOT_HEIGHT/2,
                           "[Headshot]")


def draw_body_text(c, text):
    """Draw essay text with drop cap in right column."""
    # Text column starts after headshot + margin
    text_x = HEADSHOT_WIDTH + (2 * MARGIN)
    text_y_top = PAGE_HEIGHT - HEADER_HEIGHT - MARGIN
    text_width = TEXT_COLUMN_WIDTH

    # Draw name (italicized)
    c.setFont("Helvetica-Oblique", 11)
    c.setFillColor(black)
    y = text_y_top
    c.drawString(text_x, y, CONTACT_INFO["name"])
    y -= 14

    # Draw credentials
    c.setFont("Helvetica", 7.5)
    for cred in CONTACT_INFO["credentials"]:
        c.drawString(text_x, y, cred)
        y -= 9

    y -= 6  # Extra space before essay

    # Process text: first letter as drop cap, rest as body
    text = text.strip()
    if not text:
        return

    first_char = text[0]
    rest_text = text[1:]

    # Draw drop cap
    drop_cap_size = 36
    c.setFont("Times-Bold", drop_cap_size)
    c.drawString(text_x, y - drop_cap_size + 10, first_char)
    drop_cap_width = c.stringWidth(first_char, "Times-Bold", drop_cap_size) + 3

    # Calculate text area after drop cap
    body_font_size = 9
    line_height = 10.5

    # Wrap and draw body text
    c.setFont("Times-Roman", body_font_size)

    # First few lines flow around drop cap
    drop_cap_lines = 3
    remaining_width_with_cap = text_width - drop_cap_width

    words = rest_text.split()
    current_word_idx = 0
    current_y = y

    # First lines (around drop cap)
    for line_num in range(drop_cap_lines):
        if current_word_idx >= len(words):
            break

        current_line = []
        current_x = text_x + drop_cap_width

        while current_word_idx < len(words):
            test_line = ' '.join(current_line + [words[current_word_idx]])
            width = c.stringWidth(test_line, "Times-Roman", body_font_size)

            if width <= remaining_width_with_cap:
                current_line.append(words[current_word_idx])
                current_word_idx += 1
            else:
                break

        if current_line:
            c.drawString(current_x, current_y, ' '.join(current_line))
        current_y -= line_height

    # Remaining lines (full width)
    while current_word_idx < len(words):
        current_line = []

        while current_word_idx < len(words):
            test_line = ' '.join(current_line + [words[current_word_idx]])
            width = c.stringWidth(test_line, "Times-Roman", body_font_size)

            if width <= text_width:
                current_line.append(words[current_word_idx])
                current_word_idx += 1
            else:
                break

        if current_line:
            c.drawString(text_x, current_y, ' '.join(current_line))
        current_y -= line_height

        # Stop if we hit footer area
        if current_y < FOOTER_HEIGHT + MARGIN:
            break


def draw_footer(c):
    """Draw black footer bar with white contact information."""
    # Black background
    c.setFillColor(BLACK_CMYK)
    c.rect(0, 0, PAGE_WIDTH, FOOTER_HEIGHT, fill=1, stroke=0)

    # White text
    c.setFillColor(WHITE_CMYK)

    # Large title: "Concise Personal Counseling"
    c.setFont("Helvetica-Bold", 11)
    y = FOOTER_HEIGHT - 18
    text_width = c.stringWidth(CONTACT_INFO["service"], "Helvetica-Bold", 11)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["service"])
    y -= 12

    # Session info
    c.setFont("Helvetica", 7)
    text_width = c.stringWidth(CONTACT_INFO["rate"], "Helvetica", 7)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["rate"])
    y -= 9

    # Contact info
    text_width = c.stringWidth(CONTACT_INFO["contact"], "Helvetica", 7)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["contact"])
    y -= 10

    # License numbers (left) and ADVERTISEMENT (right)
    c.setFont("Helvetica", 6)
    c.drawString(MARGIN, y, CONTACT_INFO["license_left"])

    adv_width = c.stringWidth(CONTACT_INFO["license_right"], "Helvetica", 6)
    c.drawString(PAGE_WIDTH - adv_width - MARGIN, y, CONTACT_INFO["license_right"])


def generate_ad(title, text, output_path, headshot_path=None):
    """Generate complete ad PDF."""
    # Create canvas with exact dimensions
    c = canvas.Canvas(str(output_path), pagesize=(PAGE_WIDTH, PAGE_HEIGHT))

    # Set metadata
    c.setTitle(title)
    c.setAuthor("Joe Ferguson, PhD")
    c.setSubject("Psychotherapy Advertisement")

    # Draw components
    draw_header(c, title)

    if headshot_path and Path(headshot_path).exists():
        draw_headshot(c, headshot_path)

    draw_body_text(c, text)
    draw_footer(c)

    # Save PDF
    c.save()
    print(f"✅ Generated: {output_path}")
    print(f"   Dimensions: 4.75\" × 5.625\" (Pasatiempo tabloid quarter-page, 300 DPI)")
    print(f"   Ready for submission!")


def main():
    parser = argparse.ArgumentParser(
        description='Generate Pasatiempo ad PDF from title and text'
    )
    parser.add_argument('--title', help='Ad title')
    parser.add_argument('--text', help='Ad body text')
    parser.add_argument('--input', help='Input text file (format: Title\\n\\nBody text...)')
    parser.add_argument('--output', default='ad.pdf', help='Output PDF path')
    parser.add_argument('--headshot',
                       default='assets/headshot.jpg',
                       help='Path to headshot image')

    args = parser.parse_args()

    # Get title and text from args or input file
    if args.input:
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"❌ Error: Input file not found: {args.input}")
            sys.exit(1)

        content = input_path.read_text()
        parts = content.split('\n\n', 1)

        if len(parts) == 2:
            title = parts[0].strip()
            text = parts[1].strip()
        else:
            print("❌ Error: Input file must have format: Title\\n\\nBody text...")
            sys.exit(1)

    elif args.title and args.text:
        title = args.title
        text = args.text

    else:
        print("❌ Error: Provide either --input file or both --title and --text")
        parser.print_help()
        sys.exit(1)

    # Generate PDF
    output_path = Path(args.output)
    generate_ad(title, text, output_path, args.headshot)


if __name__ == '__main__':
    main()
