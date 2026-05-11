#!/usr/bin/env python3
"""
Build PDF from Wiki-cn markdown files using WeasyPrint.
Better image and layout handling than raw Pandoc+LaTeX.

Handles Kramdown-style image attributes like ![img](path){: width="50%" }
"""

import os
import re
import subprocess
import sys
from pathlib import Path

try:
    import markdown
    from weasyprint import HTML, CSS
except ImportError:
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "markdown", "weasyprint", "-q"])
    import markdown
    from weasyprint import HTML, CSS

WIKI_DIR = Path("/mnt/DOC/Projects/craftium/logistica_wiki/Wiki-cn")
OUTPUT_DIR = WIKI_DIR / "pdf"

# Define merge order for combined PDF
MERGE_ORDER = [
    "首页.md",
    "基础材料.md",
    "有线网络.md",
    "无线网络.md",
    "存储-液体.md",
    "存储-固体.md",
    "工具节点.md",
    "自动合成.md",
]

TEMPLATE_CSS = """
@page {
    size: A4;
    margin: 2cm;
    @top-center {
        content: string(title);
        font-size: 9pt;
        color: #666;
    }
    @bottom-center {
        content: counter(page);
        font-size: 9pt;
    }
}

body {
    font-family: "Noto Sans CJK SC", "Source Han Sans SC", "WenQuanYi Micro Hei", sans-serif;
    font-size: 10pt;
    line-height: 1.6;
    color: #333;
}

h1 {
    font-size: 20pt;
    color: #1a1a1a;
    border-bottom: 2px solid #4a90d9;
    padding-bottom: 8px;
    margin-top: 25px;
    page-break-after: avoid;
    string-set: title content();
}

h2 {
    font-size: 14pt;
    color: #2c5aa0;
    border-bottom: 1px solid #ddd;
    padding-bottom: 4px;
    margin-top: 18px;
    page-break-after: avoid;
}

h3 {
    font-size: 12pt;
    color: #444;
    margin-top: 12px;
}

h4 {
    font-size: 10pt;
    color: #555;
}

p {
    margin: 8px 0;
    text-align: justify;
    hyphens: auto;
    overflow-wrap: break-word;
}

img {
    max-width: 100%;
    height: auto;
    display: block;
    margin: 12px auto;
    border-radius: 4px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

ul, ol {
    margin: 10px 0;
    padding-left: 25px;
}

li {
    margin: 4px 0;
}

blockquote {
    border-left: 4px solid #4a90d9;
    background: #f5f8fc;
    margin: 12px 0;
    padding: 10px 15px;
}

blockquote p {
    margin: 5px 0;
}

code {
    font-family: "Source Code Pro", "DejaVu Sans Mono", monospace;
    font-size: 9pt;
    background: #f4f4f4;
    padding: 2px 5px;
    border-radius: 3px;
}

pre {
    background: #f8f8f8;
    border: 1px solid #ddd;
    border-radius: 4px;
    padding: 10px;
    overflow-x: auto;
    font-size: 9pt;
    page-break-inside: avoid;
}

pre code {
    background: none;
    padding: 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 9pt;
    table-layout: fixed;
}

th, td {
    border: 1px solid #ddd;
    padding: 6px;
    text-align: left;
    word-wrap: break-word;
}

th {
    background: #f0f4f8;
    font-weight: bold;
}

tr:nth-child(even) {
    background: #fafafa;
}

a {
    color: #4a90d9;
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
}

/* Prevent orphans and widows */
p, li {
    orphans: 3;
    widows: 3;
}

/* Keep headings with content */
h1, h2, h3, h4 {
    break-after: avoid;
}

/* Each H1 starts on a new page (except 首页 and 目录) */
h1.section-start {
    break-before: page !important;
}

/* Table rows should stay together */
tr {
    break-inside: avoid;
}

/* Handle Kramdown-style image width classes */
img.width-20 { width: 20%; }
img.width-30 { width: 30%; }
img.width-50 { width: 50%; }
img.width-80 { width: 80%; }
"""


def preprocess_kramdown(md_content):
    """
    Preprocess Kramdown-style image attributes.
    Converts ![img](path){: width="50%" } to ![img](path)
    and adds a class for CSS styling.
    """
    # Pattern: ![alt](path){: attribute="value" }
    # Convert to markdown image + add style/comment for later processing
    pattern = r'!\[([^\]]*)\]\(([^)]+)\)\{:\s*([^}]+)\}'

    def replace_image(match):
        alt = match.group(1)
        path = match.group(2)
        attrs = match.group(3)

        # Extract width if present
        width_match = re.search(r'width\s*=\s*["\']?([^"\'}\s]+)', attrs)
        width_class = ""
        if width_match:
            width = width_match.group(1)
            # Create a class name from width percentage
            width_class = f'width-{width.replace("%", "")}'
            return f'<img src="{path}" alt="{alt}" class="{width_class}" />'

        return f'![{alt}]({path})'

    result = re.sub(pattern, replace_image, md_content)
    return result


def md_to_html(md_content, base_dir):
    """Convert markdown to HTML using markdown library with extensions."""
    # Preprocess Kramdown syntax
    md_content = preprocess_kramdown(md_content)

    md = markdown.Markdown(
        extensions=[
            'markdown.extensions.tables',
            'markdown.extensions.fenced_code',
            'markdown.extensions.codehilite',
            'markdown.extensions.nl2br',
            'markdown.extensions.sane_lists',
        ],
        extension_configs={
            'markdown.extensions.codehilite': {
                'css_class': 'highlight',
                'guess_lang': False
            }
        }
    )

    # Convert markdown to HTML
    html_body = md.convert(md_content)

    # Wrap in full HTML document
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Logistica Wiki</title>
</head>
<body>
{html_body}
</body>
</html>"""

    return html


def convert_file(md_path, output_path, css):
    """Convert a single markdown file to PDF."""
    print(f"  Converting: {md_path.name} -> {output_path.name}")

    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    html_content = md_to_html(md_content, md_path.parent)

    # Generate PDF with WeasyPrint
    HTML(string=html_content, base_url=str(md_path.parent)).write_pdf(
        output_path,
        stylesheets=[CSS(string=css)]
    )


def extract_headings(md_content):
    """Extract H1 and H2 headings from markdown content."""
    headings = []
    for line in md_content.split('\n'):
        if line.startswith('## '):
            headings.append(('h2', line[3:].strip()))
        elif line.startswith('# '):
            headings.append(('h1', line[2:].strip()))
    return headings


def get_h1_title(md_content):
    """Extract H1 title from markdown content."""
    for line in md_content.split('\n'):
        if line.startswith('# '):
            return line[2:].strip()
    return None


def estimate_pages_by_content(html_content):
    """Estimate page count based on HTML content length."""
    # WeasyPrint roughly does ~3500 chars per page with our font size
    text = html_content.replace('<', ' ').replace('>', ' ').replace('&nbsp;', ' ')
    char_count = len(text)
    return max(1, char_count // 3500)


def get_page_for_section_ordered(pdf_reader, section_ids, start_page):
    """
    Return page numbers for sections in order, assuming each section starts
    a new page (due to break-before: page CSS).
    We count cumulative pages based on content.
    """
    section_pages = []
    current_page = start_page

    for page in pdf_reader.pages[start_page:]:
        text = page.extract_text()
        for section_id in section_ids:
            if section_id in text:
                section_pages.append((section_id, current_page))
                section_ids.remove(section_id)
                break
        current_page += 1

    return section_pages


def create_combined_pdf(md_files, output_path, css):
    """Create a combined PDF with table of contents from multiple markdown files."""
    print(f"\nCreating combined PDF with TOC...")

    # First pass: generate TOC with placeholder page numbers and build the PDF
    print("  Building PDF structure...")

    # Collect all headings and H1 titles
    section_headings = {}
    section_h1_titles = {}  # Maps stem -> H1 title
    for md_file in md_files:
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        section_headings[md_file.stem] = extract_headings(md_content)
        h1 = get_h1_title(md_content)
        section_h1_titles[md_file.stem] = h1 if h1 else md_file.stem

    # Build TOC HTML with placeholder page numbers
    toc_html = """
    <h1>目录 Table of Contents</h1>
    <ul class="toc-list">
    """
    for md_file in md_files:
        title = section_h1_titles.get(md_file.stem, md_file.stem)
        anchor = md_file.stem  # Use stem as anchor
        toc_html += f'    <li><a href="#{anchor}">{title}</a> <span class="page-num" data-page="{anchor}">-</span></li>\n'
        for level, heading_text in section_headings.get(md_file.stem, []):
            if level == 'h2':
                heading_escaped = heading_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                toc_html += f'        <ul class="toc-h2"><li><a href="#{heading_escaped}">{heading_text}</a></li></ul>\n'
    toc_html += "    </ul>\n    <hr/>\n"

    # Add TOC CSS
    toc_css = """
    <style>
    .toc-list { list-style: none; padding-left: 0; }
    .toc-list > li { margin: 8px 0; }
    .toc-list .page-num { color: #666; margin-left: 10px; }
    .toc-h2 { list-style: none; padding-left: 20px; }
    .toc-h2 li { margin: 4px 0; font-size: 9pt; color: #555; }
    </style>
    """

    combined_html_parts = []
    title = "Logistica Wiki 完整版"

    combined_html_parts.append(f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
    </head>
    <body>
    """)

    # Helper to extract body content from full HTML
    def get_body_content(full_html):
        """Extract content between <body> and </body> tags."""
        import re
        match = re.search(r'<body>(.*?)</body>', full_html, re.DOTALL)
        if match:
            return match.group(1)
        return full_html

    # Add 首页 content first (before TOC)
    home_file = WIKI_DIR / "首页.md"
    if home_file.exists():
        with open(home_file, 'r', encoding='utf-8') as f:
            home_content = f.read()
        home_html = md_to_html(home_content, home_file.parent)
        home_html = home_html.replace('<h1>', '<h1 id="首页">', 1)
        combined_html_parts.append(get_body_content(home_html))
        combined_html_parts.append('<hr/>')

    # Add TOC with CSS
    combined_html_parts.append(toc_css)
    combined_html_parts.append(toc_html)

    # Add each file's content with anchor (skip 首页, already added before TOC)
    for md_file in md_files:
        if md_file.stem == "首页":
            continue

        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()

        html_content = md_to_html(md_content, md_file.parent)
        html_content = html_content.replace('<h1>', f'<h1 id="{md_file.stem}" class="section-start">', 1)

        combined_html_parts.append(get_body_content(html_content))

    combined_html_parts.append("</body></html>")

    full_html = "\n".join(combined_html_parts)

    # Generate first version
    HTML(string=full_html, base_url=str(WIKI_DIR)).write_pdf(
        output_path,
        stylesheets=[CSS(string=css)]
    )

    # Second pass: analyze PDF to get actual page numbers
    print("  Analyzing PDF for page numbers...")
    from pypdf import PdfReader
    reader = PdfReader(str(output_path))

    # Find TOC page number
    toc_page = 2
    for page_num, page in enumerate(reader.pages, 1):
        text = page.extract_text()
        if "目录" in text and page_num > 1:
            toc_page = page_num
            break

    # Find section start pages by looking for H1 titles after TOC
    # Use actual H1 titles, not filenames
    section_titles = [section_h1_titles.get(md_file.stem) for md_file in md_files if md_file.stem != "首页"]
    section_titles = [t for t in section_titles if t]  # Remove None
    section_pages_dict = {}

    import re
    for page_num, page in enumerate(reader.pages, 1):
        if page_num <= toc_page:
            continue
        text = page.extract_text()
        if not text:
            continue
        # Check if this page starts with a section title followed by newline
        page_start = text[:50]
        for title in section_titles:
            if page_start.startswith(title):
                after = page_start[len(title):]
                if after and after[0] == '\n':
                    # Use stem as key but title for display
                    stem = [k for k, v in section_h1_titles.items() if v == title and k != "首页"]
                    if stem:
                        section_pages_dict[stem[0]] = page_num
                    break

    # Find 首页 page
    home_page = 1

    # Update TOC with correct page numbers
    print(f"  首页 starts on page {home_page}")
    print(f"  目录 on page {toc_page}")
    for section_id, page in sorted(section_pages_dict.items(), key=lambda x: x[1]):
        print(f"  {section_id} starts on page {page}")

    # Rebuild with correct page numbers
    toc_html_updated = """
    <h1>目录 Table of Contents</h1>
    <ul class="toc-list">
    """
    # 首页
    toc_html_updated += f'    <li><a href="#首页">首页</a> <span class="page-num">{home_page}</span></li>\n'

    # Other sections
    for md_file in md_files:
        if md_file.stem == "首页":
            continue
        stem = md_file.stem
        h1_title = section_h1_titles.get(stem, stem)
        page_num = section_pages_dict.get(stem, toc_page)
        toc_html_updated += f'    <li><a href="#{stem}">{h1_title}</a> <span class="page-num">{page_num}</span></li>\n'
        for level, heading_text in section_headings.get(stem, []):
            if level == 'h2':
                heading_escaped = heading_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                toc_html_updated += f'        <ul class="toc-h2"><li><a href="#{heading_escaped}">{heading_text}</a></li></ul>\n'
    toc_html_updated += "    </ul>\n    <hr/>\n"

    # Rebuild full HTML with updated TOC
    combined_html_parts = []
    combined_html_parts.append(f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
    </head>
    <body>
    """)

    if home_file.exists():
        combined_html_parts.append(get_body_content(home_html))
        combined_html_parts.append('<hr/>')

    combined_html_parts.append(toc_css)
    combined_html_parts.append(toc_html_updated)

    for md_file in md_files:
        if md_file.stem == "首页":
            continue
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        html_content = md_to_html(md_content, md_file.parent)
        html_content = html_content.replace('<h1>', f'<h1 id="{md_file.stem}" class="section-start">', 1)
        combined_html_parts.append(get_body_content(html_content))

    combined_html_parts.append("</body></html>")

    full_html = "\n".join(combined_html_parts)

    # Regenerate with correct page numbers
    HTML(string=full_html, base_url=str(WIKI_DIR)).write_pdf(
        output_path,
        stylesheets=[CSS(string=css)]
    )
    print(f"  PDF regenerated with correct page numbers")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Converting Wiki-cn markdown files to PDF...")

    # Get all md files
    md_files = sorted(WIKI_DIR.glob("*.md"))

    # Filter out non-markdown files
    md_files = [f for f in md_files if f.suffix == '.md']

    print(f"Found {len(md_files)} markdown files")

    # Convert individual files
    for md_file in md_files:
        output_file = OUTPUT_DIR / f"{md_file.stem}.pdf"
        convert_file(md_file, output_file, TEMPLATE_CSS)

    # Create combined PDF with proper order
    md_files_ordered = []
    for filename in MERGE_ORDER:
        filepath = WIKI_DIR / filename
        if filepath.exists():
            md_files_ordered.append(filepath)

    # If any files not in MERGE_ORDER, add them at the end
    for md_file in md_files:
        if md_file not in md_files_ordered:
            md_files_ordered.append(md_file)

    combined_output = OUTPUT_DIR / "Logistica-Wiki-Complete.pdf"
    create_combined_pdf(md_files_ordered, combined_output, TEMPLATE_CSS)

    print(f"\nDone! PDFs saved to: {OUTPUT_DIR}")
    print(f"Generated {len(md_files)} individual PDFs + 1 combined PDF")


if __name__ == "__main__":
    main()
