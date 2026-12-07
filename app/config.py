from typing import Annotated

from pydantic import field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    port: int = 8000
    authorized_frontends: Annotated[list[str], NoDecode] = ["http://localhost"]
    oidc_issuer: str = ""
    oidc_audience: str = ""

    database_user: str = "chessuser"
    database_password: str = ""
    database_password_file: str = "/run/secrets/database_password"
    database_host: str = "localhost"
    database_port: int = 5432
    database_db: str = "chess"

    @field_validator("authorized_frontends", mode="before")
    @classmethod
    def parse_authorized_frontends(cls, value: object) -> object:
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


settings = Settings()
