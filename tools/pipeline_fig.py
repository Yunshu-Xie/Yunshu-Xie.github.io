"""Styled pipeline figure for the website (zh/ja/en).
Layout: tall reference on the left spanning both rows; row 1: 1 template (front/back) -> 2 model colors;
row 2 (right to left): 3 skin <- (down from 2), 4 any angle <- 3, plus a dashed reference -> 4 arrow.
Colours and type follow the site's style.css; labels keep the original wording in full."""
from PIL import Image, ImageDraw, ImageFont
import sys
pipe = Image.open(sys.argv[1]).convert('RGB'); demo = Image.open(sys.argv[2]).convert('RGB'); out_dir = sys.argv[3]
INK, MUTED, FAINT, RULE, ACCENT = (22, 26, 38), (93, 100, 121), (110, 170, 205), (211, 216, 229), (194, 62, 104)   # site palette: text, dim, sky, line, sakura
CJK_M = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
CJK_R = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
INTER_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
INTER_R = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
T, S = 32, 25                       # title / secondary sizes
SS = 4                              # supersampling for vector bits
body = pipe.crop((0, 36, pipe.width, pipe.height)); BH = body.height
REF = demo.crop((11, 30, 360, 509))
row1 = body.crop((0, 0, 375, BH)), body.crop((425, 0, 780, BH))      # step 1 cells, step 2 cells (their arrow removed)
s3, s4 = body.crop((835, 0, 1066, BH)), body.crop((1122, 0, 1452, BH))
# (number, title, secondary) per step; the reference has no number
L = {
 'zh': dict(font=(CJK_M, CJK_R), ref='参考图', steps=[('1', '灰色模板', '（固定机位）'), ('2', '生图模型上色', ''), ('3', '算法回投成皮肤', ''), ('4', '任意角度都成立', '')], sub=['正面', '背面']),
 'ja': dict(font=(CJK_M, CJK_R), ref='参考画像', steps=[('1', '灰色テンプレート', '（固定カメラ）'), ('2', '画像生成モデルが\n着色', ''), ('3', 'アルゴリズムで\nスキンに逆投影', ''), ('4', 'どの角度から\n見ても成立', '')], sub=['正面', '背面']),
 'en': dict(font=(INTER_M, INTER_R), ref='Reference', steps=[('1', 'Gray template', '(fixed camera)'), ('2', 'Image model\ncolors it', ''), ('3', 'Algorithm\nprojects it back\ninto a skin', ''), ('4', 'Holds up from\nany angle', '')], sub=['Front', 'Back']),
}
PAD, GAP, HEAD, ROWGAP, AG = 24, 56, 0, 0, 96
def head_h(steps):  # label block height: title lines (+ secondary line)
    return max(44 * (s[1].count('\n') + 1) + (34 if s[2] else 0) for s in steps) + 14
for lang, cfg in L.items():
    fM, fR = cfg['font']
    FT, FS2, FN = ImageFont.truetype(fM, T), ImageFont.truetype(fR, S), ImageFont.truetype(INTER_SB, T)
    FSUB = ImageFont.truetype(fR, 22)
    h1, h2 = head_h(cfg['steps'][:2]), head_h(cfg['steps'][2:])
    top = 20
    r1y = top + h1                                  # row-1 images top
    subh = 30                                       # 正面/背面 line
    downh = 76                                      # down arrow space
    r2h = r1y + BH + subh + downh                   # row-2 label top
    r2y = r2h + h2
    H = r2y + BH + 20
    rh = H - 20 - r1y                               # reference spans both rows
    ref = REF.resize((round(REF.width * rh / REF.height), rh), Image.LANCZOS)
    off = PAD + ref.width + GAP
    x1, x2 = off, off + 375 + 60                    # step 1, step 2 (gap holds a fresh arrow)
    W = x2 + row1[1].width + PAD
    c2 = x2 + row1[1].width // 2
    x3 = c2 - s3.width // 2; x4 = x3 - AG - s4.width
    im = Image.new('RGB', (W, H), 'white')
    im.paste(row1[0], (x1, r1y)); im.paste(row1[1], (x2, r1y))
    im.paste(s3, (x3, r2y)); im.paste(s4, (x4, r2y))
    # rounded reference with a hairline frame
    mask = Image.new('L', (ref.width * SS, rh * SS), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, ref.width * SS - 1, rh * SS - 1), 10 * SS, fill=255)
    im.paste(ref, (PAD, r1y), mask.resize(ref.size, Image.LANCZOS))
    # vector layer (supersampled)
    V = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); v = ImageDraw.Draw(V)
    k = SS
    v.rounded_rectangle((PAD * k, r1y * k, (PAD + ref.width) * k, (r1y + rh) * k), 10 * k, outline=RULE + (255,), width=2 * k)
    def line(p, q, dashed=False, w=3):
        (xa, ya), (xb, yb) = p, q
        if not dashed:
            v.line((xa * k, ya * k, xb * k, yb * k), fill=FAINT + (255,), width=w * k); return
        n = int(((xb - xa) ** 2 + (yb - ya) ** 2) ** .5 // 14)
        for i in range(n):
            if i % 2: continue
            t0, t1 = i / n, min((i + 1) / n, 1)
            v.line(((xa + (xb - xa) * t0) * k, (ya + (yb - ya) * t0) * k, (xa + (xb - xa) * t1) * k, (ya + (yb - ya) * t1) * k), fill=FAINT + (255,), width=w * k)
    def head(tip, d):  # open chevron arrow head; d = unit direction
        dx, dy = d; L_ = 14
        a = (tip[0] - dx * L_ - dy * L_ * .8, tip[1] - dy * L_ + dx * L_ * .8)
        b = (tip[0] - dx * L_ + dy * L_ * .8, tip[1] - dy * L_ - dx * L_ * .8)
        v.line((a[0] * k, a[1] * k, tip[0] * k, tip[1] * k, b[0] * k, b[1] * k), fill=FAINT + (255,), width=3 * k, joint='curve')
    def arrow(p, q, dashed=False):
        line(p, q, dashed); dx, dy = q[0] - p[0], q[1] - p[1]; n = (dx * dx + dy * dy) ** .5
        head(q, (dx / n, dy / n))
    mid1 = r1y + 112                                # the renders' torso height
    arrow((x1 + 375 + 8, mid1), (x2 - 6, mid1))                               # 1 -> 2
    arrow((c2, r1y + BH + subh + 10), (c2, r2h - 12))                         # 2 -> 3 (down)
    mid2 = r2y + 112
    arrow((x3 - 14, mid2), (x4 + s4.width + 8, mid2))                         # 3 -> 4 (left)
    arrow((PAD + ref.width + 12, mid2), (x4 - 10, mid2), dashed=True)         # reference -> 4
    im.paste(V.resize((W, H), Image.LANCZOS), (0, 0), V.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(im)
    def label(x, y, num, title, sec):
        if num:
            d.text((x, y), num, font=FN, fill=ACCENT); x += d.textlength(num, font=FN) + 12
        lines = title.split('\n')
        for i, l in enumerate(lines): d.text((x, y + 44 * i), l, font=FT, fill=INK)
        if sec: d.text((x, y + 44 * len(lines)), sec, font=FS2, fill=MUTED)
    d.text((PAD, top), cfg['ref'], font=FT, fill=INK)
    st = cfg['steps']
    label(x1 + 4, top, *st[0]); label(x2 + 4, top, *st[1])
    label(x4 + 4, r2h, *st[3]); label(x3 + 4, r2h, *st[2])
    for cx, t in zip([x1 + 75, x1 + 306], cfg['sub']):
        d.text((cx - d.textlength(t, font=FSUB) / 2, r1y + BH - 10), t, font=FSUB, fill=MUTED)
    # sanity: labels must not run into each other
    for (xa, w_max, txt) in [(x1, x2 - x1 - 20, st[0][1]), (x4, x3 - x4 - 20, st[3][1]), (x2, W - PAD - x2, st[1][1]), (x3, W - PAD - x3, st[2][1])]:
        assert 4 + d.textlength('4', font=FN) + 12 + max(d.textlength(l, font=FT) for l in txt.split('\n')) <= w_max, (lang, txt)
    im.save(f'{out_dir}/skin-pipeline-{lang}.png', optimize=True); print(lang, im.size)
