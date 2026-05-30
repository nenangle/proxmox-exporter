import logging
from typing import List, Optional, Literal, Any
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, Field, computed_field, field_validator, model_validator

from proxmox_exporter.utils import string_time_to_float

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

class AuthenticationSettings(BaseSettings):
    username: str = Field(default=None, alias=USER_ALIAS)
    password: Optional[str] = Field(default=None, alias=PASS_ALIAS)
    token: Optional[str] = Field(default=None, alias=TOKEN_ALIAS)
    token_name: Optional[str] = Field(default=None, alias=TOKEN_NAME_ALIAS)

    @computed_field
    @property
    def auth_mechanism(self) -> Literal["BASIC", "TOKEN"]:
        return "BASIC" if self.password else "TOKEN"

    @model_validator(mode='after')
    def validate_auth_fields(self):
        if self.password:
            return self
        if self.token and self.token_name:
            return self
        raise ValueError(f"Either {PASS_ALIAS.upper()} or {TOKEN_ALIAS.upper()}/{TOKEN_NAME_ALIAS.upper()} must be supplied")
    

class ScrapeConfig(BaseModel):
    scheme: Optional[Literal["HTTP", "HTTPS"]] = Field(default=False, alias="target_scheme")
    tls_skip_verify: Optional[bool] = Field(default=False, alias="tls_skip_verify")
    scrape_interval: Optional[str] = Field(default="10s", alias="scrape_interval")
    scrape_timeout: Optional[str] = Field(default="1s", alias="scrape_timeout")

    @computed_field
    @property
    def numeric_scrape_interval(self) -> float:
        try:
            return string_time_to_float(self.scrape_interval)
        except ValueError:
            raise ValueError("scrape_interval must be of the format NUM[s|m|h], for example: 15s")
    
    @computed_field
    @property
    def numeric_scrape_timeout(self) -> float:
        try:
            return string_time_to_float(self.scrape_timeout)
        except ValueError:
            raise ValueError("scrape_timeout must be of the format NUM[s|m|h], for example: 1s")

    @field_validator("scheme", mode="before")
    @classmethod
    def to_upper(cls, value):
        if isinstance(value, str):
            return value.upper()
        return value


class ScrapeTarget(BaseModel):
    endpoint: str
    tls_skip_verify: Optional[bool]