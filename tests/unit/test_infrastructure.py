import tempfile
from unittest.mock import patch

import pytest

from yt_reports_cli.domain.entities.video_metrics import VideoMetricsEntity
from yt_reports_cli.infrastructure.services.console_printer import ConsolePrinter
from yt_reports_cli.infrastructure.services.csv_reader import CSVReader


class TestCSVReader:
    def test_read_csv(self):
        content = """title,ctr,retention_rate
1,20,30
2,10,50
"""

        with tempfile.NamedTemporaryFile(mode="w") as f:
            f.write(content)
            f.flush()

            reader = CSVReader()
            result = reader.read([f.name])

        assert result == [
            VideoMetricsEntity(title="1", ctr=20, retention_rate=30),
            VideoMetricsEntity(title="2", ctr=10, retention_rate=50),
        ]

    def test_file_not_found(self):
        reader = CSVReader()

        with pytest.raises(FileNotFoundError):
            reader.read(["non_existent.csv"])


class TestConsolePrinter:
    def test_print_table(self):
        printer = ConsolePrinter()
        video_metrics = [VideoMetricsEntity("test metrics", 20, 30)]

        with patch("builtins.print") as mock_print:
            printer.print_table(video_metrics)

        mock_print.assert_called_once()
        printed = mock_print.call_args.args[0]

        assert "test metrics" in printed

    def test_empty_data(self):
        printer = ConsolePrinter()
        video_metrics = []

        with patch("builtins.print") as mock_print:
            printer.print_table(video_metrics)

        mock_print.assert_called_once()
        printed = mock_print.call_args.args[0]

        assert "Нет данных" in printed
