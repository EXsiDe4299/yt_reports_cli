from dataclasses import dataclass


@dataclass
class VideoMetricsEntity:
    title: str
    ctr: float
    retention_rate: float
