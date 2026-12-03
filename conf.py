project = "ECA-RSI"
author = "Sijie Chen"
copyright = "2026, Sijie Chen"

extensions = ["myst_parser", "sphinx_copybutton"]
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

html_theme = "sphinx_rtd_theme"
html_title = "ECA-RSI documentation"
html_logo = "assets/eca-rsi-logo.svg"
html_favicon = "assets/eca-rsi-logo.svg"
html_theme_options = {
    "logo_only": False,
    "style_nav_header_background": "#1F7F75",
    "navigation_depth": 3,
}
html_context = {
    "display_github": True,
    "github_user": "chansigit",
    "github_repo": "eca-docs",
    "github_version": "main",
    "conf_py_path": "/",
}

exclude_patterns = ["_build", "README.md", ".*"]
