# GenAI (uv) Clean Start

A minimal, fast Python setup using **uv** + VS Code, with tiny scripts to refresh Python and make your first Claude API calls.

## Environment

- Python 3.12+
- Virtual env managed by **uv**: `uv venv` then `.\.venv\Scripts\Activate.ps1`
- Install libs: `uv pip install requests ruff black python-dotenv anthropic`

## Scripts

- `scripts/http_demo.py` — calls a public API (Cat Fact) and prints a fact.
- `scripts/csv_filter.py` — creates `people.csv` (if missing), filters rows by age, writes `people_filtered.csv`.
- `scripts/cli_timer.py` — CLI tool to time a URL request and print status + latency.
- `scripts/llm_claude_summary.py` — asks Claude to summarise a short article.
- `scripts/llm_claude_classify.py` — classifies text as **summary | question | task** using Claude.
