# eca-docs

Usage guides for ECA-RSI and ECA-PP, published at <https://chansigit.github.io/eca-docs/>.
Sphinx with MyST Markdown and the Read the Docs theme; a push to `main` rebuilds the site
(`.github/workflows/docs.yml`).

Build locally:

```bash
pip install -r requirements.txt
sphinx-build -W -b html . _build/html
```
