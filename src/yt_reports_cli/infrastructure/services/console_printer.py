from dataclasses import asdict
from tabulate import tabulate

from yt_reports_cli.application.interfaces.printer import IPrinter
from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity


class ConsolePrinter(IPrinter):
    def print_table(self, video_metrics: list[VideoMetricsEntity]) -> None:
        if not video_metrics:
            print("Нет данных")
            return

        # преобразование делается из-за ошибки pyright
        rows = [asdict(m) for m in video_metrics]
        print(tabulate(rows, headers="keys", tablefmt="grid"))
