"""DINHTUONG60s v0.96 release build: capitals v0.95 (marks v0.96c) + lowercase F, one font per weight.

  A2_WEIGHT=<w> python3 build96.py  ->  out/v096/DINHTUONG60s-<W>.otf / .ttf / .woff2

* Lowercase = lcfont.lowercase_set() (option F, spacing S1, Vietnamese marks R8/R8d lowered to the x-height, F12).
* Latin-1 / Ext-A lowercase that the Vietnamese composer does not cover (ä ë ï ö ü ÿ å ç š ž, ı) are composed by the
  SAME rule: the capital's own mark (diaeresis, ring, caron, cedilla), moved to the lowercase base:
  centred on the base, top marks lowered by XH − CAP (the caps mark zone moved to the x-height, F12).
* æ œ ø (lcfont F14) and þ ð ß (lc_extra R17-R19, v1.001) are true lowercase; nothing is typed as its capital any more,
  and the caps-only ccmp ß -> S S is gone.
* Kerning = out/lc96/kern_lc96f_<w>.json; the new letters join their base letter's class, then the S3 collision
  guard (ink gap >= 26 after kerning) is re-run for every pair that contains one of them.
"""
import os, sys, json, math, unicodedata
os.environ.setdefault('LC_OPT', 'f')
import lcfont as LF
import family as FM
import glyphs_c as GL
import kern, kern_style
import build_otf as BO
from geo import Glyph

W8 = LF.W8
STYLE = {'regular': 'Regular', 'medium': 'Medium', 'bold': 'Bold', 'extrabold': 'ExtraBold'}[W8]
OUTD = os.environ.get('OUTD') or os.path.join(BO.OUT, 'v096')
os.makedirs(OUTD, exist_ok=True)
PAIR_MIN = 26

CAPS = LF.CAPS
LO = LF.lowercase_set()
LO['ı'] = LF.BASE['ı']
EXTRA = 'äëïöüÿåçšž'


def from_caps(lo):
    cap = CAPS[lo.upper()]
    base = unicodedata.normalize('NFD', lo)[0]
    bg = LF.BASE['ı' if base == 'i' else base]
    g = Glyph('lc_uni%04X' % ord(lo), bg.body, bg.lsb, bg.rsb, ord(lo))
    g.ops = list(bg.ops); g.parts = [('base', list(bg.ops))]
    dx = bg.body / 2 - cap.body / 2
    for nm, ops in cap.parts[1:]:
        dy = -(LF.lcm.OV - GL.OV_C) if nm in ('cedilla', 'commabelow') else (LF.lcm.XH - GL.CAP)
        o = GL.shift_ops(ops, dx, dy)
        g.ops += o; g.parts.append((nm, o))
    FM._open_narrow(lo, g)                  # ï: the diaeresis overhangs the advance by <= 10 (caps Ï rule)
    return g


for c in EXTRA:
    LO[c] = from_caps(c)

# GF Latin Core lowercase (28/10): marks from the capitals (F12: lowercase marks follow the caps), lowered to the x-height
CORE_FC = 'āċčēėěġīňőřūůűżẁẃẅķļņşșț'
for c in CORE_FC:
    LO[c] = from_caps(c)


def core_lc(c):
    import latin_core_c as LC
    lv, lh = LF.B.v, LF.B.h
    if c in 'ąęįų':                                # R8k: ogonek from the rightmost foot of the lowercase base
        # SD1 (1.004): į keeps the dot of i (it was drawn on ı); the ogonek is a mark below, the dot stays
        bg = LF.BASE[unicodedata.normalize('NFD', c)[0]]
        o = LC.ogonek_on(bg.ops, bg.body, base=unicodedata.normalize('NFD', c)[0])
        nm = 'ogonek'
    elif c in 'ďľť':                               # R8m: vertical caron right of the stem, top on the stem's top
        b0 = unicodedata.normalize('NFD', c)[0]
        bg = LF.BASE[b0]
        xs_r = LC.ink_x_at(bg.ops, LF.lcm.ASC - 60, 'r') if b0 in 'dl' else LC.ink_x_at(bg.ops, LF.lcm.XH + 60, 'r')
        top = LF.lcm.ASC if b0 in 'dl' else LC.bounds(bg.ops)[3]
        sc = 0.85
        if b0 == 't':
            # R8m-t (1.004): on t the comma came down onto the crossbar (ť was one contour, 0 u gap; rule >= 38).
            # It now stands ABOVE the x-height, MARK_GAP over it, top on the ascender like ď ľ, scaled to that room
            # (Regular ~170 u; Inter / Liberation / DejaVu / Carlito: 155-185 u, bottom 22-83 over the x-height)
            top = LF.lcm.ASC
            h85 = LC.bounds(LC.mk_vcaron(0.85)); h85 = h85[3] - h85[1]
            sc = 0.85 * (LF.lcm.ASC - LF.lcm.XH - LC.MARK_GAP) / h85
        o = LC.vcaron_on(xs_r, top, sc)
        nm = 'vcaron'
    elif c == 'ģ':                                 # R8l: the comma turned above (no room under the g)
        bg = LF.BASE['g']
        o = GL.shift_ops(LC.mk_commaturned(), bg.body / 2, LF.ZONE)
        nm = 'commaturned'
    elif c == 'ł':                                 # R8n: the Ł slash at the lowercase horizontal (0.9 h)
        bg = LF.BASE['l']
        o = [LC.slash_bar(-60, lv + 110, 0.62 * LF.lcm.XH, 0.9 * lh)]
        nm = 'slash'
    elif c == 'ħ':                                 # R8o: the đ bar mirrored on the h's stem
        bg = LF.BASE['h']
        yb = max((LF.lcm.XH + LF.lcm.ASC) / 2 - lh * 0.45, LF.lcm.XH + getattr(LF.lcm, 'OV', 0) + 0.5 * 93)
        yb = min(yb, LF.lcm.ASC - 0.9 * lh - 40)
        if abs(yb + 0.9 * lh - 700) < 4:             # W1-e (QA alignment): a top edge within 4 u of the cap height sits ON it
            yb = 700 - 0.9 * lh
        o = [('add', GL.rect(-25, yb, lv + 120, yb + 0.9 * lh))]
        nm = 'bar'
    else:
        return None
    g = Glyph('lc_uni%04X' % ord(c), bg.body, bg.lsb, bg.rsb, ord(c))
    g.ops = list(bg.ops) + o; g.parts = [('base', list(bg.ops)), (nm, o)]
    b = LC.bounds(o)
    if b[2] > bg.body + bg.rsb - 20:              # a mark reaching past the advance widens it (ď ľ ť)
        g.rsb = b[2] - bg.body + 30
    if b[0] < -bg.lsb + 20:
        g.lsb = -b[0] + 30
    FM._open_narrow(c, g)
    return g


for c in 'ąęįųďľťģłħ':
    LO[c] = core_lc(c)
LO['ȷ'] = LF.BASE['ȷ']
EXTRA = EXTRA + CORE_FC + 'ąęįųďľťģłħȷ'

# R17-R19 (v1.001, 29/10 'ß -> SS'): þ ð ß drawn from the lowercase modules (lc_extra), sides from the tuned base
# letters (þ = p's, ð = o's, ß = h's left / b's right), free ends flared like every lowercase letter (R4b)
import lc_extra as LX
import flare
LX_SIDES = {'þ': ('p', 'p'), 'ð': ('o', 'o'), 'ß': ('h', 'b')}
for ch, fn in (('þ', LX.g_thorn), ('ð', LX.g_eth), ('ß', LX.g_germandbls)):
    gd = fn(LF.B)
    sl, sr = LX_SIDES[ch]
    g = Glyph('lc_uni%04X' % ord(ch), gd['body'], LF.BASE[sl].lsb, LF.BASE[sr].rsb, ord(ch))
    g.ops = list(gd['ops'])
    if os.environ.get('FLARE_ALL', '1') == '1':
        flare.apply(g, (0, LF.lcm.XH, LF.lcm.ASC, LF.lcm.DESC), LF.B.fl)
    LO[ch] = g
FM.CASE_MULTI.clear()                    # R19: ß is its own letter: no ccmp ß -> S S
G = dict(CAPS); G.update(LO)


def seq_acute(seq, base, ref, ref_base, y_probe):
    """R8p (fontspector shape_languages, Dutch 'ÍJ́ íj́'): J́ / j́ = the J / dotless j with the house acute of Í / í, its
    axis moved from the I / ı stem centre onto the J / j stem centre (measured on the ink at y_probe)."""
    import latin_core_c as LC
    bg, rg = G[base], G[ref]
    acute = [o for nm, o in rg.parts if nm == 'acute'][0]
    rb = G[ref_base]
    c_ref = (LC.ink_x_at(rb.ops, y_probe, 'l') + LC.ink_x_at(rb.ops, y_probe, 'r')) / 2
    c_j = (LC.ink_x_at(bg.ops, y_probe, 'l') + LC.ink_x_at(bg.ops, y_probe, 'r')) / 2
    o = GL.shift_ops(acute, c_j - c_ref, 0)
    g = Glyph(seq, bg.body, bg.lsb, bg.rsb, None)
    g.ops = list(bg.ops) + o; g.parts = [('base', list(bg.ops)), ('acute', o)]
    b = __import__('latin_core_c').bounds(o)
    if b[0] < -bg.lsb + 20:
        g.lsb = -b[0] + 20
    G[seq] = g


seq_acute('J\u0301', 'J', 'Í', 'I', GL.CAP - 20)
seq_acute('j\u0301', 'ȷ', 'í', 'ı', LF.lcm.XH - 20)
for lo in list(FM.CASE_ALIAS):
    if lo in G:
        del FM.CASE_ALIAS[lo]
ALIASED = ''.join(sorted(FM.CASE_ALIAS))

# ---- kerning: lc96f + new letters in their base classes + collision guard
K = json.load(open(os.path.join(BO.OUT, 'lc96', f'kern_lc96f_{W8}.json')))
NEWK = {c: {'ı': 'i', 'ł': 'l', 'ħ': 'h', 'ȷ': 'j'}.get(c, unicodedata.normalize('NFD', c)[0]) for c in EXTRA + 'ı'}
for c, b in NEWK.items():
    for side, fn in (('classesL', kern_style.kclassL), ('classesR', kern_style.kclass)):
        cls = fn(b)
        if cls in K[side]:
            if c not in K[side][cls]:
                K[side][cls].append(c)
        elif b in K[side]:
            K[side][b].append(c)


for c, (sl, sr) in LX_SIDES.items():    # R17-R19: each side kerns with the base letter whose side it copies
    NEWK[c] = sl
    for side, fn, b in (('classesL', kern_style.kclassL, sr), ('classesR', kern_style.kclass, sl)):
        cls = fn(b)
        tgt = cls if cls in K[side] else b
        K[side].setdefault(tgt, [b])                 # a base letter without a class gets one (b p): its pairs keep their key
        if c not in K[side][tgt]:
            K[side][tgt].append(c)


def cls_of(side, ch):
    for k, mem in K[side].items():
        if ch in mem:
            return k
    return ch


def kv(a, b):
    if a + b in K['exceptions']:
        return K['exceptions'][a + b]
    return K['pairs'].get(cls_of('classesL', a) + cls_of('classesR', b), 0)


TONEM = set('̣́̀̉̃')
toned = lambda c: bool(set(unicodedata.normalize('NFD', c)[1:]) & TONEM)
kern.MASK.clear()
letters = [c for c in G if len(c) == 1 and c.isalpha()]
added = 0

# K3 (28/10 15:41 'kiểm tra lại kerning của tất cả các cặp chữ'; designer chose 'sửa theo luật'): reference envelope.
# Every base pair (A-Z a-z 0-9 . , : ; ! ? - ' " ( ) & /) is measured as optical white minus its reference pair
# (nn / HH / Hn / 00), in x-heights, against Inter, Liberation, DejaVu, Carlito and Poppins (Regular + Bold):
# never tighter than the tightest reference; never looser than the loosest unless the ink floor (26) holds it open.
# The values (absolute kerning per class pair / exception) are solved from the built font by k3_gen.py.
K3F = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'k3_{W8}.json')
if os.environ.get('K3', '1') == '1' and os.path.exists(K3F):
    K3 = json.load(open(K3F))
    for key, v in K3.get('pairs', {}).items():
        K['pairs'][key] = v
        aL, bR = key[0], key[1:]
        for la in K['classesL'].get(aL, [aL]):                 # an exception may not stay tighter than its new class value
            for rb in K['classesR'].get(bR, [bR]):
                if la + rb in K['exceptions'] and K['exceptions'][la + rb] < v:
                    K['exceptions'][la + rb] = v
    for pr, v in K3.get('exceptions', {}).items():
        K['exceptions'][pr] = v
    # S1f: a side that (unkerned) is outside the references for MOST partners moves as spacing, on the base glyph and
    # every member of its class (accented forms keep the base's spacing)
    done_ids = set()
    # S1g (1.004, Bold ( 313 vs ) 288): a bracket's spacing is its partner's mirrored: a side moved on ( [ { moves the
    # opposite side of ) ] } (and back), unless the partner carries its own value.
    SIDES = dict(K3.get('sides', {}))
    for a, b in (('(', ')'), ('[', ']'), ('{', '}')):
        for p, q in ((a, b), (b, a)):
            if p in SIDES and q not in SIDES:
                SIDES[q] = [SIDES[p][1], SIDES[p][0]]
    for x, (dl, dr) in SIDES.items():
        for c, g in G.items():
            if len(c) != 1 or id(g) in done_ids:
                continue
            hit = False
            if dl and kern_style.kclass(c) == x:
                g.lsb += dl; hit = True
            if dr and kern_style.kclassL(c) == x:
                g.rsb += dr; hit = True
            if hit:
                done_ids.add(id(g))
    kern.MASK.clear()
    print('S1f sides', SIDES)
    print('K3 pairs', len(K3.get('pairs', {})), 'exceptions', len(K3.get('exceptions', {})))

# K4 (19/11 'kerning CD bị xa'): C's open right side read loose before every straight-sided capital (CD = CH = CE = CB
# ... = 1.49 / 1.30 / 1.42 x HH white, R / M / B) against the seven references' median 1.11-1.17 (Inter, Liberation,
# Carlito, DejaVu, Poppins, Work Sans, FreeSans): C (and its accented forms, by class) before B D E F H K L M N P R kerns
# to that median (CI already holds it). Only ever tightens a pair.
K4_C = {'regular': -35, 'medium': -30, 'bold': -25, 'extrabold': -20}[W8]   # absolute values (Medium already held -15 from K3)
for b in 'BDEFHKLMNPR':
    key = cls_of('classesL', 'C') + cls_of('classesR', b)
    if K['pairs'].get(key, 0) > K4_C:
        K['pairs'][key] = K4_C
print('K4 C + straight capitals', K4_C)

# S3b (28/10 full pair audit): the collision guard covers EVERY pair that can occur in text: letters, figures and
# punctuation, lowercase before a capital too (kA, kV, mA, McD), & ( ) / quotes, not only pairs with a new letter.
# Skipped: two toned letters side by side (never in Vietnamese), punctuation with punctuation.
PUNCT_G = [c for c in '&()[]{}/\\\'"‘’“”.,:;!?¿¡«»‹›-–—*@#%' if c in G]
FIGS = [c for c in G if len(c) == 1 and c.isdigit()]
pool = letters + FIGS + PUNCT_G
added3 = 0
for a in pool:
    for b in pool:
        if toned(a) and toned(b):
            continue
        if a in PUNCT_G and b in PUNCT_G:
            continue
        k = kv(a, b)
        gap = kern.raw_gap(G[a], G[b], -400, 1240, k)
        if gap < PAIR_MIN:
            K['exceptions'][a + b] = int(math.ceil((k + PAIR_MIN - gap) / 5.0)) * 5
            added3 += 1
print('S3b guard: pairs', len(pool) ** 2, 'exceptions added', added3)
for n in NEWK:
    for a, b in [(n, x) for x in letters] + [(x, n) for x in letters]:
        if (b.isupper() and a.islower()) or (toned(a) and toned(b)):
            continue
        k = kv(a, b)
        gap = kern.raw_gap(G[a], G[b], -400, 1240, k)
        if gap < PAIR_MIN:
            K['exceptions'][a + b] = int(math.ceil((k + PAIR_MIN - gap) / 5.0)) * 5
            added += 1
# R16b (31/10 'kerning số cặp 6 và 7 cần chỉnh lại cho gần hơn' -> 'nên làm tương đương 6 và 9'): the white of 67 equals
# that of 69, and 76 equals 96 (S1c white, profiles clamped 0.12 cap), nearest 5; ink gap kept >= 26
# (superseded by R16g, which kerns every figure pair against 0|0)
# R16c (31/10 'kerning chữ K và A nên gần lại' -> 'Regular 40, Bold 44'): capitals whose diagonals meet at one point
# (K A, X A, A X, A A, R A, R X, K V..Y, V W X Y with each other) were held open by the 26 floor (kern +5..+25) though the
# white opens into a V right above the contact. For these the feet / arm tips OVERLAP by R16C_OV (Regular 40, Medium 42,
# Bold 44) inside the body band; marks of accented forms still keep >= 26 from the other letter. Only ever tightens.
R16C_OV = {'regular': 40, 'medium': 42, 'bold': 44, 'extrabold': 46}[W8]
R16C_OV = -3 if W8 == 'regular' else R16C_OV   # R16c-c (20/11 'các cặp bị dính thì regular vừa đủ tách ra một chút
# xíu thôi, các weight kế tiếp chấp nhận bị dính'): Regular 3 apart, Medium / Bold overlap as in 1.007 (42 / 44)
# K1 (19/11 'tăng kerning của các cặp KA, WY, XA, XY, XX, WX lên một chút'): these six open by 15 from the R16c overlap
# (accented forms follow their base pair)
R16C_OPEN = {'KA': 15, 'WY': 15, 'XA': 15, 'XY': 15, 'XX': 15, 'WX': 15}
R16C_L, R16C_R = set('AKRVWXY'), set('AVWXY')
base_of = lambda c: unicodedata.normalize('NFD', c)[0]
held = {a + b for a in R16C_L for b in R16C_R if a in G and b in G and kv(a, b) > 0}
r16c = 0
for a in letters:
    for b in letters:
        if not (a.isupper() and b.isupper()) or base_of(a) + base_of(b) not in held or (toned(a) and toned(b)):
            continue
        k = kv(a, b)
        body = kern.raw_gap(G[a], G[b], 0, kern.CAP, k)
        kn = k - (body + R16C_OV)
        for y0, y1 in ((kern.CAP + 1, 1240), (-400, -1)):            # marks above the cap / below the baseline
            mg = kern.raw_gap(G[a], G[b], y0, y1, kn)
            if mg < PAIR_MIN:
                kn = max(kn, kn + PAIR_MIN - mg)
        kn = int(round(kn)) + R16C_OPEN.get(base_of(a) + base_of(b), 0)
        if kn < k:
            K['exceptions'][a + b] = kn
            r16c += 1
print('R16c point-contact pairs', len(held), sorted(held), 'exceptions', r16c)
# R16e (20/11 'back lại kerning cũ cho các cặp xéo song song như VA, AV, WA, AW, YA'): the pairs whose diagonals run
# parallel keep their 1.007 values in every weight (the lighter 1.008 shapes had opened them by 5); accented forms
# follow their base pair as far as their marks keep PAIR_MIN from the other letter
R16E = {'VA': (-85, -90, -90), 'AV': (-85, -90, -90), 'WA': (-75, -85, -85), 'AW': (-75, -85, -85),
        'YA': (-95, -100, -105), 'AY': (-95, -100, -105)}
r16e = 0
R16E_SET = {}
for a in letters:
    for b in letters:
        pb = base_of(a) + base_of(b)
        if pb not in R16E or not (a.isupper() and b.isupper()) or (toned(a) and toned(b)):
            continue
        kn = R16E[pb][{'regular': 0, 'medium': 1, 'bold': 2, 'extrabold': 2}[W8]]   # X1: Extra Bold as Bold
        for y0, y1 in ((kern.CAP + 1, 1240), (-400, -1)):
            mg = kern.raw_gap(G[a], G[b], y0, y1, kn)
            if mg < PAIR_MIN:
                kn = max(kn, kn + PAIR_MIN - mg)
        K['exceptions'][a + b] = int(round(kn)); R16E_SET[a + b] = int(round(kn)); r16e += 1
print('R16e parallel diagonal pairs (1.007 values):', r16e)
# R16d (01/11 'Kerning chữ F và các chữ còn lại hơi khít' -> QA, option A): every base pair (A-Z a-z 0-9 . , : ; ! ? -)
# is measured as S1c white over the CAP band for any pair with a capital (lowercase pairs over the x-height), normalised
# by HH / Hn / nH / nn / 00, against Inter, Poppins, Liberation, Carlito. A pair tighter than the tightest reference
# (by > 0.03) opens by the difference, nearest 5 up (k16d.json, solved from the 1.002 build). The old K3 pass measured
# capital + lowercase pairs in the x-height band only, so F T P K + lowercase lost the white above it (Fr / Fa 50-60
# units too tight). R16b (67 / 76) and R16c (diagonal pairs) are the designer's and stay. Accented forms follow their
# base pair. Only ever opens.
K16D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k16d.json')))[W8]
r16d = 0
for a in G:
    if len(a) != 1:
        continue
    for b in G:
        if len(b) != 1:
            continue
        dlt = K16D.get(base_of(a) + base_of(b))
        if not dlt or (toned(a) and toned(b)):
            continue
        K['exceptions'][a + b] = kv(a, b) + dlt
        r16d += 1
print('R16d base pairs', len(K16D), 'exceptions', r16d)
K['exceptions'].update(R16E_SET)   # R16e last: the 1.007 values already had R16d in them
# R16g (1.010, designer: 'Kiêm tra lại kerning các cặp số' -> 'Cân đều'): figures are SPACED (R16), not kerned by the
# letters' class kerning, which opened x3 / x5 by +25..+40 in Bold / Extra Bold (93 33 43: 1.32-1.39 x the 0|0 white).
# Measured unkerned, R16's spacing holds 80 % of the 100 figure pairs within +-10 % of their median S1c white (each
# side's profile clamped 0.12 cap from its own extreme, over the cap band). Only the pairs left loose by an open side
# - with 1 or 7, 74, 67 (11-20 % over) - are kerned: a pair over the median by more than R16G_TOL closes to the median,
# nearest 5, its ink kept R16G_MIN apart. Round pairs (00 10 18) measure under the median but read even, as S1c's
# round offsets say: they are not opened. Every figure pair gets an exception, 0 included, so no class pair applies
# between figures. Replaces R16b's fixed 67 / 76 values (set on the 1.008 widths).
import numpy as _np16
from geo import CAP
_sl16, _D16 = kern.band_rows(0, CAP), 0.12 * CAP
R16G_TOL, R16G_MIN = 0.08, 40
# R16g-c (1.010, designer, on the R16g proof: 'Kerning 24 hơi xa', '74 nữa' / '74 cần gần hơn', '94 luôn', '67 nữa', '69 hơi xa',
# '76'; '87 không sao'): the 0.12 cap depth does not see the deep wedge beside 4's open diagonal side or under 7's bar
# (24: 1.06 x the median, its ink 182 u apart in Regular) - as S1e found for r. The pairs the designer reads as apart
# (R16G_CLOSE) are measured DEEP (0.30 cap, S1e's depth) and close to the deep median of the figure pairs, ink still
# >= R16G_MIN. A deep measure for every pair (tried) also closed pairs the designer reads as even (87 at 1.23 x the deep
# median), so it is kept to these pairs; any other pair the designer marks joins the list.
R16G_CLOSE = ['24', '74', '94', '67', '76', '69']
_D16_DEEP = 0.30 * CAP
def _white16(a, b, D=None):
    D = _D16 if D is None else D
    lA, rA, aA = kern.mask(G[a]); lB, rB, aB = kern.mask(G[b])
    ra, lb = rA[_sl16], lB[_sl16]
    ra = _np16.where(_np16.isnan(ra), -1e9, ra); lb = _np16.where(_np16.isnan(lb), 1e9, lb)
    ra = _np16.maximum(ra, _np16.nanmax(rA[_sl16]) - D); lb = _np16.minimum(lb, _np16.nanmin(lB[_sl16]) + D)
    return float(_np16.mean(aA - ra + lb))
FIG16 = [d for d in '0123456789' if d in G]
_w16 = {a + b: _white16(a, b) for a in FIG16 for b in FIG16}
_wd16 = {a + b: _white16(a, b, _D16_DEEP) for a in FIG16 for b in FIG16}
_med16 = float(_np16.median(list(_w16.values())))
_medd16 = float(_np16.median(list(_wd16.values())))
# R16g-d (1.010, designer: 'kerning số giữa regular và bold không đều. bản bold kerning chuẩn hơn' -> 'làm theo bold'):
# the figure kerning is solved once, in Bold (R16g / R16g-c), and every other weight takes Bold's value for each pair
# (out/r16g_bold.json, written by the Bold build, which generate.sh runs first); each weight still keeps its ink
# R16G_MIN apart (only ever opens Bold's value).
_R16G_FILE = os.path.join(OUTD, 'r16g_bold.json')
_r16g_bold = None if W8 == 'bold' else json.load(open(_R16G_FILE))
r16g = {}
for p16, w16 in _w16.items():
    if _r16g_bold is not None:
        k = _r16g_bold[p16]
        gap = kern.raw_gap(G[p16[0]], G[p16[1]], -400, 1240, k)
        if gap < R16G_MIN:
            k += int(math.ceil((R16G_MIN - gap) / 5.0)) * 5
        K['exceptions'][p16] = k
        r16g[p16] = k
        continue
    k = 0
    need = 0.0
    if w16 > _med16 * (1 + R16G_TOL):
        need = w16 - _med16
    if p16 in R16G_CLOSE:
        need = max(need, _wd16[p16] - _medd16)
    if need > 0:
        k = -int(round(need / 5.0)) * 5
        gap = kern.raw_gap(G[p16[0]], G[p16[1]], -400, 1240, k)
        if gap < R16G_MIN:
            k = min(0, k + int(math.ceil((R16G_MIN - gap) / 5.0)) * 5)
    K['exceptions'][p16] = k
    r16g[p16] = k
if W8 == 'bold':
    json.dump(r16g, open(_R16G_FILE, 'w'), indent=0, sort_keys=True)
print('R16g figure pairs (' + ('solved' if W8 == 'bold' else 'from Bold') + '): median white', round(_med16), 'deep', round(_medd16), 'kerned', {p: v for p, v in r16g.items() if v})

# R16f (20/11 'chỉnh kerning các cặp r luôn'): after the lighter Bold (W1-q) the r's arm came 1-3 u inside the 26 u
# guard (rc r3 23, rz rS 24 against the final outlines). Last, every pair after r / ŕ ř ŗ is held R16F_MIN apart
# (the guard plus the 3 u the final outlines lose against the build's profiles), nearest 5 up; only ever opens.
R16F_MIN = PAIR_MIN + 3
r16f = 0
for a in [c for c in G if len(c) == 1 and base_of(c) == 'r']:
    for b in pool:
        if toned(a) and toned(b):
            continue
        k = kv(a, b)
        gap = kern.raw_gap(G[a], G[b], -400, 1240, k)
        if gap < R16F_MIN:
            K['exceptions'][a + b] = int(math.ceil((k + R16F_MIN - gap) / 5.0)) * 5
            r16f += 1
print('R16f r pairs opened', r16f)
kf = os.path.join(OUTD, f'kern_v096_{W8}.json')
json.dump(K, open(kf, 'w'), ensure_ascii=False, indent=0)
print('new letters', len(NEWK), 'collision exceptions added', added)

# ---- compile
FM.style_glyphs = lambda: G
BO.VERSION = os.environ.get('REL', '0.961')   # 0.961: s = caps S construction (F7s)
BO.FAM_WIN_DESC = 330                     # ỵ: nặng under the y tail reaches -299 / -310 / -321 (R / M / B); line spacing (typo/hhea -250) unchanged
BO.OUT = OUTD
BO.DESCRIPTION = ('DINHTUONG60s — chữ khuôn thép đúc của biển hiệu, biển cổng Sài Gòn thập niên 1960. '
                  'Chữ hoa và chữ thường, hỗ trợ tiếng Việt đầy đủ, dấu vẽ cùng nét với chữ.')
p, yy = BO.build(kf)
from fontTools.ttLib import TTFont
f = TTFont(p); f['head'].fontRevision = float(BO.VERSION); f.save(p)
import otf2ttf
ttf = p[:-4] + '.ttf'
otf2ttf.convert(p, ttf)
try:
    w2 = TTFont(ttf); w2.flavor = 'woff2'; w2.save(p[:-4] + '.woff2')
except ImportError as e:                    # brotli not installed: WOFF2 skipped (OTF / TTF unaffected)
    print('woff2 skipped:', e)
print(STYLE, 'glyphs', len(G), 'lowercase', len(LO), 'still typed as caps:', ALIASED, 'ymin/ymax', [round(v) for v in yy])
