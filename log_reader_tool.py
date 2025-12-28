from smolagents import Tool
import os


class GetLogsByDateTool(Tool):
    name = "get_logs_by_date"
    description = """
    This tool reads log files from a folder and returns all log entries
    for a given date (YYYY-MM-DD).
    """

    inputs = {
        "date": {
            "type": "string",
            "description": "Date in YYYY-MM-DD format (e.g., 2025-10-14)",
        }
    }

    output_type = "array"

    def __init__(self, log_folder: str):
        super().__init__()
        self.log_folder = log_folder

    def forward(self, date: str):
        if not self._is_valid_date(date):
            return ["Invalid date format. Use YYYY-MM-DD."]

        matched_logs = []

        for filename in os.listdir(self.log_folder):
            file_path = os.path.join(self.log_folder, filename)

            if not os.path.isfile(file_path):
                continue

            with open(file_path, "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith(date):
                        matched_logs.append(line.strip())

        return matched_logs

    def _is_valid_date(self, date: str) -> bool:
        return (
            len(date) == 10
            and date[4] == "-"
            and date[7] == "-"
        )
