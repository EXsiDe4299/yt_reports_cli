from yt_reports_cli.application.interfaces.printer import IPrinter
from yt_reports_cli.application.interfaces.reader import IReader
from yt_reports_cli.domain.interfaces.report import IReport


class GenerateReport:
    def __init__(
        self,
        files: list[str],
        reader: IReader,
        report: IReport,
        printer: IPrinter,
    ):
        self.files = files
        self.reader = reader
        self.report = report
        self.printer = printer

    def run(self) -> None:
        video_metrics = self.reader.read(self.files)
        result = self.report.generate(video_metrics)
        self.printer.print_table(result)
