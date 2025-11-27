import argparse
import matplotlib.pyplot as plt
from .timeline import plot_timeline


def main():
    parser = argparse.ArgumentParser(
        description="Plot a project timeline from a CSV file."
    )
    parser.add_argument("csv", help="Path to events CSV file.")
    parser.add_argument(
        "-o", "--output",
        help="Output image file (e.g. timeline.png). If omitted, shows the plot.",
    )
    args = parser.parse_args()

    fig, _ = plot_timeline(args.csv)

    if args.output:
        fig.savefig(args.output, bbox_inches="tight")
    else:
        plt.show()
