from yt_reports_cli.utils.parser import parse_args
from yt_reports_cli.utils.console_printer import print_table
from yt_reports_cli.utils.csv_reader import read_files
from yt_reports_cli.reports.registry import REPORTS


def main():
    args = parse_args()

    if args.report not in REPORTS:
        raise ValueError(f"Unknown report: {args.report}")

    video_metrics = read_files(args.files)

    report_class = REPORTS[args.report]
    report = report_class()

    result = report.generate(video_metrics)

    print_table(result)
