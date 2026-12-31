# Video Contact Sheet · FrameAtlas

**See a whole video at a glance. Replace a single bad frame without rebuilding the grid.** A browser tool by [vbqu](https://github.com/vbqu).

[Download FrameAtlas](https://github.com/vbqu/video-contact-sheet/archive/refs/heads/main.zip) · [MIT license](LICENSE)

![FrameAtlas showing nine timestamped frames of an illustrated sunset](preview.png)

## From a video to a contact sheet

Extract the ZIP and open **index.html**. The illustrated demo works immediately. No installation, account, backend or external assets are required.

1. Drop a local video onto the page. A portrait clip keeps its aspect ratio.
2. Set the grid and time range in seconds. Click **Resample frames**.
3. Click any tile to scrub to a better shot. Choose **Replace** to update just that tile, or **Save still** for a full-resolution PNG without a label.
4. Choose the export width per tile. Toggle the title and timestamps, then click **Save sheet**.

For a 60-second trailer, try three columns and two rows. FrameAtlas samples the center of each equal time interval at 5, 15, 25, 35, 45 and 55 seconds. Replacing a shot does not move the other tiles. Changing the grid or time range clears manual picks.

## Local playback

All processing happens in the active browser tab. The app uses the browser's video decoder and a canvas. No video bytes leave the app through a network request. The source filename stays out of the exported image unless you enter it as a title.

- Browser codec support determines which MP4, WebM and other containers play.
- Times indicate requested seek positions, not exact frame numbers. Very short clips can produce repeated frames. Audio is not played.
- Inputs are limited to 34 megapixels per frame with a height-to-width ratio of 5 or less. PNG sheets are limited to 24 megapixels and 12,000 pixels in height.
- The mobile preview uses two columns for legibility. The downloaded PNG uses your chosen grid.

## Optional Windows setup

Extract the entire archive and run **Install.cmd** to add FrameAtlas to your Start menu. This copies the HTML app into your user profile. The scripts are unsigned. Opening index.html directly also works.

To uninstall, delete these paths.

- `%LOCALAPPDATA%\Programs\FrameAtlas`
- `%APPDATA%\Microsoft\Windows\Start Menu\Programs\FrameAtlas.cmd`

## Test the app

Install Python 3 and FFmpeg with libvpx support, then run these commands from the project directory.

~~~sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
~~~

The test generates a two-color portrait clip and verifies the exported pixels, dimensions, tile replacement, single-frame export, invalid ranges and narrow layout. It refreshes preview.png. Set CHROMIUM to override the browser executable.

Tested offline in Chromium on Linux. Windows setup has not been tested on Windows.

MIT · vbqu
