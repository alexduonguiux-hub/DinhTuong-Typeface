# Changelog

## 1.011 (2026-11-30)
Arrows join the font; -> and <- set as arrows; one heavier underline for the family; @ joins its tail cleanly. Version raised so that installed
1.010 fonts are replaced, not kept from the system's font cache.

### Symbols
- **Arrows (A1-arrows**, 'Lỗi underline sympol bị gãy khi đứng chung với chữ'; drawn after the designer's sketch): the
  font had no arrows, so → fell back to another font and the underline broke where that font took over. ← ↑ → ↓ ↖ ↗ ↘ ↙
  are now in the font: the shaft weighs the math stroke (as + -) on the math axis; the head is two open bars at 45°, the
  shaft's weight, with square ends, cut vertically at the tip as tall as the shaft; each outer edge runs back 0.315 of
  the 600 u length (head 0.75 of it). The other seven are the → turned.
- **-> and <- (L2**, 'sao gõ -> không tự ra mũi tên' -> 'Tự động luôn'): set as → and ← by the standard ligatures (liga,
  on by default); turning ligatures off keeps the two characters.
- **@ (R17e**, 'góc này của @ có vẻ bị lỗi'): the ring's right side runs straight down to the foot's underside. The
  rounded ring had started to turn in just above the foot, leaving a 3 u step on the outer edge where the foot ended
  and a small round nub on the inner edge (sharpest in Regular and Medium); the outer edge is now filled out straight
  and the inner edge trimmed square.

### Metrics
- **Underline (U1):** 60 u in every weight (it was ufo2ft's default 50 u, light under Bold / Extra Bold); its top stays
  75 u under the baseline. One value for the family: Google Fonts and the universal profile require the same underline
  thickness in every font of a family (a per-weight 49 / 57 / 72 / 80 u, tried, failed opentype/family/
  underline_thickness). Written by the generators (post) and carried into the UFO masters.

### QA
Font Bakery PASS (no new results); variable font = static fonts at all four masters; no area shrink or uneven step from
400 to 800; no level points off the guidelines; build = reference in all four weights.

## 1.010 (2026-11-30)
Heavier weights keep Regular's proportions; the ẞ folds deeper; the symbols are rebuilt; B and 8 stand on their larger
lower bowls; figures kern evenly. (Revised 2026-11-24, 2026-11-29 and 2026-11-30: the first 1.010 build of 2026-11-23 took half the width growth; the
release of 2026-11-29 08:23 had no B / 8 / 2 / ẞ-fold changes, the 10:04 release kept ẞ's heavy diagonal, and the 15:54 release
the figures' class kerning (and the R16g build of 2026-11-30 kerned each weight on its own); each was first built as 1.011 and folded in here.)

### Widths
- **W2 / W3 / W4** ('Khi bold lên các chữ hoa bị rộng ra quá nhiều làm hư form chữ', 'các chữ thường bold cũng hơi
  rộng', 'các chữ bold lên vẫn rộng hơn chữ regular nhiều quá'): capitals, figures and lowercase take a quarter of
  their R2c width growth (`r2c.CAP_K`, `r2c.LC_K` 0.25; 1.009: all of it); the rest of the stroke goes inside, and the
  sidebearings still close with the weight. Total width of the 26 letters over Regular, Medium / Bold / Extra Bold:
  capitals +0.1 / +0.2 / +0.1 % (1.009: +1.7 / +4.8 / +6.3 %); lowercase +0.8 / +2.6 / +3.6 % (1.009: +2.5 / +7.5 /
  +10.0 %). Many advances shrink by a few units with the weight (tighter sidebearings); the ink still widens in every
  letter.
- **C, c, r (W2-b, W3-b):** keep their full growth (their cut follows the counter, so with less growth they got
  narrower with weight).
- **w (W4-c):** keeps half growth (at a quarter its ink narrowed with weight); ink 724 / 730 / 738 / 744.
- **Œ (W2-c / W4-c):** the E part moves right by 0.8 of the stroke growth; advance 939 / 939 / 938 / 938, ink
  866 -> 873. **æ œ (W3-c):** the e part moves right with the stroke growth.
- **ƒ (W3-d):** its stem meets the j hook with lc96f's own counter formula (it fell short in Bold / Extra Bold).

### Letters
- **ẞ (L-ẞ-b**, 'Bụng gấp của ký tự tiếng đức phải sâu thêm mới đúng'): the fold reaches deeper; its diagonal lands
  0.30 of the way from the stem (was 0.45), so it runs longer and the upper counter opens. All weights, Regular too.
- **B, 8 (B1**, 'bụng dưới B nhỏ hơn bụng trên có là sai không?' -> 'làm B1 luôn, áp dụng cho cả số 8'): the lower
  counter stands 1.06 x as tall as the upper one in every weight, so the bar / waist sits a touch above the middle and
  the letter stands on its larger lower bowl (the rule book's crossbar principle). B's bar foot was fixed at 296, so in
  Regular the lower counter was 32 u LOWER than the upper (212 vs 244); 8's waist (316) left Regular's upper counter
  8 u taller. Now B 221 / 235, 8 235 / 248 in Regular (lower / upper 1.055-1.065 in all weights). Widths unchanged.
- **2 (R15f**, 'đầu móc số 2 hơi thụt vào'): the hook reaches the ring's left edge, over the foot's left end (it
  reached 0.84 of the ring's half-width and stood ~35 u inside).
- **ẞ (L-ẞ-c**, 'ẞ dư nét ở chỗ gấp phía trên'): the top bar's right end is cut along the diagonal's outer edge, which
  runs on as one slanted line to the top. The bar's vertical end stood past the diagonal at the bar's underside - a
  step the flare rule turned into a lip.
- **ẞ (L-ẞ-d**, 'ẞ độ dày thanh xéo hơi dày so với các thanh xéo khác'): the diagonal's width is solved on the stroke
  as drawn (its centre line from xj + dw/2 at ym to xt - dw/2 at the top), so its perpendicular weight is DIAG. Solved
  over xt - xj and top - yj it came out about 30 % heavier, more so once L-ẞ-b made it steeper: 115 / 137 / 175 / 195
  -> 88 / 103 / 130 / 145 (V and A: 90 / 103 / 131 / 147).

### Kerning
- **R16g** ('Kiêm tra lại kerning các cặp số' -> 'Cân đều'): figures are spaced (R16), not kerned by the letters'
  class kerning, which opened every pair before 3 and 5 by +25..+40 in Bold / Extra Bold (93 33 43 25: 1.32-1.39 x the
  0|0 white). Measured unkerned (S1c white: each side's profile clamped 0.12 cap from its own extreme, over the cap
  band), R16's spacing holds 80 % of the 100 figure pairs within +-10 % of their median. Only pairs looser than the
  median by more than 8 % - with 1 or 7, 74, 67 - close to it, nearest 5, ink kept 40 u apart (-5..-25). Round pairs
  (00 10 18) measure under the median but read even (as S1c's round offsets say) and are not opened. Every figure pair
  has an exception, 0 included, so no class pair applies between figures. Replaces R16b's fixed 67 / 76 values (set on
  the 1.008 widths, they left 67 at 0.96 x 00 against 69 at 1.13). Figure pairs now 0.90-1.07 x the median (10th-90th
  percentile); 71 / 77 stay 15-21 % loose in Bold / Extra Bold, held by the 40 u ink gap.
- **R16g-c** (on the R16g proof: 'Kerning 24 hơi xa', '74 nữa', '74 cần gần hơn', '94 luôn', '67 nữa', '76', '69 hơi xa';
  '87 không sao'): the 0.12 cap depth does not see the deep wedge beside 4's open diagonal side or under 7's bar (24:
  1.06 x the median, its ink 182 u apart in Regular), as S1e found for r. The pairs the designer reads as apart -
  24 74 94 67 76 69 - are measured deep (0.30 cap, S1e's depth) and close to the deep median of the figure pairs, ink
  still >= 40 u. A deep measure for every pair (tried) also closed pairs the designer reads as even (87 at 1.23 x the
  deep median), so it is kept to these pairs.
- **R16g-d** ('kerning số giữa regular và bold không đều. bản bold kerning chuẩn hơn' -> 'làm theo bold'): the figure
  kerning is solved once, in Bold, and Regular, Medium and Extra Bold take Bold's value for each pair
  (out/r16g_bold.json; generate.sh builds Bold first), each weight still keeping its ink 40 u apart. Every weight:
  24 -50, 74 -80, 94 -40, 67 -105, 69 -60, 76 -20, 87 -15, 41 -20, 93 / 33 / 43 / 25 0 (71 +5 in Extra Bold only).

### Symbols
- **@ (R0b-3**, 'ký tự @ không nên dùng chữ a có râu móc'): the a inside is the single-storey a (bowl + stem, built as
  d and q), not the hooded a. **R17d** ('đuôi @ nên dài sát mép phải', 'đuôi @ bị dính vào thân rồi'): the ring's tail
  runs round the bottom toward the right side and ends in a vertical cut where the ring's inner edge stands one foot
  stroke under the foot; the right side is cut level with the foot's underside, so the tail end stays a stroke clear of
  the body in every weight (was a vertical cut at 0.60 of the width).
- **% ‰ (P1**, 'độ dày của các số 0 của ký tự % hơi chưa ổn'): the rings weigh what the diagonal weighs (0.8 DIAG;
  their sides were 0.55 V, a quarter lighter than the diagonal); top and bottom 0.83 of the side, as in 0. The ring's
  box grows by the stroke's growth in width and half the top's growth in height (Extra Bold counter 92 x 166).
  **P3** ('bold lên các glyph của symbol phần trăm và ngàn hơn bị dính lại'): the diagonal's ends stand in by the
  ring's growth, and % widens until each ring stands 60 u clear of the diagonal (Bold had 12 u, Extra Bold touched);
  Regular, at 85 u, keeps its width. ‰'s third ring stands 50 u + the stroke's growth from the second.
  % advance 752 / 757 / 819 / 862.
- **| ¦ × (P2**, stroke-weight QA): | and ¦ weigh 0.70 V (V - 30 grew 16 % faster than the letters); ×'s arms are
  0.834 of the math stroke (MT - 12 grew 10 % faster). They now grow with the letters.
- **# (P4**, '# mảnh hơn † ‡ + − -> chỉnh luôn'): the stems weigh the math stroke (as + and †), the bars †'s bar
  (0.67 -> 0.74 V). **P6** ('dấu # nên cho nghiêng như đa số các font khác'): the stems lean 12° off vertical, at their
  perpendicular weight, centred where the upright stems stood (advance unchanged).
- **© ® (P5**, 'độ dày của U+00A9 và U+00AE hơi mỏng hơn các glyph còn lại'): the ring and the letter weigh the math
  stroke (0.73 V measured; were 0.55 / 0.56 V). The letter is C / R's finished outline scaled 0.56 and emboldened
  (every point moved along its bisector, FreeType-style: point structure kept for the variable font); R's bowl is cut
  back out. The ring grows by its stroke's growth ('có thể tăng vòng lên khi bold 1 chút không?': 780 -> 827 in Extra
  Bold). **P5b:** the letter scales down, if it must, until it stands 50 u inside the ring (Bold ® had 10 u, Extra Bold
  touched).
- **« » ‹ › (P7**, 'tăng « » ‹ › lên 0,75 luôn'): the chevrons weigh 0.75 of the caps stem (were 0.50), near the hyphen
  (0.78). Each chevron grows taller by half its arms' growth over Regular, so its open end closes by half of it; the
  second chevron of « » stands 50 u clear of the first in every weight. « advance 533 / 542 / 552 / 556 (was 500).

### QA tools
- **Stroke-weight QA** (new, run on every symbol): the stroke widths along each glyph's medial axis, per weight,
  against the letters; it found the light % rings and the | ¦ × that grew faster than the letters.
- **V2, `vf_vs_static`:** a glyph whose every point is within 0.5 u of the static font's is the integer rounding of the
  gvar deltas, not a difference (Bold V 145 is 0.33 u off the line through Medium and Extra Bold; Bold × moved 0.33 u).

### Outline rules
- **A1 (QA alignment):** a level edge within 1.5 u of the baseline, x-height or cap height sits on it, both ends of
  the run (`snap_levels.py`, last step of `generate.sh`): M's top stood at 699 in Bold / Extra Bold.
- **R-colinear-b (QA):** two straight runs in a row that turn less than 0.1 rad (Font Bakery's colinear tolerance) are
  one run when their shared point is within 2 u of the chord (Medium ½: 474,47 -> 592,153 -> 606,168 bent 5.1°,
  1.6 u off). In Regular, 2 ¾ £ move < 1 u where curves merge to keep the masters compatible; otherwise Regular only
  changes in ẞ.

### Documentation
- README and the Google Fonts article list the four weights and the 400–800 axis (they still said three weights and
  400–700); README names the `case` colon and semicolon.

### QA
Font Bakery PASS (no new results); variable font = static fonts at all four masters; no area shrink or uneven step from
400 to 800; no level points off the guidelines; build = reference in all four weights. Ink narrows only where a mark
moves with the weight (ą ę ų Ą Ę ogonek, Ĵ Ĺ, Ư at Medium).

## 1.009 (2026-11-20)
Extra Bold: a fourth master at wght 800, static and in the variable font (now wght 400-800); case-sensitive : ;.
The other weights are 1.008's.

### Weights
- **X1, Extra Bold:** one more even step past Bold. Caps stem V 161 (Regular / Medium / (SemiBold) / Bold / Extra Bold =
  98 / 114 / (129) / 145 / 161), every other stroke in the same ratios (H 134, lowercase v 143). Sidebearings follow
  the stem rule (46 / 32 / 16 -> 43 / 30 / 15). Per-weight rules continue one step past Bold (joints, flares, the a's
  hood, the diagonals); kerning starts from Bold's tables and runs every pass (guard, R16c-f).
- **Variable font:** masters at 400 / 500 / 700 / 800; instances Regular, Medium, SemiBold, Bold, ExtraBold. Every
  glyph is point-compatible across the four masters (no glyph steps).

### Features
- **C1, `case`** ('thêm tính năng case để các dấu : ; không chạm đáy khi cap'): colon.case and semicolon.case are : ;
  moved up (CAP - XH) / 2 = 85 u, so the colon's dots stand centred on the capitals instead of the lowercase (the
  lower dot no longer sits on the baseline in all-caps text). Same advances; kerned as their base glyphs. Applied by
  `font-feature-settings: "case"` (and by apps that switch it on for all-caps).
- **C1-c, automatic** ('bản cài vẫn chưa fix được': most apps never switch `case` on for text typed in capitals): the
  same forms come in by context in `calt`, which is on by default - a colon or semicolon right after a capital or a
  figure (the figures stand at cap height) takes its case form: 'GIỜ: 10:30', 'HÀ NỘI: SÀI GÒN' raised; 'giờ:' and
  'Ghi chú:' (after a lowercase letter) as before.

### Build and QA
- `vf_compat.py` (VF3) and `scripts/vf_compat_generic.py` (VF5) work on any number of masters. VF3 first tries the
  exact fix for a contour that only starts elsewhere (Extra Bold's dots, ~, ¹, ˛): it is rotated to the first
  master's start on the raw segments; nothing is redrawn.
- TrueType curves within 0.4 u of the cubic outlines (`-e 0.0004`, static and variable).
- `scripts/vf_vs_static.py` counts an area difference past 0.5 % and 400 u2, as `scripts/compare_build.py` does (the
  variable font's integer points move small glyphs such as ¹ by ~0.2 u a point).
- QA: Font Bakery PASS (no new results); the variable font matches the static fonts at all four masters; no area
  shrink or uneven step from 400 to 800; build = reference in all four weights. Ỏ / Ở Extra Bold: hook 22 / 25 u
  from the O (Bold 24 / 26 as in 1.007).

## 1.008 (2026-11-20)
1.007's letters on lighter, evenly spaced weights, and a full QA pass. Every glyph changes (the strokes changed), so
1.008 is a full build from the generators, not a patch on 1.007.

### Weights
- **W1, lighter, evenly spaced:** Regular was as heavy as other families' Medium-SemiBold (n stem 0.204 x-height against
  the references' 0.160-0.180; Inter, Liberation Sans, DejaVu Sans, Carlito, Poppins, FreeSans). The stroke tables are
  set so Regular / Medium / SemiBold / Bold sit at even steps on the 400 / 500 / 600 / 700 axis:
  caps stem V 98 / 114 / (129) / 145 (was 116 / 142 / (155) / 168), every other stroke in the same ratios;
  n stem / x-height 0.172 / 0.199 / 0.226 / 0.252 (Inter 0.161 / 0.197 / 0.233 / 0.268). W1-q ('phần bold nên cho mỏng
  hơn'): Bold 145, not the first 157; Medium a third of the way. Sidebearings open as the
  stems thin (existing rule, now on the new stems). Medium used to sit halfway to Bold, so SemiBold was almost Bold.
- Rules written in 1.007 Regular units now take the new Regular as their base: the round capitals' growth (R2c) is
  measured from V 98; the tails' Regular reach is a floor taken on each weight's own counter (W1-b), so the Bold S, c,
  e no longer run past their bowls.

### Letters
- **D7, 1.007's letters on the 1.008 weights** ('trả về bản 1.007 nhưng tối ưu Weight lại cho giống weight của 1.008'):
  C, G, Q, d b p q g, a, c and e keep their 1.007 drawings; only the strokes change (W1). The Figma revisions tried
  during 1.008 stay in the generator behind switches, off by default: CG=5 / CG=6 (squared / round-cornered C and G),
  Q2D=1 (Q's tail at 35 deg), F5D=1 (d b p q g bowl joints), L5CE=1 (c and e from Frame 40), A_CUT=radial (a's hood cut
  on the radius).
- Kept because the lighter strokes need them:
  - **S (W1-c):** the cuts stand where the 1.007 S had them, measured from the other bowl's outer edge (top 52 -> 35,
    bottom 25 -> 14, Regular -> Bold), so no terminal runs past a bowl in any weight.
  - **a (A1-d):** Medium and Bold hoods keep the cut face at least as thick as the hood's own stroke (no taper) and move
    less far toward the bowl (Medium 0, Bold -0.4 of the gap), so the letter stands upright.
  - **e (W1-n):** the tail keeps its full reach.
  - **C, G, c (D7-b):** the arms stand on their counters as 1.007's did ('lỗi quá thì giữ như v1.007 rồi điều chỉnh
    weight lại theo chuẩn v1.008'): with the lighter Regular's bigger counter the Bold arms had run further round and
    closed C (gap 76). They keep 0.695 of the arm's growth over Regular (Bold's share as in 1.007) and take no reach
    floor; Regular unchanged. Gaps C 270 / 234 / 166, c 202 / 168 / 102, G 138 / 104 / 67 (1.007: 300 / 228 / 150,
    220 / 154 / 90, 131 / 78 / 73). No aperture rule and no cut-back.
  - **d g q b p (D7-c):** the bowl's ring never stands past the stem's outer edge ('g lỗi', 'g regular vẫn lòi'): with
    the lighter stem the Regular ring's extreme showed as a nub on the stem's far side.
  - **@ (QA):** the foot ends where the ring's outer edge stands at the foot's top (a 2-9 u jog in Medium).
  - **1 (R15e / R15g):** the flag follows the stem, growing with the square root of the stem from Regular ('nét móc của số
    1 khi bold lên vẫn lỗi dày lên quá nhiều'): depth Regular 92 (was 109 in every weight), Bold 112.
  - **5 (R15i):** half the round figures' growth ('số 5 bold bị rộng quá'): Bold ink 492 (was 509; 6 515).
  - **@ (R17c):** the outer ring's tail runs on to 0.60 of the width before its cut (was 0.52, 'đuôi @ nên vòng qua thêm
    xíu nữa').
  - **₫ (R15f):** the rule under it is the đ bar's thickness (0.9 h: 67 / 79 / 104), not 110 in every weight.

### Spacing
- **W1-l:** lowercase sidebearings close by up to 15 % from Regular to Bold (the heavier weights read wider set than
  Regular once the stems thinned: 'Bold lên kerning lại rộng ra').

### Kerning
- **R16c-c:** the diagonal capital pairs that touch (AA AX KX KV..KY RA RX VV..YY): in Regular they stand just apart (3 u;
  they overlapped by 40 in 1.007); Medium and Bold keep the 1.007 overlap (42 / 44, 'các weight kế tiếp chấp nhận bị
  dính'); KA WY XA XY XX WX 15 more open as before.
- **R16f:** every pair after r ŕ ř ŗ is held 29 u apart, last ('chỉnh kerning các cặp r luôn'; the lighter Bold had
  rc r3 at 23, rz rS 24); only ever opens.
- **R16e:** the pairs whose diagonals run parallel (VA AV WA AW YA AY and their accented forms) keep their 1.007 values in
  every weight (Regular -85 / -75 / -95, Medium -90 / -85 / -100, Bold -90 / -85 / -105), set after R16d.

### Marks
- **W1-i:** a mũ is never placed between the stems of a flat-topped letter (Û Ĥ Ŭ in the lighter Regular had it inside the
  letter): the letter's top is closed across the strokes that reach it before the clearance is measured. Ŵ Ŷ now carry
  it at Ê's height.
- **W1-f:** the trăng and the hỏi beside the mũ keep at least the 1.007 clearance (28 u) from the letter / the mũ.

### Fixes found by QA on the lighter weights
- Figure 2 (and ², ½): the diagonal lands inside the lighter base bar (a needle at its top).
- ¶: the bowl ends on the stem's edge (it stood 6 u past the lighter Bold stem).
- đ ð ₫ ħ bars and the [ ] bars: an edge within 4 u of the cap height sits on it.
- e: the bar meets the ring's outer edge without a step; t_t / t_f / f_f / f_t bars joined on whole units.
- @: the variable font's start points chosen leftmost-then-lowest in every master (it interpolated underweight).
- `scripts/compare_build.py`: glyphs carrying the S spine are held to 1.5 % ink area (the spine repair runs on the UFOs
  after the reference binaries; it moves s Regular 1.03 %); advances, bounds and kerning are still checked exactly.

### QA
Font Bakery PASS (no new results); variable font = static fonts at every master, no area shrink or uneven step between
them; build = reference (with the spine tolerance above); no level point within 2 u of a guideline; advance and ink
width never decrease Regular -> Bold; no mark lower than its letter's top; mark-to-mark and mark-to-letter >= 28
(1.007's level; Ỏ Bold 24 as in 1.007).

## 1.007 (2026-11-19)
s, the Bold S, Q and the hỏi redrawn from the designer's Figma drawings and review, heavier diagonals, and c's
spacing in Bold. Only the glyphs listed below (and the accented letters built from them) change, and four ligatures are
added; every other glyph is byte-identical to 1.006 (`scripts/patch_release_glyphs.py`). Kerning is re-made for the changed glyphs only.
- **F7d, s:** the same construction fitted to the drawing at Regular: narrower (381 / 399 / 417, was 411 / 429 / 446),
  terminals reaching further round (insets from the glyph edge 36 top / 21 bottom, were 64 / 43), so the letter no
  longer leans back ('phần thụt đuôi trên của s hơi thụt nhiều so với dưới làm cảm giác chữ bị ngã ra sau'). Strokes
  unchanged.
- **F7d-w / F7d-b, s and S in heavier weights:** the arms keep the stroke to the cut in Medium and Bold (were thinning
  to 108 against a 128 stroke in the Bold s), and the terminals reach further as the weight grows, never past the bowls
  (s Bold insets 24 / 12; S Bold 35 / 14, were 48 / 22). The Regular S is unchanged.
- **Q2, Q:** the tail is a straight bar with level cuts that starts inside the counter and ends 50 under the baseline
  (was a bar from outside the ring to 96 under it); its top rises with the ring's bottom stroke so it stays visible in
  Bold.
  Square to the stroke the tail is as light as the other diagonals: the mean of X's diagonal and K's leg (Regular 103,
  Medium 126, Bold 148; was 109 / 133 / 156; 'nét xéo của Q cho mỏng như nét xéo của X và K').
- **R11h, hỏi:** redrawn from the designer's drawing over Ô Ổ ('update lại dấu hỏi', Subtract 591:63): a hook opening
  to the left, a level top arm cut square, a ring of one thickness on the right and the lower arm a straight band down to
  the left, cut square. The outline is the drawing's own at the drawing's scale (top arm 1.04 x the mark strip). Alone it
  is centred by eye, not by box: the bowl swings right of the stem, so it stands 0.10 of its width left of the old hỏi's
  ink centre ('canh dấu hỏi mới cho cảm nhận thị giác là giữa'), and 0.10 of its
  height lower than the other tones' line (Regular 17, Bold 22; 'kéo dấu hỏi ở các dấu đơn thấp xuống chút'). On the mũ (Ổ ẩ …) its cut stands 6.8 px right of the mũ
  and its bottom 0.40 of its height under the mũ's top, as drawn.
- **A1, a:** the hood's free end runs further round the same curve toward the bowl's left extreme: in Regular halfway
  from where its vertical cut stood (64 -> 32 from the bowl; 'dời đuôi chữ a ra thêm tới lằn đỏ ở giữa'); in Medium and
  Bold 0.2 of that gap, so the a stands as upright as in Regular (its upper half's ink centre right of the lower half's by
  0.026-0.028 of the advance; 0.5 left them at 0.016, 'chữ a bold cảm giác bị ngã về trái'). Where the clearance over
  the bowl holds the tip, the outer arm runs flatter so the cut keeps its face ('bold đuôi a bị vuốt nhọn'). The marks
  over a follow the head; kerning is re-solved from the new outline.
- **R10y, ỵ:** its nặng stands beside the tail on the nặng line of every letter (centre 0.78 of the y's width, the
  references' median), not under the tail ('dấu nặng y ... bỏ bên hông như các font khác').
- **R11a, marks on a:** they ride over a's head (0.89 of the way from the whole letter's centre to the head's, the
  references' median), not the whole letter, which put them 22-29 left of it ('dấu ă đang không canh giữa'); their
  height is unchanged.
- **R10d, nặng:** one length on every letter, 0.70 of the I's advance - 40: 140 / 153 / 165 (was 300; 'giảm bề ngang
  dấu nặng cho bằng dấu nặng dưới chữ I', then 'hẹp lại thêm 30%').
- **D2, diagonals:** V W X Y A K (and M with W) and v w x y were 0.77-0.86 of the stem measured square to the stroke
  ('nét xéo chữ X, Y, V, W cảm giác mỏng hơn các chữ khác'); now 0.90 in every weight. Outer widths unchanged.
- **D3, diagonals between stems:** N and M, the two inner diagonals of W and w, and K's upper arm are lighter than the
  diagonal that carries a letter alone ('nét xéo của M, N, và nét xéo trên của K sẽ mỏng hơn ...'; '2 nét xéo trong của W
  cũng vậy'; 'kiểm tra nét xéo giữa của w thường'). They follow the primary diagonal, square to the stroke, by the medians
  of seven reference families (Inter, Liberation Sans, Carlito, DejaVu Sans, Poppins, Work Sans, FreeSans: N 0.93 x V,
  M 0.88 x V, K's arm 0.94 x its leg), taken ~4 % heavier by the designer ('đậm lên chút nữa'): N 0.96 x V, M and the
  W / w inner diagonals 0.92 x V, K's arm 0.97 x its leg. W and w now overlap their two halves by the inner
  stroke, so the middle peak is one clean apex.
- **L1, ligatures tt ft tf ff:** standard ligatures (`liga`, on by default) whose crossbars run on unbroken ('khi gõ 2
  chữ tt gõ liền kề thì cho nét ngang dính nhau'; fi / fl not wanted). t and f carry their bar at the same height, so
  each ligature is the two letters at their natural spacing with the two flared bar ends that meet cut back to the
  plain bar and joined. Kerned as their outer letters; GDEF carets between the two letters. Four new glyphs: t_t f_t
  t_f f_f.
- **R9a, trăng:** redrawn from the designer's drawing ('update dấu ă mới'): a U-shaped crescent with level cuts on its top
  line and arms that lean in a little. Same width (280); Regular takes the drawing's proportions (height 89, bottom 52,
  arms 68 wide at the top), heavier weights grow with the mark strip. It stands 12-14 lower than the old trăng's top
  line would put it, so its foot keeps the old gap over the letter ('dời nó thấp 1 chút'); the tones on it keep their
  line (ắ = ấ).
- **R9r, lowercase marks higher:** every lowercase top mark and its stack stands 15 higher (30 % of the lone mark's
  gap over the x-height: 'dời đồng bộ các dấu chữ thường cao lên 1 chút, khoảng 30%'). Capitals unchanged.
- **K2, K narrower:** K is 0.923 of X wide in every weight (the reference median; it was 0.94 Regular, 0.97 Bold).
- **K1, kerning:** KA WY XA XY XX WX (and their accented forms) open by 15 from the R16c point-contact overlap.
- **K4, C before straight capitals:** C's open right side read loose before B D E F H K L M N P R ('kerning CD bị xa':
  1.49 / 1.30 / 1.42 x the HH white, R / M / B, against the seven references' median 1.11-1.17); these pairs now kern to
  that median (Regular -35, Medium -30, Bold -25; accented C follow by class).
- **S1f, c Bold:** c's right side came out looser as the weight grew (rsb 30 / 39 / 61); Bold is now 47, the
  designer's choice between Regular's proportion (33, read too tight) and the old 61. Regular and Medium unchanged.

## 1.006 (2026-11-19)
Lowercase m: the joint of the second arch was thin next to the thick stems ('khớp nối m thường bị lỗi chỗ dày chỗ
mỏng'). Only `m` changes (all three weights); every other glyph and table is byte-identical to 1.005
(`scripts/patch_release_glyphs.py`).
- **F10m:** the second arch of m has no stem behind its shoulder, so the full F10c shoulder thinning left a thin neck.
  It now keeps only part of it (`M_JT2` Regular 0.82, Medium 0.86, Bold 0.90). The neck (largest inscribed circle)
  goes from 39.8 / 50.9 / 62.6 to 55.2 / 64.8 / 75.2, the same as the n joint. Width, sidebearings and kerning are
  unchanged.

## 1.005 (2026-11-10)
Vietnamese marks redrawn from the designer's samples (KÉ KẾ KỀ KÈ Ằ). Only the glyphs that carry these marks change
(Regular 229, Medium 229, Bold 164); every other glyph and table is byte-identical to 1.004.1
(`scripts/patch_release_glyphs.py`, the same release method as 1.004).
- **R8w sắc / huyền:** one long wedge: a level underside, the top edge rising toward the thick end (sắc thick on the
  right, huyền the mirror), both ends cut vertical; span 300, ends 0.42 T / 1.22 T, underside 64 over the cap line.
  The double acute (Ő ő) keeps its strips.
- **Mũ (R8k) lower:** same width (240) and stroke, arms at 23° (were 30°): 125 tall (was 145); feet 33 over the
  letter's ink (were 40). The caron (the mũ turned over) follows. The trăng keeps its shape; its top now stands on the
  mũ's top line on the same letter (R8w-ă).
- **Stacked tones (R8w-h):** on the mũ and on the trăng the sắc / huyền are centred, 30 over the mark; ấ ầ ắ ằ (and the
  capitals) end on one top line (Regular 761 / 927, Medium 782 / 944, Bold 799 / 959). Ngã and hỏi keep 30 from the
  mark and may stand higher (designer: 'dấu hỏi và ngã cho phép cao hơn').
- **Mark weight (R8w-t):** the mark strip is heavier in the lighter weights (Regular x1.14, Medium x1.06; Bold as before).
- Kerning: the generator's collision guard re-run with the new marks (UFO features.fea).
- Checks: variable font = static fonts at 400 / 500 / 700 (450 characters, 11,789 kerning pairs, no difference) and
  steady between; Font Bakery: no new result; `make compare`: identical.

## 1.004.1 (2026-11-04)
- Same fonts as 1.004: the static Regular / Medium / Bold and the variable font draw exactly as in the 1.004 release. This release tags the repository state that Google Fonts builds from.
- **Variable font on main** (Google Fonts onboarding). `fonts/variable/DinhTuong[wght].ttf`, weight 400–700, named instances Regular / Medium / SemiBold / Bold, built by gftools builder from `sources/vf` (`sources/config.yaml`). `sources/vf` holds the three masters of `sources/ufo` made point-compatible (`scripts/make_vf_sources.py`: VF3 corner-matched splits and VF5 position-matched splits, both exact) and the designspace. At 400 / 500 / 700 it draws exactly like the static fonts (`scripts/vf_vs_static.py`: 450 characters and 11,789 kerning pairs, no difference). In between, every glyph interpolates steadily (`scripts/vf_interp_check.py`). The static fonts are built by `sources/config-static.yaml`. Font Bakery's googlefonts profile now also checks the variable font (`make qa`).
- **Google Fonts article** (`documentation/article/ARTICLE.en_us.html`): rewritten (330 words) with three images rendered from the fonts (sign texts in three weights, the Vietnamese marks, the character set; 2000 × 1000 px, under 160 KB each). Font Bakery's article check passes in the Google Fonts layout.

## 1.004 (2026-11-04)
- **Parentheses ( )** redrawn (R17 / R17b, after the designer: "sửa phần cắt của dấu ()", then "dấu () nét không đều mà lại nhỏ dần, không đúng concept" with a sample). They are now a shallow arc of one even stroke: both edges are concentric circles, so the stroke is the same weight from end to end (V × 0.92 measured square: Regular 107, Bold 155, within 0.5 units). The ends are cut level on the bracket lines (CAP + 90 and −140) shared with [ ] { }. The bulge is 0.092 of the height, as in the sample. Earlier states: the 1.003 polygon band left a wavy counter and short kinked segments in Bold. The first 1.004 draft was an elliptical ring cut square to the stroke, and it thinned from the side weight to the top weight towards the ends. Widths: Regular 300, Medium 326, Bold 377 (were 288 / 288 / 313). The K3 kerning check was run again against the reference fonts, and every pair with ( or ) is inside the reference range.
- **Straight runs are exactly level or vertical** (outline rule R-axis). Rounding after the boolean unions had left lines 1–2 units off level or vertical: the foot bar of E L Æ Œ and every accented E / L (Ê Ế … Ệ included), the bar of e æ œ and every ê, S, b, $, @, € in Regular, Ħ in Medium, Z z 7 ß b Ħ and their accented forms in Bold. Each run is made exactly level or vertical by moving the end that does not continue along it; no outline moves by more than 1 unit (@: 2 units).
- **Near-collinear points removed** (outline rule R-colinear): 2 and the tabular 2 (Regular), ² ½ ¾ and the comma / quote shapes (Medium) had a point within 1 unit of a straight line. Bold 7ï is kerned 10 (was 15) after the 7's cut was straightened.
- **Diagonal weight evened out** (D1, after the designer: "độ dày các chữ x, W, Y hoa so với các chữ khác có vẻ cũng chưa cân bằng"; chosen: "B, M bằng W luôn"). Measured square to the stroke against the stem:
  - **W w** are drawn with the same diagonal weight as V v (0.86–0.88; they were 0.80–0.82, lighter by rule). The Regular W keeps its width. The accented forms (Ẁ Ẃ Ŵ Ẅ and lowercase) follow.
  - **M**: its diagonals match W's at mid-height in every weight, with the same ink trap as every vertex (0.85–0.86; they were 0.73, because the stroke had been solved on the wrong run). ™ follows.
  - **x**: 0.88 / 0.87 / 0.88 in Regular / Medium / Bold (was 0.88 / 0.90 / 0.93: it grew heavier with the weight). The Regular x is unchanged.
  - Y is unchanged: its arms already measure as V (0.84–0.88).
  - Kerning re-measured for every pair with a changed glyph (e.g. Bold AW −85 → −90).
- **Soft-dotted i j į ị** (SD1, Font Bakery soft_dotted). The dot of i, j, į, ị now goes whenever a combining mark is set above it, also with a mark below or the horn in between: i + ◌̊, j + ◌̀, į + ◌́, ị + ◌̂ and the other 37 test sequences. The ccmp feature swaps in ı, ȷ and two new glyphs, į and ị without their dot. Precomposed letters and Vietnamese input (NFC or NFD) render exactly as before.
- **į has its dot again.** It had been drawn on ı in every weight. It is now built on i, which makes it 6 units narrower; kerning was re-measured for its pairs.
- **ť**: the comma-form caron came down onto the crossbar (it touched the t, the gap was 0). It now stands 40 units over the x-height with its top on the ascender, like ď and ľ. It is scaled to that room (about 170 units; Inter, Liberation, DejaVu and Carlito use 155–185). The mark-to-letter gap is 41–42 units, against the rule of ≥ 38. ť is narrower (Regular 364 → 328), and its kerning was re-measured. Ľ ď ľ were checked and are unchanged.
- **Math signs share one width** (M1): × < > now sit on the 560-unit width of + − = ÷ ± ¬ (they were 500 and 512), with the ink centred. Their outlines are unchanged; only the sidebearings change, so the signs line up in tabular settings.
- **§ redrawn** (R0c, after the designer: "vẽ lại §"). It was two s stacked 370 units apart, so the bowls overlapped off-centre and the middle filled solid. It is now built from the s: its lower ring, used whole as the shared middle loop; its upper half (upper ring and spine); and that half turned 180° about the ring's centre. The counter is the ring's own counter ellipse, cut last, so it is smooth, centred and point-symmetric, open in every weight (after the designer: "smooth và cân"). No terminal cut is left on or inside the loop. Every stroke, terminal and the spine are exactly the s's. The § is point-symmetric, with its top on the lowercase ascender line (it was 53 units above it), and it has two contours like the reference fonts.
- **Soft hyphen (U+00AD)** is an empty, zero-width glyph (designer's choice; it was a copy of the hyphen). Renderers draw the hyphen where they break the line.
- **Micro segments absorbed** (outline rule R-absorb). A straight segment shorter than 6.5 units that continues a curve smoothly is taken over by that curve; the corner at its other end stays, and the outline moves by at most 1 unit (measured: 0.92 at most). These segments were left by rounding after the unions: at stem / bowl notches (b d g p q đ ď ģ), bar joins (t ț Ħ), terminals (? ¿), braces and the Vietnamese ỏ ở ỷ … family. The rule applies in 32 / 28 / 34 glyphs (Regular / Medium / Bold). Short segments in the design drop from 101 / 99 / 129 to 76 / 81 / 109. The rest are designed cuts that Font Bakery flags only because it measures them against the contour's length.
- **Outline clean-up from the pre-release audit** (R-micro2 and R-g1, scripts/apply_outline_rules.py, run on the finished masters as the last step of sources/generate.sh). Every glyph in the three weights was audited for short segments, near-smooth kinks, crossing handles, near-touching parts, thin walls and contour counts. Unions had left 2–5 unit steps and tiny curve pieces where a line meets a curve: Œ œ, ơ ớ ờ ở ỡ ợ and Ơ (the horn joint), Ħ ħ, đ ₫, ø, ¾, §, b (Medium), the comma below family (Ģ ģ Ķ ķ Ļ ļ Ņ ņ Ș ș Ț ț) and the hook above family (ẻ Ẻ ỏ Ỏ ở Ở). Each piece is taken over by the neighbour it continues, or both neighbours meet at its midpoint (the outline moves at most 1.25 units). Joints that turn 0.6–10° on the integer grid are made smooth, and a handle tip moves at most 4 units. No outline moved by more than 3 units, except the 5-unit ledge removed inside Ų. About 150 glyphs per weight changed.
- Font Bakery: outline_semi_vertical, outline_colinear_vectors, soft_dotted, math_signs_width and contour_count now pass in every weight; alt_caron, outline_alignment_miss and outline_short_segments were checked and accepted with their reasons (documentation/qa/fontbakery-accepted.txt).
- **Even-stroke corners** (R-conc / R-conc2, after the designer: "đường cong trong và ngoài nên đồng tâm", then "dựng đường trong bằng offset cho nét đều tuyệt đối"). The turns of the cedilla (Ç ç Ş ş and the combining cedilla), the ogonek (Ą ą Ę ę Į į Ų ų and the combining ogonek) and { } swelled because the inner and outer arcs did not match. The inner curve is now the true offset of the outer one: each outer point moves inward along its normal by the stroke weight in that direction (vertical stroke → horizontal stroke), and one cubic is fitted to the result. The outer corner also keeps its design radius. Before, it was cut to half the side of its box, which no offset could follow. Thickness across the turn now never exceeds the stroke: ogonek Regular 76 → 70 (stroke 70), Bold 107 → 101 (stroke 101); cedilla Regular 64 → 62 (61), Bold 91 → 87 (88). The corners of { } are noticeably rounder. Kerning was re-measured for the pairs with these glyphs.
- **Ogonek redrawn and re-placed** (R8k-c / R8k-d, after the designer: "các glyph này nên canh cho nét nối giữa glyph", "so sánh với các font khác", "hướng 2", "nét móc phải đều như concept"). The hook now has the c shape of the reference fonts (Inter, Poppins, JetBrains Mono, DejaVu). It leaves the foot running down-left, bulges left, rounds the bottom and ends with the tail rising a little to the right. It is one arc of two concentric circles, so the stroke is the same weight measured square from end to end (Regular 70, Bold 101, within 1 unit), like the parentheses. Both ends are cut square to the stroke, and above the baseline the hook stays inside its own width in the foot. The hook is placed by its own ink on the baseline, where it visibly joins the letter (designer: "xem lại đoạn gắn chưa ngay giữa các mối glyph"); placing it by the arc's start inside the foot had left it 13–14 units left of centre. On Į į it hangs from the middle of the stem and on Ų from the middle of the bowl's bottom, within 1 unit, as in the reference fonts. Ą ą Ę ę ų keep the right foot. The first 1.004 draft (a vertical drop with one compass turn, then an L-shaped quarter bend) is replaced. Collision kerning was re-measured for the new hook (e.g. Įj).
- **& (Regular)**: the arm started at x 360 in every weight. Regular's thinner leg crossed the arm's top line left of that, which left a 13-unit vertical ledge, a spike in the joint. The arm now always starts inside the leg. Medium and Bold are unchanged.
- **Q (Regular)**: the tail's level top now runs into the ring's inner edge, as in Medium and Bold. Regular's thinner tail stopped 23 units short and left a small wedge of counter between the tail and the ring. The three weights now share one cut, which also lets the variable font interpolate Q smoothly.
- **( ) share their spacing** (S1g). The spacing pass had opened the inside of ( in Bold by 25 units but not the inside of ), so ( and ) had different widths, and about 50 pairs such as "a)" made up the difference with kerning. A side moved on ( [ { now moves the opposite side of ) ] } too.
- **Kerning re-checked after the 1.004 shape changes** (K3, against the reference fonts). Regular 8, Medium 15, Bold 11 pairs were corrected for the redrawn v w x y 6 9 and the new diagonals, for example W after a h l n w e (−10), "W-", "7W" and "x6" closer, Bold "ix" and "uv" opened. Pairs held by the ink floor (26 units), R16c (RX) and R16d (figure pairs) keep their values. k3_gen.py no longer rounds a close below the ink floor.
- **The released glyphs now match the UFO sources exactly** (designer 04/11: "chuyển toàn bộ sang bản UFO"). Earlier releases replaced only the glyphs a change touched, so 150–180 glyphs per weight kept outlines from older builds. Most of these were only TTF curve-conversion differences, but some differed in design: the horn of Ư ư and Ơ ơ with their accented forms (the Ơ family was mixed), the commas below Ģ Ķ Ļ Ņ Ț ķ ļ ņ ț, ¬, F, ¥, 3 and ³, the ogonek of Ą Ų, Ħ and Œ. Every glyph in the OTF and TTF is now the fontmake build of the UFO, with overlaps removed. No advance width changed, and the vertical extents and metrics are unchanged.
- **e family unified on the tapered tail (designer 04/11: "chuyển sang e thuôn trong UFO").** In Medium and Bold, 1.003 mixed two e tails. é ê ě ẽ ệ, rebuilt in 1.002 for the new marks, came from the UFO with the tapered tail, which follows the revert of R5i/R5j. e è ē ĕ ė ë ę ẹ æ œ still carried the 1.001 full-stroke cut. All of them now use the UFO e (7–9 units at the tail). The Regular e was already consistent; Regular œ was aligned too.

## 1.003 (2026-11-01)
- Kerning floor (R16d): every pair of letters, figures and . , : ; ! ? - was measured against Inter, Poppins, Liberation and Carlito, over the cap height whenever a capital is involved. Pairs tighter than the tightest of them are opened to it (357 / 293 / 411 base pairs, accented forms included; only ever opens). The largest change is F + lowercase, which had lost the white above the x-height: Fa −90 → −35, Fr −90 → −30, Fe / Fo −55 → −35 in Regular; also T, P, K + lowercase and r + capitals. 67 / 76 and the diagonal capital pairs keep the values chosen above.

## 1.002 (2026-10-31)
- New **acute** (dấu sắc), after the designer's sample. It is the grave strip (huyền) sheared up to the right: both ends cut vertically, the same vertical thickness as every mark, rising 27°, 195 units wide. Huyền stays level and sắc now leans, so the two read apart at any size.
  - Alone (Á É Í Ó Ú Ý Ớ Ứ, á é í ó ú ý …): it sits on the mark zone, centred on the letter.
  - On the breve (Ắ ắ): it keeps 35 units from the breve and sits 62 units right of the axis.
  - On the circumflex (Ấ Ế Ố ấ ế ố): it rides behind the circumflex, over its right arm. Its centre is 189 units (capitals) / 212 units (lowercase) right of the circumflex's centre, but never further right than the letter's own ink. Capitals sit on Ắ's line; lowercase keep 40 units from the circumflex.
  - The spacing acute ´, the combining acute and the acute of Ć Ĺ Ń Ŕ Ś Ź Ẃ (and lowercase) use the same mark.
- New **double acute** (Ő Ű ő ű ˝ and the combining mark). It follows the new acute, the same way most typefaces derive it (6 of 8 reference fonts keep the single acute's angle; the pair spans 0.55–0.68 of the O). Two parallel acute strips, each 0.75 of the acute's width, at the same 27° rise, on one foot line, with a 40-unit ink gap between them. The pair is about 0.62 of the O.
- New **circumflex** (mũ), after the designer's sample. Two strips of the new acute meeting in a pointed apex, inside and out. Each arm rises 30°, the outer ends are cut vertically, the vertical thickness is that of every mark, and the mark is 240 units wide. It sits 40 units above its letter's ink (Â 720, Ê 739, â 563 in Bold), so each letter keeps the same gap. Hỏi beside the circumflex (Ẩ ẩ) also keeps 40 units from it.
  - The same mark serves Ĉ Ĝ Ĥ Ĵ Ŝ Ŵ Ŷ and their lowercase, the spacing ˆ, the combining circumflex and ^.
  - The caron (Č Ě Ň Ř Š Ž and lowercase, ˇ) is this circumflex turned over, as before.
- New **tilde** (ngã), after the designer's sample. Its curve is balanced: the crest and trough sit at 0.29 / 0.71 of the width, the left end's lower corner on the trough line and the right end's upper corner on the crest line. The old tilde stopped at mid height and read as leaning down to the right. Each edge is three smooth curves with nodes only at its ends and extremes. Applies to Ã Ẽ Ĩ Õ Ũ Ỹ Ñ, the stacked Ẫ Ễ Ỗ, ˜, ~ and the combining tilde.
- All marks share one stroke weight, measured square to the stroke: the sloped strips of the acute, double acute, circumflex and caron are cut T / cos(angle) thick vertically, so they read as heavy as the level grave, breve, tilde, hook and dot below (before: 0.89–0.92 T).
- **S s** (and Ś Š Ş Ŝ Ș $ with their lowercase): the spine now joins both bowls tangentially in every weight. The boolean re-fit had left 4–18° kinks at the joins; the largest break is now 0.7–2.4°. The masters are also point-compatible, so the static fonts and the coming variable font draw the same outlines.
- Kerning re-run for every pair with a changed letter (acute, double acute, circumflex, caron). Every Vietnamese marked-letter pair inside a Vietnamese syllable (lowercase, Capitalised, ALL CAPS) keeps at least 26 units of ink gap. The only exceptions are the Bold É / Ế + t, v, y pairs, which are as tight as E + t, v, y in 1.001.
- Figure kerning: 6 7 and 7 6 are set as close as 6 9 and 9 6 (67: −50 / −45 / −40, 76: −40 / −35 / −35 in Regular / Medium / Bold); they were 26–32 units looser.
- Kerning of capitals whose diagonals meet at one point (K A, X A, A X, A A, R A, R X, K V W X Y, and V W X Y with each other, accented forms included): these were held open by the 26-unit ink floor although the white opens into a wide V right above the contact. Their feet / arm tips now overlap by 40 / 42 / 44 units (Regular / Medium / Bold); KA = −61 / −57 / −52 (was +10 / +15 / +20). Marks of accented forms keep at least 26 units from the other letter. No other pair changes.
- The highest point of the font drops from 1102 to 1097 (Bold Ế). Vertical metrics are unchanged.

## 1.001 (2026-10-29)
- Lowercase **ß**, **ð** and **þ** are drawn as true lowercase letters. Until now ß was replaced by "SS" (a `ccmp` rule left from the capitals-only edition) and ð þ were typed as the capitals Ð Þ.
  - þ = the b and the p on one stem: the p's bowl, the stem running from the descender to the ascender.
  - ð = the o with the straight diagonal of the 6 and 9 (tangent to the ring, 12° off vertical, level cut on the ascender) and the bar of đ / ħ.
  - ß = a stem with two stacked elliptic rings (like s and 3): the upper ring springs from the stem and ends near it with a vertical cut (the e's aperture), the lower ring ends in the house tail, clear of the stem's foot.
- The `ccmp` rule ß → SS is removed. Kerning: þ kerns like p, ð like o, ß like h on the left and b on the right; every pair keeps at least 26 units of ink gap.

## 1.000 (2026-10-28) — first Google Fonts release
- Family renamed **Dinh Tuong** (was DINHTUONG / DINHTUONG60s). Files `DinhTuong-Regular / -Medium / -Bold`.
- Licensed under the SIL Open Font License 1.1.
- Character set extended to **GF Latin Core** (79 new characters): Ā Ą Ċ Č Ď Ē Ė Ę Ě Ġ Ģ Ħ Ī Į İ Ķ Ļ Ľ Ł Ņ Ň Ő Ř Ş Ť Ū Ů Ű Ų Ż Ș Ț Ẁ Ẃ Ẅ ẞ and their lowercase, ȷ, ˘ ˙ ˛ ˝ and the combining dot above, double acute, comma below and ogonek. New mark rules, all cut from the existing kit: dot above, double acute (two 18° acutes), ogonek (the mirrored cedilla), comma below (also for Latvian Ģ Ķ Ļ Ņ; ģ takes the turned comma), the apostrophe caron on ď ľ ť Ľ, the Ł slash and the Ħ / ħ bar.
- Figures 1, 6, 9 redrawn after the designer's "196" sample: the 6 and 9 are a circular counter in an elliptic ring with one straight diagonal tangent to it (6 = 9 turned 180°); the 1 has the diagonal's thickness and a longer wedge flag.
- Figure 2 redrawn after the designer's sample (0.915 of the 9, strokes synchronised with the other figures). Figure 5: the tail is cut flush with the stem, the bowl sits higher (0.645 cap) and the head is pulled in by half a figure stem. Figure 3: the lower tail is cut flush under the upper one. Figure 4: 1.04 × the 0 in every weight.
- Capitals re-proportioned for optical balance, measured as ratios against Inter, Liberation, DejaVu, Carlito and Poppins while keeping the narrow upright-ellipse O C G Q: U = H + 1.5 %, D = 0.977 O, B = 0.95 R, P = 0.96 B, K = 1.02 H; T and Z keep their ratio to H in the heavier weights; the 3 is wider (0.95 of the 8).
- The macron is the house mark strip cut to 0.6 of its length, so Ā ā Ē ē Ī ī Ū ū no longer read like À à (the Vietnamese grave is the full-length strip lying).
- Dutch: J́ and j́ (íj́ ÍJ́) through ccmp.
- Vertical metrics 1050 / −350 (line 1.40): the capitals sit centred in the line box, so text centres in UI containers; Vietnamese stacks stay inside the line.
- Bar ends lying on the baseline or the cap height no longer flare past it (T E F L Z 7 5 are exactly 700 tall, like H I).
- Lowercase joints: the arch of n m r h u leaves the stem through a deeper cut (0.14 x-height), so the shoulder thins into the joint.
- Kerning: lowercase pairs never close in at one point tighter than the references (eg, eo, ru …).
- S and s: each spine edge is one curve with a true inflection, joined to the bowls with matching tangent and curvature (no ripple at the centre); the spine weighs 0.96 of the side stroke in every weight, like the reference fonts (no bulge in Bold).
- Kerning: every pair checked (about 135,000 per weight) and kept inside the envelope of Inter, Liberation, DejaVu, Carlito and Poppins (figure pairs never looser than their median, e.g. 96); no pair closer than an ink gap of 26 units.

## 0.973
- Lowercase r ends in a vertical cut (50° inner corner, like c); g keeps Regular's tail curve in every weight; capital G with one vertical cut and a stretched round; I i l spacing; z diagonal weight.

## 0.972
- Capital Ư horn depth per weight; visual-weight review.

## 0.971
- Full-length grave on ì Ì.

## 0.970
- Acute tilted 18°, one top line for stacked acutes (ấ ắ ế ố); C G kerning never closer than O.

## 0.969
- Complete Vietnamese, English, French and Spanish; lowercase æ œ ø; narrow no-break spaces.

## 0.961 – 0.968
- Lowercase (option F) added to the capitals; consistent weight growth (R2c); spacing by optical white (S1c).
