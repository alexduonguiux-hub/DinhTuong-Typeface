"""GF Latin Core completion (28/10 16:52 'chuẩn hoá ... upload lên google font'; designer chose 'mở rộng đủ GF Latin Core').

Rule book additions (R8i … R8p, L-letters), every part cut from the house kit, sized from the stroke table:
  R8i  dot above  ( ̇ )  = ONE dot of the diaeresis (the tittle family), centred on the letter's axis
  R8j  double acute ( ̋ ) = TWO house acutes (18°, length 216, R8e), mark-to-mark gap 40 (R8 mark gap), centred
  R8k  ogonek ( ̨ )     = the house cedilla MIRRORED (drops from the foot, turns right, free end cut flat); it hangs
                          from the letter's rightmost foot on the baseline (A E U I / a e u i), stroke overlapping the
                          foot by 40 like the cedilla
  R8l  comma below ( ̦ ) = the house comma (dot + flat-cut tail) at 0.78 size, its top 40 under the baseline,
                          centred under the letter. Latvian Ģ Ķ Ļ Ņ ķ ļ ņ (Unicode: cedilla) take the comma below,
                          as in every reference font; ģ takes the comma TURNED above (no room below the g)
  R8m  vertical caron   = the house apostrophe ’ at 0.85 size, 40 right of the stem, top on the stem's top:
                          ď ľ ť Ľ (Ď Ť keep the chevron caron, R8 caron)
  R8n  stroke Ł ł       = a slash of the Ø rule turned into a short bar: parallel edges, flat level cuts, vertical
                          thickness = the horizontal of the case (HM caps, 0.9 h lowercase), rising 35°, centred on the stem
  R8o  stroke Ħ ħ       = the Đ / đ bar rule: Ħ a second bar HM across both stems at 0.78 cap, overhanging 60 with flared
                          ends; ħ the đ bar mirrored (25 past the stem outside, 120 over the shoulder)
  L-ẞ  capital sharp s  = stem V + top bar H + one diagonal (DIAG, flat cuts) into a lower bowl drawn like the 3's
                          (ring of V / H, open left, vertical house cut on the counter wall)
"""
import math
import unicodedata
import glyphs_c as GL
import math as _m
from glyphs_c import *
import figs_c as F

DOTA, DBLAC, OGON, COMMAB, CEDIL, CARON = '̇', '̋', '̨', '̦', '̧', '̌'
MARK_GAP = 40
LATVIAN = set('GKLNRgklnr')          # Unicode cedilla on these = comma below (typographic convention)


# ------------------------------------------------------------------ helpers
def ink_x_at(ops, y, side='r'):
    """rightmost / leftmost ink x of a glyph's outline at height y (union evaluated)."""
    import booleng
    xs = []
    for c in booleng.evaluate(ops):
        pts = []
        for s in c:
            if s[0] in ('M', 'L'):
                pts.append((s[1], s[2]))
            elif s[0] == 'C':
                p0 = pts[-1] if pts else (s[5], s[6])
                for i in range(1, 9):
                    t = i / 8; m = 1 - t
                    pts.append((m**3 * p0[0] + 3 * m * m * t * s[1] + 3 * m * t * t * s[3] + t**3 * s[5],
                                m**3 * p0[1] + 3 * m * m * t * s[2] + 3 * m * t * t * s[4] + t**3 * s[6]))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            if (y0 - y) * (y1 - y) < 0:
                xs.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
    if not xs:
        return None
    return max(xs) if side == 'r' else min(xs)


def bounds(ops):
    import latin1_c as L1
    return L1.bounds(ops)


# ------------------------------------------------------------------ marks
def mk_dotabove(upper=False):
    k = 0.15 + 0.85 * GL.WK
    d = (140 if upper else 132) * k                # R8i: one dot of the diaeresis
    return [('add', circle(0, d / 2, d / 2))]


DBL_K = 0.75        # R8j-B (31/10, designer chose B): each stroke of the double acute = the R8i sắc at 0.75 of its span


def mk_dblacute(upper=False):
    mf = __import__('marks_flat')
    if mf.R8I():
        # R8j-B (1.002, measured on Inter Liberation DejaVu Barlow Work Sans Montserrat Carlito Poppins Bold: 6/8 draw the
        # double acute at the single acute's angle (±5°), each stroke 0.7-1.0 of it, the pair 0.55-0.68 of the O): two
        # parallel R8i strips — vertical cuts, vertical thickness T, rise ACUTE_R8I_ANG — each DBL_K of the span, side by
        # side on the same foot line with a PERPENDICULAR ink gap MARK_GAP (40). Pair ≈ 0.62 of O (Bold).
        t, s = mf.tv(mf.ACUTE_R8I_ANG), DBL_K * mf.ACUTE_R8I_SPAN      # R8l: T square to the strip
        a_ = math.radians(mf.ACUTE_R8I_ANG)
        dx = (MARK_GAP + t * math.cos(a_)) / math.sin(a_)      # horizontal offset that leaves MARK_GAP square to the strips
        rise = s * math.tan(a_)
        def strip(cx):
            return [('add', __import__('geo').poly([(cx - s / 2, 0), (cx + s / 2, rise), (cx + s / 2, rise + t), (cx - s / 2, t)]))]
        return strip(-dx / 2) + strip(dx / 2)
    a = mf._mk_acute_r8e()
    b = bounds(a)
    w = b[2] - b[0]
    off = (w + MARK_GAP) / 2                       # R8j: two acutes, gap 40
    c = (b[0] + b[2]) / 2
    return shift_ops(a, -off - c, 0) + shift_ops(a, off - c, 0)


def mk_ogonek(upper=True):
    """R8k-d (1.004 review, designer: 'hướng 2' = the hook shape of the reference fonts, 'nét móc phải đều như
    concept'): the ogonek is a c-shaped hook, ONE arc of two concentric circles, so the stroke is exactly w measured
    square everywhere (the parentheses' construction, R17b). It leaves the base at 150 deg (running down-left out of the
    foot), bulges left, rounds the bottom and ends at 285 deg with the tail rising a little to the right; both ends
    are cut along the radius (square to the stroke). Bottom of the ink at -175 as before. Above the baseline only what
    lies inside the stroke's own width is kept (it sits in the base's foot), so nothing shows beside the foot.
    Stroke centre at the top: x = 0 (the placement rules of ogonek_on put it under the foot / the stem's middle)."""
    import figs_c as F
    w = 1.15 * 88 * GL.WK
    a1, a2 = _m.radians(150), _m.radians(285)
    ytop, ybot = 40, -175
    rc = (ytop - ybot - w / 2) / (1 + _m.sin(a1))         # centre-line radius: top of the arc at ytop, ink bottom at ybot
    cx, cy = -rc * _m.cos(a1), ybot + w / 2 + rc
    Ro, Ri = rc + w / 2, rc - w / 2
    pt = lambda R, a: (cx + R * _m.cos(a), cy + R * _m.sin(a))
    hook = [('M',) + pt(Ro, a1)] + F._arc((cx, cy), Ro, a1, a2) + [('L',) + pt(Ri, a2)] + \
           F._arc((cx, cy), Ri, a2, a1) + [('Z',)]
    xl0, xr0 = ogonek_base_run()
    return [('group', [('add', hook), ('sub', rect(-600, 0, xl0, 400)), ('sub', rect(xr0, 0, 600, 400))])]


def ogonek_base_run():
    """R8k-e (1.004 review, designer: 'xem lại đoạn gắn chưa ngay giữa các mối glyph'): where the hook meets the base
    is the BASELINE, not the arc's start inside the foot: the ink run of the hook at y = 0 (outer and inner circle
    crossing the baseline, left of the centre). Placement aligns this run; above the baseline the hook keeps to it."""
    w = 1.15 * 88 * GL.WK
    a1 = _m.radians(150)
    rc = (40 + 175 - w / 2) / (1 + _m.sin(a1))
    cx, cy = -rc * _m.cos(a1), -175 + w / 2 + rc
    x = lambda R: cx - _m.sqrt(R * R - cy * cy)
    return x(rc + w / 2), x(rc - w / 2)


def mk_commabelow(scale=0.78):
    ops = F._comma_ops(0, 0)                       # dot centre at (R, R), tail down to -170
    b = bounds(ops)
    ops = scale_ops(shift_ops(ops, -(b[0] + b[2]) / 2, -b[3]), scale, scale)
    return shift_ops(ops, 0, -MARK_GAP)            # R8l: top 40 under the baseline


def mk_commaturned(scale=0.78):
    ops = F._comma_ops(0, 0)
    b = bounds(ops)
    ops = shift_ops(ops, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
    ops = F.rot180_ops(ops, 0, 0)
    ops = scale_ops(ops, scale, scale)
    b = bounds(ops)
    return shift_ops(ops, 0, -b[1])                # bottom on 0: placed in the mark zone by the caller


def mk_vcaron(scale=0.85):
    ops = F._comma_ops(0, 0)
    b = bounds(ops)
    ops = scale_ops(shift_ops(ops, -b[0], -b[3]), scale, scale)   # left edge 0, top 0
    return ops


# ------------------------------------------------------------------ placement on a base
OGONEK_CENTRE = set('IiU')     # R8k-c: bases whose ogonek joins the MIDDLE of the glyph's foot


def ogonek_on(bops, body, foot_y=12, base=None):
    """R8k: the ogonek's stroke stands under the base's rightmost foot on the baseline (its right edge 12 inside it).
    R8k-c (1.004 review, designer: 'các glyph này nên canh cho nét nối giữa glyph' + 'so sánh với các font khác'):
    on I i (a single stem) and U (a bowl, no right foot) the ogonek's stroke is centred on the base's ink at the
    baseline: the middle of the stem, the middle of the bowl's bottom. Inter, DejaVu, Liberation, Carlito and Poppins
    all hang Į į from the stem's centre and Ų from the bottom of the bowl; Ą ą Ę ę ų keep the right foot."""
    # R8k-e: aligned by the hook's own ink run on the baseline (where it visibly joins the base)
    h0, h1 = ogonek_base_run()
    if base in OGONEK_CENTRE:
        xl, xr = ink_x_at(bops, foot_y, 'l'), ink_x_at(bops, foot_y, 'r')
        if xl is not None and xr is not None:
            return shift_ops(mk_ogonek(), (xl + xr) / 2 - (h0 + h1) / 2, 0)
    xr = ink_x_at(bops, foot_y, 'r')
    xr = body if xr is None else xr
    return shift_ops(mk_ogonek(), xr - 12 - h1, 0)


def vcaron_on(stem_right, top, scale=0.85):
    return shift_ops(mk_vcaron(scale), stem_right + MARK_GAP, top)


# ------------------------------------------------------------------ capitals
def compose_caps(ch, bg, upper=True):
    """caps (and lowercase, upper=False) composites with the new marks; returns (ops, parts, extra_rsb) or None."""
    d = unicodedata.normalize('NFD', ch)
    base, marks = d[0], d[1:]
    zone = GL.ZONE_UC if upper else GL.ZONE_LC
    cx = bg.body / 2
    ops, parts, xr = list(bg.ops), [('base', list(bg.ops))], 0
    for m in marks:
        if m == DOTA:
            o = shift_ops(mk_dotabove(upper), cx, zone); nm = 'dotabove'
        elif m == DBLAC:
            o = shift_ops(mk_dblacute(upper), cx, zone); nm = 'dblacute'
        elif m == OGON:
            o = ogonek_on(bg.ops, bg.body, base=base); nm = 'ogonek'
        elif m == COMMAB or (m == CEDIL and base in LATVIAN):
            yb = min(0, bounds(bg.ops)[1])           # R8l: 40 under the base's own ink (round bases overshoot)
            o = shift_ops(mk_commabelow(), cx, yb); nm = 'commabelow'
        else:
            return None
        ops += o; parts.append((nm, o))
    return ops, parts


# ------------------------------------------------------------------ letters + spacing marks (called by latin1_c.build_latin1)
def slash_bar(x0, x1, yc, t_perp, ang=35.0):
    """R8n: a short bar rising ang°, perpendicular thickness t_perp, ends cut vertically like every house bar."""
    dy = (x1 - x0) * math.tan(math.radians(ang))
    t = t_perp / math.cos(math.radians(ang))
    y0 = yc - dy / 2 - t / 2
    return ('add', poly([(x0, y0), (x1, y0 + dy), (x1, y0 + dy + t), (x0, y0 + t)]))


def L_Lslash():
    import latin1_c as L1
    l = G['L']
    ops = list(l.ops) + [slash_bar(-70, V + 130, 0.40 * CAP, HM)]
    return L1.make('Ł', ops, max(20, l.lsb - 70), l.rsb)


def L_Hbar():
    import latin1_c as L1
    h = G['H']
    yb = 0.78 * CAP - HM / 2
    ops = list(h.ops) + [('add', fbar(-60, yb, h.body + 60, yb + HM, left=True, right=True))]   # R8o: flared free ends
    return L1.make('Ħ', ops, max(20, h.lsb - 60), max(20, h.rsb - 60))


def L_Germandbls():
    """ẞ: stem V + top bar H + one diagonal (DIAG, level cuts) landing on the lower bowl; the lower bowl is the B's
    (D-shape, V / H, compass corners) whose bottom stroke ends free, cut vertically 0.6 V off the stem."""
    import latin1_c as L1
    W = G['B'].body + 70                            # wider than B: the upper counter is a triangle
    top = CAP
    yj = round(0.58 * CAP)                          # top of the lower bowl
    ym = yj - HM
    xt = W - 40                                     # the top bar's right end = the diagonal's top right
    # L-ẞ-b (1.010, designer: 'Bụng gấp của ký tự tiếng đức phải sâu thêm mới đúng'): the fold reaches deeper in - the
    # diagonal lands 0.30 of the way from the stem (was 0.45), so it runs longer and the upper counter opens
    xj = V + 0.30 * (W - V)                         # the diagonal lands on the bowl's top bar here
    # L-ẞ-d (1.010, designer: 'ẞ độ dày thanh xéo hơi dày so với các thanh xéo khác'): the diagonal's width is solved
    # on the stroke as drawn - its centre line runs xj + dw/2 -> xt - dw/2 over ym -> top - so its perpendicular weight
    # is DIAG like every other diagonal (solved over xt - xj and top - yj it came out ~20 % heavier: 106 vs 85-91 u)
    dw = diag_dx(DIAG, xt - xj, top - ym)
    for _ in range(20):
        dw = diag_dx(DIAG, xt - xj - dw, top - ym)
    kd = (xt - dw - xj) / (top - ym)                # the diagonal's inner edge: x = xj + kd (y - ym)
    xr = lambda y: xj + dw + (xt - xj - dw) * (y - ym) / (top - ym)   # ... and its outer edge
    ops = [('add', fstem(0, 0, V, top, top=False)),
           # L-ẞ-c (1.010, designer: 'ẞ dư nét ở chỗ gấp phía trên'): the top bar's right end is cut along the diagonal's
           # outer edge, so that edge runs on as ONE slanted line to the top (the bar's vertical end stood past the
           # diagonal at the bar's underside: a step, which the flare rule then flared into a lip)
           ('group', [('add', rect(V / 2, top - H, xt, top)),
                      ('sub', poly([(xr(top - H - 1), top - H - 1), (W + 50, top - H - 1), (W + 50, top + 1), (xr(top + 1), top + 1)]))]),
           ('add', poly([(xj, ym), (xj + dw, ym), (xt, top), (xt - dw, top)])),
           ('group', [('add', rrect(V / 2, 0, W, yj, (0, FULL, FULL, 0))),
                      ('sub', rrect(V - 1, H, W - V, ym, (0, FULL, FULL, 0))),
                      ('sub', poly([(V - 1, ym - 1), (xj + 1 - kd, ym - 1), (xj + 1 + kd * (yj + 2 - ym), yj + 1), (V - 1, yj + 1)])),   # open left of the diagonal's inner edge
                      ('sub', rect(V - 1, -1, V + 0.6 * V, H + 1))])]        # the bottom stroke ends free
    return L1.make('ẞ', ops, SB_STRAIGHT, SB_ROUND)


def S_core_marks():
    import latin1_c as L1
    L1.spacing_mark('˘', GL.mark_ops('breve'))
    L1.spacing_mark('˙', mk_dotabove())
    L1.spacing_mark('˝', mk_dblacute())
    og = mk_ogonek(); b = bounds(og)
    L1.make('˛', shift_ops(og, -b[0], 0), 60, 60)


def build_core():
    L_Lslash(); L_Hbar(); L_Germandbls(); S_core_marks()
