from pydantic_settings import BaseSettings, SettingsConfigDict

class Configuracoes(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        env_file_encoding="utf-8"
    )

    db_url: str
    ambiente: str = "producao"

settings = Configuracoes()
