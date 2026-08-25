# -*- coding: utf-8 -*-
# 增强版两帧预览：t=8.5 黄河段 / t=25 太行山汲县段
import sys, asyncio
from playwright.async_api import async_playwright

URL_BASE = 'http://127.0.0.1:8765/yongji-demo.html'
OUT = r'D:\desktop\china-antique-maplibre\china-antique-maplibre\tuner\_verify'

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=['--use-gl=angle'])
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('console', lambda m: errors.append('console-error: ' + m.text) if m.type == 'error' else None)

        for t, name in [(8.5, 'enh-t8.5-huanghe'), (25.0, 'enh-t25-taihang')]:
            await page.goto(f'{URL_BASE}?t={t}', wait_until='domcontentloaded')
            try:
                await page.wait_for_function('window.__seekReady === true', timeout=60000)
            except Exception:
                print(f'[{name}] seekReady TIMEOUT; __map=', await page.evaluate('!!window.__map'))
            ok = await page.evaluate('!!window.__map')
            print(f'[{name}] __map={ok} t={t}s errors={errors[-3:] if errors else "none"}')
            await page.screenshot(path=OUT + '\\_' + name + '.jpg', type='jpeg', quality=92)
            print(f'[{name}] saved')
        await browser.close()

asyncio.run(main())
