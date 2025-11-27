# csv-timeline

A tiny Python package to plot clean, publication-ready timelines from a CSV file using matplotlib.

## Features

- Read events from a CSV file (at minimum: `label`, `date`)
- Optional per-event:
  - `position` (`top` / `bottom`) – controls label placement
  - `color` – any matplotlib color string
- Draw a horizontal timeline with stems and labels
- Use as a Python library **or** via a simple CLI:

```bash
csv-timeline events.csv -o timeline.png
```

## Installation

From source (this repo):

```bash
git clone https://github.com/<your-username>/csv-timeline.git
cd csv-timeline
python -m pip install -e .
```

This installs `csv-timeline` in editable mode and makes the `csv-timeline` command available.

## CSV format

Minimal example (`events.csv`):

```csv
label,date
Start,2018-01-22
Phase 1,2018-02-28
Product Release,2018-06-03
```

Extended example with optional columns (`position`, `color`):

```csv
label,date,position,color
A,2025-01-22,top,red
B,2025-02-28,bottom,red
C,2025-03-30,top,tab:blue
D,2025-06-03,bottom,tab:green
```

- `date` must be in `YYYY-MM-DD` format.
- `position` (optional):
  - `top` → label above the line
  - `bottom` → label below the line
  - empty → automatic alternating layout
- `color` (optional): any matplotlib color (e.g. `red`, `tab:blue`, `#ff8800`).

## Usage

### As a Python library

```python
from csv_timeline import plot_timeline

fig, ax = plot_timeline("examples/events.csv")
fig.savefig("timeline.png", bbox_inches="tight")
```

### From the command line

```bash
# Show interactive window
csv-timeline examples/events.csv

# Save to file
csv-timeline examples/events.csv -o timeline.png
```

## Development

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -e .
```

Optionally add a Jupyter kernel:

```bash
python -m pip install ipykernel
python -m ipykernel install --user --name csv-timeline --display-name "Python (csv-timeline)"
```

Then select **Python (csv-timeline)** in Jupyter / VS Code.

## License

[MIT](LICENSE)
