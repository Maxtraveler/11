import os
from dataclasses import dataclass
from typing import Optional

from dotenv import find_dotenv, load_dotenv


@dataclass
class Settings:
    bot_token: str
    target_url: str
    request_delay_min: float = 0.5
    request_delay_max: float = 2.0


def load_settings(env_file: Optional[str] = ".env") -> Settings:
    if env_file is not None:
        # Пытаемся найти .env относительно текущей рабочей директории (полезно в Docker/хостингах)
        candidate = ""
        try:
            candidate = find_dotenv(env_file, usecwd=True)
        except Exception:
            candidate = ""

        if candidate:
            load_dotenv(candidate)
        else:
            # Если env_file абсолютный путь или файл рядом с точкой запуска
            load_dotenv(env_file)

    bot_token = (os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN") or "").strip()
    target_url = os.getenv("TARGET_URL", "").strip()

    if not bot_token:
        raise RuntimeError("BOT_TOKEN (or TELEGRAM_BOT_TOKEN) is not set in environment/.env")
    if not target_url:
        raise RuntimeError("TARGET_URL is not set in environment/.env")

    delay_min = float(os.getenv("REQUEST_DELAY_MIN", "0.5"))
    delay_max = float(os.getenv("REQUEST_DELAY_MAX", "2.0"))

    if delay_min <= 0 or delay_max <= 0 or delay_min > delay_max:
        raise RuntimeError("Invalid delay range in REQUEST_DELAY_MIN/MAX")

    return Settings(
        bot_token=bot_token,
        target_url=target_url,
        request_delay_min=delay_min,
        request_delay_max=delay_max,
    )

