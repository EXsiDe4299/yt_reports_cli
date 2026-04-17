import csv
import os

from yt_reports_cli.entities.video_metrics import VideoMetricsEntity


def read_files(paths: list[str]) -> list[VideoMetricsEntity]:
    result = []

    for path in paths:
        if not os.path.exists(path):
            raise FileNotFoundError(path)

        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                result.append(
                    VideoMetricsEntity(
                        title=row["title"],
                        ctr=float(row["ctr"]),
                        retention_rate=float(row["retention_rate"]),
                    )
                )

    return result
