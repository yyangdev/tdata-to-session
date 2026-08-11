import asyncio
import argparse
import logging
from pathlib import Path
from dotenv import load_dotenv
import os

from opentele.td import TDesktop
from opentele.api import API, UseCurrentSession
from telethon.errors import FloodWaitError

load_dotenv()

API_ID = int(os.getenv("API_ID", 2040))
API_HASH = os.getenv("API_HASH", "b18441a1ff607e10a989891a5462e627")

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def parse_proxy(proxy_str: str):
    """socks5://user:pass@host:port или host:port"""
    if not proxy_str:
        return None
    if "://" in proxy_str:
        from urllib.parse import urlparse
        p = urlparse(proxy_str)
        if p.username and p.password:
            return ("socks5", p.hostname, p.port or 1080, True, p.username, p.password)
        return ("socks5", p.hostname, p.port or 1080)
    parts = proxy_str.split(":")
    if len(parts) == 2:
        return ("socks5", parts[0], int(parts[1]))
    if len(parts) == 4:
        return ("socks5", parts[0], int(parts[1]), True, parts[2], parts[3])
    return None


async def convert(tdata_path: str, phone: str, proxy: str = None):
    path = Path(tdata_path)

    if not path.exists():
        logger.error(f"папка не найдена: {path}")
        return

    tdesk = TDesktop(str(path))
    if not tdesk.isLoaded():
        logger.error("не удалось загрузить tdata")
        return

    api = API.TelegramDesktop.Generate()
    proxy_tuple = parse_proxy(proxy) if proxy else None

    session_file = f"{phone}.session"
    client = await tdesk.ToTelethon(
        session=session_file,
        flag=UseCurrentSession,
        api=api,
        proxy=proxy_tuple
    )

    await client.connect()

    if not await client.is_user_authorized():
        logger.error("сессия не авторизована")
        await client.disconnect()
        return

    me = await client.get_me()
    await client.disconnect()

    logger.info(f"телефон: {me.phone}")
    logger.info(f"имя: {me.first_name}")
    logger.info(f"username: @{me.username}" if me.username else "username: нет")
    logger.info(f"сессия сохранена: {session_file}")


def main():
    parser = argparse.ArgumentParser(description="tdata -> .session")
    parser.add_argument("--tdata", required=True, help="путь к папке tdata")
    parser.add_argument("--phone", required=True, help="номер (+79991234567)")
    parser.add_argument("--proxy", help="прокси (socks5://user:pass@host:port)")
    args = parser.parse_args()

    try:
        asyncio.run(convert(args.tdata, args.phone, args.proxy))
    except FloodWaitError as e:
        logger.error(f"флуд: {e.seconds} секунд")
    except KeyboardInterrupt:
        logger.info("отменено")


if __name__ == "__main__":
    main()