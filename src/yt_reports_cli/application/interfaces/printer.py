from abc import ABC, abstractmethod

from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity


class IPrinter(ABC):
    @abstractmethod
    def print_table(self, video_metrics: list[VideoMetricsEntity]) -> None:
        raise NotImplementedError()
