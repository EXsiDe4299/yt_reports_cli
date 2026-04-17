from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.domain.interfaces.report import IReport


# я поместил этот класс в domain, потому что он содержит бизнес-логику фильтрации и сортировки
class ClickbaitReport(IReport):
    def generate(
        self,
        video_metrics: list[VideoMetricsEntity],
    ) -> list[VideoMetricsEntity]:
        filtered_metrics = [
            m for m in video_metrics if m.ctr > 15 and m.retention_rate < 40
        ]

        return sorted(filtered_metrics, key=lambda m: m.ctr, reverse=True)
