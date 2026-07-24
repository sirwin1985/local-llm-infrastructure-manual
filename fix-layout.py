#!/usr/bin/env python3
"""
Fix PDF layout: ensure code blocks don't split across pages.
Strategy:
1. Add .page-break class to CSS
2. Before every <pre> block longer than ~25 lines, insert a page break
3. Add whitespace divs before long code blocks to push them to fresh pages
4. Add page breaks before chapter headers that follow long code blocks
"""

import re, os

GUIDE = "/home/steve/projects/bitnet-research/docs/local-llm-coding-agent-guide-v11.0.html"

with open(GUIDE, 'r') as f:
    html = f.read()

# ─── 1. Add .page-break class to CSS ───
css_addition = """
.page-break {
  page-break-before: always;
  clear: both;
}
.code-block {
  page-break-before: always;
}
</style>
"""

html = html.replace("</style>", css_addition)

# ─── 2. Find all <pre> blocks and add page breaks before long ones ───
def count_code_lines(match):
    """Count lines in a code block to determine if it needs a page break."""
    code = match.group(0)
    # Count actual content lines (not just whitespace)
    lines = code.split('\n')
    content_lines = sum(1 for l in lines if l.strip())
    return content_lines

def add_page_break_before_code(match):
    """Insert page break before code blocks that would span pages."""
    full_match = match.group(0)
    code_content = match.group(1)
    
    # Count content lines
    lines = code_content.split('\n')
    content_lines = sum(1 for l in lines if l.strip())
    
    # If more than 25 content lines, it will likely span pages
    # Add a page break before it
    if content_lines > 20:
        return '<div class="page-break"></div>\n' + full_match
    return full_match

# Pattern to match <pre>...</pre> blocks
pre_pattern = r'(<pre[^>]*>.*?</pre>)'
html = re.sub(pre_pattern, add_page_break_before_code, html, flags=re.DOTALL)

# ─── 3. Add whitespace before long code blocks ───
def add_whitespace_before_pre(match):
    """Add whitespace div before pre blocks to ensure clean page starts."""
    full_match = match.group(0)
    code_content = match.group(1)
    lines = code_content.split('\n')
    content_lines = sum(1 for l in lines if l.strip())
    
    if content_lines > 30:
        # Add more whitespace for very long blocks
        return '<div style="height: 10mm;"></div>\n' + full_match
    elif content_lines > 20:
        return '<div style="height: 5mm;"></div>\n' + full_match
    return full_match

html = re.sub(r'<pre[^>]*>(.*?)</pre>', add_whitespace_before_pre, html, flags=re.DOTALL)

# ─── 4. Ensure chapter headers start on fresh pages ───
# Add page-break class to chapter headers that follow code blocks
chapter_pattern = r'(<div class="chapter-header">.*?</div>)'
def ensure_chapter_on_new_page(match):
    return '<div class="page-break"></div>\n' + match.group(1)

html = re.sub(chapter_pattern, ensure_chapter_on_new_page, html)

# ─── 5. Add page breaks before Part headers ───
part_pattern = r'(<div class="part-header">.*?</div>)'
def ensure_part_on_new_page(match):
    return '<div class="page-break"></div>\n' + match.group(1)

html = re.sub(part_pattern, ensure_part_on_new_page, html)

# ─── 6. Clean up excessive whitespace ───
# Remove consecutive page-break divs (keep at most one)
html = re.sub(r'(<div class="page-break"></div>\n){2,}', '<div class="page-break"></div>\n', html)

# ─── 7. Write output ───
OUTPUT = GUIDE.replace('.html', '-v11.1.html')
with open(OUTPUT, 'w') as f:
    f.write(html)

print(f"Written: {OUTPUT}")
print(f"Size: {os.path.getsize(OUTPUT)} bytes")

# Count pre blocks
pre_count = len(re.findall(r'<pre[^>]*>', html))
page_break_count = html.count('class="page-break"')
print(f"Pre blocks: {pre_count}")
print(f"Page breaks inserted: {page_break_count}")
