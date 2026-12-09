# How to Install Allure Report

> **Prerequisite:** Virtual environment created and activated (see `setup.md`).
> Your terminal must show `(aienv)` before running any `pip install` command.

Allure has **two parts**:

| Part | What it does | Installed with |
|---|---|---|
| `allure-pytest` | pytest plugin – **collects** test results into `allure-results/` | `pip` (inside venv) |
| Allure CLI | **generates and opens** the HTML report (needs Java) | `brew` (system-wide) |

---

## 1. allure-pytest – Collect results

```bash
pip install allure-pytest
```

## 2. Allure CLI – View the report (macOS)

```bash
brew install allure
```

> Allure CLI needs **Java**. Homebrew installs it automatically if missing.

Check:

```bash
allure --version
java -version
```

> Installed once on the system – not per project, not inside the venv.

## 3. Save dependencies

```bash
pip freeze > requirements.txt
```

---

## Run tests and open the report

**Run tests and collect results:**

```bash
pytest --alluredir=allure-results
```

**Open the report in the browser:**

```bash
allure serve allure-results
```

> Press `Ctrl + C` in the terminal to stop the report server.

---

## Optional – Add Allure to `pytest.ini`

So you don't need to type `--alluredir` every time:

```ini
[pytest]
addopts = --alluredir=allure-results --clean-alluredir
```

> `--clean-alluredir` removes old results before each run, so the report shows only the latest run.

Now just run:

```bash
pytest
allure serve allure-results
```

---

## Optional – Save a static HTML report

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

| Command | Use |
|---|---|
| `allure serve` | Quick view – temporary report, opens immediately |
| `allure generate` + `allure open` | Saves a report folder you can keep or share |

---

## Add to `.gitignore`

```gitignore
allure-results/
allure-report/
```

> These are generated on every run – don't push them to GitHub.

---

## Notes – Issues Faced

| Issue | Reason | Fix |
|---|---|---|
| Course notes say `npx allure serve allure-results` | Windows/Node approach (needs Node + Java) | On macOS use `brew install allure`, then `allure serve allure-results` |
| `allure: command not found` | Only `allure-pytest` installed, not the CLI | `brew install allure` |
| Java error when opening report | Java missing | `brew install openjdk` |
| Report shows old/duplicate tests | Old results still in `allure-results/` | Add `--clean-alluredir` |
| `allure-results/` folder empty | Tests run without `--alluredir` | Run `pytest --alluredir=allure-results` or add it to `pytest.ini` |
| `((aienv) )` double bracket in terminal | Venv activated twice (auto-activate + IDE) | Harmless – open a new terminal |