from unittest.mock import Mock

from yt_reports_cli.application.interfaces.printer import IPrinter
from yt_reports_cli.application.interfaces.reader import IReader
from yt_reports_cli.application.use_cases.generate_report import GenerateReport
from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.domain.interfaces.report import IReport


class TestGenerateReport:
    def test_run_all_calls(self):
        reader = Mock(spec=IReader)
        report = Mock(spec=IReport)
        printer = Mock(spec=IPrinter)

        video_metrics = [VideoMetricsEntity(title="1", ctr=20, retention_rate=30)]
        filtered_metrics = [VideoMetricsEntity(title="1", ctr=20, retention_rate=30)]

        reader.read.return_value = video_metrics
        report.generate.return_value = filtered_metrics

        use_case = GenerateReport(
            files=["test.csv"],
            reader=reader,
            report=report,
            printer=printer,
        )

        use_case.run()

        reader.read.assert_called_once_with(["test.csv"])
        report.generate.assert_called_once_with(video_metrics)
        printer.print_table.assert_called_once_with(filtered_metrics)
