from enum import Enum
# URLS
CITILINK_URL = "https://www.citilink.ru/"
DNS_URL = "https://www.dns-shop.ru/"
OZON_URL = "https://www.ozon.ru/"
AVITO_URL = "https://www.avito.ru/moskva/"
BIT28_URL = "https://28bit.ru/"

#EN
#! The problem is, you need to change the city based on the user's request, i.e., ParseAvito.get_cards_by_placeholder(TEXT, add_city="NewYork")
#! or use a different format, or create separate keys for cities supported specifically by this site, for example: ny_city, msk_city, and so on.
#! You can try using the site's cache.
#RU
#! Проблема, нужно менять город по запросу пользователя, то есть ParseAvito.get_cards_by_placeholder(TEXT, add_city="NewYork")
#! или же в другом оформлении, либо сделать отдельные ключи городов, которые поддерживаются именно этим сайтом, например: ny_city, msk_city и далее.
#! Можно попробовать сделать через кэш сайта.

# AVITO FILTER
FILTERED_SEARCH = ["видеокарт", "rtx", "5080"]

# Placeholders для поисков
class SearchPlaceholders(str, Enum):
    OZON = "Искать на Ozon"
    BIT28 = "Поиск товаров..."
    AVITO = "Поиск по объявлениям"
    CITILINK = "Поиск по товарам"
    DNS = "Поиск по сайту"


# STATIC HEADER
STATIC_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

# File
file_path = "all_data.json"

# ARGS
DEFAULT_LAUNCH_ARGS = [
    "--disable-blink-features=AutomationControlled",
    "--no-sandbox",
    "--disable-dev-shm-usage",
]