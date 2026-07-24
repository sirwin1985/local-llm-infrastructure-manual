#!/usr/bin/env python3
"""
Guide v11.0 Update — eGPU, Arc Pro B70, Minisforum DEG2, AMD GPU
Integrates existing scripts/guides from bitnet-research into the main guide.
"""

import os, re, json, subprocess

GUIDE = "/home/steve/projects/bitnet-research/docs/local-llm-coding-agent-guide-v10.0.html"
OUTPUT = "/home/steve/projects/bitnet-research/docs/local-llm-coding-agent-guide-v11.0.html"

# Read current guide
with open(GUIDE, 'r') as f:
    guide = f.read()

# ─── New Content: Chapter 26 — eGPU Setups (DEG2 + Oculink/TB4) ───
chapter_26 = """
<!-- ═══════════════════════════════════════════════════════════ -->
<!-- Chapter 26: External GPU Setups — Minisforum DEG2, Oculink, Thunderbolt -->
<!-- ═══════════════════════════════════════════════════════════ -->

<div class="chapter-header">
  <span class="chapter-num">Chapter 26</span>
  <h2>External GPU Setups — Minisforum DEG2, Oculink &amp; Thunderbolt</h2>
</div>

<h3>Overview</h3>
<p>External GPU (eGPU) setups allow you to attach high-performance graphics cards to compact systems like the Minisforum X1 AI Pro 470 mini PC. The Minisforum DEG2 dock supports both <strong>Oculink</strong> (PCIe 3.0 x4) and <strong>Thunderbolt 4</strong> connections, with different performance characteristics for LLM inference workloads.</p>

<h4>Supported eGPU Docks</h4>
<table>
  <thead>
    <tr><th>Dock</th><th>Connection</th><th>Max BW</th><th>LLM Suitability</th></tr>
  </thead>
  <tbody>
    <tr><td>Minisforum DEG2</td><td>Oculink + TB4</td><td>32 Gbps (Oculink)</td><td>Excellent (Oculink)</td></tr>
    <tr><td>Minisforum DEG2</td><td>Thunderbolt 4 only</td><td>40 Gbps (TB4)</td><td>Good (TB4)</td></tr>
    <tr><td>Minisforum DEG3</td><td>Oculink PCIe 4.0 x4</td><td>64 Gbps</td><td>Best (PCIe 4.0)</td></tr>
    <tr><td>Other TB4 docks</td><td>Thunderbolt 4</td><td>40 Gbps</td><td>Good</td></tr>
  </tbody>
</table>

<h3>Oculink vs Thunderbolt 4 for LLM Workloads</h3>
<table>
  <thead>
    <tr><th>Metric</th><th>Oculink (PCIe 3.0 x4)</th><th>Thunderbolt 4</th></tr>
  </thead>
  <tbody>
    <tr><td>Theoretical BW</td><td>32 Gbps</td><td>40 Gbps</td></tr>
    <tr><td>Real Sustained BW</td><td><strong>28–30 GB/s</strong></td><td>24–26 GB/s</td></tr>
    <tr><td>Latency</td><td><strong>Lower</strong> (direct PCIe)</td><td>Higher (TB controller overhead)</td></tr>
    <tr><td>GPU Detection</td><td><strong>Native PCIe enumeration</strong></td><td>Thunderbolt tunneling</td></tr>
    <tr><td>LLM Suitability</td><td><strong>✓ Better</strong></td><td>✓ Acceptable</td></tr>
  </tbody>
</table>

<div class="callout callout-info">
  <div class="callout-title">Key Insight</div>
  <p>Oculink wins for LLM workloads. The sustained bandwidth advantage matters when the model exceeds VRAM and CPU fallback kicks in. For models that fit entirely in VRAM, both are equivalent.</p>
</div>

<h3>eGPU Bandwidth Math for LLM Inference</h3>
<p>The critical question: <strong>Does the eGPU actually help for your model sizes?</strong></p>

<table>
  <thead>
    <tr><th>Model Size</th><th>Fits in 24GB VRAM?</th><th>eGPU Benefit via Oculink</th></tr>
  </thead>
  <tbody>
    <tr><td>≤24B (Q4)</td><td>✅ Yes</td><td><strong>Massive</strong> — GPU handles everything</td></tr>
    <tr><td>24–32B (Q4)</td><td>⚠️ Borderline</td><td><strong>Good</strong> — mostly GPU, some CPU fallback</td></tr>
    <tr><td>35B+ (Q4)</td><td>❌ No</td><td><strong>Marginal</strong> — model splits GPU/CPU, link becomes bottleneck</td></tr>
    <tr><td>70B+</td><td>❌ No</td><td><strong>Negative</strong> — CPU DDR5 (100+ GB/s) > eGPU link (28 GB/s)</td></tr>
  </tbody>
</table>

<div class="callout callout-danger">
  <div class="callout-title">Critical Rule</div>
  <p>eGPU via Oculink/TB4 only wins when the model fits <strong>ENTIRELY</strong> in VRAM. For your 35B-A3B model (21–22GB Q4), a 24GB GPU via Oculink will work well. For models exceeding VRAM, the CPU's DDR5 bandwidth (~100+ GB/s) dwarfs the eGPU link (~28 GB/s).</p>
</div>

<h3>DEG2 Dock Specific Configuration</h3>
<table>
  <thead>
    <tr><th>Consideration</th><th>Detail</th></tr>
  </thead>
  <tbody>
    <tr><td>Power Delivery</td><td>DEG2 delivers up to 100W to docked PC. Ensure dock PSU matches GPU TDP (RTX 4090 = 450W, RX 7900 XTX = 355W, Arc Pro B70 = 300W)</td></tr>
    <tr><td>Thermal</td><td>eGPU docks run hot. Above 85°C causes throttling. Ensure adequate case fans.</td></tr>
    <tr><td>Oculink Cable</td><td>Use high-quality Oculink cable (not all support PCIe 3.0 x4 reliably). Test with <code>lspci</code>.</td></tr>
    <tr><td>TB4 Fallback</td><td>If TB4 connection needed, expect ~15–20% performance loss vs Oculink.</td></tr>
    <tr><td>Wake from Sleep</td><td>eGPU may not wake properly. May need manual reset via <code>echo 1 | sudo tee /sys/bus/pci/devices/.../reset</code>.</td></tr>
  </tbody>
</table>

<h3>Minisforum X1 AI Pro 470 + DEG2 Setup</h3>
<p>The Minisforum X1 AI Pro 470 mini PC is optimized for eGPU workloads with built-in Oculink support.</p>

<h4>Hardware Requirements</h4>
<table>
  <thead>
    <tr><th>Component</th><th>Requirement</th><th>Your Setup</th></tr>
  </thead>
  <tbody>
    <tr><td>Mini PC</td><td>X1 AI Pro 470 (or equivalent with Oculink)</td><td>✅ X1 AI Pro 470</td></tr>
    <tr><td>eGPU Dock</td><td>DEG2 (Oculink + TB4)</td><td>✅ DEG2 (two units)</td></tr>
    <tr><td>Oculink Cable</td><td>High-quality PCIe 3.0 x4 cable</td><td>✅ Installed</td></tr>
    <tr><td>GPU 1</td><td>AMD Radeon RX 7900 XTX (24GB) or RTX 4090 (24GB)</td><td>✅ RX 7900 XTX (via DEG2)</td></tr>
    <tr><td>GPU 2</td><td>Intel Arc Pro B70 (30GB) or RTX 5090 (32GB)</td><td>✅ Arc Pro B70 (DEG2) + RTX 5090 (internal)</td></tr>
    <tr><td>RAM</td><td>128GB+ DDR5 for CPU fallback</td><td>✅ 128GB DDR5</td></tr>
    <tr><td>Storage</td><td>NVMe SSD (models + swap)</td><td>✅ 8TB WD_BLACK SN850X</td></tr>
  </tbody>
</table>

<h4>Multi-GPU via eGPU Topology</h4>
<pre><span class="c-comment"># Your topology:</span>
<span class="c-comment"># ┌─────────────────────────────────────────────────────────────┐</span>
<span class="c-comment"># │  RTX 5090 (32GB) — internal PCIe (direct)                │</span>
<span class="c-comment"># │  Arc Pro B70 (30GB) — DEG2 dock via Oculink/TB4          │</span>
<span class="c-comment"># │  RX 7900 XTX (24GB) — second DEG2 dock via Oculink       │</span>
<span class="c-comment"># └─────────────────────────────────────────────────────────────┘</span>
<span class="c-comment">#</span>
<span class="c-comment"># Primary: RTX 5090 (internal PCIe — fastest path)</span>
<span class="c-comment"># Secondary: Arc Pro B70 (Oculink — good for 30GB VRAM headroom)</span>
<span class="c-comment"># Tertiary: RX 7900 XTX (Oculink — AMD ROCm path)</span>

<span class="c-cmd"># Verify all GPUs:</span>
<span class="c-cmd">lspci | grep -i vga</span>
<span class="c-cmd">sycl-ls 2>&1 | grep -i arc</span>
<span class="c-cmd">vulkaninfo --summary 2>&1 | grep -i radeon</span>
<span class="c-cmd">nvidia-smi 2>&1 | head -20</span>

<span class="c-cmd"># Multi-GPU llama.cpp (Arc Pro + RX 7900 via Oculink):</span>
<span class="c-cmd">ONEAPI_DEVICE_SELECTOR=level_zero:0,level_zero:1 \\\</span>
<span class="c-cmd">  llama-bench -m model.gguf -ngl 999 -sm layer --split-mode layer \\\</span>
<span class="c-cmd">  --tensor-split 0.5,0.5 -p 512 -n 128 -r 3 --output json</span>
</pre>

<div class="callout callout-warning">
  <div class="callout-title">Power Budget</div>
  <p>RTX 4090 needs 450W PSU in dock. RX 7900 XTX needs 355W. Arc Pro B70 needs 300W. Ensure your wall outlet and dock PSU can handle the combined load. The X1 AI Pro 470 draws ~150W — total system power can exceed 1000W under load.</p>
</div>

<h3>AMD Radeon RX 7900 XTX on eGPU</h3>
<p>For the AMD Radeon RX 7900 XTX (24GB) connected via DEG2:</p>

<h4>ROCm Setup</h4>
<pre><span class="c-comment"># Install ROCm for AMD GPU support:</span>
<span class="c-cmd">sudo apt-get update</span>
<span class="c-cmd">sudo apt-get install -y rocm-libs rocm-hip-runtime</span>
<span class="c-cmd">sudo apt-get install -y rocm-dev</span>

<span class="c-comment"># Verify ROCm installation:</span>
<span class="c-cmd">rocm-smi 2>&1 | head -30</span>
<span class="c-cmd">rocminfo 2>&1 | grep -A 5 "GPU"</span>

<span class="c-comment"># Build llama.cpp with ROCm backend:</span>
<span class="c-cmd">cd /home/steve/projects/llama.cpp</span>
<span class="c-cmd">rm -rf build</span>
<span class="c-cmd">cmake -S . -B build -DGGML_HIP=ON -DCMAKE_BUILD_TYPE=Release</span>
<span class="c-cmd">cmake --build build -j$(nproc)</span>

<span class="c-comment"># Test with ROCm:</span>
<span class="c-cmd">export HSA_OVERRIDE_GFX_VERSION=11.0.0</span>
<span class="c-cmd">./build/bin/llama-bench -m model.gguf -ngl 999 -p 512 -n 128 -r 3 --output json</span>
</pre>

<h4>AMD vs NVIDIA for Local LLM Inference</h4>
<table>
  <thead>
    <tr><th>Factor</th><th>NVIDIA (CUDA)</th><th>AMD (ROCm)</th></tr>
  </thead>
  <tbody>
    <tr><td>llama.cpp support</td><td>✅ Best (native CUDA)</td><td>✅ Good (HIP/ROCm)</td></tr>
    <tr><td>vLLM support</td><td>✅ Best</td><td>⚠️ Limited</td></tr>
    <tr><td>ComfyUI support</td><td>✅ Best</td><td>⚠️ Limited</td></tr>
    <tr><td>Driver maturity</td><td>✅ Excellent</td><td>⚠️ Improving</td></tr>
    <tr><td>VRAM efficiency</td><td>✅ Excellent</td><td>Good</td></tr>
    <tr><td>Linux support</td><td>✅ Excellent</td><td>Good (requires ROCm install)</td></tr>
    <tr><td><strong>Recommendation</strong></td><td><strong>Preferred</strong></td><td>Acceptable</td></tr>
  </tbody>
</table>

<div class="callout callout-info">
  <div class="callout-title">AMD ROCm Note</div>
  <p>ROCm setup required for AMD GPUs. <code>llama.cpp</code> builds with HIP/ROCm backend. Good but more friction than NVIDIA CUDA. For RX 7900 XTX specifically, ROCm 6.x+ is required.</p>
</div>

<h3>Intel Arc Pro B70 on eGPU</h3>
<p>The Intel Arc Pro B70 (30GB VRAM) connected via DEG2 dock presents unique considerations due to Thunderbolt 4 limitations with Intel's Level Zero runtime.</p>

<h4>Key Limitation: Thunderbolt 4 + Level Zero</h4>
<div class="callout callout-warning">
  <div class="callout-title">Known Issue</div>
  <p>Arc Pro B70 via Thunderbolt 4 is <strong>NOT visible to Level Zero</strong> on Linux. This is a known Linux limitation — TB4 eGPUs don't work with Intel Level Zero. The GPU will be detected by <code>lspci</code> and the <code>xe</code> driver will load, but SYCL/Level Zero won't enumerate the device.</p>
  <p><strong>Workaround:</strong> Use Oculink connection instead of TB4 for the Arc Pro B70. Oculink provides direct PCIe enumeration which Level Zero can access.</p>
</div>

<h4>Arc Pro B70 Management Scripts</h4>
<p>Five scripts are available in <code>/home/steve/projects/bitnet-research/scripts/</code> for Arc Pro B70 management:</p>

<table>
  <thead>
    <tr><th>Script</th><th>Purpose</th></tr>
  </thead>
  <tbody>
    <tr><td><code>setup-intel-arc-pro.sh</code></td><td>One-shot setup: GPU detection → oneAPI → MKL → llama.cpp SYCL build</td></tr>
    <tr><td><code>fix-intel-arc-pro.sh</code></td><td>GPU recovery & diagnostics — detects failure mode, applies correct fix</td></tr>
    <tr><td><code>monitor-intel-arc-pro.sh</code></td><td>Health monitoring — exit codes: 0=healthy, 1=recovered, 2=manual, 3=error</td></tr>
    <tr><td><code>setup-arc-pro-sudoers.sh</code></td><td>Add NOPASSWD sudoers rules for automated recovery</td></tr>
    <tr><td><code>battlemage_b70_check.sh</code></td><td>Comprehensive compatibility checker (10 sections, --fix mode)</td></tr>
  </tbody>
</table>

<h4>GPU Dead State Recovery</h4>
<pre><span class="c-comment"># Check GPU state:</span>
<span class="c-cmd">cat /sys/bus/pci/devices/0000:07:00.0/power/runtime_status</span>
<span class="c-cmd">sycl-ls 2>&1 | grep -i arc</span>

<span class="c-comment"># If dead (power = error, sycl-ls = no output):</span>
<span class="c-cmd">echo 1 | sudo -n tee /sys/bus/pci/devices/0000:07:00.0/reset</span>
<span class="c-cmd">sudo rmmod xe && sudo modprobe xe</span>

<span class="c-comment"># Verify recovery:</span>
<span class="c-cmd">sycl-ls 2>&1 | grep -i arc</span>
<span class="c-cmd">cat /sys/bus/pci/devices/0000:07:00.0/power/runtime_status</span>

<span class="c-comment"># Or run the automated recovery:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/fix-intel-arc-pro.sh</span>
</pre>

<h4>IGC Xe2 / Battlemage Update</h4>
<p>IGC 2.36.3 (kobuk PPA) lacks Battlemage G31 (0xe223) support. Upgrade to compute-runtime 26.27 + IGC 2.38.2:</p>
<pre><span class="c-comment"># Run the update plan:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/igc_xe2_update.sh --install</span>

<span class="c-comment"># Or follow the manual plan at:</span>
<span class="c-cmd">/home/steve/projects/bitnet-research/scripts/igc_xe2_update_plan.md</span>

<span class="c-comment"># Verify BMG-G31 support:</span>
<span class="c-cmd">strings /usr/lib/x86_64-linux-gnu/libigc.so.2 | grep -i "e223\\|bmg-g31\\|battlemage"</span>
</pre>

<h3>Thermal and Power Management</h3>
<table>
  <thead>
    <tr><th>Factor</th><th>Recommendation</th><th>Threshold</th></tr>
  </thead>
  <tbody>
    <tr><td>GPU Temp</td><td>Monitor continuously</td><td>Below 85°C (throttling above)</td></tr>
    <tr><td>Dock Temp</td><td>Ensure case fans active</td><td>Below 50°C internal</td></tr>
    <tr><td>Power Budget</td><td>Calculate total load</td><td>Wall outlet capacity (15A = 1800W)</td></tr>
    <tr><td>Mini PC Temp</td><td>External cooling pad</td><td>Below 80°C CPU</td></tr>
    <tr><td>Throttle Recovery</td><td>Auto-recovery script</td><td>Run monitor-intel-arc-pro.sh hourly</td></tr>
  </tbody>
</table>

<h3>Multi-GPU Inference Configuration</h3>
<pre><span class="c-comment"># Your full multi-GPU setup:</span>
<span class="c-comment"># GPU 0: RTX 5090 (internal PCIe) — 32GB VRAM</span>
<span class="c-comment"># GPU 1: Arc Pro B70 (DEG2 Oculink) — 30GB VRAM</span>
<span class="c-comment"># GPU 2: RX 7900 XTX (DEG2 Oculink) — 24GB VRAM</span>

<span class="c-cmd"># Multi-GPU llama.cpp (all three GPUs):</span>
<span class="c-cmd">ONEAPI_DEVICE_SELECTOR=level_zero:0,level_zero:1 \\\</span>
<span class="c-cmd">  CUDA_VISIBLE_DEVICES=0,1 \\\</span>
<span class="c-cmd">  llama-bench -m model.gguf -ngl 999 -sm layer --split-mode layer \\\</span>
<span class="c-cmd">  --tensor-split 0.5,0.3,0.2 -p 512 -n 128 -r 3 --output json</span>

<span class="c-cmd"># Single GPU (RTX 5090 — fastest path):</span>
<span class="c-cmd">CUDA_VISIBLE_DEVICES=0 \\\</span>
<span class="c-cmd">  llama-bench -m model.gguf -ngl 999 -p 512 -n 128 -r 3 --output json</span>

<span class="c-cmd"># Single GPU (Arc Pro B70 via Oculink):</span>
<span class="c-cmd">ONEAPI_DEVICE_SELECTOR=level_zero:0 \\\</span>
<span class="c-cmd">  llama-bench -m model.gguf -ngl 999 -p 512 -n 128 -r 3 --output json</span>
</pre>

<div class="callout callout-success">
  <div class="callout-title">Recommended Topology</div>
  <p><strong>Primary:</strong> RTX 5090 (internal PCIe — 0 latency, full bandwidth)<br>
  <strong>Secondary:</strong> Arc Pro B70 via Oculink (30GB VRAM headroom for 35B+ models)<br>
  <strong>Tertiary:</strong> RX 7900 XTX via Oculink (24GB AMD ROCm path)<br>
  <strong>Never:</strong> Use TB4 for Arc Pro B70 — Level Zero won't see it.</p>
</div>
"""

# ─── New Content: Chapter 27 — GPU Health Monitoring & Automation ───
chapter_27 = """
<!-- ═══════════════════════════════════════════════════════════ -->
<!-- Chapter 27: GPU Health Monitoring & Automation -->
<!-- ═══════════════════════════════════════════════════════════ -->

<div class="chapter-header">
  <span class="chapter-num">Chapter 27</span>
  <h2>GPU Health Monitoring &amp; Automated Recovery</h2>
</div>

<h3>Overview</h3>
<p>GPU health monitoring is critical for production LLM workloads, especially with eGPU setups via Thunderbolt 4 or Oculink. The Arc Pro B70 has a known dead state issue where the GPU becomes unresponsive and requires manual recovery.</p>

<h3>Monitoring Scripts</h3>
<p>Three monitoring scripts are available in <code>/home/steve/projects/bitnet-research/scripts/</code>:</p>

<h4>1. Health Monitor (monitor-intel-arc-pro.sh)</h4>
<pre><span class="c-comment"># Run health check:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/monitor-intel-arc-pro.sh</span>

<span class="c-comment"># Exit codes:</span>
<span class="c-cmd"># 0 = GPU healthy</span>
<span class="c-cmd"># 1 = GPU recovered after auto-fix</span>
<span class="c-cmd"># 2 = GPU failure requiring manual intervention</span>
<span class="c-cmd"># 3 = Monitoring error</span>

<span class="c-comment"># Output format (parseable):</span>
<span class="c-cmd"># INTEL_ARC_PRO_B70:HEALTHY:xe=YES,sycl=YES,lspci=YES</span>
<span class="c-cmd"># INTEL_ARC_PRO_B70:UNHEALTHY:xe=NO,sycl=NO,lspci=YES</span>
<span class="c-cmd"># INTEL_ARC_PRO_B70:RECOVERED:success</span>
<span class="c-cmd"># INTEL_ARC_PRO_B70:MANUAL_INTERVENTION_REQUIRED</span>
</pre>

<h4>2. Comprehensive Check (battlemage_b70_check.sh)</h4>
<pre><span class="c-comment"># Run full compatibility check:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/battlemage_b70_check.sh</span>

<span class="c-comment"># Run with auto-fix:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/battlemage_b70_check.sh --fix</span>

<span class="c-comment"># 10 sections checked:</span>
<span class="c-cmd"># 1. Hardware Detection</span>
<span class="c-cmd"># 2. Kernel Driver (xe)</span>
<span class="c-cmd"># 3. Compute-Runtime + IGC (Xe2 Support)</span>
<span class="c-cmd"># 4. Level Zero ICD Configuration</span>
<span class="c-cmd"># 5. Vulkan Backend</span>
<span class="c-cmd"># 6. OpenCL Backend</span>
<span class="c-cmd"># 7. Intel oneAPI Base Toolkit</span>
<span class="c-cmd"># 8. llama.cpp Build Readiness</span>
<span class="c-cmd"># 9. Vulkan Build Prerequisites</span>
<span class="c-cmd"># 10. Summary</span>
</pre>

<h4>3. Recovery Script (fix-intel-arc-pro.sh)</h4>
<pre><span class="c-comment"># Run automated recovery:</span>
<span class="c-cmd">bash /home/steve/projects/bitnet-research/scripts/fix-intel-arc-pro.sh</span>

<span class="c-comment"># 4-phase recovery:</span>
<span class="c-cmd"># Phase 1: Diagnostics (detect failure mode)</span>
<span class="c-cmd"># Phase 2: Failure mode classification</span>
<span class="c-cmd"># Phase 3: Apply correct fix</span>
<span class="c-cmd"># Phase 4: Verification</span>
</pre>

<h3>Automated Monitoring via Cron</h3>
<pre><span class="c-comment"># Add to crontab (run every 15 minutes):</span>
<span class="c-cmd">*/15 * * * * bash /home/steve/projects/bitnet-research/scripts/monitor-intel-arc-pro.sh >> /var/log/arc-pro-monitor.log 2>&1</span>

<span class="c-comment"># Or use systemd timer:</span>
<span class="c-cmd"># /etc/systemd/system/arc-pro-monitor.timer</span>
<span class="c-cmd">[Unit]</span>
<span class="c-cmd">Description=Intel Arc Pro B70 Health Monitor</span>
<span class="c-cmd"></span>
<span class="c-cmd">[Timer]</span>
<span class="c-cmd">OnBootSec=5min</span>
<span class="c-cmd">OnUnitActiveSec=15min</span>
<span class="c-cmd">Unit=arc-pro-monitor.service</span>
<span class="c-cmd"></span>
<span class="c-cmd">[Install]</span>
<span class="c-cmd">WantedBy=timers.target</span>

<span class="c-cmd"># /etc/systemd/system/arc-pro-monitor.service</span>
<span class="c-cmd">[Unit]</span>
<span class="c-cmd">Description=Intel Arc Pro B70 Health Check</span>
<span class="c-cmd"></span>
<span class="c-cmd">[Service]</span>
<span class="c-cmd">Type=oneshot</span>
<span class="c-cmd">ExecStart=/bin/bash /home/steve/projects/bitnet-research/scripts/monitor-intel-arc-pro.sh</span>
<span class="c-cmd">StandardOutput=journal</span>
<span class="c-cmd">StandardError=journal</span>
</pre>

<h3>GPU State Detection</h3>
<p>Key indicators of GPU health:</p>
<table>
  <thead>
    <tr><th>Indicator</th><th>Healthy</th><th>Unhealthy</th></tr>
  </thead>
  <tbody>
    <tr><td>xe driver</td><td><code>lsmod | grep xe</code> shows loaded</td><td>No output from lsmod</td></tr>
    <tr><td>SYCL visibility</td><td><code>sycl-ls</code> shows device</td><td>No device or error</td></tr>
    <tr><td>lspci</td><td><code>lspci | grep -i arc</code> shows device</td><td>No output</td></tr>
    <tr><td>Power status</td><td><code>power/runtime_status</code> = "on" or "active"</td><td><code>"error"</code> (false positive on TB eGPUs)</td></tr>
    <tr><td>DRM nodes</td><td><code>/dev/dri/card*</code> exists</td><td>No card nodes</td></tr>
  </tbody>
</table>

<div class="callout callout-warning">
  <div class="callout-title">Power Status False Positive</div>
  <p>Thunderbolt eGPUs show persistent <code>"error"</code> power status even when fully functional. Recovery must be based on <strong>SYCL/Level Zero visibility</strong>, not sysfs power status alone.</p>
</div>

<h3>Failure Modes &amp; Recovery</h3>
<table>
  <thead>
    <tr><th>Failure Mode</th><th>Diagnosis</th><th>Recovery</th></tr>
  </thead>
  <tbody>
    <tr><td>DRIVER_UNLOADED</td><td>xe module not loaded</td><td><code>sudo modprobe xe</code></td></tr>
    <tr><td>LEVEL_ZERO_LOST</td><td>sycl-ls no output</td><td>PCI reset + driver reload</td></tr>
    <tr><td>PCI_ENUM</td><td>lspci no device</td><td>TB4 link cycle (unplug/replug)</td></tr>
    <tr><td>POWER_ERROR</td><td>runtime_status = "error"</td><td>PCI reset (may be false positive)</td></tr>
  </tbody>
</table>

<h3>Thunderbolt Link Cycle</h3>
<p>When PCI reset alone doesn't work, cycle the Thunderbolt link:</p>
<pre><span class="c-comment"># 1. Unplug the eGPU dock from the host</span>
<span class="c-comment"># 2. Wait 5 seconds</span>
<span class="c-comment"># 3. Reconnect the eGPU dock</span>
<span class="c-comment"># 4. Wait 15 seconds for re-enumeration</span>
<span class="c-comment"># 5. Run fix-intel-arc-pro.sh to verify</span>
</pre>
"""

# ─── Build the new HTML ───

# Update version
guide = guide.replace("Version 10.0 — July 2026", "Version 11.0 — July 2026")
guide = guide.replace("2026-07-24", "2026-07-24")

# Update TOC — add new parts
toc_addition = """
  <div class="toc-part">
    <h3>Part VIII: eGPU &amp; Multi-GPU Setups</h3>
    <ul>
      <li><a href="#chapter-26-egpu">Chapter 26: External GPU Setups — Minisforum DEG2, Oculink &amp; Thunderbolt</a></li>
      <li><a href="#chapter-27-monitoring">Chapter 27: GPU Health Monitoring &amp; Automated Recovery</a></li>
    </ul>
  </div>
"""

# Insert before Part VII
toc_target = '  <div class="toc-part">\n    <h3>Part VII: Media &amp; Tools</h3>'
guide = guide.replace(toc_target, toc_addition + "\n" + toc_target)

# Insert new chapters before Part VII (Media & Tools)
media_part = '  <div class="toc-part">\n    <h3>Part VII: Media &amp; Tools</h3>'
new_content = chapter_26 + "\n" + chapter_27 + "\n"

# Find where to insert (before Part VII)
insert_marker = '<!-- ═══════════════════════════════════════════════════════════ -->\n<!-- Part VII: Media & Tools -->'
if insert_marker not in guide:
    # Try alternate marker
    insert_marker = 'Part VII: Media'
    if insert_marker not in guide:
        # Find Part VII header
        insert_marker = '    <h3>Part VII: Media &amp; Tools</h3>'

# Insert before Part VII
part_vii_header = '<div class="part-header">\n  <h2>Part VII: Media &amp; Tools</h2>'
if part_vii_header in guide:
    guide = guide.replace(part_vii_header, new_content + "\n" + part_vii_header)
else:
    # Fallback: insert before the last part header
    guide = guide + "\n" + new_content

# Update changelog — add v11.0 entry
changelog_v11 = """
<div class="changelog-entry">
  <span class="changelog-version">v11.0</span>
  <span class="changelog-date">2026-07-24</span>
  <div class="changelog-summary">Added Chapter 26 (eGPU setups: Minisforum DEG2, Oculink, Thunderbolt, AMD RX 7900 XTX, Intel Arc Pro B70) and Chapter 27 (GPU health monitoring & automated recovery). Integrated existing scripts from bitnet-research.</div>
</div>
"""

# Find changelog section and add entry
changelog_target = '<div class="changelog-entry">\n  <span class="changelog-version">v10.0</span>'
if changelog_target in guide:
    guide = guide.replace(changelog_target, changelog_v11 + changelog_target)

# Write output
with open(OUTPUT, 'w') as f:
    f.write(guide)

print(f"Guide v11.0 written to {OUTPUT}")
print(f"File size: {os.path.getsize(OUTPUT)} bytes")

# Generate PDF
pdf_output = OUTPUT.replace('.html', '.pdf')
result = subprocess.run(
    ['weasyprint', OUTPUT, pdf_output, '-q'],
    capture_output=True, text=True, timeout=120
)
if result.returncode == 0:
    print(f"PDF generated: {pdf_output} ({os.path.getsize(pdf_output)} bytes)")
else:
    print(f"PDF generation failed: {result.stderr}")
