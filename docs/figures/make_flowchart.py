#!/usr/bin/env python3
"""Generate Figure 1 (methods flowchart) as SVG + editable PPTX from one layout.

Every number on the figure comes from the code defaults or from the trained
parameter file models/jitter_reducer_S001.json, so if those change, edit the
TEXT below and re-run:

    python3 docs/figures/make_flowchart.py            # writes .svg and .pptx next to this file
    rsvg-convert -z 2 Figure1_methods_flowchart.svg -o Figure1_methods_flowchart.png

Needs: python-pptx (pip install python-pptx).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
W, H = 1300, 1575
FONT = 'Liberation Sans, Arial, Helvetica, sans-serif'

# ------------------------------------------------------------------ styles
STY = {
    'data':   dict(fill='#E8EEF7', stroke='#3B5B8C'),
    'live':   dict(fill='#FFFFFF', stroke='#444444'),
    'train':  dict(fill='#F1F1EC', stroke='#6B6B5E'),
    'reduce': dict(fill='#E6F2EA', stroke='#2F7A4A', dash=True),
    'noise':  dict(fill='#FBE9E2', stroke='#B4532A'),
    'robot':  dict(fill='#ECECEC', stroke='#333333'),
    'eval':   dict(fill='#F3EEF8', stroke='#5E4B8B'),
}

# ------------------------------------------------------------------ layout
LX, LW = 40, 500          # training column
RX, RW = 600, 620         # test / real-time column
ROW0, ROWH, GAP = 224, 92, 28
LANE = 1245               # right-hand lane for the step-7 -> evaluation arrow


def row_y(k):             # k = 1..8
    return ROW0 + (k - 1) * (ROWH + GAP)


boxes = []                # (key, x, y, w, h, style, title, lines)
arrows = []               # (points, kind, label, label_xy, anchor)
texts = []                # (x, y, text, size, bold, italic, anchor, color)


def box(key, x, y, w, h, style, title, *lines):
    boxes.append((key, x, y, w, h, style, title, list(lines)))
    return x, y, w, h


def arrow(pts, kind='solid', label=None, lxy=None, anchor='middle'):
    arrows.append((pts, kind, label, lxy, anchor))


def text(x, y, s, size=16, bold=False, italic=False, anchor='middle', color='#222'):
    texts.append((x, y, s, size, bold, italic, anchor, color))


# top: dataset
box('data', 40, 30, 1220, 100, 'data',
    'Public EEG data: PhysioNet EEG Motor Movement/Imagery Database (v1.0.0)',
    'Subject S001 · 14 runs · 64 channels recorded, 21 sensorimotor channels used (FC, C, CP) · 160 Hz',
    'Task = executed movement · cues: left fist, right fist, both fists, both feet, rest (T0)')

LC, RC = LX + LW / 2, RX + RW / 2
text(LC, 168, 'TRAINING  (runs 1, 3, 5, 7, 9)', 17, bold=True)
text(LC, 188, 'baseline + executed fist and fists/feet runs', 14, italic=True, color='#555')
text(RC, 168, 'HELD-OUT TEST  (runs 11, 13) · real-time replay in ROS 2', 17, bold=True)
text(RC, 188, 'never seen by decoder or reducer training', 14, italic=True, color='#555')
arrow([(LC, 130), (LC, 150)])
arrow([(RC, 130), (RC, 150)])

# right column: the live pipeline
R = {}
R[1] = box('r1', RX, row_y(1), RW, ROWH, 'live', '1. EEG replay  (eeg_decoder)',
           'held-out runs streamed back-to-back at 160 Hz, real time',
           'also publishes /bci/true_label (cue actually given)')
R[2] = box('r2', RX, row_y(2), RW, ROWH, 'live', '2. Preprocessing (causal)',
           '4th-order Butterworth 8–30 Hz band-pass + 60 Hz notch (Q = 30)',
           '2 s sliding window, new decision every 0.25 s')
R[3] = box('r3', RX, row_y(3), RW, ROWH, 'live', '3. Decoder: 5-class CSP + LDA',
           'CSP 8 components (Ledoit–Wolf) → shrinkage LDA',
           'p = [left, right, fists, feet, rest] at 4 Hz')
R[4] = box('r4', RX, row_y(4), RW, ROWH, 'reduce', '4. Decision filter  (trained, mode = full)',
           'EMA α = 0.5 → threshold 0.4 (below → rest) → dwell k = 1',
           'k = 1 selected, so dwell does not delay switches')
R[5] = box('r5', RX, row_y(5), RW, ROWH, 'live', '5. Command mapper',
           'top class → joint velocity 0.3 rad/s, republished at 50 Hz',
           'left/right → base pan ± · fists/feet → shoulder lift ± · rest → 0')
R[6] = box('r6', RX, row_y(6), RW, ROWH, 'noise', '6. Jitter injector  (seeded, 50 Hz)',
           'Gaussian σ = 0.03 rad/s · tremor 0.05 rad/s at 5 Hz',
           'spurious 6 /min × 0.25 s at 0.3 rad/s · 5 % dropped (hold last)')
R[7] = box('r7', RX, row_y(7), RW, ROWH, 'reduce', '7. Command reducer  (trained)',
           'direction gate 0 s (selected = off) → 2nd-order Butterworth low-pass',
           'fc = 0.35 × decision Nyquist (2 Hz) = 0.70 Hz  (Wn = 0.028)')
R[8] = box('r8', RX, row_y(8), RW, ROWH, 'robot', '8. Simulated UR3 arm',
           'Gazebo Harmonic + ROS 2 Lyrical forward velocity controller',
           'soft limits: pan ±3.0 rad, lift −2.4 … −0.8 rad')

for k in range(1, 8):
    arrow([(RC, row_y(k) + ROWH), (RC, row_y(k + 1))])

# left column: offline training
L = {}
L[2] = box('l2', LX, row_y(2), LW, ROWH, 'train', 'Same preprocessing',
           'identical causal filter, 2 s window / 0.25 s hop',
           'rest windows subsampled to balance the classes')
L[3] = box('l3', LX, row_y(3), LW, ROWH, 'train', 'Train decoder',
           '5-class CSP (8) + LDA',
           'cross-validated, grouped by trial (no window overlap)')
L[4] = box('l4', LX, row_y(4), LW, ROWH, 'train', 'Out-of-fold decoding',
           '4 contiguous blocks per run; each block decoded',
           'by a CSP + LDA refit without it (+ guard gap)')
L[5] = box('l5', LX, row_y(5), LW, ROWH, 'train', 'Offline simulation of full chain',
           'jitter_core.py: same code as the ROS 2 nodes',
           'same injected jitter, training seeds 1000 + run')
tune_h = 2 * ROWH + GAP
L[6] = box('l6', LX, row_y(6), LW, tune_h, 'train', 'Tune reducer (coordinate search)',
           'α ∈ {0.2 … 1.0}, threshold ∈ {0 … 0.6}, dwell ∈ {1 … 6}',
           'gate ∈ {0 … 0.4 s}, cutoff ∈ {0.15 … 1.0} × 2 Hz',
           'cost = NRMSE + 0.15·log₁₀(jerk / jerk_jittered)',
           '+ 0.15·log₁₀(reversals / reversals_jittered)',
           's.t. correct-direction time ≥ 0.8 × raw decoder',
           'selected: α 0.5 · thr 0.4 · dwell 1 · gate 0 s · fc 0.70 Hz')

arrow([(LC, 194), (LC, row_y(2))])
for k in (2, 3, 4, 5):
    arrow([(LC, row_y(k) + ROWH), (LC, row_y(k + 1))])
arrow([(RC, 194), (RC, row_y(1))])

# trained things passed across (dashed)
y3 = row_y(3) + ROWH / 2
arrow([(LX + LW, y3), (RX, y3)], 'dashed', 'decoder', (570, y3 - 8))
y4 = row_y(4) + ROWH / 2
y7 = row_y(7) + ROWH / 2
arrow([(LX + LW, row_y(6) + 40), (563, row_y(6) + 40), (563, y4), (RX, y4)], 'dashed')
arrow([(LX + LW, y7), (RX, y7)], 'dashed', 'gate, fc', (570, y7 - 8))

# evaluation
EY = row_y(8) + ROWH + 58
box('eval', 40, EY, 1220, 100, 'eval', 'Evaluation on held-out runs 11 + 13 (mean ± sd over seeds)',
    'clean reference (no jitter, no filter, 1 pass)  +  4 jittered conditions × 10 matched seeds:',
    'jittered, no reduction  ·  decision filter only  ·  command reducer only  ·  both stages')
# metrics are computed on the commanded velocity that leaves step 7 (what the controller receives)
arrow([(RX + RW, y7), (LANE, y7), (LANE, EY)], 'solid',
      'metrics use commanded velocity', (LANE - 10, EY - 12), 'end')
# arm state not used yet
arrow([(RC, row_y(8) + ROWH), (RC, EY)], 'dotted',
      '/joint_states (planned)', (RC - 10, EY - 12), 'end')

MY = EY + 100 + 45
MW = 390
metrics = [
    ('Smoothness', 'SPARC, log dimensionless jerk (LDLJ)', 'per cue (+1 s lag) · RMS jerk (rad/s³)'),
    ('Task performance', 'tracking error (NRMSE) on intended', 'velocity · correct- / wrong-direction %'),
    ('Stability and delay', 'false starts /min, direction reversals', '/min, latency to first correct move (s)'),
]
for i, (t, a, b) in enumerate(metrics):
    x = 40 + i * (MW + 25)
    box(f'm{i}', x, MY, MW, 100, 'eval', t, a, b)
    arrow([(x + MW / 2, EY + 100), (x + MW / 2, MY)])

# rates + legend
NY = MY + 100 + 32
text(650, NY, 'Rates (Nyquist): EEG 160 Hz (80 Hz) · decisions 4 Hz (2 Hz) · commands 50 Hz (25 Hz). '
     'Tremor is injected at the command level because 5 Hz > decision Nyquist.',
     14, italic=True, color='#444')
LY = NY + 30


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
         'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="white"/>']

    def t(x, y, s, size, bold=False, italic=False, anchor='middle', color='#1a1a1a'):
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        st = (' font-weight="bold"' if bold else '') + (' font-style="italic"' if italic else '')
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{FONT}" '
                 f'font-size="{size}" fill="{color}"{st}>{s}</text>')

    for _, x, y, w, h, style, title, lines in boxes:
        s = STY[style]
        dash = ' stroke-dasharray="9 6"' if s.get('dash') else ''
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{s["fill"]}" '
                 f'stroke="{s["stroke"]}" stroke-width="2"{dash}/>')
        block = 24 + 22 * len(lines)
        ty = y + (h - block) / 2 + 19
        t(x + w / 2, ty, title, 19, bold=True)
        for i, ln in enumerate(lines):
            t(x + w / 2, ty + 24 + 22 * i, ln, 16, color='#333')
    for pts, kind, label, lxy, anchor in arrows:
        d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        da = {'dashed': ' stroke-dasharray="7 5"', 'dotted': ' stroke-dasharray="2 5"'}.get(kind, '')
        col = '#888' if kind == 'dotted' else '#444'
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{da} marker-end="url(#ah)"/>')
        if label:
            t(lxy[0], lxy[1], label, 14, italic=True, anchor=anchor, color='#555')
    for x, y, s, size, bold, italic, anchor, color in texts:
        t(x, y, s, size, bold, italic, anchor, color)
    # legend
    o.append(f'<rect x="40" y="{LY}" width="44" height="24" rx="5" fill="#E6F2EA" stroke="#2F7A4A" '
             f'stroke-width="2" stroke-dasharray="9 6"/>')
    t(94, LY + 18, 'trained; active only in reduction conditions', 15, anchor='start', color='#333')
    o.append(f'<path d="M 430,{LY + 12} L 480,{LY + 12}" stroke="#444" stroke-width="2" '
             f'stroke-dasharray="7 5" marker-end="url(#ah)"/>')
    t(490, LY + 18, 'trained model / parameters', 15, anchor='start', color='#333')
    o.append(f'<path d="M 700,{LY + 12} L 750,{LY + 12}" stroke="#888" stroke-width="2" '
             f'stroke-dasharray="2 5" marker-end="url(#ah)"/>')
    t(760, LY + 18, 'planned', 15, anchor='start', color='#333')
    o.append(f'<rect x="870" y="{LY}" width="44" height="24" rx="5" fill="#FBE9E2" stroke="#B4532A" stroke-width="2"/>')
    t(924, LY + 18, 'noise added on purpose', 15, anchor='start', color='#333')
    o.append(f'<rect x="1105" y="{LY}" width="44" height="24" rx="5" fill="#F1F1EC" stroke="#6B6B5E" stroke-width="2"/>')
    t(1159, LY + 18, 'offline only', 15, anchor='start', color='#333')
    o.append('</svg>')
    (OUT / 'Figure1_methods_flowchart.svg').write_text('\n'.join(o), encoding='utf-8')


def pptx():
    from pptx import Presentation
    from pptx.util import Emu, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.oxml.ns import qn
    from lxml import etree

    PX = 9525
    E = lambda v: Emu(int(round(v * PX)))
    rgb = lambda h: RGBColor.from_string(''.join(c * 2 for c in h.lstrip('#')) if len(h.lstrip('#')) == 3 else h.lstrip('#'))
    prs = Presentation()
    prs.slide_width, prs.slide_height = E(W), E(H)
    sl = prs.slides.add_slide(prs.slide_layouts[6])

    def tb(x, y, w, h, paras, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, shape=None):
        tf = (shape or sl.shapes.add_textbox(E(x), E(y), E(w), E(h))).text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'):
            setattr(tf, m, E(4))
        for i, (s, size, bold, italic, color) in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            r = p.add_run()
            r.text = s
            f = r.font
            f.name, f.size, f.bold, f.italic = 'Arial', Pt(size * 0.75), bold, italic
            f.color.rgb = rgb(color)
        return tf

    def dash(line, kind):
        if kind in ('dashed', 'dotted'):
            ln = line._get_or_add_ln()
            pd = etree.SubElement(ln, qn('a:prstDash'))
            pd.set('val', 'dash' if kind == 'dashed' else 'sysDot')

    def head(line):
        ln = line._get_or_add_ln()
        te = etree.SubElement(ln, qn('a:tailEnd'))
        te.set('type', 'triangle')

    for _, x, y, w, h, style, title, lines in boxes:
        s = STY[style]
        sh = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, E(x), E(y), E(w), E(h))
        sh.adjustments[0] = min(0.5, 10 / min(w, h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(s['fill'])
        sh.line.color.rgb = rgb(s['stroke'])
        sh.line.width = Pt(1.5)
        if s.get('dash'):
            dash(sh.line, 'dashed')
        sh.shadow.inherit = False
        tb(0, 0, 0, 0, [(title, 19, True, False, '#1a1a1a')] +
           [(ln, 16, False, False, '#333333') for ln in lines], shape=sh)

    for pts, kind, label, lxy, anchor in arrows:
        col = '#888888' if kind == 'dotted' else '#444444'
        for i in range(len(pts) - 1):
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
            c.line.color.rgb = rgb(col)
            c.line.width = Pt(1.5)
            dash(c.line, kind)
            if i == len(pts) - 2:
                head(c.line)
        if label:
            lw = 9 * len(label)
            lx = {'middle': lxy[0] - lw / 2, 'start': lxy[0], 'end': lxy[0] - lw}[anchor]
            al = {'middle': PP_ALIGN.CENTER, 'start': PP_ALIGN.LEFT, 'end': PP_ALIGN.RIGHT}[anchor]
            tb(lx, lxy[1] - 16, lw, 22, [(label, 14, False, True, '#555555')], align=al)

    for x, y, s, size, bold, italic, anchor, color in texts:
        lw = 1240
        tb(x - lw / 2, y - size - 2, lw, size + 10, [(s, size, bold, italic, color)])

    # legend
    def swatch(x, style):
        s = STY[style]
        sh = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, E(x), E(LY), E(44), E(24))
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(s['fill'])
        sh.line.color.rgb = rgb(s['stroke']); sh.line.width = Pt(1.5)
        if s.get('dash'):
            dash(sh.line, 'dashed')

    def leg_line(x, kind):
        c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x), E(LY + 12), E(x + 50), E(LY + 12))
        c.line.color.rgb = rgb('#888888' if kind == 'dotted' else '#444444')
        c.line.width = Pt(1.5); dash(c.line, kind); head(c.line)

    def leg_text(x, s, w):
        tb(x, LY, w, 24, [(s, 15, False, False, '#333333')], align=PP_ALIGN.LEFT)

    swatch(40, 'reduce'); leg_text(90, 'trained; active only in reduction conditions', 330)
    leg_line(430, 'dashed'); leg_text(486, 'trained model / parameters', 210)
    leg_line(700, 'dotted'); leg_text(756, 'planned', 100)
    swatch(870, 'noise'); leg_text(920, 'noise added on purpose', 180)
    swatch(1105, 'train'); leg_text(1155, 'offline only', 120)

    notes = sl.notes_slide.notes_text_frame
    notes.text = ('Figure 1. Methods overview. All values come from the code defaults and '
                  'models/jitter_reducer_S001.json. Regenerate with docs/figures/make_flowchart.py.')
    prs.save(OUT / 'Figure1_methods_flowchart.pptx')


if __name__ == '__main__':
    svg()
    pptx()
    print('wrote', OUT / 'Figure1_methods_flowchart.svg', 'and .pptx')
