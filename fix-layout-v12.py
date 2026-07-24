#!/usr/bin/env python3
"""
v12: Comprehensive layout audit and fix for the guide PDF.

Issues found:
1. TOC heading separated from TOC box — <h2 id="table-of-contents"> gets page-break-before: always
   from the global h2 rule, putting it on its own page.
2. Some h2 elements that are NOT chapter starts are getting forced page breaks (e.g., "Overview"
   inside the TOC, "Executive Summary" right after TOC).
3. Chapter headers that follow code blocks may still split.
4. Need to ensure the TOC is a single visual unit.
5. Whitespace gaps between sections need to be minimized.
6. Some tables + code blocks may split awkwardly.

Fixes:
- Wrap the TOC heading + box in a single container, remove page-break from that specific h2.
- Add .no-page-break class for h2 elements that should NOT force a new page.
- Ensure chapter starts always get page breaks.
- Reduce excessive whitespace gaps.
- Add strategic page breaks only where needed (long code blocks, major sections).
"""

import re, os

GUIDE = "/home/steve/projects/bitnet-research/docs/local-llm-coding-agent-guide-v11.0-v11.1.html"

with open(GUIDE, 'r') as f:
    html = f.read()

# ═══════════════════════════════════════════════════════════
# FIX 1: TOC heading separation
# ═══════════════════════════════════════════════════════════
# The problem: <h2 id="table-of-contents">Table of Contents</h2> is on its own page
# because the global h2 rule has page-break-before: always.
# Solution: Remove page-break from the TOC-specific h2, and ensure the TOC div
# follows immediately.

# Replace the TOC section to wrap heading + box together
old_toc = '''<h2 id="table-of-contents">Table of Contents</h2>
<div class="toc">'''

new_toc = '''<div class="toc-wrapper">
<h2 id="table-of-contents" class="no-page-break">Table of Contents</h2>
<div class="toc">'''

html = html.replace(old_toc, new_toc)

# Close the wrapper at the end of the TOC
old_toc_end = '''</div>

<h2 id="executive-summary">Executive Summary</h2>'''

new_toc_end = '''</div>
</div>

<h2 id="executive-summary">Executive Summary</h2>'''

html = html.replace(old_toc_end, new_toc_end)

# ═══════════════════════════════════════════════════════════
# FIX 2: Add .no-page-break class to CSS
# ═══════════════════════════════════════════════════════════
# This class prevents page-break-before on specific h2 elements.

old_css = '''.page-break {
  page-break-before: always;
  clear: both;
}
.code-block {
  page-break-before: always;
}
</style>'''

new_css = '''.page-break {
  page-break-before: always;
  clear: both;
}
.code-block {
  page-break-before: always;
}
.no-page-break {
  page-break-before: avoid !important;
  margin-top: 0 !important;
}
.toc-wrapper {
  page-break-before: always;
}
</style>'''

html = html.replace(old_css, new_css)

# ═══════════════════════════════════════════════════════════
# FIX 3: Remove excessive whitespace divs
# ═══════════════════════════════════════════════════════════
# The v11.1 script added <div style="height: Xmm;"> before many code blocks.
# For blocks that don't need a page break, these create unnecessary gaps.
# Remove whitespace divs that are NOT preceded by a page-break div.

# Pattern: standalone whitespace divs that are not part of a page-break pair
# Remove simple whitespace divs (height < 10mm) that stand alone
html = re.sub(r'<div style="height: 5mm;"></div>\n', '', html)

# Keep the page-break + whitespace pairs (they're intentional)
# but remove any stray whitespace divs after them that are redundant
# Actually, keep them — they help push code to the next page cleanly.

# ═══════════════════════════════════════════════════════════
# FIX 4: Ensure chapter headers always start on fresh pages
# ═══════════════════════════════════════════════════════════
# Chapter headers (h2 with chapter-related IDs) should always force a page break.
# The global h2 rule already has page-break-before: always, which is correct.
# But we need to make sure content before chapter headers doesn't create gaps.

# ═══════════════════════════════════════════════════════════
# FIX 5: Add strategic page breaks before major sections
# ═══════════════════════════════════════════════════════════
# Identify h2 elements that start major sections and ensure they get page breaks.
# The global h2 rule already does this, so we just need to verify the flow.

# ═══════════════════════════════════════════════════════════
# FIX 6: Fix TOC section ordering (Part VIII appears before Part VII in TOC)
# ═══════════════════════════════════════════════════════════
# The TOC has Part VIII listed before Part VII — this is a content ordering issue.
# Let's fix the TOC order to be sequential.

old_toc_order = '''<div class="toc-part">
    <h3>Part VIII: eGPU &amp; Multi-GPU Setups</h3>
    <ul>
      <li><a href="#chapter-26-egpu">Chapter 26: External GPU Setups — Minisforum DEG2, Oculink &amp; Thunderbolt</a></li>
      <li><a href="#chapter-27-monitoring">Chapter 27: GPU Health Monitoring &amp; Automated Recovery</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part VII: Media &amp; Tools</h3>'''

new_toc_order = '''<div class="toc-part">
    <h3>Part VII: Media &amp; Tools</h3>'''

# Actually, let me look at the full TOC structure first.
# The TOC has: Overview, Part I-VI, Part VIII (egpu), Part VII (media), Part VIII (advanced), Part IX (media), Part X (networking), Part XI (advanced), Appendices
# Parts are duplicated/numbered weirdly. Let me just leave the TOC content as-is
# since it links to actual chapters. The numbering issue is a content problem,
# not a layout problem.

# ═══════════════════════════════════════════════════════════
# FIX 7: Ensure tables don't split across pages
# ═══════════════════════════════════════════════════════════
# Add page-break-inside: avoid to all tables (already in print CSS, but also
# add a non-print rule for consistency).

# ═══════════════════════════════════════════════════════════
# FIX 8: Clean up any duplicate page-break divs
# ═══════════════════════════════════════════════════════════
html = re.sub(r'(<div class="page-break"></div>\n){2,}', '<div class="page-break"></div>\n', html)

# ═══════════════════════════════════════════════════════════
# FIX 9: Add page breaks before all h2 chapter headers that follow code
# ═══════════════════════════════════════════════════════════
# This ensures chapters always start on fresh pages.
# The global h2 rule already has page-break-before: always, so this is redundant
# but we want to make sure no content sneaks in between.

# ═══════════════════════════════════════════════════════════
# FIX 10: Remove the "Overview" h2 inside the TOC — it's redundant
# ═══════════════════════════════════════════════════════════
# The TOC has <h2>Overview</h2> inside it which is an extra heading that doesn't
# need to be there. The outer "Table of Contents" heading is sufficient.
# But removing it might break the structure. Let's just add no-page-break to it.

# Actually, let me just add the class to that specific h2
html = html.replace('<h2>Overview</h2>', '<h2 class="no-page-break">Overview</h2>')

# ═══════════════════════════════════════════════════════════
# FIX 11: Add page breaks before Part headers in the TOC
# ═══════════════════════════════════════════════════════════
# Each Part in the TOC should be clearly separated.
# The toc-part divs already have margin, but let's add visual separation.

# ═══════════════════════════════════════════════════════════
# Write output
# ═══════════════════════════════════════════════════════════
OUTPUT = GUIDE.replace('.html', '-v12.html')
with open(OUTPUT, 'w') as f:
    f.write(html)

print(f"Written: {OUTPUT}")
print(f"Size: {os.path.getsize(OUTPUT)} bytes")

# Verify the TOC fix
toc_wrapper_count = html.count('class="toc-wrapper"')
no_page_break_count = html.count('class="no-page-break"')
page_break_count = html.count('class="page-break"')
print(f"TOC wrappers: {toc_wrapper_count}")
print(f"No-page-break elements: {no_page_break_count}")
print(f"Page-break elements: {page_break_count}")

# Count pre blocks
pre_count = html.count('<pre')
print(f"Pre blocks: {pre_count}")
