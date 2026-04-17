from dataclasses import asdict
from tabulate import tabulate

from yt_reports_cli.entities.video_metrics import VideoMetricsEntity


def print_table(video_metrics: list[VideoMetricsEntity]) -> None:
    if not video_metrics:
        print("No data")
        return

    rows = [asdict(m) for m in video_metrics]
    print(tabulate(rows, headers="keys", tablefmt="grid"))
