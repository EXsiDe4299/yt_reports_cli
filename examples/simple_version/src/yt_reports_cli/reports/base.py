from abc import ABC, abstractmethod

from yt_reports_cli.entities.video_metrics import VideoMetricsEntity


class IReport(ABC):
    @abstractmethod
    def generate(
        self,
        video_metrics: list[VideoMetricsEntity],
    ) -> list[VideoMetricsEntity]:
        raise NotImplementedError()
