from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_LINE_SPACING
from openai import OpenAI

# ================= CONFIG =================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-4o-mini"
SECTIONS = ["S1", "S2", "S3"]

client = OpenAI(api_key=OPENAI_API_KEY)

# ================= HELPERS =================
def strip_bullet_prefix(text: str) -> str:
    text = text.strip()
    for prefix in ("•", "-", "–", "—", "*"):
        if text.startswith(prefix):
            return text[len(prefix):].strip()
    return text

def set_font_size(paragraph, size=10):
    for run in paragraph.runs:
        run.font.size = Pt(size)

def set_paragraph_text_preserve_style(paragraph, text, font_size=10):
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)
    set_font_size(paragraph, font_size)

def hide_paragraph(paragraph):
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    paragraph.paragraph_format.line_spacing = Pt(1)

    if paragraph.runs:
        for run in paragraph.runs:
            run.text = "\u200b"
            run.font.hidden = True
            run.font.size = Pt(1)

def extract_sections(paragraphs, sections):
    data = {}

    for section in sections:
        start_tag = f"[{section}_START]"
        end_tag = f"[{section}_END]"

        inside = False
        bullets = []

        for p in paragraphs:
            text = p.text.strip()

            if text == start_tag:
                inside = True
                continue

            if text == end_tag:
                inside = False
                continue

            if inside and text:
                bullets.append(strip_bullet_prefix(text))

        data[section] = bullets

    return data

def parse_output(output, sections):
    result = {}
    current_section = None

    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue

        header = line.replace(":", "").strip()

        if header in sections:
            current_section = header
            result[current_section] = []
            continue

        if line.startswith("•") and current_section:
            result[current_section].append(strip_bullet_prefix(line))

    return result

def enforce_length(bullets, max_chars=235):
    trimmed = []
    for b in bullets:
        b = b.strip()
        if len(b) > max_chars:
            b = b[:max_chars].rsplit(" ", 1)[0]
        trimmed.append(b)
    return trimmed

def replace_section(doc, section, new_bullets):
    start_tag = f"[{section}_START]"
    end_tag = f"[{section}_END]"

    paragraphs = list(doc.paragraphs)
    start_idx = None
    end_idx = None

    for i, p in enumerate(paragraphs):
        text = p.text.strip()
        if text == start_tag and start_idx is None:
            start_idx = i
        elif text == end_tag and start_idx is not None:
            end_idx = i
            break

    if start_idx is None or end_idx is None:
        return

    content_paragraphs = paragraphs[start_idx + 1:end_idx]

    for i, p in enumerate(content_paragraphs):
        if i < len(new_bullets):
            set_paragraph_text_preserve_style(p, new_bullets[i], 10)
        else:
            hide_paragraph(p)

    hide_paragraph(paragraphs[start_idx])
    hide_paragraph(paragraphs[end_idx])

# ================= INPUT =================
with open("job.txt", "r", encoding="utf-8") as f:
    job_description = f.read()

# ================= LOAD DOC =================
doc = Document("master_resume.docx")
paragraphs = doc.paragraphs

# Extract sections
sections_data = extract_sections(paragraphs, SECTIONS)

# ================= BUILD PROMPT TEXT =================
sections_text = ""
for section, bullets in sections_data.items():
    sections_text += f"\n{section}:\n"
    for b in bullets:
        sections_text += f"- {b}\n"

# ================= PROMPT =================
prompt = f"""
You are an expert resume strategist.

Your job is to rewrite resume bullets so they are highly aligned with the job description while staying truthful.

====================
JOB DESCRIPTION:
====================
{job_description}

====================
CANDIDATE BULLETS:
====================
{sections_text}

====================
TASK:
====================
You are to rewrite the resume points to best fit for the role and the qualities mentioned in the job description, identify the role and the related keywords mentioned in the Job description to rewrite each point to make the resume be the best fit for the role. Do not use ";", use full stop instead. Focus heavily on the below instructions

- Focus heavily on including keywords from the job description. Do not use terms that make sense for the role that are not originally present in the job description, prioritize using terms mentioned in the job description first. 
- Identify different tasks expected by the applicant from the job description and include them in the resume while you rewrite.
- Make sure the written bullet point makes sense and is consistent with what the rest of the bullet point is about. 
- MAke sure to not craft points that sound like stupidly repeating words from the job description without making sense with what the point is about.

====================
OUTPUT RULES:
====================

- Same number of bullets per section
- Same order
- Each bullet ≤ 235 characters
- Try to keep bullet at atleast 180 characters
- No explanations

FORMAT:

S1:
• bullet
• bullet

S2:
• bullet
• bullet

S3:
• bullet
• bullet

Return ONLY the rewritten bullets.
"""

# ================= OPENAI CALL =================
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": prompt}]
)

output = response.choices[0].message.content.strip()

# ================= PARSE =================
parsed_data = parse_output(output, SECTIONS)

# ================= APPLY REPLACEMENTS =================
for section in SECTIONS:
    if section in parsed_data:
        bullets = enforce_length(parsed_data[section], 235)
        replace_section(doc, section, bullets)

# ================= SAVE =================
doc.save("tailored_resume.docx")

print("✅ Resume successfully rewritten and saved as tailored_resume.docx")