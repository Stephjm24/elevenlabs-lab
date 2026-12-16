import sys, re, glob, os, shutil, zipfile
from PIL import Image
src_dir, out_pptx, v1, v2 = sys.argv[1:5]
REPL = [
 ('What can Copilot help you do at CUH?', 'What can Copilot help you do at work?'),
 ('Copilot at CUH · Chief Nurse Directorate', 'Copilot · Chief Nurse Directorate'),
 ('Availability at CUH is still being confirmed', 'Local availability is still being confirmed'),
 ('Availability at CUH not yet confirmed', 'Local availability not yet confirmed'),
 ('schedule prompts at CUH.', 'schedule prompts here.'),
 ('Request it through the CUH ServiceNow request desk', 'Request it through the ServiceNow request desk'),
 ('At CUH: Premium to build', 'Here: Premium to build'),
 ('At CUH, building', 'Here, building'),
 ('At CUH you need', 'Here you need'),
 ('at CUH it&apos;s', 'here it&apos;s'),
 ('what&apos;s available at CUH', 'what&apos;s available to us'),
 ('available to everyone at CUH', 'available to everyone here'),
 ('name="CUH ', 'name="'),
 ('"CUH Copilot"', '"Copilot"'),
]
VALUES = {'Together', 'Safe', 'Kind', 'Excellent'}
logo_targets = set()
for f in glob.glob(f'{src_dir}/**/*.xml', recursive=True) + glob.glob(f'{src_dir}/**/*.rels', recursive=True):
    s = open(f, encoding='utf8').read(); o = s
    if f.endswith('.xml'):
        # drop the CUH logo picture
        def droppic(m):
            return '' if 'Cambridge University Hospitals' in m.group(0) else m.group(0)
        s = re.sub(r'<p:pic>.*?</p:pic>', droppic, s, flags=re.S)
        # drop values-line text boxes
        def dropsp(m):
            txt = ''.join(re.findall(r'<a:t>([^<]*)</a:t>', m.group(0))).strip()
            return '' if txt in VALUES else m.group(0)
        s = re.sub(r'<p:sp>(?:(?!<p:sp>).)*?</p:sp>', dropsp, s, flags=re.S)
        for a, b in REPL: s = s.replace(a, b)
    if s != o: open(f, 'w', encoding='utf8').write(s)
# blank out logo image files (any copy of the brand PNG)
import hashlib
logo_md5 = '41a41bdfb5a4ed6d8c427333d4d4ad95'
for f in glob.glob(f'{src_dir}/ppt/media/*.png'):
    if hashlib.md5(open(f,'rb').read()).hexdigest() == logo_md5:
        Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(f)
# paint the logo and values line out of full-HD video poster frames (same layout as the films' title cards)
import numpy as np
for f in glob.glob(f'{src_dir}/ppt/media/*.png'):
    im = Image.open(f)
    if im.size != (1920, 1080): continue
    a = np.asarray(im.convert('RGB')).copy()
    p = a[1000, 1450].astype(int)
    if p[2] - p[0] > 120:   # the solid blue block of the title card
        a[30:745, 1575:1830] = 255
        Image.fromarray(a).save(f)
        print('poster cleaned:', f)
# swap embedded films
m1, m2 = f'{src_dir}/ppt/media/media-2-1.mp4', f'{src_dir}/ppt/media/media-12-1.mp4'
if os.path.exists(m1): shutil.copy(v1, m1)
if os.path.exists(m2): shutil.copy(v2, m2)
# leftover mentions report
left = []
for f in glob.glob(f'{src_dir}/**/*.xml', recursive=True):
    for m in re.finditer(r'.{0,40}(CUH|Cambridge).{0,40}', open(f, encoding='utf8').read()):
        left.append((f, m.group(0)))
print('leftover:', left)
# rezip, [Content_Types].xml first
names = []
for root, _, files in os.walk(src_dir):
    for fn in files:
        p = os.path.join(root, fn); names.append(os.path.relpath(p, src_dir))
names.sort(key=lambda n: (n != '[Content_Types].xml', n))
with zipfile.ZipFile(out_pptx, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.write(os.path.join(src_dir, n), n, compress_type=zipfile.ZIP_STORED if n.endswith('.mp4') else zipfile.ZIP_DEFLATED)
