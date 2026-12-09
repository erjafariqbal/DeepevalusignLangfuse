# How to Install DeepEval

> **Prerequisite:** Virtual environment created and activated (see `setup.md`).
> Your terminal must show `(aienv)` before running any `pip install` command.

---

## 1. pytest – Test runner

```bash
pip install pytest
```

DeepEval tests are written and run using pytest.

## 2. openai – LLM provider

```bash
pip install openai
```

Used to call OpenAI models (e.g. `gpt-4o-mini`). DeepEval also uses OpenAI as the default **judge model** for LLM-based metrics.

## 3. deepeval – LLM evaluation framework

```bash
pip install -U deepeval
```

> `-U` means **upgrade** – installs the latest version, or upgrades it if already installed.

## 4. python-dotenv – Load API keys from `.env`

```bash
pip install python-dotenv
```

> Package name is `python-dotenv` (NOT `dotenv`).

---

## Install all at once

```bash
pip install --upgrade pip
pip install pytest openai python-dotenv
pip install -U deepeval
```

## Save dependencies

```bash
pip freeze > requirements.txt
```

Reinstall later / on another machine:

```bash
pip install -r requirements.txt
```

---

## Add your API key

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY="your-api-key-here"
```

> Add `.env` to `.gitignore` – never push API keys to GitHub.

---

## Verify the installation

```bash
pip show deepeval | grep -E "Version|Location"
```

Expected:

- `Version:` shows the installed version
- `Location:` contains your venv folder (e.g. `aienv/lib/python3.12/site-packages`)

> If `Location` shows a system path (e.g. `/Library/Frameworks/...`), the package was installed **outside** the venv. Activate the venv and install again.

---

## Notes – Issues Faced

| Issue | Reason | Fix |
|---|---|---|
| `zsh: command not found: pip` | Venv not active (macOS has no global `pip`) | `source aienv/bin/activate`, then retry |
| IDE popup: *"installed packages into your global environment"* | IDE using system Python, not the venv | Don't click **Create**. Select interpreter → `aienv/bin/python` |
| Red underline: `Cannot find module 'openai'` | Same – IDE using wrong interpreter | Select interpreter → `aienv/bin/python` → Reload Window |
| Typed `pytest - pip install pytest` → error | That line is a note, not a command | Run only the part after the dash: `pip install pytest` |
| Many `DeprecationWarning` when running pytest | Library not fully updated for latest Python | Harmless – can be hidden in `pytest.ini` |