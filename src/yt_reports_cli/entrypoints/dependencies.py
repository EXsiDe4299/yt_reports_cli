import argparse

from yt_reports_cli.application.use_cases.generate_report import GenerateReport
from yt_reports_cli.domain.interfaces.report import IReport
from yt_reports_cli.domain.reports.clickbait_report import ClickbaitReport
from yt_reports_cli.infrastructure.services.console_printer import ConsolePrinter
from yt_reports_cli.infrastructure.services.csv_reader import CSVReader

REPORTS: dict[str, type[IReport]] = {
    "clickbait": ClickbaitReport,
}


def get_report(name: str) -> IReport:
    report = REPORTS.get(name)
    if report is not None:
        return report()
    raise ValueError(name)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    return parser.parse_args()


def build_generate_report_use_case(
    files: list[str],
    report_name: str,
) -> GenerateReport:
    reader = CSVReader()
    report = get_report(report_name)
    printer = ConsolePrinter()

    return GenerateReport(
        files=files,
        reader=reader,
        report=report,
        printer=printer,
    )


def get_generate_report_use_case() -> GenerateReport:
    args = parse_args()
    return build_generate_report_use_case(args.files, args.report)
