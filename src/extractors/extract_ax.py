async def extract_ax(page):
    return await page.accessibility.snapshot()