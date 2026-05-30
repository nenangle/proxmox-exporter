import logging
import json

from proxmox_exporter import LOG_LEVEL, LOG_OUTPUT_TYPE

STANDARD_LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s (%(filename)s:%(lineno)d): %(message)s"

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": self.formatTime(record, '%Y-%m-%dT%H:%M:%SZ'), # 2026-02-06T12:48:00Z
            "level": record.levelname,
            "name": record.name,
            "file": record.filename,
            "line": record.lineno,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_entry)


def configure_logger():
    handler = logging.StreamHandler()

    handler.setFormatter(JSONFormatter() if LOG_OUTPUT_TYPE == "JSON" else logging.Formatter(STANDARD_LOG_FORMAT))
    logging.basicConfig(level=LOG_LEVEL, handlers=[handler])