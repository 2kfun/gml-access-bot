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

class BotSettings(BaseConfig):
    TOKEN: str = Field(alias="BOT_TOKEN")

class YooMoneySettings(BaseConfig):
    PAYMENT_TOKEN: str = Field(alias="YOO_PAYMENT_TOKEN")
    ACCOUNT: str = Field(alias="YOO_ACCOUNT")

class AppSettings(BaseConfig):
    DEFAULT_PRICE: int = Field(alias="DEFAULT_PRICE")
    DEFAULT_EXTENSION_TIME: int = Field(alias="DEFAULT_EXTENSION_TIME")

class StorageSettings(BaseConfig):
    SKIN_CAPE_PATH: str = Field(alias="SKIN_CAPE_PATH")
    SKIN_CAPE_NETPATH: str = Field(alias="SKIN_CAPE_NETPATH")

class GmlSettings(BaseConfig):
    APP_TOKEN: str = Field(alias="GML_APP_TOKEN")
    API_URL: str = Field(alias="GML_API_URL")

class DbSettings(BaseConfig):
    USER: str = Field(alias="DB_USER")
    PASSWORD: str = Field(alias="DB_PASSWORD")
    NAME: str = Field(alias="DB_NAME")
    ADDRESS: str = Field(alias="DB_ADDRESS")

class Settings:
    bot: BotSettings = BotSettings()
    yoo: YooMoneySettings = YooMoneySettings()
    app: AppSettings = AppSettings()
    storage: StorageSettings = StorageSettings()
    gml: GmlSettings = GmlSettings()
    db: DbSettings = DbSettings()

settings = Settings()