"""Generate real workbooks with the app and validate before packaging."""
from pathlib import Path
import os, sys, json
from openpyxl import load_workbook
from playwright.sync_api import sync_playwright

work, version = Path(sys.argv[1]), sys.argv[2]
def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)

pwa = work / 'pwa'
for icon in json.loads((pwa / 'manifest.webmanifest').read_text())['icons']:
    check((pwa / icon['src']).is_file(), 'Missing icon')
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    page = browser.new_page(locale='zh-CN')
    page.set_default_timeout(12000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    for file in [pwa / 'index.html', work / 'LingLong-WMS.html']:
        page.goto(file.as_uri())
        page.get_by_role('button', name='恢复示例仓库', exact=True).wait_for()
        check(page.title() == 'LingLong WMS · V'+version, 'Wrong version')
    for name, action in [('Template','out(true)'),('Delta','deltaTemplate(true)')]:
        path = work / f'LingLong-{name}.xlsx'
        with page.expect_download() as download:
            page.evaluate(action)
        download.value.save_as(path)
        page.locator('#busy').wait_for(state='hidden')
        book = load_workbook(path)
        check(version in str(list(book['README'].values)[:3]), 'Template version')
        for sheet in ['电阻','电容','电感']:
            cols = [c.value for c in book[sheet][1]]
            check(cols[:3] == (['操作','库位','数量'] if name=='Delta' else ['库位','数量','目标库存']), 'Columns')
        if name == 'Delta':
            check('未绑定仓库' in str(book['README']['C2'].value), 'Warehouse binding')
            check(book['电阻'].data_validations.dataValidation[0].formula1 == '"ADD,UPDATE,DELETE,IN,OUT"', 'Actions')
    if not page.locator('dialog[open]').count():
        page.locator('[onclick="files()"]').click()
    page.get_by_role('button',name='恢复示例仓库',exact=True).click()
    page.get_by_role('button',name='库存管理',exact=True).click()
    page.locator('.search input').fill('100 0603')
    page.wait_for_function("document.querySelectorAll('#results .line').length===2")
    check(not errors, errors)
    browser.close()
