from proxmox_exporter.config import AppSettings

_app_settings = AppSettings()

HOST = _app_settings.host
PORT = _app_settings.port
BACKGROUND_REFRESH = _app_settings.background_refresh

LOG_LEVEL = _app_settings.log_level
LOG_OUTPUT_TYPE = _app_settings.log_output_type