#!/usr/bin/env python3
"""Generate Figure 1 (methods flowchart) as SVG + editable PPTX from one layout.

Every number on the figure comes from the code defaults or from the trained
parameter files models/jitter_reducer_S001.json and
models/jitter_mitigator_S001.json, so if those change, edit the TEXT below and
re-run:

    python3 docs/figures/make_flowchart.py            # writes .svg and .pptx next to this file
    rsvg-convert -z 2 Figure1_methods_flowchart.svg -o Figure1_methods_flowchart.png

Needs: python-pptx (pip install python-pptx).

Revised 2026-12-20 after Dr. Chakraborty's comments (Dec 12):
  - shaded panels split offline training (left) from the live test (right)
  - thicker dashed arrows, routed through the gap so they don't touch text;
    one arrow from "Tune reducer" branches to both step 4 and step 7
  - the same short forms everywhere (alpha, thr, dwell k, gate, fc, dir)
  - one grey box groups the evaluation and the three metric boxes
  - step 3 says how CSP handles 5 classes; step 7 gives the filter delay
  - NRMSE reference (cued velocity) and the soft-limit check are stated
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
W = 1330
FONT = 'Liberation Sans, Arial, Helvetica, sans-serif'

# ------------------------------------------------------------------ styles
STY = {
    'data':   dict(fill='#E8EEF7', stroke='#3B5B8C'),
    'live':   dict(fill='#FFFFFF', stroke='#444444'),
    'train':  dict(fill='#FFFFFF', stroke='#6B6B5E'),
    'reduce': dict(fill='#E6F2EA', stroke='#2F7A4A', dash=True),
    'robot':  dict(fill='#ECECEC', stroke='#333333'),
    'eval':   dict(fill='#F3EEF8', stroke='#5E4B8B'),
}
PANEL = {
    'offline': dict(fill='#F4F3EC', stroke='#C9C6B4'),   # left: before the test
    'live':    dict(fill='#EEF3FA', stroke='#B9C8DE'),   # right: during the test
    'group':   dict(fill='#F2F2F2', stroke='#BDBDBD'),   # evaluation section
}

# ------------------------------------------------------------------ layout
LX, LW = 40, 460          # training column  (40 .. 500)
RX, RW = 640, 600         # test column      (640 .. 1240)
TRUNK = 570               # x of the vertical dashed line in the gap
ROW0, ROWH, GAP = 238, 100, 26
LANE = 1292               # right-hand lane for the step-7 -> evaluation arrow


def row_y(k):             # k = 1..8
    return ROW0 + (k - 1) * (ROWH + GAP)


panels = []               # (x, y, w, h, style)
boxes = []                # (key, x, y, w, h, style, title, lines)
arrows = []               # (points, kind, label, label_xy, anchor, label_size)
texts = []                # (x, y, text, size, bold, italic, anchor, color, width)
dots = []                 # (x, y) junction dots on dashed lines


def panel(x, y, w, h, style):
    panels.append((x, y, w, h, style))


def box(key, x, y, w, h, style, title, *lines):
    boxes.append((key, x, y, w, h, style, title, list(lines)))
    return x, y, w, h


def arrow(pts, kind='solid', label=None, lxy=None, anchor='middle', size=14):
    arrows.append((pts, kind, label, lxy, anchor, size))


def text(x, y, s, size=16, bold=False, italic=False, anchor='middle', color='#222', width=600):
    texts.append((x, y, s, size, bold, italic, anchor, color, width))


# top: dataset
box('data', 22, 24, 1236, 110, 'data',
    'Public EEG data: PhysioNet EEG Motor Movement/Imagery Database (v1.0.0)',
    'S001 shown (one subject) · 64 ch recorded, 21 sensorimotor used (FC, C, CP) · 160 Hz',
    'cues: left fist, right fist, both fists, both feet, rest (T0)',
    'executed task shown · imagined task uses the same pipeline (train runs 1, 4, 6, 8, 10 · test runs 12, 14)')

LC, RC = LX + LW / 2, RX + RW / 2
PTOP = 156
PBOT = row_y(8) + ROWH + 16
panel(22, PTOP, 506, PBOT - PTOP, 'offline')
panel(612, PTOP, 646, PBOT - PTOP, 'live')
arrow([(LC, 134), (LC, PTOP)])
arrow([(RC, 134), (RC, PTOP)])

text(LC, PTOP + 27, 'OFFLINE TRAINING  (before the test)', 17, bold=True, width=490)
text(LC, PTOP + 48, 'runs 1, 3, 5, 7, 9: baseline + executed fist and fists/feet runs',
     14, italic=True, color='#555', width=490)
text(RC, PTOP + 27, 'LIVE TEST  (real-time replay in ROS 2)', 17, bold=True, width=630)
text(RC, PTOP + 48, 'held-out runs 11, 13 · never seen by decoder, reducer or mitigator training',
     14, italic=True, color='#555', width=630)

# right column: the live pipeline
R = {}
R[1] = box('r1', RX, row_y(1), RW, ROWH, 'live', '1. EEG replay  (eeg_decoder)',
           'held-out runs streamed back-to-back at 160 Hz, real time',
           'also publishes /bci/true_label (cue actually given)')
R[2] = box('r2', RX, row_y(2), RW, ROWH, 'live', '2. Preprocessing (causal)',
           '4th-order Butterworth 8–30 Hz band-pass + 60 Hz notch (Q = 30)',
           '2 s sliding window, new decision every 0.25 s')
R[3] = box('r3', RX, row_y(3), RW, ROWH, 'live', '3. Decoder: 5-class CSP + LDA',
           'multi-class CSP (not one-vs-rest): all 5 class covariances',
           'jointly diagonalized; 8 filters ranked by mutual information',
           'Ledoit–Wolf covariances → shrinkage LDA → 5 class probs at 4 Hz')
R[4] = box('r4', RX, row_y(4), RW, ROWH, 'reduce', '4. Decision filter  (trained, mode = full)',
           'EMA α 0.5 → thr 0.4 (below thr → rest) → dwell k 1',
           'dwell k 1 selected, so dwell does not delay switches')
R[5] = box('r5', RX, row_y(5), RW, ROWH, 'live', '5. Command mapper',
           'top class → joint velocity 0.3 rad/s, republished at 50 Hz',
           'left/right → base pan ± · fists/feet → shoulder lift ± · rest → 0',
           'soft limits (from /joint_states): pan ±3.0 rad, lift −2.4 … −0.8 rad')
R[6] = box('r6', RX, row_y(6), RW, ROWH, 'reduce', '6. Learned mitigator  (replaces 4 + 7)',
           'logistic regression: decoder probs + command history → cued class',
           'hard output (thr 0.4) → low-pass fc 0.30 Hz (0.15 × 2 Hz)',
           'trained on sim logs of training runs · learned condition only')
R[7] = box('r7', RX, row_y(7), RW, ROWH, 'reduce', '7. Command reducer  (trained, Butterworth condition)',
           'gate 0 s (selected = off) → 2nd-order Butterworth low-pass',
           'fc 0.70 Hz = 0.35 × decision Nyquist (2 Hz) · Wn 0.028',
           'adds ≈ 0.32 s delay (group delay, matches Gazebo latency)')
R[8] = box('r8', RX, row_y(8), RW, ROWH, 'robot', '8. Simulated UR3 arm',
           'Gazebo Harmonic + ROS 2 Lyrical forward velocity controller',
           'publishes /joint_states (used by the step 5 limits and evaluation)')

arrow([(RC, PTOP + 56), (RC, row_y(1))])
for k in range(1, 8):
    arrow([(RC, row_y(k) + ROWH), (RC, row_y(k + 1))])

# left column: offline training
L = {}
L[2] = box('l2', LX, row_y(2), LW, ROWH, 'train', 'Same preprocessing',
           'identical causal filter, 2 s window / 0.25 s hop',
           'rest windows subsampled to balance the classes')
L[3] = box('l3', LX, row_y(3), LW, ROWH, 'train', 'Train decoder',
           'same 5-class CSP (8 filters) + LDA as step 3',
           'cross-validated, grouped by trial (no overlap)')
L[4] = box('l4', LX, row_y(4), LW, ROWH, 'train', 'Out-of-fold decoding',
           '4 contiguous blocks per run; each block decoded',
           'by a CSP + LDA refit without it (+ guard gap)')
L[5] = box('l5', LX, row_y(5), LW, ROWH, 'train', 'Offline simulation of full chain',
           'jitter_core.py: same code as the ROS 2 nodes',
           'real out-of-fold decoder output · nothing injected')
tune_h = 2 * ROWH + GAP
L[6] = box('l6', LX, row_y(6), LW, tune_h, 'train', 'Tune reducer (coordinate search)',
           'α ∈ {0.2 … 1.0} · thr ∈ {0 … 0.6} · dwell k ∈ {1 … 6}',
           'gate ∈ {0 … 0.4 s} · fc ∈ {0.15 … 1.0} × 2 Hz',
           'cost = NRMSE + 0.15·log₁₀(jerk / jerk_raw)',
           '+ 0.15·log₁₀(reversals / reversals_raw)',
           's.t. correct-dir % and moving in cues % ≥ 0.8 × raw',
           'selected → step 4: α 0.5 · thr 0.4 · dwell k 1',
           'selected → step 7: gate 0 s · fc 0.70 Hz')

arrow([(LC, PTOP + 56), (LC, row_y(2))])
for k in (2, 3, 4, 5):
    arrow([(LC, row_y(k) + ROWH), (LC, row_y(k + 1))])

# trained things passed across (dashed, thicker, routed through the gap)
y3 = row_y(3) + ROWH / 2
arrow([(LX + LW, y3), (RX, y3)], 'dashed', 'decoder', (TRUNK, y3 - 12), size=14)
y4 = row_y(4) + ROWH / 2
y7 = row_y(7) + ROWH / 2
yt = row_y(6) + tune_h / 2          # middle of the Tune reducer box
arrow([(LX + LW, yt), (TRUNK, yt)], 'dashed_noarrow')
arrow([(TRUNK, yt), (TRUNK, y4), (RX, y4)], 'dashed', 'α, thr, k', (TRUNK + 35, y4 - 12), size=13)
arrow([(TRUNK, yt), (TRUNK, y7), (RX, y7)], 'dashed', 'gate, fc', (TRUNK + 35, y7 - 12), size=13)
dots.append((TRUNK, yt))

# evaluation section (one grey group box around evaluation + metrics)
GY = PBOT + 58
EY = GY + 18
EH = 120
MH = 110
MY = EY + EH + 40
GH = (MY + MH + 18) - GY
panel(22, GY, 1236, GH, 'group')
box('eval', 40, EY, 1200, EH, 'eval',
    'Evaluation on held-out test runs  (real decoder output, deterministic replay)',
    'conditions: raw · decision filter only · command reducer only · both (Butterworth) · learned',
    'Gazebo closed loop: S001, S002 (executed) · offline twin fitted to Gazebo: 106 subjects, executed + imagined',
    'extra twin tests: R02 eyes-closed rest (false starts) · decision-filter setting sweep')
# metrics use the commanded velocity leaving step 6/7 and, in Gazebo, the measured joint velocity
arrow([(RX + RW, y7), (LANE, y7), (LANE, EY + EH / 2), (1240, EY + EH / 2)], 'solid',
      'commanded velocity', (LANE - 10, GY - 14), 'end')
arrow([(RC, row_y(8) + ROWH), (RC, EY)], 'solid',
      '/joint_states (measured)', (RC - 10, GY - 14), 'end')

MW = (1200 - 2 * 25) / 3
metrics = [
    ('Smoothness', 'SPARC, LDLJ per cue (+1 s decoder lag)', 'RMS jerk (rad/s³)'),
    ('Task performance', 'correct-dir %, dir precision, wrong-dir %', 'NRMSE vs cued velocity (secondary)'),
    ('Stability and delay', 'false starts/min, reversals/min,', 'latency to first correct move (s),',
     'outside soft limits % (Gazebo)'),
]
for i, (t, *ls) in enumerate(metrics):
    x = 40 + i * (MW + 25)
    box(f'm{i}', x, MY, MW, MH, 'eval', t, *ls)
    arrow([(x + MW / 2, EY + EH), (x + MW / 2, MY)])

# rates + footnote + legend
NY = GY + GH + 32
text(W / 2 - 25, NY, 'Rates (Nyquist): EEG 160 Hz (80 Hz) · decisions 4 Hz (2 Hz) · commands 50 Hz (25 Hz). '
     'No synthetic jitter: the only jitter is the real decoder\'s output.',
     14, italic=True, color='#444', width=1236)
text(W / 2 - 25, NY + 22, 'All settings shown are S001\'s trained values (executed task); '
     'every subject in the twin study gets its own trained settings.',
     14, italic=True, color='#444', width=1236)
LY = NY + 46
H = LY + 40


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
         'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>'
         '<marker id="ahb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" '
         'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="white"/>']

    def t(x, y, s, size, bold=False, italic=False, anchor='middle', color='#1a1a1a'):
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        st = (' font-weight="bold"' if bold else '') + (' font-style="italic"' if italic else '')
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{FONT}" '
                 f'font-size="{size}" fill="{color}"{st}>{s}</text>')

    for x, y, w, h, style in panels:
        p = PANEL[style]
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{p["fill"]}" '
                 f'stroke="{p["stroke"]}" stroke-width="1.5"/>')
    for pts, kind, label, lxy, anchor, size in arrows:
        d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        if kind.startswith('dashed'):
            head = '' if kind == 'dashed_noarrow' else ' marker-end="url(#ahb)"'
            o.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="3" '
                     f'stroke-dasharray="9 6" stroke-linejoin="round"{head}/>')
        else:
            o.append(f'<path d="{d}" fill="none" stroke="#444" stroke-width="2" marker-end="url(#ah)"/>')
    for x, y in dots:
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#333"/>')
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
    for pts, kind, label, lxy, anchor, size in arrows:
        if label:
            t(lxy[0], lxy[1], label, size, italic=True, anchor=anchor, color='#444')
    for x, y, s, size, bold, italic, anchor, color, _w in texts:
        t(x, y, s, size, bold, italic, anchor, color)
    # legend
    o.append(f'<rect x="40" y="{LY}" width="44" height="24" rx="5" fill="#E6F2EA" stroke="#2F7A4A" '
             f'stroke-width="2" stroke-dasharray="9 6"/>')
    t(94, LY + 18, 'trained; active only in reduction conditions', 15, anchor='start', color='#333')
    o.append(f'<path d="M 430,{LY + 12} L 480,{LY + 12}" stroke="#333" stroke-width="3" '
             f'stroke-dasharray="9 6" marker-end="url(#ahb)"/>')
    t(490, LY + 18, 'trained model / settings', 15, anchor='start', color='#333')
    for x, style, label in ((700, 'offline', 'offline, before the test'), (960, 'live', 'live, during the test')):
        p = PANEL[style]
        o.append(f'<rect x="{x}" y="{LY}" width="44" height="24" rx="5" fill="{p["fill"]}" '
                 f'stroke="{p["stroke"]}" stroke-width="1.5"/>')
        t(x + 54, LY + 18, label, 15, anchor='start', color='#333')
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

    def dash(line):
        ln = line._get_or_add_ln()
        pd = etree.SubElement(ln, qn('a:prstDash'))
        pd.set('val', 'dash')

    def head(line):
        ln = line._get_or_add_ln()
        te = etree.SubElement(ln, qn('a:tailEnd'))
        te.set('type', 'triangle')

    def rect(x, y, w, h, fill, stroke, width, radius):
        sh = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, E(x), E(y), E(w), E(h))
        sh.adjustments[0] = min(0.5, radius / min(w, h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
        sh.line.color.rgb = rgb(stroke)
        sh.line.width = Pt(width)
        sh.shadow.inherit = False
        return sh

    for x, y, w, h, style in panels:
        p = PANEL[style]
        rect(x, y, w, h, p['fill'], p['stroke'], 1.1, 14)

    for pts, kind, label, lxy, anchor, size in arrows:
        dashed = kind.startswith('dashed')
        for i in range(len(pts) - 1):
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
            c.line.color.rgb = rgb('#333333' if dashed else '#444444')
            c.line.width = Pt(2.25 if dashed else 1.5)
            if dashed:
                dash(c.line)
            if i == len(pts) - 2 and kind != 'dashed_noarrow':
                head(c.line)

    for x, y in dots:
        d = sl.shapes.add_shape(MSO_SHAPE.OVAL, E(x - 5), E(y - 5), E(10), E(10))
        d.fill.solid(); d.fill.fore_color.rgb = rgb('#333333'); d.line.fill.background()
        d.shadow.inherit = False

    for _, x, y, w, h, style, title, lines in boxes:
        s = STY[style]
        sh = rect(x, y, w, h, s['fill'], s['stroke'], 1.5, 10)
        if s.get('dash'):
            dash(sh.line)
        tb(0, 0, 0, 0, [(title, 19, True, False, '#1a1a1a')] +
           [(ln, 16, False, False, '#333333') for ln in lines], shape=sh)

    for pts, kind, label, lxy, anchor, size in arrows:
        if label:
            lw = 0.62 * size * len(label) + 12
            lx = {'middle': lxy[0] - lw / 2, 'start': lxy[0], 'end': lxy[0] - lw}[anchor]
            al = {'middle': PP_ALIGN.CENTER, 'start': PP_ALIGN.LEFT, 'end': PP_ALIGN.RIGHT}[anchor]
            tb(lx, lxy[1] - size - 4, lw, size + 10, [(label, size, False, True, '#444444')], align=al)

    for x, y, s, size, bold, italic, anchor, color, w in texts:
        tb(x - w / 2, y - size - 2, w, size + 10, [(s, size, bold, italic, color)])

    # legend
    sw = rect(40, LY, 44, 24, '#E6F2EA', '#2F7A4A', 1.5, 5)
    dash(sw.line)
    tb(90, LY, 330, 24, [('trained; active only in reduction conditions', 15, False, False, '#333333')],
       align=PP_ALIGN.LEFT)
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(430), E(LY + 12), E(480), E(LY + 12))
    c.line.color.rgb = rgb('#333333'); c.line.width = Pt(2.25); dash(c.line); head(c.line)
    tb(486, LY, 200, 24, [('trained model / settings', 15, False, False, '#333333')], align=PP_ALIGN.LEFT)
    for x, style, label in ((700, 'offline', 'offline, before the test'), (960, 'live', 'live, during the test')):
        p = PANEL[style]
        rect(x, LY, 44, 24, p['fill'], p['stroke'], 1.1, 5)
        tb(x + 50, LY, 200, 24, [(label, 15, False, False, '#333333')], align=PP_ALIGN.LEFT)

    notes = sl.notes_slide.notes_text_frame
    notes.text = ('Figure 1. Methods overview. All values come from the code defaults, '
                  'models/jitter_reducer_S001.json and models/jitter_mitigator_S001.json. '
                  'Multi-class CSP: MNE CSP with 5 classes (approximate joint diagonalization of the '
                  'class covariances, components ordered by mutual information; Grosse-Wentrup & Buss 2008). '
                  'Regenerate with docs/figures/make_flowchart.py.')
    prs.save(OUT / 'Figure1_methods_flowchart.pptx')


if __name__ == '__main__':
    svg()
    pptx()
    print('wrote', OUT / 'Figure1_methods_flowchart.svg', 'and .pptx')
