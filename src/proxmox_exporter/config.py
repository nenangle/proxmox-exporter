import logging
from typing import List, Optional, Literal, Any
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, computed_field, model_validator

class AppSettings(BaseSettings):
    host: Optional[str] = Field(default="0.0.0.0", alias="host")
    port: Optional[int] = Field(default=9121, alias="port")
    background_refresh: Optional[bool] = Field(default=True, alias="background_refresh")

    ilog_level: Optional[Literal["DEBUG", "INFO", "WARNING", "ERROR"]] = Field(default="ERROR", alias="log_level")
    log_output_type: Optional[Literal["STANDARD", "JSON"]] = Field(default="STANDARD", alias="LOG_OUTPUT_TYPE")

    @computed_field
    @property
    def log_level(self) -> Any:
        levels = {"DEBUG": logging.DEBUG, "INFO": logging.INFO, "WARNING": logging.WARNING, "ERROR": logging.ERROR}
        return levels.get(self.ilog_level)
    

USER_ALIAS = "auth_user"
PASS_ALIAS = "auth_pass"
TOKEN_ALIAS = "auth_token"
TOKEN_NAME_ALIAS = "auth_token_name"

class Authentication(BaseSettings):
    username: str = Field(default=None, alias=USER_ALIAS)
    password: Optional[str] = Field(default=None, alias=PASS_ALIAS)
    token: Optional[str] = Field(default=None, alias=TOKEN_ALIAS)
    token_name: Optional[str] = Field(default=None, alias=TOKEN_NAME_ALIAS)

    @model_validator(mode='after')
    def validate_auth_fields(self):
        if self.password:
            return self
        if self.token and self.token_name:
            return self
        raise ValueError(f"Either {PASS_ALIAS.upper()} or {TOKEN_ALIAS.upper()}/{TOKEN_NAME_ALIAS.upper()} be supplied")