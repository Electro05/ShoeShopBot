import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    SQL_DB_URL = os.getenv("SQL_DB_URL")

settings = Settings()
