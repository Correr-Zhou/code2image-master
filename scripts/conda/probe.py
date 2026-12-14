"""Real small Python drawing/readback probe for the complete bundle."""
import importlib.metadata as metadata
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
a = np.full((48, 64, 3), 240, dtype=np.uint8)
a[10:30, 10:40] = [35, 110, 80]
im = Image.fromarray(a); ImageDraw.Draw(im).ellipse((25, 8, 52, 36), fill=(190, 80, 50))
im.save(out / 'pillow-numpy.png')
assert np.asarray(Image.open(out / 'pillow-numpy.png'))[15, 15].tolist() == [35, 110, 80]
fig, ax = plt.subplots(figsize=(2, 1.5), dpi=80); ax.plot([0, 1, 2], [0, 1, .3]); ax.set_title('Drawing probe')
fig.savefig(out / 'matplotlib.png'); plt.close(fig)
assert Image.open(out / 'matplotlib.png').size == (160, 120)
plotted = np.asarray(Image.open(out / 'matplotlib.png').convert('RGB'), dtype=np.int16)
assert np.count_nonzero(plotted[:, :, 2] - plotted[:, :, 0] > 60) > 20, 'Matplotlib blue line must produce pixels'
font_checks = {}
if len(sys.argv) > 2:
    sys.path.insert(0, str(Path(__file__).resolve().parent/'scripts'))
    from font_support import inspect_font
    fonts = json.loads(Path(sys.argv[2]).read_text())['entries']
    manifest = {entry['id']: entry for entry in json.loads((Path(__file__).resolve().parent/'fonts/manifest.json').read_text())['fonts']}
    assert set(fonts) == {'noto-sans-sc-regular', 'dejavu-sans-regular'}
    for identifier, text in [('noto-sans-sc-regular','修理铺里的光'), ('dejavu-sans-regular','Workshop 12')]:
        file=Path(fonts[identifier]['path']); result=inspect_font(file,text)
        assert result['fontSha256'] == manifest[identifier]['font']['sha256'], 'Font resource hash mismatch: ' + identifier
        license_file = Path(fonts[identifier]['licensePath'])
        assert hashlib.sha256(license_file.read_bytes()).hexdigest() == manifest[identifier]['license']['sha256'], 'Font license hash mismatch: ' + identifier
        assert result['coverage']=='complete'
        image=Image.new('RGB',(400,100),'white'); draw=ImageDraw.Draw(image)
        draw.text((16,12),text,font=ImageFont.truetype(str(file),36),fill='black')
        image.save(out/('font-'+identifier+'.png'))
        assert np.count_nonzero(np.asarray(image)[:,:,0]<128)>100
        font_checks[identifier]={'cmap':'complete','fileSha256':result['fontSha256'],'text':text,'rendered':True,'shaping':'not-measured'}
print(json.dumps({'pillow': metadata.version('Pillow'), 'numpy': np.__version__, 'matplotlib': matplotlib.__version__, 'drawing': 'passed','fonts':font_checks}))
