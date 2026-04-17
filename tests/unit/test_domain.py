from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.domain.reports.clickbait_report import ClickbaitReport


class TestClickbaitReport:
    def test_generate_correct_data(self):
        report = ClickbaitReport()

        video_metrics = [
            VideoMetricsEntity(title="1", ctr=10, retention_rate=30),
            VideoMetricsEntity(title="2", ctr=20, retention_rate=50),
            VideoMetricsEntity(title="3", ctr=18, retention_rate=35),
            VideoMetricsEntity(title="4", ctr=25, retention_rate=20),
        ]

        result = report.generate(video_metrics)

        assert result == [
            VideoMetricsEntity(title="4", ctr=25, retention_rate=20),
            VideoMetricsEntity(title="3", ctr=18, retention_rate=35),
        ]
