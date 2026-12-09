# DeepevalusignLangfuse

The banking chatbot application is in the workspace-level `app/` directory, alongside `DeepEval/`.
DeepEval's pytest configuration adds the workspace root to the import path so its tests can use the app.

Run the DeepEval tests from the workspace root:

```bash
./DeepEval/aienv/bin/python -m pytest DeepEval -q
```

Or from the `DeepEval/` directory:

```bash
./aienv/bin/python -m pytest -q
```
