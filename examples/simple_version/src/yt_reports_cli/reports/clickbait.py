from yt_reports_cli.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.reports.base import IReport


class ClickbaitReport(IReport):
    def generate(
        self,
        video_metrics: list[VideoMetricsEntity],
    ) -> list[VideoMetricsEntity]:
        filtered_metrics = [
            m for m in video_metrics if m.ctr > 15 and m.retention_rate < 40
        ]

        return sorted(filtered_metrics, key=lambda m: m.ctr, reverse=True)
