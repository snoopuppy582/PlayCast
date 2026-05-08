from parsers.base import Parse
from data.config import BIT28_URL, SearchPlaceholders
import random
from datetime import datetime, timezone

# Не менял город тк, не имеет смысла, все товары одиннаковые
class ParseBit28(Parse):
    async def parse(self):
        if not self.context:
            await self.init_context(use_real_chrome=False)

        assert self.context is not None
        self.page = await self.context.new_page()

        if self.add_setup_blocker == True:
            await self._setup_blocker()

        await self._try_load_page(BIT28_URL)

        await self.page.wait_for_timeout(2000 + random.randint(500, 1500))
        await self.page.mouse.move(
            random.randint(300, 900),
            random.randint(200, 600)
        )

        await self._search_enter(SearchPlaceholders.BIT28.value)

        await self.page.wait_for_timeout(2000) # тайм аут 100% отловит все карточки

        cards = await self.page.locator("div[class*='products__item']").all()
        result = []

        for card in cards:
            name_element = card.locator("a[class*='products__name']")
            if await card.locator("div[class*='prices__price']").count() == 0:
                continue
            price_element = card.locator("div[class*='prices__price']")

            name = await name_element.inner_text()
            href = await name_element.get_attribute("href")
            price = await price_element.inner_text()

            if name:
                result.append({
                    "site": "Bit28",
                    "name": name.strip(),
                    "price": price.strip(),
                    "url": str(href) if str(href).startswith("http") else f"{BIT28_URL}{href}",
                    "time_parse": datetime.now(timezone.utc).isoformat(),
                })

        if len(result) == 0:
            print("Парсер Бит28, не смог корректно отработать")
        else:
            print("Парсер Бит28 отработал.")

        return result