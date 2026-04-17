from abc import ABC, abstractmethod

from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity


class IReader(ABC):
    @abstractmethod
    def read(self, files: list[str]) -> list[VideoMetricsEntity]:
        raise NotImplementedError()
