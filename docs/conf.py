"""Sphinx configuration for the FastDisjointSet guide."""

import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
version = release = re.search(
    r'^#define DISJOINTSET_VERSION "([^"]+)"',
    (root / "fastdisjointset.c").read_text(encoding="utf-8"),
    re.MULTILINE,
).group(1)

project = "FastDisjointSet"
author = "Grant Jenks"
copyright = "2026, Grant Jenks"
extensions = ["sphinx.ext.doctest"]
exclude_patterns = ["_build"]
html_baseurl = "https://grantjenks.com/docs/fastdisjointset/"
html_theme = "gjtheme"
html_theme_options = {"project_docs": True}
html_sidebars = {}
html_title = f"{project} {release}"
html_use_modindex = False
html_show_sourcelink = False
html_copy_source = False
