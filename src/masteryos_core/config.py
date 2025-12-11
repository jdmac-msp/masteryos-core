from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "MasteryMade Python"
    VERSION: str = "1.0.0"
    MYSQL_HOST: str
    MYSQL_PORT: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_DB: str
    TOKENSECRET: str
    OPENAI_API_KEY: str
    SUPABASE_URL: str
    SUPABASE_API_KEY: str
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    GOOGLE_REDIRECT_URI: str
    CHUNK_SIZE: int
    DEFAULT_REDIRECT_URI: str
    MAIL_MAILER: str
    MAIL_HOST: str
    MAIL_PORT: int
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_ENCRYPTION: str
    MAIL_FROM_ADDRESS: str
    MAIL_FROM_NAME: str
    JWT_SECRET_KEY: str
    FRONTEND_URL: str
    STRIPE_API_LIVE_KEY: str 
    STRIPE_API_TEST_KEY: str 
    STRIPE_WEBHOOK_LIVE_SECRET: str
    STRIPE_WEBHOOK_TEST_SECRET: str
    YOUTUBE_API_KEY: str 
    SUPADATA_API_KEY:str

    class Config:
        env_file = ".env"

settings = Settings()
