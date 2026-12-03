"""Add verified deployment evidence without clearing executed notebook outputs."""

from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "notebooks" / "MyTravelHelper_Exercise_H.ipynb"
notebook = nbformat.read(path, as_version=4)

ui_cell = next(cell for cell in notebook.cells if cell.cell_type == "markdown" and cell.source.startswith("## 9. Streamlit application"))
live_image = "![Deployed topic analysis](../docs/screenshots/topics-live.png)"
if live_image not in ui_cell.source:
    ui_cell.source += "\n\n" + live_image

deployment_cell = next(cell for cell in notebook.cells if cell.cell_type == "markdown" and cell.source.startswith("## 11. Deployment"))
deployment_cell.source = """## 11. Deployment

Streamlit Community Cloud URL: **https://mytravel-nlp-exercise-h.streamlit.app/**. Verified on **3 December 2026** using Python 3.12.16 and CPU PyTorch 2.6.0. The public review sample returned MIXED with positive food and negative transportation aspects (43.7 s); the request sample returned `find_a_hotel` and the `Hồ Gươm` location candidate; the topic sample returned food, price, accommodation, transportation, and location (12.6 s). The date phrase without a year was flagged for clarification. These are observed model outputs, not guaranteed results for other inputs.
"""

nbformat.write(notebook, path)
print(path)
