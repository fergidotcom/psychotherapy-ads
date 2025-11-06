# CLAUDE.md - Psychotherapy Ads Project

This file provides guidance to Claude Code (claude.ai/code) when working with this project.

## Infrastructure

@~/.claude/global-infrastructure.md

All Fergi projects share common infrastructure for deployment, APIs, and data storage. See the imported guide above for complete details.

---

## Project Overview

**Psychotherapy Ads** - A creative management system for Dr. Joe Ferguson's Personal Counseling and Psychotherapy practice educational advertisements. This project helps create, manage, and organize thoughtful, intellectually engaging ads that explore psychological concepts and therapeutic approaches.

**Practice Information:**
- **Practitioner:** Joe Ferguson, PhD
- **Credentials:**
  - PhD Clinical Psychology, Fielding University
  - MBA, Wharton School of Business
  - NM LICENSE 1401 / CA LICENSE 22260
- **Service:** Concise Personal Counseling
- **Rate:** $225 per 70-minute session
- **Location:** Walking Distance From St. John's College (Santa Fe, NM)
- **Contact:**
  - Phone: (505) 913-7159
  - Email: DrJoe@Fergi.com
  - Website: www.Fergi.com

**Project Status:** ✅ Active Development
**Current Version:** v1.0
**Created:** November 4, 2025
**Last Updated:** November 4, 2025

---

## Purpose

**PRIMARY OBJECTIVE: Eliminate human graphic designer from workflow.**

This Claude Code project provides **end-to-end automated ad production** from concept to publishable PDF:

1. **Ad Content Generation** - Create new educational ads on psychological topics
2. **Automated PDF Production** - Generate print-ready PDFs programmatically (NO DESIGNER NEEDED)
3. **Content Management** - Organize existing ads (66 PDFs in RevisedAds collection)
4. **Format Standardization** - Maintain consistent ad structure and style via code
5. **Topic Development** - Brainstorm and develop new psychological topics
6. **Copywriting Assistance** - Draft, refine, and polish ad copy
7. **One-Command Publishing** - From draft text to final PDF in single operation

---

## Directory Structure

```
PsychotherapyAds/
├── .claude/                    # Claude Code configuration
├── CLAUDE.md                   # This file - project documentation
├── README.md                   # Project overview and quick start
├── AD_CATALOG.md              # Index of all existing ads with topics
├── STYLE_GUIDE.md             # Writing style and format specifications
├── generate_ad.py             # ⭐ MAIN SCRIPT - Generate PDF from text
├── ad_config.yaml             # PDF layout configuration
├── requirements.txt           # Python dependencies for PDF generation
├── assets/                     # Production assets
│   ├── headshot.jpg           # Dr. Ferguson's photo
│   └── fonts/                 # Typography files
├── templates/                  # Ad templates and layouts
│   ├── standard_ad_template.md
│   └── quick_draft_template.md
├── working/                    # Active ad development
│   ├── drafts/                # Work-in-progress ad copy
│   └── review/                # Ads ready for final review
├── output/                     # Generated PDFs
│   ├── published/             # Final PDFs ready for distribution
│   └── proofs/                # Test renders
├── archive/                    # Completed/published ads
│   └── by_topic/              # Organized by psychological topic
└── ideas/                      # Topic ideas and concept notes
    ├── topic_brainstorm.md
    └── concepts_to_develop.md
```

---

## Ad Format Specification

### Visual Layout
All ads follow this consistent structure:

**Header:**
- Large white text on black background
- Topic title (e.g., "Hug Your AI", "Full Spectrum", "Anxiety and Stress")

**Main Body:**
- Left side: Professional headshot photo (Dr. Ferguson)
- Right side:
  - "JOE FERGUSON, PhD" (italicized)
  - Credentials (PhD Clinical Psychology, MBA Wharton)
  - Main essay text (350-450 words)
  - Drop cap on first letter
  - Concludes with: "Trust me. Call me."

**Footer:**
- Black bar with white text: "Concise Personal Counseling"
- Session details: "$225 per 70-minute session ~ Walking Distance From St. John's College"
- Contact info: "(505) 913-7159 ~ DrJoe@Fergi.com ~ www.Fergi.com"
- Bottom line: "NM LICENSE 1401 / CA LICENSE 22260" left, "ADVERTISEMENT" right

### Content Style

**Voice & Tone:**
- First person narrative
- Intellectual but accessible
- Personal anecdotes and reflections
- Scientific concepts explained through lived experience
- Philosophical and contemplative
- Authoritative yet conversational
- Often includes humor or unexpected insights

**Essay Structure:**
1. **Opening Hook** - Personal story, observation, or provocative statement
2. **Concept Development** - Explores psychological/scientific principle
3. **Practical Application** - How it relates to everyday life or therapy
4. **Closing** - Invitation to explore further: "Trust me. Call me."

**Typical Word Count:** 350-450 words (fits comfortably in ad layout)

**Common Themes:**
- Neuroscience and psychology
- Technology and AI (modern applications)
- Cognitive processes (metacognition, mind wandering, etc.)
- Emotional regulation (anxiety, stress, guilt, regret)
- Relationships and interpersonal dynamics
- Philosophy and perspective shifts
- Behavioral change and self-improvement
- Creativity and aesthetics

---

## Existing Ad Collection

The practice has **66 published ads** located at:
`~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`

### Topic Categories (Sample)

**Technology & Modern Life:**
- Hug Your AI (AI integration in daily life)
- We And AI (AI collaboration)
- What Are You Doing (digital distraction)
- Whats Your Prompt (AI interaction)

**Mental Health & Emotions:**
- Anxiety and Stress (stress response biology)
- Depression (mood disorders)
- Guilt (emotional regulation)
- Regret (cognitive patterns)
- Passive Aggression (communication patterns)

**Self & Identity:**
- Your Multiplicity (self-concept)
- Enlightened Narcissism (healthy self-focus)
- You Are Here (present moment awareness)
- Walkabout (personal exploration)

**Cognition & Awareness:**
- Metacognition (thinking about thinking)
- Mind Wandering (default mode network)
- Mindfulness (attention training)
- Don't Believe Everything You Think (cognitive distortions)

**Health & Wellness:**
- Full Spectrum (continuous glucose monitoring, data-driven health)
- Ketamine (therapeutic applications)
- Rx For Depression (treatment approaches)

**Relationships:**
- Attachment (attachment theory)
- Partner Interruption (communication)
- Aliens In The Family (family dynamics)
- Herding Cats (managing relationships)

**Philosophy & Perspective:**
- Forever In Your Life (time perception)
- NotForever (impermanence)
- The Hedonic Treadmill (adaptation)
- Strong and Strange Attractors (complexity theory)

(See `AD_CATALOG.md` for complete list)

---

## Common Development Tasks

### 1. Creating a New Ad

**Process:**
1. **Topic Selection**
   - Review `ideas/topic_brainstorm.md`
   - Consider current events, recent scientific discoveries
   - Look for gaps in existing catalog

2. **Research & Concept Development**
   - Identify key psychological/scientific concept
   - Find personal angle or anecdote
   - Determine practical application

3. **Drafting**
   - Create new file in `working/drafts/[topic-name].md`
   - Use `templates/standard_ad_template.md`
   - Write 350-450 word essay
   - Follow style guide specifications

4. **Review & Refinement**
   - Move to `working/review/`
   - Polish language and flow
   - Verify technical accuracy
   - Ensure alignment with brand voice

5. **Finalization**
   - Prepare final copy for PDF production
   - Archive in `archive/by_topic/`

### 2. Analyzing Existing Ads

**To Study an Existing Ad:**
```bash
# Read the PDF
cat ~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/[ad-name].pdf

# Extract themes
# Analyze word count
# Note structural patterns
# Identify voice/tone elements
```

### 3. Generating Topic Ideas

**Brainstorming Prompts:**
- What psychological concepts are trending in research?
- What challenges do clients commonly face?
- What personal experiences illustrate larger principles?
- What cultural phenomena have psychological implications?
- What scientific discoveries have therapeutic applications?

### 4. Maintaining the Catalog

**Keep `AD_CATALOG.md` Updated:**
- List all existing ads by topic
- Tag by theme/category
- Note publication dates
- Track which topics have been covered

---

## Development Patterns

### Ad Copy Development

**Step 1: Hook (First 50 words)**
- Personal story or observation
- Surprising fact or statistic
- Provocative question or statement

**Step 2: Concept (Middle 250 words)**
- Introduce psychological/scientific principle
- Explain mechanism or theory
- Use accessible language for complex ideas
- Include relevant research or data when appropriate

**Step 3: Application (Next 100 words)**
- Connect to everyday experience
- Practical implications for readers
- How therapy can help explore/apply concept

**Step 4: Closing (Last 20 words)**
- Brief wrap-up or final thought
- "Trust me. Call me."

### Writing Style Guidelines

**Do:**
- Use first person ("I discovered...", "I recognized...")
- Include specific details and examples
- Balance intellectual rigor with readability
- Show personality and humor
- Make unexpected connections
- End with confident invitation

**Avoid:**
- Jargon without explanation
- Overly academic tone
- Generic self-help clichés
- Defensive or apologetic language
- Obvious or predictable insights
- Lengthy paragraphs (keep it scannable)

### Topic Selection Criteria

**Good Ad Topics:**
- Timely/relevant to current culture
- Intellectually interesting
- Personally experienced by therapist
- Scientifically grounded
- Practically applicable
- Distinctive perspective or angle

**Topics to Avoid:**
- Overly controversial political issues
- Topics covered in recent ads
- Concepts too complex to explain in 400 words
- Issues requiring extensive disclaimers
- Generic advice available anywhere

---

## Production Workflow (FULLY AUTOMATED)

### From Draft to Published PDF - One Command

**No Designer Required! Complete automation from text to PDF.**

#### Single-Command Workflow:
```bash
# Write draft content in Markdown
vim working/drafts/my-new-topic.md

# Generate production PDF automatically
python generate_ad.py working/drafts/my-new-topic.md

# Output: output/published/My-New-Topic.pdf (ready to distribute!)
```

#### Detailed Steps:

**1. Content Development**
   - Write copy in Markdown (350-450 words)
   - Save to `working/drafts/[topic-name].md`
   - Front matter includes: title, date, category

**2. Automated PDF Generation** (via `generate_ad.py`)
   - Parses Markdown content
   - Applies standard layout template programmatically
   - Embeds headshot photo from `assets/headshot.jpg`
   - Renders typography (header, body text, drop cap)
   - Adds formatted header/footer with contact info
   - Exports print-ready PDF to `output/published/`

**3. Review & Finalize**
   - View proof PDF in `output/proofs/` (if using --proof flag)
   - Make text edits if needed
   - Regenerate PDF (instant)

**4. Distribution**
   - Final PDF in `output/published/` ready to use
   - Optionally copy to RevisedAds collection
   - Archive text source in `archive/by_topic/`
   - Update `AD_CATALOG.md`

### PDF Generation Technologies

**Primary Approach: ReportLab (Python)**
- Industry-standard PDF generation library
- Precise control over layout, typography, images
- Programmatic design = perfect consistency
- Can extract exact layout from existing PDFs

**Alternative: WeasyPrint or Playwright**
- HTML/CSS to PDF conversion
- May be easier for complex layouts
- Good browser-based rendering

**Decision: ReportLab** (most precise control for ad format)

---

## Claude Code Usage Patterns

### When Working on Ads

**Typical Session Flow:**
1. Review existing ads for style/format
2. Brainstorm new topics or refine concepts
3. Draft new ad copy
4. Refine and polish language
5. Verify word count and structure
6. Save to appropriate directory

**Common Commands:**
```bash
# Navigate to project
cd ~/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds

# View existing ads
ls -la ~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/

# Read an ad for reference
cat ~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/[ad-name].pdf

# Check working drafts
ls -la working/drafts/
```

### Best Practices

1. **Study Before Creating** - Always review 3-5 existing ads before drafting new ones
2. **Maintain Voice** - Match Dr. Ferguson's distinctive voice and perspective
3. **Verify Facts** - Double-check scientific/psychological claims
4. **Count Words** - Keep within 350-450 word target
5. **Test Readability** - Ensure essay flows smoothly when read aloud

---

## Integration with Other Fergi Projects

### Cross-Project Resources

**Shared Infrastructure:**
- All projects use infrastructure defined in `FERGI_INFRASTRUCTURE_GUIDE.md`
- Dropbox storage pattern consistent across projects
- Git workflows follow standard Fergi patterns

**Related Projects:**
- **FergiDotCom** - May feature ads or link to practice site
- **Ferguson Family Archive** - Professional history documentation
- **Reference Refinement** - Research tool for psychological concepts

### Project Switcher

This project is integrated into Fergi workspace project switcher:

```bash
# Switch to this project
project psychotherapy
# or
project ads
# or
proj 5  # (number assigned in switcher)
```

---

## File Naming Conventions

### Ad Drafts
- Format: `[topic-name]-draft-[date].md`
- Example: `digital-distraction-draft-2025-11-04.md`

### Final Copy
- Format: `[topic-name]-final.md`
- Example: `digital-distraction-final.md`

### Topic Ideas
- Format: `[category]-ideas.md`
- Example: `technology-ideas.md`

### Archive
- Format: `[topic-name]-published-[date].md`
- Example: `digital-distraction-published-2025-11-15.md`

---

## Quality Standards

### Ad Copy Must:
1. ✅ Be 350-450 words
2. ✅ Match Dr. Ferguson's voice and style
3. ✅ Include personal narrative or anecdote
4. ✅ Explain psychological/scientific concept clearly
5. ✅ Offer practical application or insight
6. ✅ End with "Trust me. Call me."
7. ✅ Be intellectually engaging but accessible
8. ✅ Maintain professional credibility
9. ✅ Avoid clichés and generic advice
10. ✅ Flow naturally when read aloud

### Before Finalizing:
- [ ] Word count verified (350-450)
- [ ] Style guide followed
- [ ] Voice matches existing ads
- [ ] Scientific accuracy checked
- [ ] No typos or grammatical errors
- [ ] Reads smoothly aloud
- [ ] Opening hook is engaging
- [ ] Concept is clearly explained
- [ ] Application is practical
- [ ] Ending is strong

---

## Version History

### v1.0 (November 4, 2025)
- Initial project setup
- Project structure created
- CLAUDE.md documentation established
- Integrated with Fergi workspace
- Style guide based on 66 existing ads

---

## Notes

- This is a **creative content project** focused on writing and content management
- PDF design/production happens outside Claude Code
- Primary value is in content development, organization, and maintaining voice consistency
- Ad collection represents ~5+ years of practice marketing content
- Each ad is both educational and promotional

---

**Project Root:** `/Users/joeferguson/Library/CloudStorage/Dropbox/Fergi/PsychotherapyAds`
**Source Material:** `/Users/joeferguson/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds`
**Last Updated:** November 4, 2025
**Maintained by:** Psychotherapy Ads project

---

## Quick Start

**To Begin a New Session:**
1. Review 3-5 existing ads for voice/style
2. Check `ideas/topic_brainstorm.md` for topics
3. Use `templates/standard_ad_template.md` for structure
4. Draft in `working/drafts/`
5. Polish and move to `working/review/`
6. Archive final copy in `archive/by_topic/`

**To Study Existing Ads:**
1. Browse `~/Library/CloudStorage/Dropbox/DrJoe/Column/RevisedAds/`
2. Read PDFs directly (Claude can view PDFs)
3. Note themes, structure, word count, voice
4. Extract patterns for new ad development
