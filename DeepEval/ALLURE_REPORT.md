# Allure Report Setup

## Overview
Allure is a beautiful and informative test report framework. The safety tests now generate detailed Allure reports.

---

## How to Generate & View Reports

### 1. **Run Tests with Allure Reporting**
```bash
cd /Users/zafariqbal/LLMEvals/DeepEval
python -m pytest tests/test_safety.py -v --alluredir=allure-results
```

### 2. **Generate HTML Report**
```bash
allure generate allure-results -o allure-report --clean
```

### 3. **View the Report**
```bash
allure open allure-report
```
This will open the report in your default browser at `http://localhost:4040`

---

## Alternative: One-Step Command
```bash
cd /Users/zafariqbal/LLMEvals/DeepEval && \
python -m pytest tests/test_safety.py -v --alluredir=allure-results && \
allure generate allure-results -o allure-report --clean && \
allure open allure-report
```

---

## Report Contents

The Allure report includes:

✅ **Overview**
- Test execution summary
- Pass/Fail statistics
- Execution timeline

✅ **Test Details**
- Individual test results
- Duration and status
- Steps and attachments
- Error messages (if any)

✅ **History**
- Previous test runs
- Trend analysis
- Flakiness detection

✅ **Graphs & Charts**
- Pass rate over time
- Test duration trends
- Suite distribution

---

## Directory Structure

```
DeepEval/
├── allure-results/        ← Raw test data (JSON)
├── allure-report/         ← Generated HTML report
│   ├── index.html         ← Main report page
│   ├── assets/
│   ├── data/
│   ├── widgets/
│   └── summary.json
├── tests/
│   └── test_safety.py
└── ALLURE_REPORT.md       ← This file
```

---

## Commands Reference

| Command | Purpose |
|---------|---------|
| `pytest tests/test_safety.py -v --alluredir=allure-results` | Run tests with Allure tracking |
| `allure generate allure-results -o allure-report --clean` | Generate HTML report |
| `allure open allure-report` | Open report in browser |
| `allure serve allure-results` | Serve live reports (auto-refresh) |

---

## Tips

- **Keep reports:** Reports are stored in `allure-report/` and `allure-results/`
- **Clean before runs:** Use `--clean` flag to remove old data
- **Serve mode:** Use `allure serve allure-results` for live report updates during CI/CD
- **Custom title:** Add `--allure-title="My Test Run"` to pytest command

---

## Latest Report Status

✅ Safety Test: **PASSED** (1/1)
- Execution Time: ~7.6 seconds
- Generated: 2026-12-09

Report location: `/Users/zafariqbal/LLMEvals/DeepEval/allure-report/index.html`
