```txt
# TData to Session Converter

Конвертер папки tdata (Telegram Desktop) в .session для Telethon.
## Установка

```bash
pip install opentele2 telethon
```

## Использование

```bash
python tdata_to_session.py --tdata ./tdata --phone +79991234567
```

С прокси:

```bash
python tdata_to_session.py --tdata ./tdata --phone +79991234567 --proxy socks5://user:pass@host:1080
```

## Аргументы

| Аргумент | Описание |
|----------|----------|
| `--tdata` | Путь к папке tdata |
| `--phone` | Номер телефона (+79991234567) |
| `--proxy` | Прокси (опционально) |

## .env

```env
API_ID=2040
API_HASH=b18441a1ff607e10a989891a5462e627
```

## Результат

```text
телефон: 79991234567
имя: Сергей
username: @sergey
сессия сохранена: +79991234567.session
```

## Лицензия

MIT
```