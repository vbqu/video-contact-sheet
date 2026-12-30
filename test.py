"""FrameAtlas offline browser tests by vbqu."""
import os
import subprocess
import tempfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def png(page, button):
    with page.expect_download() as save:
        page.click(button)
    with Image.open(save.value.path()) as image:
        return image.convert('RGB')


def run(folder):
    clip = folder / 'portrait.webm'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'lavfi', '-i',
                    'color=red:size=180x320:rate=10:d=2', '-f', 'lavfi', '-i',
                    'color=blue:size=180x320:rate=10:d=2', '-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1:a=0', '-c:v','libvpx', str(clip)], check=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page(viewport={'width':1400,'height':910})
        page.set_default_timeout(10000)
        page_errors = []
        page.on('pageerror', lambda e: page_errors.append(str(e)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        page.context.set_offline(True)
        page.wait_for_selector('#download:enabled')
        assert page.locator('.tile').count() == 9
        page.screenshot(path='preview.png', full_page=True)
        assert png(page, '#download').size == (1480,912)
        page.set_input_files('#file',clip)
        page.get_by_text('portrait.webm',exact=True).wait_for()
        page.wait_for_selector('#download:enabled')
        page.select_option('#cols','2')
        page.select_option('#rows','1')
        page.select_option('#size','240')
        page.uncheck('#heading')
        page.uncheck('#times')
        page.click('#build')
        page.wait_for_selector('#download:enabled')
        sheet=png(page,'#download')
        assert sheet.size == (510,447), sheet.size
        assert sheet.getpixel((100,100))[0] > 230
        assert sheet.getpixel((350,100))[2] > 230
        page.get_by_role('button',name='Edit frame 1',exact=True).click()
        page.wait_for_selector('#replace:enabled')
        page.locator('#seek').press('End')
        page.wait_for_selector('#saveStill:enabled')
        still=png(page,'#saveStill')
        assert still.size == (180,320)
        assert still.getpixel((40,40))[2] > 230
        page.click('#replace')
        assert png(page,'#download').getpixel((100,100))[2] > 230
        page.fill('#start','5')
        page.click('#build')
        assert page.is_disabled('#download')
        page.click('#demo')
        page.set_viewport_size({'width':375, 'height':812})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not page_errors, page_errors
        browser.close()


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        run(Path(tmp))
    print('FrameAtlas tests passed.')
