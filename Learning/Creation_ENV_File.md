# Create a Virtual Environment for Your Project

Create the virtual environment in your project's **root folder**.

> Replace `<your-project-folder>` with your own project folder name.
> Example: if your project is `LLMEvals`, use `cd ~/LLMEvals`

## 1. Go to your project root folder

```bash
cd ~/<your-project-folder>
```

## 2. Create the virtual environment (one time)

```bash
python3.12 -m venv aienv
```

> `aienv` is the environment name. You can use any name.

## 3. Activate the virtual environment

```bash
source aienv/bin/activate
```

You will see `(aienv)` at the start of the terminal line.

## 4. Check Python version

```bash
python --version
```

## 5. Deactivate the virtual environment

```bash
deactivate
```

---

**Every time you start working:**

```bash
cd ~/<your-project-folder>
source aienv/bin/activate
```

---

## Note: Virtual environment not auto-activating

**Issue faced:** After closing and reopening the terminal (or the IDE), `(aienv)` did not appear. The virtual environment was not active, so `python` showed `command not found`.

**Reason:** Activation works only for the current terminal. Every new terminal starts without it.

**Fix 1 – Auto-activate in the terminal (one time setup, macOS)**

```bash
echo '[[ "$PWD" == "$HOME/<your-project-folder>"* ]] && [ -f "$HOME/<your-project-folder>/aienv/bin/activate" ] && source "$HOME/<your-project-folder>/aienv/bin/activate"' >> ~/.zshrc
source ~/.zshrc
```

> Replace `<your-project-folder>` with your project folder name (e.g. `LLMEvals`).

Now every new terminal opened inside the project shows `(aienv)` automatically.

**Fix 2 – Select the interpreter in the IDE (VS Code / Antigravity)**

1. `Cmd + Shift + P` → **Python: Select Interpreter**
2. Choose **Enter interpreter path...**
3. Enter: `<your-project-folder>/aienv/bin/python`
4. `Cmd + Shift + P` → **Developer: Reload Window**

This also removes red underlines like `Cannot find module 'openai'` in the editor.

> Do not choose options like **Install Python** or **Create Virtual Environment** in the interpreter list – the venv already exists.