"""Execute and save the Exercise H notebook with real local model outputs."""

from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "notebooks" / "MyTravelHelper_Exercise_H.ipynb"

notebook = nbformat.read(PATH, as_version=4)
client = NotebookClient(notebook, timeout=1800, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}})
try:
    client.execute()
finally:
    nbformat.write(notebook, PATH)
print(f"Executed and saved {PATH}")
