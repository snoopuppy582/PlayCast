from parsers.base import Parse
from data.config import CITILINK_URL, SearchPlaceholders
import random
from datetime import datetime, timezone

class ParseCitilink(Parse):
    async def parse(self):

        if not self.context:
            await self.init_context(use_real_chrome=False)

        assert self.context is not None
        self.page = await self.context.new_page()

        # ДЛЯ ПОТРЕБЛЕНИЯ МЕНЬШИХ РЕСУРСОВ
        if self.add_setup_blocker == True:
            await self._setup_blocker()

        await self._try_load_page(CITILINK_URL)

        await self.page.locator("button[data-meta-name='CityChangeButton']").click()
        await self.page.wait_for_timeout(random.randint(300, 450))

        await self.page.locator("a[href*='action=changeCity&space=msk_cl']").click()
        await self.page.wait_for_timeout(random.randint(500, 1000))

        await self._search_enter(SearchPlaceholders.CITILINK.value)

        await self.page.wait_for_timeout(2000)

        cards = await self.page.locator("[data-meta-name='ProductVerticalSnippet']").all()
        result = []

        for card in cards:
            title_name = card.locator("a[data-meta-name='Snippet__title']")
            if await title_name.count() == 0:
                continue
            element_price = card.locator("span[data-meta-name='Snippet__price'] span[data-meta-price]")

            name = await title_name.get_attribute("title")
            href = await title_name.first.get_attribute("href")
            price = await element_price.get_attribute("data-meta-price")

            if name and price:
                result.append({
                    "site": "Citilink",
                    "name": name.strip(),
                    "price": price.strip(),
                    "url": href if str(href).startswith("http") else f"{CITILINK_URL}{href}",
                    "time_parse": datetime.now(timezone.utc).isoformat(),
                })

        if len(result) == 0:
            print("Парсер Ситилинк, не смог корректно отработать")
        else:
            print("Парсер Ситилинк отработал.")

        return result