from playwright.async_api import (
    Browser,
    Page,
    BrowserContext
)
from playwright import async_api
from undetected_playwright import Malenia
from data.config import STATIC_UA
from common.utils import get_UserAgent, human_type
import asyncio
import random

class Parse:
    browser: Browser
    context: BrowserContext | None
    page: Page | None

    def __init__(self, keyword: str, browser: Browser, add_setup_blocker: bool):
        self.keyword = keyword
        self.browser = browser
        self.add_setup_blocker = add_setup_blocker
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    # СЕТАП ДЛЯ ПОТРЕБЛЕНИЯ МЕНЬШИХ РЕСУРСОВ
    async def _setup_blocker(self):
        if self.page:
            async def handle_route(route):
                if route.request.resource_type in ["image", "media"]:
                    await route.abort()
                else:
                    await route.continue_()

            await self.page.route("**/*", handle_route)

    # ИНИЦИАЛИЗАЦИЯ КОНТЕКСТА
    async def init_context(self, use_real_chrome: bool = False):
        self.context = await self.browser.new_context(
            locale="ru-RU",
            timezone_id="Europe/Moscow",
            user_agent=STATIC_UA if use_real_chrome else get_UserAgent(),
            permissions=[],
            geolocation=None, 
            #viewport={"width": 1920, "height": 1080},
            extra_http_headers={
                "Accept-Language": "ru-RU,ru;q=0.9",
                "Accept-Encoding": "gzip, deflate, br",
                "sec-ch-ua": '"Google Chrome";v="124", "Chromium";v="124", "Not-A.Brand";v="99"',
                "sec-ch-ua-mobile": "?0",
                "sec-ch-ua-platform": '"Windows"',
            }
        )

        await Malenia.apply_stealth(self.context)

    async def _try_load_page(self, URL: str):
        assert self.page is not None

        for att in range(1, 4):
            try:
                await self.page.goto(URL, wait_until="domcontentloaded", referer="https://google.com")
                print(f"Начинаю задачу над сайтом: {URL}")
                await asyncio.sleep(random.randint(1, 2))
                break
            except (async_api.TimeoutError, async_api.Error) as e:
                if att == 3:
                    print(f"Ошибка после 3 попыток: {e}")
                    raise
                print(f"Попытка {att} не удалась. Повторный запуск...")
                await asyncio.sleep(3)

    async def _search_enter(self, search_key: str):
            try:
                if self.page:
                    search = self.page.get_by_placeholder(search_key).first

                    await search.wait_for(state="visible", timeout=10000)

                    await human_type(search, self.keyword)
                    await self.page.keyboard.press("Enter")

                    await self.page.wait_for_load_state("domcontentloaded", timeout=10000)
            except (async_api.TimeoutError, async_api.Error) as e:
                print(f"Ошибка при вводе: {e}")
                raise

#EN1
#* Improvement, You can add loops in try...expect
#RU1
#* Улучшение, можно опрокинуть циклы в try...expect

#EN2
#* Improvement, you can delete all unnecessary prints or conclusions
#RU2
#* Улучшение, можно удалить все ненужные принты или выводы

#EN3
#* Improvement, you can add new methods for parsers, such as: get_cards_by_url (meaning getting data directly from the url), 
#* get_cards_by_category (category_name/id), and it is possible to create other methods
#RU3
#* Улучшение, можно добавлять новые методы для парсеров, такие как: get_cards_by_url(подразумевается получение данных прямо из url), 
#* get_cards_by_category(category_name/id), возможно создание других методов

#EN4
#! The problem is, that parsers can't get a specific number of cards right now. You can create a parameter for the number of cards needed
#RU4
#! Проблема, сейчас парсеры, не могут получить именно определенное кол-во карточек, можно сделать параметр на количество нужных карточек

#EN5
#! The problem is, unfortunately, there is no common style for the card cycle. Some sites use dynamic js and need to load data on the fly, 
#! while other sites, on the contrary, provide full data as soon as the page has loaded. We need to bring the cycle to a single common style, 
#! or write the main cycles in the Parse class from which we will build.
#RU5
#! Проблема, к сожалению нет общего стиля для цикла у карточек, некоторые сайты используют динамический js и нужно подгружать данные на лету, 
#! а другие сайты наоборот дают полные данные как только загрузилась страница, нужно привести цикл к одному общему стилю, 
#! либо же в class Parse написать основные циклы от которых будем отталкиваться

#EN6
#! Problem, add the ability to use proxies for websites
#RU6
#! Проблема, добавить возможность использовать прокси для сайтов