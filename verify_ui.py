import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://localhost:8000')

        # Check aria-hidden on cursor
        cursor_aria = await page.get_attribute('#cursor', 'aria-hidden')
        print(f"Cursor aria-hidden: {cursor_aria}")

        # Check if Explorar soluciones is an anchor
        is_anchor = await page.locator('a:has-text("Explorar soluciones")').count() > 0
        print(f"Explorar soluciones is anchor: {is_anchor}")

        # Check decorative icons aria-hidden
        icons_aria = await page.evaluate("Array.from(document.querySelectorAll('i[data-lucide]')).every(i => i.getAttribute('aria-hidden') === 'true')")
        print(f"All decorative icons have aria-hidden='true': {icons_aria}")

        # Focus first nav link and take screenshot
        await page.keyboard.press('Tab')
        await asyncio.sleep(0.5) # Wait for cursor transition
        await page.screenshot(path='screenshot_focus_1.png')

        # Focus a button and take screenshot
        # Tabbing order: Inicio, Proyectos, Sobre mí, Contacto, Comenzar ahora
        for _ in range(4):
            await page.keyboard.press('Tab')
        await asyncio.sleep(0.5)
        await page.screenshot(path='screenshot_focus_button.png')

        await browser.close()

asyncio.run(main())
