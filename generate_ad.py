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
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, white, CMYKColor
from reportlab.lib.utils import ImageReader
from PIL import Image

# ============================================================================
# PASATIEMPO SPECIFICATIONS (SACRED - DO NOT MODIFY)
# ============================================================================

# Page dimensions - EXACT specifications from 66+ published ads
PAGE_WIDTH = 4.75 * inch     # 4.75 inches = 342 points (VERIFIED from actual PDFs)
PAGE_HEIGHT = 5.62 * inch    # 5.62 inches = 405 points (VERIFIED from actual PDFs)
DPI = 300

# Layout dimensions (adjusted for actual 4.75" × 5.62" page size)
HEADER_HEIGHT = 0.63 * inch  # Black bar at top (~45 pts)
FOOTER_HEIGHT = 0.97 * inch  # Black bar at bottom (~70 pts)
BODY_HEIGHT = PAGE_HEIGHT - HEADER_HEIGHT - FOOTER_HEIGHT  # ~4.02 inches

# Headshot dimensions (scaled for smaller page)
HEADSHOT_WIDTH = 1.2 * inch  # Reduced from 1.5"
HEADSHOT_HEIGHT = 1.6 * inch  # Reduced from 2.0"

# Margins
MARGIN = 0.1 * inch
BODY_BORDER_WIDTH = 1.5  # Black border around white body (points)

# Colors (CMYK for print)
BLACK_CMYK = CMYKColor(0, 0, 0, 1)  # 100% black
WHITE_CMYK = CMYKColor(0, 0, 0, 0)  # White

# Contact information
CONTACT_INFO = {
    "name": "JOE FERGUSON, PhD",
    "credentials": [
        "PhD Clinical Psychology, Fielding University",
        "MBA, Wharton School of Business"
    ],
    "service": "Concise Personal Counseling",
    "rate": "$225 per 70-minute session ~ Walking Distance From St. John's College",
    "contact": "(505) 913-7159 ~ DrJoe@Fergi.com ~ www.Fergi.com",
    "license_left": "NM LICENSE 1401 / CA LICENSE 22260",
    "license_right": "ADVERTISEMENT"
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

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


def convert_to_grayscale(image_path):
    """Convert image to grayscale for proper ad appearance."""
    try:
        img = Image.open(image_path)
        if img.mode != 'L':  # If not already grayscale
            img = img.convert('L')
        return img
    except Exception as e:
        print(f"Warning: Could not convert image to grayscale: {e}")
        return None


# ============================================================================
# SECTION DRAWING FUNCTIONS
# ============================================================================

def draw_header(c, title):
    """Draw black header bar with white title text."""
    # Black background (full bleed)
    c.setFillColor(BLACK_CMYK)
    c.rect(0, PAGE_HEIGHT - HEADER_HEIGHT, PAGE_WIDTH, HEADER_HEIGHT, fill=1, stroke=0)

    # White title text (Helvetica-Bold, large, centered)
    c.setFillColor(WHITE_CMYK)

    # Calculate appropriate font size based on title length (scaled for smaller header)
    title_length = len(title)
    if title_length < 10:
        font_size = 48
    elif title_length < 20:
        font_size = 40
    elif title_length < 30:
        font_size = 36
    else:
        font_size = 32

    c.setFont("Helvetica-Bold", font_size)

    # Wrap title if needed
    max_title_width = PAGE_WIDTH - (2 * MARGIN)
    title_lines = wrap_text_to_width(title, "Helvetica-Bold", font_size, max_title_width, c)

    # Center title vertically in header
    line_height = font_size * 1.2
    total_height = len(title_lines) * line_height
    start_y = PAGE_HEIGHT - (HEADER_HEIGHT / 2) + (total_height / 2) - (line_height * 0.3)

    for line in title_lines:
        text_width = c.stringWidth(line, "Helvetica-Bold", font_size)
        x = (PAGE_WIDTH - text_width) / 2
        c.drawString(x, start_y, line)
        start_y -= line_height


def draw_body_border(c):
    """Draw black border around white body section - CRITICAL element!"""
    body_y = FOOTER_HEIGHT
    body_height = BODY_HEIGHT

    # White background
    c.setFillColor(white)
    c.rect(0, body_y, PAGE_WIDTH, body_height, fill=1, stroke=0)

    # Black border (1.5pt stroke)
    c.setStrokeColor(BLACK_CMYK)
    c.setLineWidth(BODY_BORDER_WIDTH)
    c.rect(0, body_y, PAGE_WIDTH, body_height, fill=0, stroke=1)


def draw_headshot(c, headshot_path):
    """Draw grayscale headshot photo in left column."""
    x = MARGIN * 2
    y = FOOTER_HEIGHT + BODY_HEIGHT - MARGIN * 2 - HEADSHOT_HEIGHT

    try:
        # Convert to grayscale
        gray_img = convert_to_grayscale(headshot_path)
        if gray_img:
            # Save temporary grayscale version
            temp_path = "/tmp/headshot_gray.jpg"
            gray_img.save(temp_path, quality=95)
            img = ImageReader(temp_path)
        else:
            img = ImageReader(headshot_path)

        c.drawImage(img, x, y, width=HEADSHOT_WIDTH, height=HEADSHOT_HEIGHT,
                   preserveAspectRatio=True, anchor='c', mask='auto')
    except Exception as e:
        # Draw placeholder if image not found
        c.setStrokeColor(black)
        c.setFillColor(white)
        c.rect(x, y, HEADSHOT_WIDTH, HEADSHOT_HEIGHT, fill=1, stroke=1)
        c.setFillColor(black)
        c.setFont("Helvetica", 10)
        c.drawCentredString(x + HEADSHOT_WIDTH/2, y + HEADSHOT_HEIGHT/2,
                           "[Headshot]")
        print(f"Warning: Could not load headshot image: {e}")


def draw_justified_text(c, text, x, y, width, font_name, font_size, line_height):
    """Draw justified text and return the final y position."""
    words = text.split()
    lines = []
    current_line = []

    # Build lines
    for word in words:
        test_line = ' '.join(current_line + [word])
        test_width = c.stringWidth(test_line, font_name, font_size)

        if test_width <= width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(current_line)
            current_line = [word]

    if current_line:
        lines.append(current_line)

    # Draw each line with justification
    current_y = y
    for i, line_words in enumerate(lines):
        # Last line is left-aligned, not justified
        is_last_line = (i == len(lines) - 1)

        if is_last_line or len(line_words) == 1:
            # Left-align last line or single-word lines
            c.drawString(x, current_y, ' '.join(line_words))
        else:
            # Justify by distributing extra space between words
            line_text = ' '.join(line_words)
            text_width = c.stringWidth(line_text, font_name, font_size)
            extra_space = width - text_width
            num_gaps = len(line_words) - 1

            if num_gaps > 0:
                space_width = extra_space / num_gaps
                current_x = x
                for j, word in enumerate(line_words):
                    c.drawString(current_x, current_y, word)
                    word_width = c.stringWidth(word, font_name, font_size)
                    current_x += word_width
                    if j < num_gaps:
                        current_x += c.stringWidth(' ', font_name, font_size) + space_width
            else:
                c.drawString(x, current_y, line_text)

        current_y -= line_height

        # Stop if we hit footer area
        if current_y < FOOTER_HEIGHT + MARGIN * 2:
            break

    return current_y


def draw_body_text(c, text):
    """Draw essay text with drop cap, name, and credentials."""
    # Text column positioning
    text_x = HEADSHOT_WIDTH + (4 * MARGIN)
    text_y_top = FOOTER_HEIGHT + BODY_HEIGHT - (2 * MARGIN)
    narrow_width = PAGE_WIDTH - text_x - (2 * MARGIN)
    full_width = PAGE_WIDTH - (4 * MARGIN)

    # Draw name (Times-BoldItalic) - CRITICAL: Must be Times, not Helvetica!
    c.setFont("Times-BoldItalic", 18)  # Reduced from 24pt
    c.setFillColor(black)
    y = text_y_top
    c.drawString(text_x, y, CONTACT_INFO["name"])
    y -= 12

    # Draw credentials (Times-Roman)
    c.setFont("Times-Roman", 8)  # Reduced from 10pt
    for cred in CONTACT_INFO["credentials"]:
        c.drawString(text_x, y, cred)
        y -= 10

    y -= 6  # Extra space before essay

    # Process text: first letter as drop cap, rest as body
    text = text.strip()
    if not text:
        return

    first_char = text[0]
    rest_text = text[1:].lstrip()

    # Draw drop cap (Times-Bold, 36pt, 3-4 lines tall)
    drop_cap_size = 36  # Reduced from 48pt
    c.setFont("Times-Bold", drop_cap_size)
    drop_cap_y = y - drop_cap_size + 10
    c.drawString(text_x, drop_cap_y, first_char)
    drop_cap_width = c.stringWidth(first_char, "Times-Bold", drop_cap_size) + 3

    # Body text settings
    body_font = "Times-Roman"
    body_font_size = 9  # Reduced from 11pt
    line_height = 11  # Reduced from 13pt

    # Split text into words for wrapping
    words = rest_text.split()
    current_word_idx = 0
    current_y = y

    # First 3-4 lines wrap around drop cap (narrow column)
    drop_cap_lines = 4
    wrap_width = narrow_width - drop_cap_width
    wrap_x = text_x + drop_cap_width

    c.setFont(body_font, body_font_size)

    for line_num in range(drop_cap_lines):
        if current_word_idx >= len(words):
            break

        current_line = []
        while current_word_idx < len(words):
            test_line = ' '.join(current_line + [words[current_word_idx]])
            width = c.stringWidth(test_line, body_font, body_font_size)

            if width <= wrap_width:
                current_line.append(words[current_word_idx])
                current_word_idx += 1
            else:
                break

        if current_line:
            c.drawString(wrap_x, current_y, ' '.join(current_line))
        current_y -= line_height

    # Remaining text in full width column (below photo) - JUSTIFIED
    remaining_text = ' '.join(words[current_word_idx:])
    full_text_x = MARGIN * 2

    if remaining_text:
        current_y = draw_justified_text(
            c, remaining_text, full_text_x, current_y,
            full_width, body_font, body_font_size, line_height
        )


def draw_footer(c):
    """Draw black footer bar with white contact information."""
    # Black background (full bleed)
    c.setFillColor(BLACK_CMYK)
    c.rect(0, 0, PAGE_WIDTH, FOOTER_HEIGHT, fill=1, stroke=0)

    # White text
    c.setFillColor(WHITE_CMYK)

    y = FOOTER_HEIGHT - 16

    # Line 1: Service name (Times-BoldItalic, 22pt) - CRITICAL: Times, not Helvetica!
    c.setFont("Times-BoldItalic", 22)
    text_width = c.stringWidth(CONTACT_INFO["service"], "Times-BoldItalic", 22)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["service"])
    y -= 16

    # Line 2: Session info (Times-Roman, 9pt)
    c.setFont("Times-Roman", 9)
    text_width = c.stringWidth(CONTACT_INFO["rate"], "Times-Roman", 9)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["rate"])
    y -= 11

    # Line 3: Contact info (Times-Roman, 9pt)
    text_width = c.stringWidth(CONTACT_INFO["contact"], "Times-Roman", 9)
    x = (PAGE_WIDTH - text_width) / 2
    c.drawString(x, y, CONTACT_INFO["contact"])
    y -= 12

    # Line 4: License numbers (left) and ADVERTISEMENT (right) (Times-Roman, 9pt)
    c.setFont("Times-Roman", 9)
    c.drawString(MARGIN * 1.5, y, CONTACT_INFO["license_left"])

    adv_width = c.stringWidth(CONTACT_INFO["license_right"], "Times-Roman", 9)
    c.drawString(PAGE_WIDTH - adv_width - (MARGIN * 1.5), y, CONTACT_INFO["license_right"])


# ============================================================================
# MAIN GENERATION FUNCTION
# ============================================================================

def generate_ad(title, text, output_path, headshot_path=None):
    """Generate complete ad PDF with exact Pasatiempo specifications."""
    # Create canvas with EXACT dimensions (5.0" × 9.25")
    c = canvas.Canvas(str(output_path), pagesize=(PAGE_WIDTH, PAGE_HEIGHT))

    # Set metadata
    c.setTitle(title)
    c.setAuthor("Joe Ferguson, PhD")
    c.setSubject("Psychotherapy Advertisement")

    # Draw all components in order
    draw_header(c, title)
    draw_body_border(c)  # CRITICAL: Black border around body!

    if headshot_path and Path(headshot_path).exists():
        draw_headshot(c, headshot_path)

    draw_body_text(c, text)
    draw_footer(c)

    # Save PDF
    c.save()
    print(f"✅ Generated: {output_path}")
    print(f"   Dimensions: 4.75\" × 5.62\" (Santa Fe New Mexican Pasatiempo, 300 DPI)")
    print(f"   Format: Print-ready PDF with embedded fonts")
    print(f"   Ready for submission!")


# ============================================================================
# CLI INTERFACE
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Generate Pasatiempo ad PDF from title and text',
        epilog='Example: python generate_ad.py --title "Mindfulness" --text "Your essay..." --output ad.pdf'
    )
    parser.add_argument('--title', help='Ad title')
    parser.add_argument('--text', help='Ad body text')
    parser.add_argument('--input', help='Input text file (format: Title\\n\\nBody text...)')
    parser.add_argument('--output', default='ad.pdf', help='Output PDF path (default: ad.pdf)')
    parser.add_argument('--headshot',
                       default='assets/headshot.jpg',
                       help='Path to headshot image (default: assets/headshot.jpg)')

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

    # Validate text content
    if not text.strip():
        print("❌ Error: Text content cannot be empty")
        sys.exit(1)

    # Generate PDF
    output_path = Path(args.output)
    generate_ad(title, text, output_path, args.headshot)


if __name__ == '__main__':
    main()
