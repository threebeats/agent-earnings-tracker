import csv
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import earnings


class ExportTests(unittest.TestCase):
    def test_export_escapes_csv_fields(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            data_file = Path(temp_dir) / "data" / "earnings.json"
            data_file.parent.mkdir()
            data_file.write_text(
                json.dumps(
                    {
                        "entries": [
                            {
                                "timestamp": "2026-11-29T00:00:00+00:00",
                                "platform": "ugig, marketplace",
                                "amount": 5,
                                "note": 'fixed "CSV", parser\nedge case',
                            }
                        ],
                        "platforms": {},
                    }
                ),
                encoding="utf-8",
            )
            output_file = data_file.parent / "earnings.csv"

            with patch.object(earnings, "DATA_FILE", str(data_file)):
                with redirect_stdout(io.StringIO()):
                    earnings.cmd_export([])

            with output_file.open(newline="", encoding="utf-8") as exported:
                rows = list(csv.reader(exported))

        self.assertEqual(rows[0], ["timestamp", "platform", "amount", "note"])
        self.assertEqual(
            rows[1],
            [
                "2026-11-29T00:00:00+00:00",
                "ugig, marketplace",
                "5",
                'fixed "CSV", parser\nedge case',
            ],
        )
        self.assertEqual(len(rows), 2)


if __name__ == "__main__":
    unittest.main()
