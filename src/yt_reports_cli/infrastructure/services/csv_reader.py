import csv
import os

from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.application.interfaces.reader import IReader


class CSVReader(IReader):
    def read(self, files: list[str]) -> list[VideoMetricsEntity]:
        result = []

        for file in files:
            if not os.path.exists(file):
                raise FileNotFoundError(file)

            with open(file, "r", encoding="utf-8") as f:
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
