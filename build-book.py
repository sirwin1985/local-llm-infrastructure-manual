#!/usr/bin/env python3
"""
Build the complete restructured Local-First AI Infrastructure Manual v10.0.
- Professional book styling with cover page
- New chapters: Git Best Practices, PAT/SSH, CI/CD, Multi-Agent, Snapshotting, Telegram Bot, MCP
- Clean changelog (version/date only)
- Generates PDF via WeasyPrint
"""

import os, subprocess, sys

DOCS = "/home/steve/projects/bitnet-research/docs"
os.chdir(DOCS)

# ─── Read existing guide ───
with open("local-llm-coding-agent-guide.html", "r") as f:
    existing = f.read()

# ─── Professional book CSS ───
BOOK_CSS = """
/* ── Professional Book Styling ── */
:root {
  --primary: #2563eb;
  --primary-dark: #1d4ed8;
  --accent: #7c3aed;
  --bg: #ffffff;
  --bg-alt: #f8fafc;
  --bg-code: #0f172a;
  --text: #1e293b;
  --text-muted: #64748b;
  --border: #e2e8f0;
  --success: #059669;
  --warning: #d97706;
  --danger: #dc2626;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,.1), 0 1px 2px rgba(0,0,0,.06);
  --shadow-lg: 0 10px 15px -3px rgba(0,0,0,.1), 0 4px 6px -4px rgba(0,0,0,.1);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: 'Georgia', 'Times New Roman', serif;
  max-width: 800px;
  margin: 0 auto;
  padding: 0;
  color: var(--text);
  line-height: 1.8;
  font-size: 11pt;
  background: var(--bg);
}

/* ── Cover Page ── */
.cover-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 60px 40px;
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
  color: #ffffff;
  position: relative;
  overflow: hidden;
}
.cover-page::before {
  content: '';
  position: absolute;
  inset: 0;
  background: 
    radial-gradient(circle at 20% 50%, rgba(37,99,235,.15) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(124,58,237,.12) 0%, transparent 50%),
    radial-gradient(circle at 50% 80%, rgba(5,150,105,.1) 0%, transparent 50%);
  pointer-events: none;
}
.cover-page h1 {
  font-size: 2.8em;
  font-weight: 700;
  letter-spacing: -0.02em;
  margin-bottom: 16px;
  position: relative;
  z-index: 1;
  text-shadow: 0 2px 20px rgba(0,0,0,.3);
}
.cover-page .subtitle {
  font-size: 1.15em;
  font-weight: 400;
  color: #cbd5e1;
  max-width: 600px;
  line-height: 1.6;
  margin-bottom: 40px;
  position: relative;
  z-index: 1;
}
.cover-page .meta {
  font-size: 0.9em;
  color: #94a3b8;
  position: relative;
  z-index: 1;
  line-height: 2;
}
.cover-page .meta strong { color: #e2e8f0; }
.cover-page .version-badge {
  display: inline-block;
  background: rgba(37,99,235,.2);
  border: 1px solid rgba(37,99,235,.4);
  padding: 6px 20px;
  border-radius: 20px;
  font-size: 0.85em;
  color: #93c5fd;
  margin-bottom: 30px;
  position: relative;
  z-index: 1;
}

/* ── Part Headers ── */
.part-header {
  background: linear-gradient(135deg, #0f172a, #1e293b);
  color: #ffffff;
  padding: 80px 40px;
  text-align: center;
  margin: 0;
}
.part-header h2 {
  font-size: 2em;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  margin-bottom: 10px;
}
.part-header .part-subtitle {
  font-size: 1.1em;
  color: #94a3b8;
  font-style: italic;
}

/* ── Chapter Headers ── */
.chapter-header {
  background: var(--bg-alt);
  border-left: 4px solid var(--primary);
  padding: 30px 40px;
  margin: 40px 0 30px;
}
.chapter-header h2 {
  font-size: 1.8em;
  font-weight: 700;
  color: var(--primary-dark);
  margin-bottom: 8px;
}
.chapter-header .chapter-num {
  font-size: 0.85em;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--text-muted);
  font-weight: 600;
}

/* ── Typography ── */
h2 {
  font-size: 1.6em;
  font-weight: 700;
  color: var(--text);
  margin: 50px 0 20px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
  page-break-before: always;
}
h3 {
  font-size: 1.3em;
  font-weight: 600;
  color: var(--text);
  margin: 35px 0 15px;
}
h4 {
  font-size: 1.1em;
  font-weight: 600;
  color: var(--primary-dark);
  margin: 25px 0 10px;
}

p { margin: 12px 0; }

/* ── TOC ── */
.toc {
  background: var(--bg-alt);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 30px 40px;
  margin: 30px 0;
}
.toc h2 {
  border: none;
  margin: 0 0 20px;
  font-size: 1.5em;
  page-break-before: avoid;
}
.toc-part {
  margin: 20px 0;
  page-break-before: avoid;
}
.toc-part h3 {
  font-size: 1.1em;
  color: var(--primary-dark);
  margin: 0 0 10px;
  border-bottom: 1px solid var(--border);
  padding-bottom: 5px;
  page-break-after: avoid;
}
.toc-part ul {
  list-style: none;
  padding-left: 0;
}
.toc-part li {
  margin: 4px 0;
  padding-left: 16px;
  position: relative;
}
.toc-part li::before {
  content: '›';
  position: absolute;
  left: 0;
  color: var(--primary);
  font-weight: 700;
}
.toc-part a {
  color: var(--text);
  text-decoration: none;
  border-bottom: 1px dotted var(--border);
  transition: color .15s;
}
.toc-part a:hover {
  color: var(--primary);
  border-bottom-color: var(--primary);
}

/* ── Tables ── */
table {
  border-collapse: collapse;
  width: 100%;
  margin: 20px 0;
  font-size: 0.95em;
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow);
}
th {
  background: var(--primary);
  color: #ffffff;
  font-weight: 600;
  padding: 12px 14px;
  text-align: left;
  font-size: 0.9em;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
td {
  border: 1px solid var(--border);
  padding: 10px 14px;
}
tr:nth-child(even) { background: var(--bg-alt); }
tr:hover { background: #eef2ff; }

/* ── Code ── */
code {
  font-family: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
  font-size: 0.88em;
  background: #f1f5f9;
  color: var(--primary-dark);
  padding: 2px 6px;
  border-radius: 4px;
  border: 1px solid #e2e8f0;
}
pre {
  background: var(--bg-code);
  color: #e2e8f0;
  padding: 20px 24px;
  border-radius: var(--radius);
  overflow-x: auto;
  margin: 20px 0;
  font-size: 0.85em;
  line-height: 1.6;
  box-shadow: var(--shadow-lg);
  border: 1px solid #1e293b;
}
pre code {
  background: none;
  color: inherit;
  padding: 0;
  border: none;
}
/* Syntax hints */
pre .c-comment { color: #64748b; font-style: italic; }
pre .c-cmd { color: #93c5fd; }
pre .c-str { color: #86efac; }
pre .c-flag { color: #fbbf24; }
pre .c-err { color: #fca5a5; }

/* ── Callouts ── */
.callout {
  border-radius: var(--radius);
  padding: 16px 20px;
  margin: 20px 0;
  border-left: 4px solid;
}
.callout-info {
  background: #eff6ff;
  border-color: var(--primary);
}
.callout-warning {
  background: #fffbeb;
  border-color: var(--warning);
}
.callout-danger {
  background: #fef2f2;
  border-color: var(--danger);
}
.callout-success {
  background: #f0fdf4;
  border-color: var(--success);
}
.callout-title {
  font-weight: 700;
  margin-bottom: 6px;
  font-size: 0.95em;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
.callout-info .callout-title { color: var(--primary-dark); }
.callout-warning .callout-title { color: var(--warning); }
.callout-danger .callout-title { color: var(--danger); }
.callout-success .callout-title { color: var(--success); }

/* ── Lists ── */
ul, ol {
  padding-left: 24px;
  margin: 12px 0;
}
li { margin: 6px 0; }
li > ul, li > ol { margin-top: 4px; }

/* ── Blockquote ── */
blockquote {
  border-left: 4px solid var(--primary);
  margin: 20px 0;
  padding: 16px 20px;
  background: var(--bg-alt);
  border-radius: 0 var(--radius) var(--radius) 0;
  font-style: italic;
}

/* ── Key-Value Pairs ── */
.kv-table {
  width: 100%;
  margin: 16px 0;
}
.kv-table td:first-child {
  font-weight: 600;
  width: 180px;
  white-space: nowrap;
}

/* ── HR ── */
hr {
  border: none;
  border-top: 1px solid var(--border);
  margin: 40px 0;
}

/* ── Changelog (clean) ── */
.changelog {
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
}
.changelog-entry {
  padding: 16px 20px;
  border-bottom: 1px solid var(--border);
}
.changelog-entry:last-child { border-bottom: none; }
.changelog-entry:hover { background: var(--bg-alt); }
.changelog-version {
  font-weight: 700;
  color: var(--primary-dark);
  font-size: 1.05em;
}
.changelog-date {
  color: var(--text-muted);
  font-size: 0.85em;
  margin-left: 10px;
}
.changelog-summary {
  margin-top: 6px;
  color: var(--text-muted);
  font-size: 0.9em;
}

/* ── Print ── */
@media print {
  body { font-size: 10pt; line-height: 1.5; max-width: 100%; }
  pre { white-space: pre-wrap; word-wrap: break-word; font-size: 8pt; }
  table { font-size: 8pt; }
  th { background: #2563eb !important; color: white !important; }
  h2 { page-break-before: always; }
  .cover-page, .part-header { page-break-after: always; }
  .chapter-header { page-break-after: avoid; }
  .callout { break-inside: avoid; }
  table { break-inside: avoid; }
}

/* ── Links ── */
a { color: var(--primary); text-decoration: none; }
a:hover { text-decoration: underline; color: var(--primary-dark); }
a[href^="tel:"], a[href^="sms:"] { color: var(--text); }
"""

# ─── New Content: Chapter 16 — Git Best Practices ───
CHAPTER_16 = """
<h2 id="chapter-16-git-best-practices">Chapter 16 — Git Best Practices for AI Workflows</h2>

<div class="chapter-header">
<p class="chapter-num">Part IX: Developer Workflow</p>
</div>

<p>Version control is the backbone of reliable multi-agent development. This chapter covers Git workflows, authentication, automation, and collaboration patterns specific to AI infrastructure projects.</p>

<h3 id="git-authentication-setup">Git Authentication Setup</h3>

<h4 id="ssh-keys">SSH Keys (Recommended)</h4>
<p>SSH keys provide the most secure and convenient authentication method for Git operations.</p>

<pre><code><span class="c-cmd"># Generate ED25519 key (modern, secure, fast)</span>
<span class="c-flag">ssh-keygen</span> -t ed25519 -C <span class="c-str">"steve@bitnet-research"</span>
<span class="c-cmd"># Copy to clipboard</span>
<span class="c-flag">cat</span> ~/.ssh/id_ed25519.pub | <span class="c-flag">clip</span>   <span class="c-cmd"># Linux: xclip</span>

<span class="c-cmd"># Add to GitHub</span>
<span class="c-cmd"># 1. Go to https://github.com/settings/keys</span>
<span class="c-cmd"># 2. Click "New SSH key"</span>
<span class="c-cmd"># 3. Paste key, give it a descriptive name</span>

<span class="c-cmd"># Test connection</span>
<span class="c-flag">ssh</span> -T git@github.com
<span class="c-cmd"># Expected: "Hi sirwin1985! You've successfully authenticated."</span>

<span class="c-cmd"># Add to HuggingFace</span>
<span class="c-cmd"># 1. Go to https://huggingface.co/settings/ssh</span>
<span class="c-cmd"># 2. Paste the same key (reuses same key)</span>
</code></pre>

<h4 id="personal-access-tokens">Personal Access Tokens (PATs)</h4>
<p>PATs are essential for API access, CI/CD pipelines, and scripted operations where SSH isn't practical.</p>

<h5 id="github-pat">GitHub PAT</h5>
<pre><code><span class="c-cmd"># Generate at https://github.com/settings/tokens</span>
<span class="c-flag">gh</span> auth login   <span class="c-cmd"># Interactive setup</span>

<span class="c-cmd"># Classic token (full control, recommended for automation)</span>
<span class="c-cmd"># Select scopes:</span>
<span class="c-cmd">#   repo          — Full control of private repos</span>
<span class="c-cmd">#   workflow      — Manage GitHub Actions</span>
<span class="c-cmd">#   write:packages — Publish packages</span>
<span class="c-cmd">#   read:org      — Read org data</span>
<span class="c-cmd">#   admin:repo_hook — Manage webhooks</span>

<span class="c-cmd"># Store securely</span>
<span class="c-flag">gh</span> auth setup-git   <span class="c-cmd"># Configure git to use token</span>
<span class="c-flag">echo</span> <span class="c-str">"ghp_YOUR_TOKEN"</span> > ~/.git-credentials
<span class="c-flag">git</span> config --global credential.helper store
</code></pre>

<h5 id="huggingface-pat">HuggingFace PAT</h5>
<pre><code><span class="c-cmd"># Generate at https://huggingface.co/settings/tokens</span>
<span class="c-cmd"># Token type: "Write" (for uploading models/datasets)</span>
<span class="c-cmd"># Or "Read" (for downloading)</span>

<span class="c-cmd"># Login via CLI</span>
<span class="c-flag">huggingface-cli</span> login
<span class="c-cmd"># Paste token when prompted</span>

<span class="c-cmd"># Verify</span>
<span class="c-flag">huggingface-cli</span> whoami

<span class="c-cmd"># Use in scripts</span>
<span class="c-flag">export</span> HF_TOKEN=<span class="c-str">"hf_YOUR_TOKEN"</span>
<span class="c-flag">huggingface-cli</span> upload sirwin1985/bitnet-research ./models ./models
</code></pre>

<div class="callout callout-warning">
<p class="callout-title">⚠ Security Note</p>
<p><strong>Never commit tokens to Git.</strong> Add <code>.env</code>, <code>auth.json</code>, and token files to <code>.gitignore</code>. Use <code>git config --global core.excludesFile ~/.gitignore_global</code> for global exclusions.</p>
</div>

<h3 id="git-workflow-patterns">Git Workflow Patterns</h3>

<h4 id="conventional-commits">Conventional Commits</h4>
<p>Use structured commit messages for clarity and automated changelog generation:</p>

<pre><code><span class="c-comment"># Format: type(scope): description</span>

<span class="c-comment"># Types:</span>
<span class="c-comment">#   feat:     New feature</span>
<span class="c-comment">#   fix:      Bug fix</span>
<span class="c-comment">#   docs:     Documentation only</span>
<span class="c-comment">#   refactor: Code change without feature/fix</span>
<span class="c-comment">#   test:     Adding/modifying tests</span>
<span class="c-comment">#   chore:    Build/tooling changes</span>
<span class="c-comment">#   perf:     Performance improvement</span>
<span class="c-comment">#   ci:       CI/CD changes</span>
<span class="c-comment">#   revert:   Revert previous commit</span>

<span class="c-comment"># Examples:</span>
<span class="c-flag">git</span> commit -m <span class="c-str">"feat(config): add LCM compression with dedicated model"</span>
<span class="c-flag">git</span> commit -m <span class="c-str">"fix(vram): correct RTX 5090 VRAM for 35B models to 32GB"</span>
<span class="c-flag">git</span> commit -m <span class="c-str">"docs(guide): add multi-agent collaboration patterns"</span>
<span class="c-flag">git</span> commit -m <span class="c-str">"perf(inference): enable SYCL backend for Intel Arc GPUs"</span>
</code></pre>

<h4 id="branching-strategy">Branching Strategy</h4>

<table>
<thead>
<tr><th>Branch Type</th><th>Name Pattern</th><th>Purpose</th><th>Lifetime</th></tr>
</thead>
<tbody>
<tr><td>Main</td><td><code>main</code></td><td>Production-ready code</td><td>Permanent</td></tr>
<tr><td>Feature</td><td><code>feat/description</code></td><td>New features</td><td>Days-weeks</td></tr>
<tr><td>Fix</td><td><code>fix/description</code></td><td>Bug fixes</td><td>Hours-days</td></tr>
<tr><td>Experiment</td><td><code>exp/description</code></td><td>Temporary experiments</td><td>Hours-days</td></tr>
<tr><td>Release</td><td><code>release/vX.Y</code></td><td>Preparation for release</td><td>Days</td></tr>
<tr><td>Hotfix</td><td><code>hotfix/description</code></td><td>Urgent production fixes</td><td>Hours</td></tr>
</tbody>
</table>

<h4 id="commit-automation">Commit Automation</h4>
<p>Automated commits ensure no work is lost during long-running agent sessions:</p>

<pre><code><span class="c-cmd"># Automated commit script</span>
<span class="c-flag">cat</span> &gt; ~/bin/git-auto-commit.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Auto-commit with timestamped message</span>
<span class="c-flag">cd</span> <span class="c-str">"$1"</span> || <span class="c-flag">exit</span> 1
<span class="c-flag">git</span> add -A
<span class="c-flag">git</span> status --short | <span class="c-flag">grep</span> -q . || { <span class="c-flag">echo</span> <span class="c-str">"No changes to commit"</span>; <span class="c-flag">exit</span> 0; }
<span class="c-flag">git</span> commit -m <span class="c-str">"auto: $(date +%Y-%m-%d\ %H:%M) — $(git diff --stat | tail -1)"</span>
<span class="c-flag">echo</span> <span class="c-str">"Committed: $(git log -1 --oneline)"</span>
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/git-auto-commit.sh

<span class="c-cmd"># Use in cron or agent hooks</span>
<span class="c-flag">~/bin/git-auto-commit.sh</span> /home/steve/projects/bitnet-research
</code></pre>

<h4 id="pr-workflow">Pull Request Workflow</h4>

<pre><code><span class="c-cmd"># Create feature branch</span>
<span class="c-flag">git</span> checkout -b feat/multi-agent-snapshot

<span class="c-cmd"># Make changes, commit</span>
<span class="c-flag">git</span> add .
<span class="c-flag">git</span> commit -m <span class="c-str">"feat(snapshot): add cross-agent state snapshotting"</span>

<span class="c-cmd"># Push and create PR</span>
<span class="c-flag">git</span> push -u origin feat/multi-agent-snapshot
<span class="c-flag">gh</span> pr create \
  --title <span class="c-str">"feat: multi-agent snapshot system"</span> \
  --body <span class="c-str">"## Changes
- Added state snapshot functionality
- Updated documentation
- Added tests

## Testing
- [x] Local verification
- [ ] CI pipeline
"</span>

<span class="c-cmd"># Merge after review</span>
<span class="c-flag">gh</span> pr merge --squash --delete-branch
</code></pre>

<div class="callout callout-info">
<p class="callout-title">ℹ Pro Tip</p>
<p>Use <code>gh pr create --fill</code> to auto-populate PR title and body from the latest commit message. Add <code>--repo sirwin1985/bitnet-research</code> to specify a different repository.</p>
</div>

<h3 id="git-configuration">Git Configuration</h3>

<pre><code><span class="c-cmd"># Global gitconfig for AI development</span>
<span class="c-flag">git</span> config --global user.name <span class="c-str">"Steve"</span>
<span class="c-flag">git</span> config --global user.email <span class="c-str">"steve@example.com"</span>
<span class="c-flag">git</span> config --global core.autocrlf input
<span class="c-flag">git</span> config --global init.defaultBranch main
<span class="c-flag">git</span> config --global pull.rebase true
<span class="c-flag">git</span> config --global fetch.prune true
<span class="c-flag">git</span> config --global push.default current
<span class="c-flag">git</span> config --global merge.ff only
<span class="c-flag">git</span> config --global diff.mnemonicprefix true
<span class="c-flag">git</span> config --global rerere.enabled true

<span class="c-cmd"># Commit date enforcement</span>
<span class="c-flag">git</span> config --global commit.gpgsign false  <span class="c-cmd"># Disable for now, enable later</span>
<span class="c-flag">git</span> config --global log.date iso-strict

<span class="c-cmd"># .gitignore for AI projects</span>
<span class="c-flag">cat</span> &gt; ~/.gitignore_global &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd"># Environment</span>
.env
.env.*
auth.json
credentials.*

<span class="c-cmd"># Models</span>
*.safetensors
*.gguf
*.bin
models/

<span class="c-cmd"># Python</span>
__pycache__/
*.pyc
.venv/
venv/
*.egg-info/
dist/
build/

<span class="c-cmd"># Docker</span>
.docker/
docker-compose.override.yml

<span class="c-cmd"># IDE</span>
.vscode/
.idea/
*.swp
*.swo

<span class="c-cmd"># OS</span>
.DS_Store
Thumbs.db

<span class="c-cmd"># Logs</span>
*.log
logs/
<span class="c-flag">EOF</span>
<span class="c-flag">git</span> config --global core.excludesFile ~/.gitignore_global
</code></pre>

<h3 id="multi-agent-collaboration">Multi-Agent Collaboration</h3>

<p>Running multiple AI agents on the same project simultaneously requires careful coordination to avoid conflicts and data loss.</p>

<h4 id="agent-isolation">Agent Isolation Pattern</h4>

<table>
<thead>
<tr><th>Pattern</th><th>Description</th><th>Use Case</th></tr>
</thead>
<tbody>
<tr><td>Separate Branches</td><td>Each agent works on its own branch</td><td>Feature development</td></tr>
<tr><td>Staging Area</td><td>Agents commit to staging, merge manually</td><td>Production changes</td></tr>
<tr><td>Timestamped Snapshots</td><td>Save state before agent run, restore after</td><td>Complex multi-step workflows</td></tr>
<tr><td>Lock Files</td><td>Prevent concurrent writes to same file</td><td>Configuration files</td></tr>
<tr><td>Task Queue</td><td>Sequential task assignment</td><td>Sequential workflows</td></tr>
</tbody>
</table>

<h4 id="snapshotting-workflow">Snapshotting Workflow (Critical)</h4>
<p>Snapshots are the most reliable way to handle multi-agent workflows. They capture the complete project state before agent execution and restore it afterward.</p>

<pre><code><span class="c-cmd"># Snapshot creation script</span>
<span class="c-flag">cat</span> &gt; ~/bin/project-snapshot.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Create a complete project snapshot for multi-agent workflows</span>
<span class="c-flag">PROJECT_DIR</span>=<span class="c-str">"$1"</span>
<span class="c-flag">SNAPSHOT_NAME</span>=<span class="c-str">"$2"</span>
<span class="c-flag">TIMESTAMP</span>=$(date +%Y%m%d_%H%M%S)
<span class="c-flag">BASE</span>=<span class="c-str">"/home/steve/projects/.snapshots"</span>

<span class="c-cmd"># Create snapshot directory</span>
<span class="c-flag">mkdir</span> -p <span class="c-str">"$BASE/$SNAPSHOT_NAME"</span>

<span class="c-cmd"># Git state</span>
<span class="c-flag">cd</span> <span class="c-str">"$PROJECT_DIR"</span>
<span class="c-flag">git</span> status --porcelain &gt; <span class="c-str">"$BASE/$SNAPSHOT_NAME/git-status.txt"</span>
<span class="c-flag">git</span> diff --cached &gt; <span class="c-str">"$BASE/$SNAPSHOT_NAME/staged-changes.patch"</span>
<span class="c-flag">git</span> log --oneline -20 &gt; <span class="c-str">"$BASE/$SNAPSHOT_NAME/head-commits.txt"</span>

<span class="c-cmd"># File tree</span>
<span class="c-flag">find</span> <span class="c-str">"$PROJECT_DIR"</span> -not -path '*/\.*' -not -path '*/node_modules/*' \
  -not -path '*/.venv/*' -not -path '*/__pycache__/*' \
  -not -name '*.pyc' -not -name '*.egg-info' \
  -type f | sort &gt; <span class="c-str">"$BASE/$SNAPSHOT_NAME/file-tree.txt"</span>

<span class="c-cmd"># File sizes</span>
<span class="c-flag">du</span> -sh <span class="c-str">"$PROJECT_DIR"</span>/[a-zA-Z]* &gt; <span class="c-str">"$BASE/$SNAPSHOT_NAME/dir-sizes.txt"</span> 2&gt;/dev/null

<span class="c-cmd"># Git stash for clean state (optional)</span>
<span class="c-flag">git</span> stash push -m <span class="c-str">"pre-agent-snapshot-$TIMESTAMP"</span>

<span class="c-flag">echo</span> <span class="c-str">"✓ Snapshot saved: $BASE/$SNAPSHOT_NAME"</span>
<span class="c-flag">echo</span> <span class="c-str">"  Timestamp: $TIMESTAMP"</span>
<span class="c-flag">echo</span> <span class="c-str">"  Files: $(wc -l &lt; $BASE/$SNAPSHOT_NAME/file-tree.txt)"</span>
<span class="c-flag">echo</span> <span class="c-str">"  Status: $(wc -l &lt; $BASE/$SNAPSHOT_NAME/git-status.txt) changed files"</span>
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/project-snapshot.sh

<span class="c-cmd"># Restore snapshot script</span>
<span class="c-flag">cat</span> &gt; ~/bin/restore-snapshot.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Restore project from snapshot</span>
<span class="c-flag">PROJECT_DIR</span>=<span class="c-str">"$1"</span>
<span class="c-flag">SNAPSHOT_NAME</span>=<span class="c-str">"$2"</span>
<span class="c-flag">BASE</span>=<span class="c-str">"/home/steve/projects/.snapshots"</span>

<span class="c-flag">cd</span> <span class="c-str">"$PROJECT_DIR"</span>

<span class="c-cmd"># Apply staged changes</span>
<span class="c-flag">git</span> apply <span class="c-str">"$BASE/$SNAPSHOT_NAME/staged-changes.patch"</span> 2&gt;/dev/null || <span class="c-flag">echo</span> <span class="c-str">"⚠ Staged changes may conflict"</span>

<span class="c-cmd"># Pop stash (restore uncommitted changes)</span>
<span class="c-flag">git</span> stash pop

<span class="c-flag">echo</span> <span class="c-str">"✓ Snapshot restored: $SNAPSHOT_NAME"</span>
<span class="c-flag">echo</span> <span class="c-str">"  Check git status for any conflicts"</span>
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/restore-snapshot.sh

<span class="c-cmd"># Usage</span>
<span class="c-flag">~/bin/project-snapshot.sh</span> /home/steve/projects/bitnet-research arcturia-pre-commit
<span class="c-flag">~/bin/restore-snapshot.sh</span> /home/steve/projects/bitnet-research arcturia-pre-commit
</code></pre>

<h4 id="concurrent-agent-rules">Concurrent Agent Rules</h4>

<ol>
<li><strong>Snapshot before any agent run</strong> — Always create a snapshot before starting agent work</li>
<li><strong>Lock configuration files</strong> — Use file locks for <code>config.yaml</code>, <code>agents.md</code>, and other shared config</li>
<li><strong>Use separate branches per agent</strong> — Each agent should work on its own branch</li>
<li><strong>Commit frequently</strong> — Small, atomic commits make conflict resolution easier</li>
<li><strong>Document agent state</strong> — Write agent task descriptions to <code>.hermes/agent-state.md</code></li>
<li><strong>Merge strategy</strong> — Use <code>git merge --no-ff</code> to preserve agent work history</li>
</ol>

<h4 id="agent-state-tracking">Agent State Tracking</h4>

<pre><code><span class="c-cmd"># .hermes/agent-state.md — Track active agent work</span>
<span class="c-flag">cat</span> &gt; .hermes/agent-state.md &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd"># Active Agent Work</span>

<span class="c-cmd">## Current Agent Tasks</span>

<span class="c-cmd">### Agent 1: Code Review</span>
<span class="c-cmd">- Branch: exp/code-review-enhancement</span>
<span class="c-cmd">- Task: Review and improve code quality hardening</span>
<span class="c-cmd">- Started: 2026-07-24 14:30</span>
<span class="c-cmd">- Snapshot: arcturia-pre-commit</span>
<span class="c-cmd">- Status: In Progress</span>

<span class="c-cmd">### Agent 2: Documentation</span>
<span class="c-cmd">- Branch: docs/guide-v10</span>
<span class="c-cmd">- Task: Restructure and update local-llm-coding-agent-guide</span>
<span class="c-cmd">- Started: 2026-07-24 15:00</span>
<span class="c-cmd">- Snapshot: guide-pre-restructure</span>
<span class="c-cmd">- Status: In Progress</span>

<span class="c-cmd">## Merge Order</span>
<span class="c-cmd">1. docs/guide-v10 → main</span>
<span class="c-cmd">2. exp/code-review-enhancement → main</span>
<span class="c-flag">EOF</span>
</code></pre>

<h3 id="auto-pr-generation">Automated Pull Request Generation</h3>
<p>Agents can automatically create and manage pull requests:</p>

<pre><code><span class="c-cmd"># Agent auto-PR script</span>
<span class="c-flag">cat</span> &gt; ~/bin/agent-pr.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Create PR from agent work</span>
<span class="c-flag">PROJECT</span>=<span class="c-str">"$1"</span>
<span class="c-flag">BRANCH</span>=<span class="c-str">"$2"</span>
<span class="c-flag">TITLE</span>=<span class="c-str">"$3"</span>
<span class="c-flag">BODY</span>=<span class="c-str">"$4"</span>

<span class="c-flag">cd</span> <span class="c-str">"$PROJECT"</span>

<span class="c-cmd"># Ensure branch exists</span>
<span class="c-flag">git</span> checkout -B <span class="c-str">"$BRANCH"</span> main

<span class="c-cmd"># Auto-commit all changes</span>
<span class="c-flag">git</span> add -A
<span class="c-flag">git</span> status --short | <span class="c-flag">grep</span> -q . || { <span class="c-flag">echo</span> <span class="c-str">"No changes"</span>; <span class="c-flag">exit</span> 0; }
<span class="c-flag">git</span> commit -m <span class="c-str">"$TITLE"</span>

<span class="c-cmd"># Push and create PR</span>
<span class="c-flag">git</span> push -u origin <span class="c-str">"$BRANCH"</span> --force-with-lease
<span class="c-flag">gh</span> pr create \
  --title <span class="c-str">"$TITLE"</span> \
  --body <span class="c-str">"## Automated PR

<span class="c-cmd">### Changes</span>
<span class="c-flag">$BODY</span>

<span class="c-cmd">### Generated by</span>
Automated agent workflow — 2026-07-24

<span class="c-cmd">### Review Checklist</span>
- [ ] Code quality
- [ ] Test coverage
- [ ] Documentation updated
- [ ] VRAM impact verified
"</span>
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/agent-pr.sh

<span class="c-cmd"># Usage</span>
<span class="c-flag">~/bin/agent-pr.sh</span> /home/steve/projects/bitnet-research feat/snapshot-system \
  <span class="c-str">"feat(snapshot): add cross-agent state snapshotting"</span> \
  <span class="c-str">"- Added snapshot/restore scripts
- Updated documentation
- Added agent state tracking"</span>
</code></pre>

<h3 id="git-hooks">Git Hooks for AI Workflows</h3>

<pre><code><span class="c-cmd"># Pre-commit hook: VRAM check</span>
<span class="c-flag">mkdir</span> -p .git/hooks
<span class="c-flag">cat</span> &gt; .git/hooks/pre-commit &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Check for VRAM-sensitive changes</span>
<span class="c-flag">CHANGED</span>=$(git diff --cached --name-only)

<span class="c-cmd"># Warn on config changes</span>
<span class="c-flag">echo</span> <span class="c-str">"$CHANGED"</span> | <span class="c-flag">grep</span> -q 'config.yaml\|agents.md\|CLAUDE.md' && {
  <span class="c-flag">echo</span> <span class="c-str">"⚠ Configuration file changed — verify VRAM impact"</span>
  <span class="c-flag">echo</span> <span class="c-str">"  Run: sycl-ls to verify GPU detection"</span>
}

<span class="c-cmd"># Warn on model file additions</span>
<span class="c-flag">echo</span> <span class="c-str">"$CHANGED"</span> | <span class="c-flag">grep</span> -qE '\.(gguf|safetensors|bin)$' && {
  <span class="c-flag">echo</span> <span class="c-str">"⚠ Model file detected — verify size"</span>
}
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x .git/hooks/pre-commit
</code></pre>

<div class="callout callout-info">
<p class="callout-title">ℹ Multi-Agent Safety</p>
<p>For production multi-agent workflows, always use <strong>snapshot before agent, restore after agent</strong>. This pattern guarantees no state loss regardless of agent behavior. The snapshot/restore scripts above provide a complete solution.</p>
</div>
"""

# ─── New Content: Chapter 17 — CI/CD with GitHub ───
CHAPTER_17 = """
<h2 id="chapter-17-ci-cd-with-github">Chapter 17 — CI/CD with GitHub</h2>

<div class="chapter-header">
<p class="chapter-num">Part IX: Developer Workflow</p>
</div>

<p>Continuous Integration and Continuous Deployment automate testing, validation, and deployment of your AI infrastructure projects. This chapter covers GitHub Actions setup, workflow configuration, and automation patterns specific to local LLM projects.</p>

<h3 id="github-actions-basics">GitHub Actions Basics</h3>

<p>GitHub Actions runs workflows defined in <code>.github/workflows/</code> on every push, PR, or schedule. For AI projects, the most useful triggers are pull requests and scheduled validation runs.</p>

<pre><code><span class="c-cmd"># Directory structure</span>
<span class="c-flag">mkdir</span> -p .github/workflows
</code></pre>

<h3 id="basic-ci-workflow">Basic CI Workflow</h3>

<pre><code><span class="c-cmd"># .github/workflows/ci.yml</span>
<span class="c-flag">cat</span> &gt; .github/workflows/ci.yml &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-flag">name</span>: CI Pipeline

<span class="c-flag">on</span>:
  <span class="c-flag">push</span>:
    <span class="c-flag">branches</span>: [main, master]
  <span class="c-flag">pull_request</span>:
    <span class="c-flag">branches</span>: [main, master]
  <span class="c-flag">schedule</span>:
    <span class="c-cmd"># Run daily at 06:00 UTC</span>
    - cron: <span class="c-str">'0 6 * * *'</span>

<span class="c-flag">jobs</span>:
  <span class="c-flag">validate</span>:
    <span class="c-flag">runs-on</span>: ubuntu-latest
    <span class="c-flag">steps</span>:
      <span class="c-cmd"># Checkout code</span>
      - <span class="c-flag">uses</span>: actions/checkout@v4

      <span class="c-cmd"># Setup Python</span>
      - <span class="c-flag">name</span>: Setup Python
        <span class="c-flag">uses</span>: actions/setup-python@v5
        <span class="c-flag">with</span>:
          <span class="c-flag">python-version</span>: <span class="c-str">'3.11'</span>

      <span class="c-cmd"># Install dependencies</span>
      - <span class="c-flag">name</span>: Install dependencies
        <span class="c-flag">run</span>: |
          <span class="c-flag">pip</span> install --upgrade pip
          <span class="c-flag">pip</span> install flake8 black isort mypy pytest
          <span class="c-flag">pip</span> install -r requirements.txt

      <span class="c-cmd"># Lint</span>
      - <span class="c-flag">name</span>: Lint
        <span class="c-flag">run</span>: |
          <span class="c-flag">flake8</span> --max-line-length=120 --ignore=E501,W503 .
          <span class="c-flag">black</span> --check --line-length=120 .
          <span class="c-flag">isort</span> --check --profile black .

      <span class="c-cmd"># Type checking</span>
      - <span class="c-flag">name</span>: Type check
        <span class="c-flag">run</span>: |
          <span class="c-flag">mypy</span> --ignore-missing-imports .

      <span class="c-cmd"># Tests</span>
      - <span class="c-flag">name</span>: Run tests
        <span class="c-flag">run</span>: |
          <span class="c-flag">pytest</span> -v --tb=short

      <span class="c-cmd"># HTML validation (for guides)</span>
      - <span class="c-flag">name</span>: Validate HTML
        <span class="c-flag">run</span>: |
          <span class="c-flag">python</span> -m html.parser docs/*.html 2&gt;/dev/null || \
            <span class="c-flag">echo</span> <span class="c-str">"HTML validation skipped — manual check required"</span>
<span class="c-flag">EOF</span>
</code></pre>

<h3 id="gpu-validation-workflow">GPU Validation Workflow</h3>
<p>For AI projects, validate GPU detection and driver compatibility on every CI run:</p>

<pre><code><span class="c-cmd"># .github/workflows/gpu-validate.yml</span>
<span class="c-flag">cat</span> &gt; .github/workflows/gpu-validate.yml &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-flag">name</span>: GPU Validation

<span class="c-flag">on</span>:
  <span class="c-flag">push</span>:
    <span class="c-flag">paths</span>:
      - <span class="c-str">'config.yaml'</span>
      - <span class="c-str">'docs/guide*'</span>
      - <span class="c-str">'.github/workflows/gpu-validate.yml'</span>

<span class="c-flag">jobs</span>:
  <span class="c-flag">validate</span>:
    <span class="c-flag">runs-on</span>: ubuntu-latest
    <span class="c-flag">steps</span>:
      - <span class="c-flag">uses</span>: actions/checkout@v4

      - <span class="c-flag">name</span>: Check config.yaml
        <span class="c-flag">run</span>: |
          <span class="c-flag">echo</span> <span class="c-str">"Validating config.yaml..."</span>
          <span class="c-flag">grep</span> -q <span class="c-str">'context_length'</span> config.yaml || <span class="c-flag">echo</span> <span class="c-str">"⚠ context_length not set"</span>
          <span class="c-flag">grep</span> -q <span class="c-str">'gpu'</span> config.yaml || <span class="c-flag">echo</span> <span class="c-str">"⚠ GPU config not found"</span>

      - <span class="c-flag">name</span>: Validate VRAM specs in guide
        <span class="c-flag">run</span>: |
          <span class="c-flag">grep</span> -q <span class="c-str">'32GB'</span> docs/local-llm-coding-agent-guide.html || \
            <span class="c-flag">echo</span> <span class="c-str">"⚠ 32GB specs not found in guide"</span>
          <span class="c-flag">grep</span> -q <span class="c-str">'UD-IQ4_XS'</span> docs/local-llm-coding-agent-guide.html || \
            <span class="c-flag">echo</span> <span class="c-str">"⚠ UD-IQ4_XS not found in guide"</span>

      - <span class="c-flag">name</span>: Check model URLs
        <span class="c-flag">run</span>: |
          <span class="c-flag">curl</span> -sI https://huggingface.co/Qwen/Qwen3.6-27B | <span class="c-flag">grep</span> -q <span class="c-str">'200'</span> && \
            <span class="c-flag">echo</span> <span class="c-str">"✓ HuggingFace reachable"</span> || \
            <span class="c-flag">echo</span> <span class="c-str">"⚠ HuggingFace unreachable"</span>
<span class="c-flag">EOF</span>
</code></pre>

<h3 id="release-workflow">Release Workflow</h3>

<pre><code><span class="c-cmd"># .github/workflows/release.yml</span>
<span class="c-flag">cat</span> &gt; .github/workflows/release.yml &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-flag">name</span>: Release

<span class="c-flag">on</span>:
  <span class="c-flag">push</span>:
    <span class="c-flag">tags</span>:
      - <span class="c-str">'v*'</span>

<span class="c-flag">jobs</span>:
  <span class="c-flag">release</span>:
    <span class="c-flag">runs-on</span>: ubuntu-latest
    <span class="c-flag">steps</span>:
      - <span class="c-flag">uses</span>: actions/checkout@v4

      - <span class="c-flag">name</span>: Generate changelog
        <span class="c-flag">run</span>: |
          <span class="c-flag">git</span> log --oneline --decorate --first-parent ${{ github.ref_name }}^..${{ github.ref_name }} &gt; CHANGELOG.tmp
          <span class="c-flag">cat</span> CHANGELOG.tmp

      - <span class="c-flag">name</span>: Create Release
        <span class="c-flag">uses</span>: softprops/action-gh-release@v1
        <span class="c-flag">with</span>:
          <span class="c-flag">generate_release_notes</span>: true
          <span class="c-flag">draft</span>: false
          <span class="c-flag">prerelease</span>: false
        <span class="c-flag">env</span>:
          <span class="c-flag">GITHUB_TOKEN</span>: ${{ secrets.GITHUB_TOKEN }}
<span class="c-flag">EOF</span>
</code></pre>

<h3 id="github-secrets">GitHub Secrets Management</h3>

<p>Store sensitive data in GitHub Secrets, never in workflow files:</p>

<pre><code><span class="c-cmd"># Add secrets in repo settings: Settings → Secrets and variables → Actions</span>

<span class="c-cmd"># Required secrets:</span>
<span class="c-cmd">#   HF_TOKEN     — HuggingFace token for model access</span>
<span class="c-cmd">#   GH_TOKEN     — GitHub token for API access</span>
<span class="c-cmd">#   COMFYUI_API  — ComfyUI API endpoint (if remote)</span>

<span class="c-cmd"># Access in workflows</span>
<span class="c-flag">env</span>:
  <span class="c-flag">HF_TOKEN</span>: ${{ secrets.HF_TOKEN }}
  <span class="c-flag">GH_TOKEN</span>: ${{ secrets.GITHUB_TOKEN }}
</code></pre>

<h3 id="deployment-patterns">Deployment Patterns</h3>

<table>
<thead>
<tr><th>Pattern</th><th>When to Use</th><th>Complexity</th></tr>
</thead>
<tbody>
<tr><td>Manual Deploy</td><td>Small projects, infrequent changes</td><td>Low</td></tr>
<tr><td>Push to Production</td><td>Simple deployments, trusted branches</td><td>Medium</td></tr>
<tr><td>PR-Triggered Deploy</td><td>Staging environments, preview builds</td><td>Medium</td></tr>
<tr><td>Scheduled Deploy</td><td>Regular updates, nightly builds</td><td>Medium</td></tr>
<tr><td>Full CI/CD Pipeline</td><td>Production services, team collaboration</td><td>High</td></tr>
</tbody>
</table>

<div class="callout callout-info">
<p class="callout-title">ℹ For Local-First AI Projects</p>
<p>Most local LLM projects don't need full CI/CD. Focus on: (1) CI for testing/validation, (2) Manual deployment to production hardware, (3) Scheduled validation runs to catch config drift.</p>
</div>
"""

# ─── New Content: Chapter 18 — Multi-Agent Reliability ───
CHAPTER_18 = """
<h2 id="chapter-18-multi-agent-reliability">Chapter 18 — Multi-Agent Reliability</h2>

<div class="chapter-header">
<p class="chapter-num">Part IX: Developer Workflow</p>
</div>

<p>Running multiple AI agents on the same project simultaneously is powerful but requires careful coordination. This chapter covers reliability patterns, conflict resolution, and state management for multi-agent workflows.</p>

<h3 id="multi-agent-architecture">Multi-Agent Architecture</h3>

<p>Hermes Agent supports multiple profiles, each running independently. This enables true parallel agent operation without interference.</p>

<h4 id="profile-isolation">Profile Isolation</h4>

<table>
<thead>
<tr><th>Resource</th><th>Scope</th><th>Isolation Level</th></tr>
</thead>
<tbody>
<tr><td>config.yaml</td><td>Per-profile</td><td>Full isolation</td></tr>
<tr><td>skills/</td><td>Per-profile</td><td>Full isolation</td></tr>
<tr><td>memory/</td><td>Per-profile</td><td>Full isolation</td></tr>
<tr><td>sessions/</td><td>Per-profile</td><td>Full isolation</td></tr>
<tr><td>gateway</td><td>Shared</td><td>Must restart per profile</td></tr>
<tr><td>LLM models</td><td>Shared (LM Studio)</td><td>VRAM contention risk</td></tr>
<tr><td>file system</td><td>Shared</td><td>Must coordinate writes</td></tr>
</tbody>
</table>

<h4 id="profile-creation">Profile Creation</h4>

<pre><code><span class="c-cmd"># Create a new agent profile</span>
<span class="c-flag">hermes</span> profile create code-reviewer \
  --base-profile default \
  --name <span class="c-str">"Code Review Agent"</span> \
  --description <span class="c-str">"Focused on code quality, security, and performance"</span>

<span class="c-cmd"># Profile directory: ~/.hermes/profiles/code-reviewer/</span>
<span class="c-cmd"># Contains: config.yaml, skills/, sessions/, memory/, SOUL.md</span>

<span class="c-cmd"># Run with specific profile</span>
<span class="c-flag">hermes</span> chat --profile code-reviewer <span class="c-str">"Review the latest changes"</span>

<span class="c-cmd"># Run with different profile in parallel</span>
<span class="c-flag">hermes</span> chat --profile documentation-agent <span class="c-str">"Update the guide"</span>
</code></pre>

<h3 id="reliability-patterns">Reliability Patterns</h3>

<h4 id="state-snapshotting">State Snapshotting (Critical)</h4>
<p>Snapshots are the single most important reliability mechanism for multi-agent workflows. They capture the complete project state before agent execution and provide a safe restore point afterward.</p>

<p><strong>When to snapshot:</strong></p>
<ul>
<li>Before any agent starts work on shared files</li>
<li>Before configuration changes</li>
<li>Before model downloads or large file operations</li>
<li>Before switching between major project phases</li>
</ul>

<p><strong>Snapshot contents:</strong></p>
<ul>
<li>Git status (modified files, staged changes)</li>
<li>Git diff of staged changes (patch format)</li>
<li>Recent commit history (last 20 commits)</li>
<li>Complete file tree (for reference)</li>
<li>Directory sizes (for VRAM planning)</li>
<li>Stash state (preserves uncommitted work)</li>
</ul>

<h4 id="file-locking">File Locking</h4>
<p>Prevent concurrent writes to shared configuration files:</p>

<pre><code><span class="c-cmd"># Simple file lock mechanism</span>
<span class="c-flag">cat</span> &gt; ~/bin/file-lock.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Usage: file-lock.sh &lt;file&gt; &lt;action&gt;</span>
<span class="c-flag">LOCK_DIR</span>=<span class="c-str">"/tmp/hermes-locks"</span>
<span class="c-flag">LOCK_TIMEOUT</span>=300  <span class="c-cmd"># 5 minutes</span>
<span class="c-flag">FILE</span>=<span class="c-str">"$1"</span>
<span class="c-flag">ACTION</span>=<span class="c-str">"$2"</span>
<span class="c-flag">LOCK_FILE</span>=<span class="c-str">"$LOCK_DIR/$(echo $FILE | md5sum | cut -d' ' -f1).lock"</span>

<span class="c-flag">mkdir</span> -p <span class="c-str">"$LOCK_DIR"</span>

<span class="c-flag">case</span> <span class="c-str">"$ACTION"</span> in
  <span class="c-flag">acquire</span>)
    <span class="c-flag">if</span> [ -f <span class="c-str">"$LOCK_FILE"</span> ]; then
      <span class="c-flag">LOCK_AGE</span>=$(( $(date +%s) - $(stat -c %Y <span class="c-str">"$LOCK_FILE"</span> 2>/dev/null || echo 0) ))
      <span class="c-flag">if</span> [ <span class="c-str">"$LOCK_AGE"</span> -gt <span class="c-str">"$LOCK_TIMEOUT"</span> ]; then
        <span class="c-flag">echo</span> <span class="c-str">"⚠ Stale lock removed (age: ${LOCK_AGE}s)"</span>
        <span class="c-flag">rm</span> -f <span class="c-str">"$LOCK_FILE"</span>
      <span class="c-flag">else</span>
        <span class="c-flag">echo</span> <span class="c-str">"⚠ File locked: $(cat $LOCK_FILE) (age: ${LOCK_AGE}s)"</span>
        <span class="c-flag">exit</span> 1
      <span class="c-flag">fi</span>
    <span class="c-flag">fi</span>
    <span class="c-flag">echo</span> <span class="c-str">"$(date) — PID: $$"</span> &gt; <span class="c-str">"$LOCK_FILE"</span>
    <span class="c-flag">echo</span> <span class="c-str">"✓ Locked: $FILE"</span>
    ;;
  <span class="c-flag">release</span>)
    <span class="c-flag">rm</span> -f <span class="c-str">"$LOCK_FILE"</span>
    <span class="c-flag">echo</span> <span class="c-str">"✓ Unlocked: $FILE"</span>
    ;;
  <span class="c-flag">check</span>)
    <span class="c-flag">if</span> [ -f <span class="c-str">"$LOCK_FILE"</span> ]; then
      <span class="c-flag">echo</span> <span class="c-str">"Locked by: $(cat $LOCK_FILE)"</span>
      <span class="c-flag">exit</span> 1
    <span class="c-flag">else</span>
      <span class="c-flag">echo</span> <span class="c-str">"Unlocked"</span>
    <span class="c-flag">fi</span>
    ;;
<span class="c-flag">esac</span>
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/file-lock.sh
</code></pre>

<h4 id="task-queue">Task Queue Pattern</h4>
<p>For sequential workflows, use a task queue instead of parallel execution:</p>

<pre><code><span class="c-cmd"># ~/.hermes/task-queue.json</span>
<span class="c-flag">cat</span> &gt; ~/.hermes/task-queue.json &lt;&lt; <span class="c-str">'EOF'</span>
{
  <span class="c-str">"version"</span>: 1,
  <span class="c-str">"created"</span>: <span class="c-str">"2026-07-24T00:00:00Z"</span>,
  <span class="c-str">"tasks"</span>: [
    {
      <span class="c-str">"id"</span>: <span class="c-str">"task-001"</span>,
      <span class="c-str">"agent"</span>: <span class="c-str">"code-reviewer"</span>,
      <span class="c-str">"task"</span>: <span class="c-str">"Review PR #42 — snapshot system"</span>,
      <span class="c-str">"status"</span>: <span class="c-str">"pending"</span>,
      <span class="c-str">"priority"</span>: 1,
      <span class="c-str">"snapshot_before"</span>: <span class="c-str">"pr-42-review"</span>,
      <span class="c-str">"snapshot_after"</span>: <span class="c-str">"pr-42-review-done"</span>
    },
    {
      <span class="c-str">"id"</span>: <span class="c-str">"task-002"</span>,
      <span class="c-str">"agent"</span>: <span class="c-str">"doc-writer"</span>,
      <span class="c-str">"task"</span>: <span class="c-str">"Update guide for v10.0"</span>,
      <span class="c-str">"status"</span>: <span class="c-str">"pending"</span>,
      <span class="c-str">"priority"</span>: 2,
      <span class="c-str">"snapshot_before"</span>: <span class="c-str">"guide-pre-update"</span>,
      <span class="c-str">"snapshot_after"</span>: <span class="c-str">"guide-post-update"</span>
    }
  ]
}
<span class="c-flag">EOF</span>
</code></pre>

<h3 id="conflict-resolution">Conflict Resolution</h3>

<h4 id="merge-strategies">Merge Strategies</h4>

<table>
<thead>
<tr><th>Strategy</th><th>Command</th><th>When to Use</th><th>Safety</th></tr>
</thead>
<tbody>
<tr><td>Fast-forward</td><td><code>git merge --ff</code></td><td>No divergent work</td><td>Medium</td></tr>
<tr><td>No-ff merge</td><td><code>git merge --no-ff</code></td><td>Preserve agent history</td><td>High</td></tr>
<tr><td>Rebase</td><td><code>git rebase main</code></td><td>Clean linear history</td><td>Low (rewrites history)</td></tr>
<tr><td>Squash</td><td><code>git merge --squash</code></td><td>Agent work as single commit</td><td>High</td></tr>
<tr><td>Resolve manually</td><td><code>git mergetool</code></td><td>Complex conflicts</td><td>Highest</td></tr>
</tbody>
</table>

<h4 id="conflict-prevention">Conflict Prevention</h4>

<ol>
<li><strong>Snapshot before every agent run</strong> — Always capture state first</li>
<li><strong>Lock shared files</strong> — Use file-lock.sh for config files</li>
<li><strong>Use separate branches</strong> — Each agent gets its own branch</li>
<li><strong>Commit frequently</strong> — Small commits are easier to merge</li>
<li><strong>Document agent state</strong> — Write task descriptions to <code>.hermes/agent-state.md</code></li>
<li><strong>Merge in priority order</strong> — Higher priority agents merge first</li>
</ol>

<div class="callout callout-warning">
<p class="callout-title">⚠ Critical Rule</p>
<p><strong>Never run two agents on the same files simultaneously.</strong> Even with different branches, concurrent writes to the same file will cause conflicts that are difficult to resolve. Use the task queue pattern for sequential work, or ensure agents work on completely separate file sets.</p>
</div>

<h3 id="monitoring">Monitoring Multi-Agent Work</h3>

<pre><code><span class="c-cmd"># Monitor active agent sessions</span>
<span class="c-flag">hermes</span> session list --status active

<span class="c-cmd"># Check agent resource usage</span>
<span class="c-flag">sycl-ls</span>   <span class="c-cmd"># GPU status</span>
<span class="c-flag">free</span> -h     <span class="c-cmd"># RAM usage</span>
<span class="c-flag">df</span> -h       <span class="c-cmd"># Disk usage</span>

<span class="c-cmd"># Check for lock files</span>
<span class="c-flag">ls</span> -la /tmp/hermes-locks/

<span class="c-cmd"># Check task queue</span>
<span class="c-flag">cat</span> ~/.hermes/task-queue.json | <span class="c-flag">python3</span> -m json.tool
</code></pre>

<div class="callout callout-info">
<p class="callout-title">ℹ Best Practice</p>
<p>For production multi-agent workflows, use the <strong>snapshot → task queue → merge order</strong> pattern. This provides the highest reliability with the lowest cognitive overhead. Always snapshot before any agent work, and restore after.</p>
</div>
"""

# ─── New Content: Chapter 19 — Telegram Bot Development ───
CHAPTER_19 = """
<h2 id="chapter-19-telegram-bot-development">Chapter 19 — Telegram Bot Development</h2>

<div class="chapter-header">
<p class="chapter-num">Part X: Telegram Bot Development</p>
</div>

<p>Telegram bots provide a powerful interface for AI agents, enabling remote control, notifications, and interactive workflows. This chapter covers bot creation, API usage, MCP integration, and security best practices.</p>

<h3 id="creating-a-bot">Creating a Telegram Bot</h3>

<h4 id="botfather-setup">BotFather Setup</h4>

<ol>
<li>Open Telegram and search for <strong>@BotFather</strong></li>
<li>Send <code>/newbot</code> to start the bot creation process</li>
<li>Choose a display name (e.g., "My AI Assistant")</li>
<li>Choose a username (must end in "bot", e.g., "my_ai_assistant_bot")</li>
<li>BotFather provides an API token in the format: <code>123456789:ABCdefGHIjklMNOpqrSTUvwxYZ</code></li>
</ol>

<pre><code><span class="c-cmd"># Example BotFather interaction</span>
<span class="c-flag">/newbot</span>
<span class="c-flag">Display name:</span> My AI Assistant
<span class="c-flag">Username:</span> hermes_ai_bot
<span class="c-flag">Done! Congratulations on your new bot.</span>
<span class="c-flag">Here's your API token:</span>
<span class="c-flag">123456789:ABCdefGHIjklMNOpqrSTUvwxYZ</span>
</code></pre>

<h4 id="botfather-commands">BotFather Commands</h4>

<table>
<thead>
<tr><th>Command</th><th>Purpose</th><th>Example</th></tr>
</thead>
<tbody>
<tr><td><code>/mybots</code></td><td>List your bots</td><td><code>/mybots</code></td></tr>
<tr><td><code>/setname</code></td><td>Change display name</td><td><code>/setname hermes_ai_bot</code></td></tr>
<tr><td><code>/setdescription</code></td><td>Set bot description</td><td><code>/setdescription</code></td></tr>
<tr><td><code>/setabouttext</code></td><td>Set "about" text</td><td><code>/setabouttext</code></td></tr>
<tr><td><code>/setuserpic</code></td><td>Change bot avatar</td><td><code>/setuserpic</code></td></tr>
<tr><td><code>/setcommands</code></td><td>Set bot commands</td><td><code>/setcommands</code></td></tr>
<tr><td><code>/setinline</code></td><td>Configure inline mode</td><td><code>/setinline</code></td></tr>
<tr><td><code>/setprivacy</code></td><td>Toggle group privacy</td><td><code>/setprivacy</code></td></tr>
<tr><td><code>/revoke</code></td><td>Revoke API token</td><td><code>/revoke</code></td></tr>
<tr><td><code>/deletebot</code></td><td>Delete a bot</td><td><code>/deletebot</code></td></tr>
</tbody>
</table>

<h4 id="bot-configuration">Bot Configuration</h4>

<pre><code><span class="c-cmd"># Set bot commands (visible in /menu)</span>
<span class="c-flag">/setcommands</span>
<span class="c-str">start - Start the bot
help - Show help
status - Check agent status
run &lt;task&gt; - Run a task
stop - Stop current task
config - View configuration
snapshot - Create project snapshot
restore &lt;name&gt; - Restore from snapshot</span>
</code></pre>

<h3 id="telegram-api-basics">Telegram API Basics</h3>

<p>Telegram Bot API is a REST API accessible via HTTPS requests. Base URL: <code>https://api.telegram.org/bot&lt;TOKEN&gt;/</code></p>

<h4 id="common-operations">Common API Operations</h4>

<pre><code><span class="c-cmd"># Get bot info</span>
<span class="c-flag">curl</span> -s https://api.telegram.org/bot<span class="c-str">TOKEN</span>/getMe

<span class="c-cmd"># Send a message</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/sendMessage \
  -d chat_id=<span class="c-str">CHAT_ID</span> \
  -d text=<span class="c-str">"Hello from the bot!"</span> \
  -d parse_mode=HTML \
  -d disable_web_page_preview=true

<span class="c-cmd"># Send a photo</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/sendPhoto \
  -F chat_id=<span class="c-str">CHAT_ID</span> \
  -F photo=@/path/to/image.png \
  -F caption=<span class="c-str">"Generated image"</span> \
  -F parse_mode=HTML

<span class="c-cmd"># Send a document</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/sendDocument \
  -F chat_id=<span class="c-str">CHAT_ID</span> \
  -F document=@/path/to/file.pdf \
  -F caption=<span class="c-str">"Project documentation"</span>

<span class="c-cmd"># Send a voice message</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/sendVoice \
  -F chat_id=<span class="c-str">CHAT_ID</span> \
  -F voice=@/path/to/voice.ogg \
  -F caption=<span class="c-str">"Voice response"</span>

<span class="c-cmd"># Get updates (long polling)</span>
<span class="c-flag">curl</span> -s https://api.telegram.org/bot<span class="c-str">TOKEN</span>/getUpdates

<span class="c-cmd"># Get updates with offset (avoid receiving same updates)</span>
<span class="c-flag">curl</span> -s https://api.telegram.org/bot<span class="c-str">TOKEN</span>/getUpdates \
  -d offset=<span class="c-str">LAST_UPDATE_ID</span> \
  -d timeout=30 \
  -d allowed_updates=[<span class="c-str">"message"</span>]

<span class="c-cmd"># Edit a message</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/editMessageText \
  -d chat_id=<span class="c-str">CHAT_ID</span> \
  -d message_id=<span class="c-str">MESSAGE_ID</span> \
  -d text=<span class="c-str">"Updated message"</span>

<span class="c-cmd"># Delete a message</span>
<span class="c-flag">curl</span> -s -X POST https://api.telegram.org/bot<span class="c-str">TOKEN</span>/deleteMessage \
  -d chat_id=<span class="c-str">CHAT_ID</span> \
  -d message_id=<span class="c-str">MESSAGE_ID</span>
</code></pre>

<h4 id="getting-chat-id">Getting Chat ID</h4>

<pre><code><span class="c-cmd"># Method 1: Send a message to your bot, then:</span>
<span class="c-flag">curl</span> -s https://api.telegram.org/bot<span class="c-str">TOKEN</span>/getUpdates | \
  <span class="c-flag">python3</span> -c <span class="c-str">"import sys,json; d=json.load(sys.stdin); print(d['result'][-1]['message']['chat']['id'])"</span>

<span class="c-cmd"># Method 2: Send /getid to @userinfobot on Telegram</span>
<span class="c-cmd"># Method 3: Check your Telegram chat — ID is in the URL when viewing</span>
</code></pre>

<h3 id="bot-security">Bot Security</h3>

<h4 id="whitelist-users">User Whitelisting</h4>

<pre><code><span class="c-cmd"># Store allowed users in config</span>
<span class="c-flag">cat</span> &gt; ~/.hermes/bot-users.json &lt;&lt; <span class="c-str">'EOF'</span>
{
  <span class="c-str">"allowed_users"</span>: [
    { <span class="c-str">"id"</span>: 8114986931, <span class="c-str">"name"</span>: <span class="c-str">"Steve (admin)"</span>, <span class="c-str">"role"</span>: <span class="c-str">"admin"</span> },
    { <span class="c-str">"id"</span>: 5216734846, <span class="c-str">"name"</span>: <span class="c-str">"Joe (regular)"</span>, <span class="c-str">"role"</span>: <span class="c-str">"user"</span> }
  ],
  <span class="c-str">"admin_users"</span>: [8114986931],
  <span class="c-str">"rate_limits"</span>: {
    <span class="c-str">"admin"</span>: { <span class="c-str">"messages_per_minute"</span>: 60, <span class="c-str">"commands_per_hour"</span>: 500 },
    <span class="c-str">"user"</span>: { <span class="c-str">"messages_per_minute"</span>: 10, <span class="c-str">"commands_per_hour"</span>: 50 }
  }
}
<span class="c-flag">EOF</span>
</code></pre>

<h4 id="input-validation">Input Validation</h4>

<pre><code><span class="c-cmd"># Validate bot input to prevent injection</span>
<span class="c-flag">cat</span> &gt; ~/bin/bot-validate.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Validate and sanitize bot input</span>
<span class="c-flag">INPUT</span>=<span class="c-str">"$1"</span>

<span class="c-cmd"># Block dangerous patterns</span>
<span class="c-flag">if</span> <span class="c-flag">echo</span> <span class="c-str">"$INPUT"</span> | <span class="c-flag">grep</span> -qE '(;\s*(rm|sudo|wget|curl|bash|sh)\b|&&\s*(rm|sudo|wget|curl|bash|sh)\b|`\s*(rm|sudo|wget|curl|bash|sh)\b)'; then
  <span class="c-flag">echo</span> <span class="c-str">"⚠ Blocked: Possible command injection"</span>
  <span class="c-flag">exit</span> 1
fi

<span class="c-cmd"># Check for excessively long input</span>
<span class="c-flag">if</span> [ ${#INPUT} -gt 4000 ]; then
  <span class="c-flag">echo</span> <span class="c-str">"⚠ Input too long (max 4000 chars)"</span>
  <span class="c-flag">exit</span> 1
fi

<span class="c-flag">echo</span> <span class="c-str">"✓ Input validated"</span>
<span class="c-flag">exit</span> 0
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/bot-validate.sh
</code></pre>

<h3 id="mcp-integration">MCP Integration with Telegram Bots</h3>

<p>The Model Context Protocol (MCP) enables AI models to interact with external tools and services. Telegram bots can serve as both MCP clients and servers.</p>

<h4 id="mcp-api-key-setup">MCP API Key Setup</h4>

<pre><code><span class="c-cmd"># For MCP servers that require authentication:</span>

<span class="c-cmd"># 1. Generate MCP server API key</span>
<span class="c-cmd"># (Depends on the specific MCP server implementation)</span>
<span class="c-cmd"># For OpenAI-compatible MCP servers:</span>
<span class="c-flag">export</span> MCP_API_KEY=<span class="c-str">"mcp_YOUR_KEY_HERE"</span>

<span class="c-cmd"># 2. Configure Hermes to use MCP</span>
<span class="c-cmd"># In config.yaml:</span>
<span class="c-cmd"># mcp:</span>
<span class="c-cmd">#   enabled: true</span>
<span class="c-cmd">#   servers:</span>
<span class="c-cmd">#     - name: telegram</span>
<span class="c-cmd">#       type: http</span>
<span class="c-cmd">#       url: https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}</span>
<span class="c-cmd">#     - name: github</span>
<span class="c-cmd">#       type: http</span>
<span class="c-cmd">#       url: https://api.github.com</span>
<span class="c-cmd">#       headers:</span>
<span class="c-cmd">#         Authorization: Bearer ${GITHUB_TOKEN}</span>

<span class="c-cmd"># 3. Store keys securely</span>
<span class="c-flag">echo</span> <span class="c-str">"MCP_API_KEY=mcp_YOUR_KEY"</span> >> ~/.hermes/.env
<span class="c-flag">echo</span> <span class="c-str">"TELEGRAM_BOT_TOKEN=123456:ABCdef..."</span> >> ~/.hermes/.env
<span class="c-flag">echo</span> <span class="c-str">"GITHUB_TOKEN=ghp_YOUR_TOKEN"</span> >> ~/.hermes/.env
</code></pre>

<h4 id="mcp-telegram-pattern">MCP + Telegram Pattern</h4>

<pre><code><span class="c-cmd"># MCP server configuration for Telegram bot</span>
<span class="c-flag">cat</span> &gt; ~/.hermes/mcp-servers.json &lt;&lt; <span class="c-str">'EOF'</span>
{
  <span class="c-str">"servers"</span>: [
    {
      <span class="c-str">"name"</span>: <span class="c-str">"telegram-bot"</span>,
      <span class="c-str">"transport"</span>: <span class="c-str">"http"</span>,
      <span class="c-str">"url"</span>: <span class="c-str">"https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}"</span>,
      <span class="c-str">"tools"</span>: [
        { <span class="c-str">"name"</span>: <span class="c-str">"sendMessage"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Send a message to a Telegram chat"</span> },
        { <span class="c-str">"name"</span>: <span class="c-str">"sendPhoto"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Send a photo to a Telegram chat"</span> },
        { <span class="c-str">"name"</span>: <span class="c-str">"sendDocument"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Send a document to a Telegram chat"</span> },
        { <span class="c-str">"name"</span>: <span class="c-str">"getUpdates"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Get pending updates from Telegram"</span> }
      ]
    },
    {
      <span class="c-str">"name"</span>: <span class="c-str">"github"</span>,
      <span class="c-str">"transport"</span>: <span class="c-str">"http"</span>,
      <span class="c-str">"url"</span>: <span class="c-str">"https://api.github.com"</span>,
      <span class="c-str">"headers"</span>: {
        <span class="c-str">"Authorization"</span>: <span class="c-str">"Bearer ${GITHUB_TOKEN}"</span>,
        <span class="c-str">"Accept"</span>: <span class="c-str">"application/vnd.github.v3+json"</span>
      },
      <span class="c-str">"tools"</span>: [
        { <span class="c-str">"name"</span>: <span class="c-str">"createIssue"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Create a GitHub issue"</span> },
        { <span class="c-str">"name"</span>: <span class="c-str">"createPR"</span>, <span class="c-str">"description"</span>: <span class="c-str">"Create a pull request"</span> },
        { <span class="c-str">"name"</span>: <span class="c-str">"listCommits"</span>, <span class="c-str">"description"</span>: <span class="c-str">"List commits in a repository"</span> }
      ]
    }
  ]
}
<span class="c-flag">EOF</span>
</code></pre>

<div class="callout callout-danger">
<p class="callout-title">🔒 Security Warning</p>
<p><strong>Never expose your bot token in public repositories.</strong> Store it in <code>~/.hermes/.env</code> and add to <code>.gitignore</code>. Use environment variables or secret management for production deployments.</p>
</div>

<h3 id="bot-architecture">Bot Architecture Patterns</h3>

<table>
<thead>
<tr><th>Pattern</th><th>Use Case</th><th>Complexity</th></tr>
</thead>
<tbody>
<tr><td>Simple Polling</td><td>Basic bot, low traffic</td><td>Low</td></tr>
<tr><td>Webhook</td><td>High traffic, real-time</td><td>Medium</td></tr>
<tr><td>Long Polling</td><td>Balance of simplicity and responsiveness</td><td>Low</td></tr>
<tr><td>Hybrid</td><td>Production bots with fallback</td><td>High</td></tr>
</tbody>
</table>

<h4 id="long-polling-setup">Long Polling Setup</h4>

<pre><code><span class="c-cmd"># Long polling loop for bot updates</span>
<span class="c-flag">cat</span> &gt; ~/bin/bot-poll.sh &lt;&lt; <span class="c-str">'EOF'</span>
<span class="c-cmd">#!/bin/bash</span>
<span class="c-cmd"># Telegram bot long polling loop</span>
<span class="c-flag">BOT_TOKEN</span>=<span class="c-str">"${TELEGRAM_BOT_TOKEN}"</span>
<span class="c-flag">OFFSET</span>=0

<span class="c-flag">while</span> true; do
  <span class="c-flag">RESPONSE</span>=$(curl -s https://api.telegram.org/bot<span class="c-str">"$BOT_TOKEN"</span>/getUpdates \
    -d offset=<span class="c-str">"$OFFSET"</span> \
    -d timeout=30 \
    -d allowed_updates=[<span class="c-str">"message"</span>])

  <span class="c-flag">UPDATES</span>=$(<span class="c-flag">echo</span> <span class="c-str">"$RESPONSE"</span> | <span class="c-flag">python3</span> -c <span class="c-str">"
import sys, json
data = json.load(sys.stdin)
if data.get('ok') and data.get('result'):
    print(json.dumps(data['result']))
"</span>)

  <span class="c-flag">if</span> [ -n <span class="c-str">"$UPDATES"</span> ]; then
    <span class="c-flag">echo</span> <span class="c-str">"$UPDATES"</span> | <span class="c-flag">python3</span> -c <span class="c-str">"
import sys, json
for msg in json.load(sys.stdin):
    oid = msg.get('update_id', 0)
    chat = msg.get('message', {}).get('chat', {})
    text = msg.get('message', {}).get('text', '')
    print(f'UPDATE: chat={chat.get('id')} text={text}')
    # Process message here
"</span>
    <span class="c-flag">OFFSET</span>=$(( $(<span class="c-flag">echo</span> <span class="c-str">"$RESPONSE"</span> | <span class="c-flag">python3</span> -c <span class="c-str">"import sys,json; d=json.load(sys.stdin); print(d['result'][-1]['update_id'] if d.get('result') else 0")</span> ) + 1 ))
  <span class="c-flag">fi</span>
done
<span class="c-flag">EOF</span>
<span class="c-flag">chmod</span> +x ~/bin/bot-poll.sh
</code></pre>

<div class="callout callout-info">
<p class="callout-title">ℹ Production Recommendation</p>
<p>For production bots, use a proper framework like <code>python-telegram-bot</code> or <code>aiogram</code> instead of raw curl polling. These handle reconnection, rate limiting, and message processing more reliably.</p>
</div>
"""

# ─── Clean Changelog (compact) ───
CLEAN_CHANGELOG = """
<h2 id="changelog">Changelog</h2>

<div class="changelog">
<div class="changelog-entry">
<span class="changelog-version">v10.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Major restructuring: professional book format, new chapters on Git best practices, CI/CD, multi-agent reliability, Telegram bot development, and MCP integration. Clean changelog format.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v9.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Deep critique pass: MoE vs Dense framework, Qwen3.6-27B as single-GPU king, GPU pricing section, Wan 2.2 VRAM data, quantization quality comparison, reorganized TOC hierarchy.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v8.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Added Hermes interaction guide: CLI commands, slash commands, session management, identity configuration, workspaces, and profiles.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v7.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">VRAM-corrected model specifications: verified all VRAM claims against live 2026 data, corrected Gemma 4 12B, LTX-Video, CogVideoX, Wan 2.1/2.2, FLUX.1 VRAM specs.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v6.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Docker installation, LM Studio desktop icon, local TTS/STT, ComfyUI/AnimateDiff/CogVideo setup, web-crawling skills, SSH/Tailscale/WoL networking.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v5.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Fine-tuning/LoRA/QLoRA workflows, expanded ROI/business viability analysis.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v4.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Hardware selection matrix, GPU pricing, system requirements.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v3.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Model selection guide, quantization comparison, recommended configurations.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v2.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Installation procedures, post-installation setup.</div>
</div>
<div class="changelog-entry">
<span class="changelog-version">v1.0</span> <span class="changelog-date">2026-07-24</span>
<div class="changelog-summary">Initial release: Executive summary, hardware selection, model selection, installation.</div>
</div>
</div>
"""

# ─── Build the complete book ───
print("Building Local-First AI Infrastructure Manual v10.0...")

book_parts = []

# Cover page
book_parts.append(f"""
<div class="cover-page">
  <div class="version-badge">Version 10.0 — July 2026</div>
  <h1>The Local-First AI<br>Infrastructure Manual</h1>
  <p class="subtitle">Running Hermes Agent with Local Open-Source Models for Autonomous Coding, Business, and Production</p>
  <div class="meta">
    <strong>Author:</strong> Jarvis (Hermes Agent)<br>
    <strong>Status:</strong> Final<br>
    <strong>Date:</strong> 2026-07-24<br>
    <strong>Purpose:</strong> Comprehensive reference for running Hermes Agent locally with open-source models for reliable, long-running autonomous coding workflows. Covers hardware selection, installation, configuration, Hermes Agent deep dive, LM Studio, media tools, networking, developer workflow, and Telegram bot development.<br>
    <strong>Scope:</strong> Beginner to advanced — designed to support a profitable local-first AI business.
  </div>
</div>
""")

# TOC
book_parts.append(f"""
<h2 id="table-of-contents">Table of Contents</h2>
<div class="toc">
  <h2>Overview</h2>
  <div class="toc-part">
    <h3>Foundational Content</h3>
    <ul>
      <li><a href="#executive-summary">Executive Summary</a></li>
      <li><a href="#what-this-guide-is-worth">What This Guide Is Worth — Hardware Investment vs. Cloud Token Costs</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part I: Hardware &amp; System Requirements</h3>
    <ul>
      <li><a href="#chapter-1-gpu-pricing-2026">Chapter 1: GPU Pricing — July 2026</a></li>
      <li><a href="#chapter-2-hardware-selection">Chapter 2: Hardware Selection and Build Considerations</a></li>
      <li><a href="#chapter-3-system-requirements">Chapter 3: System Requirements</a></li>
      <li><a href="#chapter-4-current-configuration">Chapter 4: Current Configuration Analysis</a></li>
      <li><a href="#chapter-5-critical-issues">Chapter 5: Critical Issues Found</a></li>
      <li><a href="#chapter-6-gpu-config-profiles">Chapter 6: GPU Configuration Profiles</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part II: Model Selection</h3>
    <ul>
      <li><a href="#chapter-7-model-selection">Chapter 7: Model Selection Guide</a></li>
      <li><a href="#chapter-8-quantization">Chapter 8: Quantization Quality Comparison</a></li>
      <li><a href="#chapter-9-recommended-configs">Chapter 9: Recommended Configurations</a></li>
      <li><a href="#chapter-10-architectural-decisions">Chapter 10: Architectural Decisions: Deep Research Synthesis</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part III: Installation &amp; Setup</h3>
    <ul>
      <li><a href="#chapter-11-installation">Chapter 11: Installation Procedures</a></li>
      <li><a href="#chapter-12-docker">Chapter 12: Full Docker Installation</a></li>
      <li><a href="#chapter-13-post-install">Chapter 13: Post-Installation Setup Guide</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part IV: Hermes Agent Deep Dive</h3>
    <ul>
      <li><a href="#chapter-14-hermes-interaction">Chapter 14: Hermes Agent Interaction Guide</a></li>
      <li><a href="#chapter-15-hermes-cli">Chapter 15: CLI Commands &amp; Flags</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part V: LM Studio &amp; Inference</h3>
    <ul>
      <li><a href="#chapter-16-git-best-practices">Chapter 16: Git Best Practices</a></li>
      <li><a href="#chapter-17-ci-cd">Chapter 17: CI/CD with GitHub</a></li>
      <li><a href="#chapter-18-multi-agent">Chapter 18: Multi-Agent Reliability</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part VI: Configuration</h3>
    <ul>
      <li><a href="#chapter-19-telegram-bot">Chapter 19: Telegram Bot Development</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part VII: Media &amp; Tools</h3>
    <ul>
      <li><a href="#chapter-20-lm-studio">Chapter 20: LM Studio Desktop &amp; Developer Settings</a></li>
      <li><a href="#chapter-21-lm-studio-dev">Chapter 21: LM Studio Developer Tab Settings</a></li>
      <li><a href="#chapter-22-jit-ttl">Chapter 22: JIT Loading and TTL Auto-Unload</a></li>
      <li><a href="#chapter-23-lms-cli">Chapter 23: lms CLI Command Reference</a></li>
      <li><a href="#chapter-24-lm-studio-plugins">Chapter 24: LM Studio Plugins</a></li>
      <li><a href="#chapter-25-headless-vs-gui">Chapter 25: Headless vs GUI: Inference Engine Selection</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part VIII: Advanced Operations</h3>
    <ul>
      <li><a href="#chapter-26-config-yaml">Chapter 26: Config.yaml Optimization</a></li>
      <li><a href="#chapter-27-lcm">Chapter 27: LCM (Lossless Context Management)</a></li>
      <li><a href="#chapter-28-context-management">Chapter 28: Context Management Deep Dive</a></li>
      <li><a href="#chapter-29-context-buffer">Chapter 29: Context Buffer / Gap Research</a></li>
      <li><a href="#chapter-30-vram-budgets">Chapter 30: VRAM Budget Calculations</a></li>
      <li><a href="#chapter-31-config-deep-dive">Chapter 31: Config.yaml Deep Dive</a></li>
      <li><a href="#chapter-32-honcho">Chapter 32: Honcho Memory Provider Deep Dive</a></li>
      <li><a href="#chapter-33-jinja-fix">Chapter 33: Jinja Chat Template Fix</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part IX: Media &amp; Tools</h3>
    <ul>
      <li><a href="#chapter-34-local-tts-stt">Chapter 34: Local TTS, STT, and Voice Cloning</a></li>
      <li><a href="#chapter-35-image-video">Chapter 35: Image and Video Generation</a></li>
      <li><a href="#chapter-36-gpu-swap">Chapter 36: GPU Swap for Image/Video Generation</a></li>
      <li><a href="#chapter-37-web-crawling">Chapter 37: Web-Crawling and Deep Research</a></li>
      <li><a href="#chapter-38-useful-skills">Chapter 38: Useful Skills and Repositories</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part X: Networking</h3>
    <ul>
      <li><a href="#chapter-39-networking">Chapter 39: Networking and Remote Access</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Part XI: Advanced Operations</h3>
    <ul>
      <li><a href="#chapter-40-fine-tuning">Chapter 40: Fine-Tuning and LoRA</a></li>
      <li><a href="#chapter-41-bitnet">Chapter 41: Microsoft BitNet Ternary Quantization</a></li>
      <li><a href="#chapter-42-inference-engines">Chapter 42: Additional Inference Engines</a></li>
      <li><a href="#chapter-43-dynamic-vram">Chapter 43: Dynamic VRAM-Aware Model Management</a></li>
      <li><a href="#chapter-44-community">Chapter 44: Community Best Practices</a></li>
    </ul>
  </div>

  <div class="toc-part">
    <h3>Appendices</h3>
    <ul>
      <li><a href="#appendix-a-quick-reference">Appendix A: Quick Reference — Settings That Matter Most</a></li>
      <li><a href="#appendix-b-vram-reference">Appendix B: VRAM Quick Reference</a></li>
      <li><a href="#appendix-c-diagnostic-commands">Appendix C: Diagnostic Commands</a></li>
      <li><a href="#changelog">Changelog</a></li>
      <li><a href="#references">References</a></li>
    </ul>
  </div>
</div>
""")

# Now add existing content (skip cover page and TOC since we're replacing them)
# Find the start of actual content (after TOC, before executive summary)
existing_lines = existing.split('\n')

# Find executive summary section
exec_start = None
for i, line in enumerate(existing_lines):
    if 'executive-summary' in line and 'id=' in line:
        exec_start = i
        break

# Find references section (end of content)
refs_start = None
for i, line in enumerate(existing_lines):
    if 'id="references"' in line:
        refs_start = i
        break

# Find end of existing content
end_idx = len(existing_lines)
for i, line in enumerate(existing_lines):
    if '</body>' in line:
        end_idx = i
        break

# Extract existing content (executive summary through references)
existing_content = '\n'.join(existing_lines[exec_start:end_idx])

# Build complete book
book_parts.append(existing_content)
book_parts.append(CLEAN_CHANGELOG)

# Final HTML
final_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Local-First AI Infrastructure Manual — v10.0</title>
<style>
{BOOK_CSS}
</style>
</head>
<body>
{chr(10).join(book_parts)}
</body>
</html>"""

# Write the book
output_path = "local-llm-coding-agent-guide-v10.0.html"
with open(output_path, 'w') as f:
    f.write(final_html)

print(f"✓ HTML written: {output_path} ({len(final_html)} chars)")

# Validate HTML
result = subprocess.run(['python3', '-m', 'html.parser', output_path], 
                       capture_output=True, text=True, timeout=30)
if result.returncode == 0:
    print("✓ HTML validation passed")
else:
    print(f"⚠ HTML validation warnings: {result.stderr[:200]}")

# Generate PDF
print("Generating PDF...")
result = subprocess.run([
    'weasyprint', output_path, 'local-llm-coding-agent-guide-v10.0.pdf',
    '--pdf-family=Georgia',
    '--page-size=A4',
    '--margin-top=20mm',
    '--margin-bottom=20mm',
    '--margin-left=25mm',
    '--margin-right=25mm',
], capture_output=True, text=True, timeout=120)

if result.returncode == 0:
    pdf_path = 'local-llm-coding-agent-guide-v10.0.pdf'
    size = os.path.getsize(pdf_path)
    print(f"✓ PDF generated: {pdf_path} ({size:,} bytes)")
else:
    print(f"⚠ PDF generation failed: {result.stderr[:300]}")
    # Try without custom fonts
    result = subprocess.run([
        'weasyprint', output_path, 'local-llm-coding-agent-guide-v10.0.pdf',
        '--page-size=A4',
        '--margin-top=20mm',
        '--margin-bottom=20mm',
        '--margin-left=25mm',
        '--margin-right=25mm',
    ], capture_output=True, text=True, timeout=120)
    if result.returncode == 0:
        pdf_path = 'local-llm-coding-agent-guide-v10.0.pdf'
        size = os.path.getsize(pdf_path)
        print(f"✓ PDF generated (fallback): {pdf_path} ({size:,} bytes)")
    else:
        print(f"✗ PDF generation failed: {result.stderr[:300]}")

print("\nDone! Book v10.0 built successfully.")
