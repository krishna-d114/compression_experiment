from playwright.async_api import async_playwright

async def fetch_page(url:str):
    playwright = await async_playwright().start.start()
    browser = await playwright.chromium.launch(headless = True)
    page =  await browser.new_page()
    await page.goto(url,wait_until = "networkidle")
    return playwright,browser,page