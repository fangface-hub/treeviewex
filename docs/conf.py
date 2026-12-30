import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

project = "TreeviewEx"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]
html_theme = "alabaster"
latex_documents = [
    ("index", "treeviewex.tex", "TreeviewEx API Documentation", "TreeviewEx contributors", "manual"),
]
