# Contributing Guide

### Goals and Workflow (GitHub Flow)
Before making significant changes, please create an **issue** to discuss the design. We follow the **GitHub Flow**: 
`fork` → `branch` → `pull request` → `review` → `merge`.

### Where to look for things to do
There are comments scattered throughout the project that might contain a problem or improvement you can solve. Once solved, delete the comment and submit a commit.

### How to Add a New Parser
1. Create a file in `parsers/` named `xxx.py` with a parser class inheriting from `parsers.base.Parse`.
2. Keep selectors and site-specific values within the parser file or a separate configuration.
3. Register the wrapper in `playcast/Parser.py` using `_run_parser("parsers.xxx", "ParseXxx", ...)`.

### Commits and PR Requirements
- Write clear commit messages (concise: what and why).
- One PR = one logical feature or fix. Work in a dedicated branch (e.g., `feature/ozon-parser`).
- Ensure your branch is up to date with `main` before opening a PR (via rebase or merge).
- Provide tests or manual verification instructions whenever possible.

### Development with `uv`
The project includes a `uv.lock` file. We recommend using `uv` for dependency management:
1. Install `uv` following the official instructions.
2. Synchronize dependencies:
   ```bash
   uv sync
   ```

**If you prefer standard venv:**
```bash
python -m venv .venv
.venv\(\Scripts\Activate.\)ps1  # Windows PowerShell
pip install -U pip
pip install playwright beautifulsoup4 fake-useragent httpx lxml requests undetected-playwright playwright-stealth rebrowser-playwright
# or
pip install -r requirements.txt
python -m playwright install chromium
```

### Quick Import Check
```bash
python -c "from playcast.Parser import ParseOzon; print('Import OK')"
```

### Code Style & Licensing
- Follow **PEP8** standards; using `black` or `ruff` is encouraged.
- The project is licensed under **MIT**. Ensure any third-party code is license-compatible.

### PR/Review Process (Brief)
1. Fork the repository and create a branch in your fork.
2. Implement changes and test them thoroughly.
3. Update your branch against `main` and submit a PR.
4. Describe the purpose, details, and testing methods in the PR. Wait for review.

I would like to say that I am not a programming guru and cannot know everything, if you have found a better way to solve any problem, tell me

Thanks for your contribution! 🙏