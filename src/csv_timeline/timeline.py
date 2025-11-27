import csv
import datetime as dt
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def read_events_from_csv(path):
    """
    Read events from a CSV.

    Required columns:
        label, date (YYYY-MM-DD)

    Optional columns:
        position: 'top' or 'bottom'
        color: any matplotlib color string
    """
    labels, dates, positions, colors = [], [], [], []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            labels.append(row["label"])
            dates.append(dt.datetime.fromisoformat(row["date"]))
            positions.append(row.get("position", "").strip().lower() or None)
            colors.append(row.get("color", "").strip() or None)
    return labels, dates, positions, colors


def plot_timeline(csv_path, figsize=(14, 4), dpi=150):
    """
    Plot a timeline from a CSV file.

    Parameters
    ----------
    csv_path : str
        Path to CSV file with columns: label,date and optional position,color.
    figsize : tuple
        Matplotlib figure size.
    dpi : int
        Figure DPI.

    Returns
    -------
    fig, ax : matplotlib Figure and Axes
    """
    labels, dates, positions, colors = read_events_from_csv(csv_path)

    # default vertical levels: alternate ±2
    default_levels = [2, -2] * (len(dates) // 2 + 1)
    default_levels = default_levels[:len(dates)]

    # map position -> level; fallback to default_levels
    levels = []
    for pos, lvl in zip(positions, default_levels):
        if pos == "top":
            levels.append(2)
        elif pos == "bottom":
            levels.append(-2)
        else:
            levels.append(lvl)

    # default color if not provided
    event_colors = [c if c else "tab:red" for c in colors]

    plt.rcParams.update({
        "font.size": 11,
        "xtick.labelsize": 11,
    })

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi)

    # timeline bar
    ax.hlines(
        0,
        min(dates) - dt.timedelta(10),
        max(dates) + dt.timedelta(10),
        linewidth=10,
        color="#f4c27a",
    )

    # stems + markers (per-event color)
    for date, level, col in zip(dates, levels, event_colors):
        ax.vlines(date, 0, level, color=col, linewidth=2)
        ax.scatter(date, level, s=40, color=col, zorder=3)

    # labels
    for label, date, level in zip(labels, dates, levels):
        va = "bottom" if level > 0 else "top"
        ax.text(
            date,
            level + (0.15 if level > 0 else -0.15),
            f"{label}\n{date.strftime('%b %d, %Y')}",
            ha="center",
            va=va,
            fontsize=10,
        )

    # x-axis as months
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))

    # clean frame
    ax.get_yaxis().set_visible(False)
    for spine in ["left", "right", "top"]:
        ax.spines[spine].set_visible(False)

    ax.set_ylim(-3, 3)
    fig.tight_layout()
    return fig, ax
