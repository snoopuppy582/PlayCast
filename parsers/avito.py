from parsers.base import Parse
from data.config import AVITO_URL, FILTERED_SEARCH, SearchPlaceholders
import random
from datetime import datetime, timezone
from common.utils import is_in_viewport

class ParseAvito(Parse):
    async def parse(self):

        if not self.context:
            await self.init_context(use_real_chrome=False)

        assert self.context is not None
        self.page = await self.context.new_page()

        if self.add_setup_blocker == True:
            await self._setup_blocker()

        await self._try_load_page(AVITO_URL)

        await self.page.wait_for_timeout(2000 + random.randint(500, 1500))

        await self._search_enter(SearchPlaceholders.AVITO.value)

        cards_section = self.page.locator("div[data-marker='catalog-serp']")
        
        counter = 0
        result = []
        seen_urls = set()
        processed_count = 0

        while True:
            await self.page.wait_for_selector("div[data-marker='catalog-serp']", state="attached", timeout=30000)

            while True:
                cards = await cards_section.locator("div[data-marker='item']").all()

                new_cards = cards[processed_count:]
                processed_count = len(cards)

                for card in new_cards:
                    title_name = card.locator("a[data-marker='item-title']")
                    el_price = card.locator("meta[itemprop='price']")

                    name = await title_name.get_attribute("title")
                    price = await el_price.get_attribute("content")
                    href = await title_name.get_attribute("href")

                    if name and any(str(word).lower() in str(name).lower() for word in FILTERED_SEARCH):
                        url = str(href) if str(href).startswith("http") else f"{AVITO_URL[:7]}{href}"

                        if url not in seen_urls:
                            seen_urls.add(url)
                            result.append({
                                "site": "Avito",
                                "name": name.strip(),
                                "price": price,
                                "url": url,
                                "time_parse": datetime.now(timezone.utc).isoformat(),
                            })

                stop = self.page.get_by_text("Популярные запросы")
                stop_count = await stop.count()
                in_vp = await is_in_viewport(stop) if stop_count > 0 else False

                if await stop.count() > 0 and in_vp:
                    break

                await self.page.mouse.wheel(0, 700)

            processed_count = 0
            counter += 1
            print(f"Парсер Авито, прошел: {counter} из 3")

            pagination_page = self.page.locator("nav[aria-label='Пагинация']")
            next_page = pagination_page.locator("a[data-marker='pagination-button/nextPage']").last

            if not await next_page.is_enabled() or counter >= 3:
                break

            await next_page.click()

        if len(result) == 0:
            print("Парсер Авито, не смог корректно отработать")
        else:
            print("Парсер Авито отработал.")

        return result