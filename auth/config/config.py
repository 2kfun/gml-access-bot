from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
import pathlib
import os

class BaseConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=os.path.join(pathlib.Path(__file__).parent.resolve(), "../.env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

class DbSettings(BaseConfig):
    USER: str = Field(alias="DB_USER")
    PASSWORD: str = Field(alias="DB_PASSWORD")
    NAME: str = Field(alias="DB_NAME")
    ADDRESS: str = Field(alias="DB_ADDRESS")

class AppSettings(BaseConfig):
    BOT_TOKEN: str = Field(alias="BOT_TOKEN")
    SECRET_KEY: str = Field(alias="SECRET_KEY")
    PORT: int = Field(alias="PORT")
    
class Settings:
    db: DbSettings = DbSettings()
    app: AppSettings = AppSettings()    

settings = Settings()