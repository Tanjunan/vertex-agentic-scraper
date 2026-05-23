# Vertex AI Agentic Scraper Blueprint 🚀

A production-ready, cost-optimized agentic web data extraction pipeline that combines the open-source **ScrapeGraphAI** orchestration framework with enterprise-scale **Google Cloud Vertex AI** compute and performance benchmarking.

By routing execution graphs through self-hosted headless browser instances and utilizing standard cloud infrastructure, this framework achieves zero-cost semantic data harvesting over complex layouts without relying on paid third-party scraping SaaS keys.

## Architecture Layout

1. **Fetch Layer:** Spawns an isolated, headless Chromium engine via Playwright to fully render dynamic, JavaScript-heavy targets (e.g., Yahoo Finance).
2. **Parsing Layer:** Automatically compresses the DOM tree, stripping out script/style noise to optimize token overhead.
3. **Cognitive Layer:** Passes the sanitized payload to **Gemini 2.5 Flash** via `ChatVertexAI` to semantically map unstructured layouts into predictable JSON schemas.
4. **Profiling Layer:** Injects high-precision Unix timestamps to benchmark total pipeline duration and identify I/O bottlenecks.

## Key Engineering Challenges Solved

* **LangChain Integration Monkey-Patching:** Resolved a breaking architectural fragmentation between modern LangChain core releases and ScrapeGraphAI's source code by implementing a dynamic runtime injection framework for missing module paths (`ChatOllama`).
* **Vertex Cloud Pathing Alignment:** Bypassed regional cluster provisioning freezes in temporary deployment environments by structurally migrating execution routing from legacy 1.5 variants onto unified `gemini-2.5-flash` pathways.
* **Context Token Calculations:** Eliminated graph execution dictionary validation breaks (`KeyError: 'model_tokens not specified'`) by explicitly defining dynamic token constraints down to the backend node managers.
* **JavaScript Hydration & Timeouts:** Optimized the scraper engine to handle script-heavy enterprise websites by raising the rendering threshold to `200 seconds` to ensure complete client-side data hydration before model inference.

## Performance Benchmarking

The framework now includes native execution profiling to isolate performance bottlenecks between **Network I/O** (Playwright fetching/rendering pages) and **LLM Inference Time** (Gemini 2.5 structuring data).

Example output format:
```text
Starting Pipeline Performance Tracking...
--------------------------------------------
🏁 Execution started. Initializing browser nodes...
...
--------------------------------------------
PERFORMANCE REPORT:
   • Target URL: [https://finance.yahoo.com/markets/world-regions/asia-pacific/](https://finance.yahoo.com/markets/world-regions/asia-pacific/)
   • Total Pipeline Duration: 42.15 seconds
--------------------------------------------

##  Getting Started

1. Set your Google Cloud parameters:
   ```bash
   export GCP_PROJECT_ID="your-gcp-project-id"
   export GCP_REGION="us-central1"

2. Activate your sandbox env and execute:
    ```bash
    source .venv/bin/activate
    python3 gcp_server.py

Save the file (`Ctrl + S`).

3. Local Commit

Stage and commit your clean files:

```bash
git add gcp_server.py README.md .gitignore
git commit -m "feat: initial commit of zero-cost agentic vertex scraper blueprint"