#!/usr/bin/env python3
"""Build the two hub reels from the same themed card images used by the pages."""
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'site' / 'assets'
CARDS = ASSETS / 'cards'
from media import PROJECTS


def font(size, bold=False):
    for path in ([ '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' ] if bold else [ '/System/Library/Fonts/Menlo.ttc', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf' ]):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise RuntimeError('Install Arial or DejaVu Sans fonts to build the reels')

def build(theme, folder):
    light = theme == 'light'
    background, text, secondary, line, accent = (('#f4ede0', '#241d2e', '#5d536e', '#b3a38b', '#13685f') if light else ('#141122', '#f6f1e6', '#b6add6', '#483d74', '#5cc9bc'))
    frames = []
    for index, (_, light_file, dark_file, title, subtitle) in enumerate(PROJECTS):
        canvas = Image.new('RGB', (960, 608), background)
        with Image.open(CARDS / (light_file if light else dark_file)) as card:
            canvas.paste(card.convert('RGB'), (0, 0))
        draw = ImageDraw.Draw(canvas)
        draw.line((0, 540, 960, 540), fill=line, width=2)
        draw.text((22, 550), title, font=font(24, True), fill=text)
        draw.text((22, 580), subtitle, font=font(15), fill=secondary)
        draw.text((786, 565), f'{index + 1:02}/{len(PROJECTS):02}', font=font(15), fill=accent)
        for n in range(len(PROJECTS)):
            x = 840 + n * 14
            draw.ellipse((x, 570, x + 8, 578), fill=accent if n == index else line)
        frame = folder / f'{theme}-{index:02}.png'
        canvas.save(frame)
        frames.append(frame)
        if index == 0:
            canvas.save(ASSETS / ('hero-showcase.webp' if light else 'hero-showcase-dark.webp'), 'WEBP', quality=84, method=6)
    inputs = []
    for frame in frames:
        inputs.extend(['-loop', '1', '-t', '2.30625', '-i', str(frame)])
    filters = []
    previous = '[0:v]'
    for n in range(1, len(frames)):
        dest = '[out]' if n == len(frames) - 1 else f'[v{n}]'
        filters.append(f'{previous}[{n}:v]xfade=transition=fade:duration=0.35:offset={n * 1.95625:.5f}{dest}')
        previous = dest
    output = ASSETS / ('hero-showcase.mp4' if light else 'hero-showcase-dark.mp4')
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(filters), '-map', '[out]', '-t', '16', '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'main', '-crf', '26', '-movflags', '+faststart', '-an', str(output)], check=True)

if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        for theme in ('light', 'dark'):
            build(theme, Path(tmp))
