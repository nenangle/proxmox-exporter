from proxmox_exporter.config import AppSettings, AuthenticationSettings

_app_settings = AppSettings()
_auth_settings = AuthenticationSettings()

HOST = _app_settings.host
PORT = _app_settings.port
BACKGROUND_REFRESH = _app_settings.background_refresh

LOG_LEVEL = _app_settings.log_level
LOG_OUTPUT_TYPE = _app_settings.log_output_type

USERNAME = _auth_settings.username
PASSWORD = _auth_settings.password
TOKEN = _auth_settings.token
TOKEN_NAME = _auth_settings.token_name
AUTH_MECHANISM = _auth_settings.auth_mechanism