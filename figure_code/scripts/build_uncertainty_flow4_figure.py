# -*- coding: utf-8 -*-
"""Paper-structure version of build_uncertainty_figure_v3.py (same rows and counts; headers follow Chapters 3, 1, 2 and 4).
Where uncertainty sits, where it enters the person's model, and what changed. Band width = study records.
Reads data/figure_pass_2026-11-05/uncertainty_recoded_v3_2026-11-11.json (fields where_section, where_detail,
enters_as_v2, model_section, outcome).
    python3 scripts/build_uncertainty_figure_v3.py
"""
import json, collections, csv, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
sys.path.insert(0, 'scripts')
plt.rcParams.update({'font.family': 'Arial', 'font.size': 9.5, 'savefig.dpi': 240})
INK, MUTED = '#0b0b0b', '#52514e'
d = json.load(open('data/figure_pass_2026-11-05/uncertainty_recoded_v3_2026-11-11.json'))
for x in d:  # Chapter 3 placement; rows unchanged
    if x['where_section'] == 'Target' and x['where_detail'] == 'Own traits or self-concept': x['where_section'] = 'Target: self'
SEC = [("Agent", "The Agent: Traits of the Agent", '#3f8f5b'), ("Source: social", "The Source: Source Characteristics", '#eb6834'),
       ("Source: environment", "The Source: Uncertainty in the Environment", '#1baf7a'),
       ("Target", "The Target: What People Learn About the Target", '#6250d6'), ("Target: self", "The Target: How Self and Other Relate", '#6250d6')]
col = {s: c for s, _, c in SEC}
DET = {s: [k for k, _ in collections.Counter(x['where_detail'] for x in d if x['where_section'] == s).most_common()] for s, _, _ in SEC}
MSEC = ["Estimates", "Update rule", "Parameters", "Response rule", "Not in model"]
MLAB = {"Not in model": "Not in the model"}
MDET = {s: [k for k, _ in collections.Counter(x['enters_as_v2'] for x in d if x['model_section'] == s).most_common()] for s in MSEC}
assert {x['model_section'] for x in d} <= set(MSEC), {x['model_section'] for x in d} - set(MSEC)
RGRP = [("Learning over trials: reliance on others", ["More reliance on others", "Less reliance on others", "No reliable change in reliance"]),
        ("Learning over trials: updating", ["More updating", "Less updating", "No reliable change in updating"]),
        ("Learning over trials: accuracy", ["More accurate learning or prediction", "Less accurate learning or prediction"]),
        ("Learning over trials: choice", ["More exploration or less consistent choice", "Less exploration or more consistent choice"]),
        ("Learning over trials: confidence", ["Confidence moved toward the partner's"]),
        ("Strategy (Chapter 2)", ["Shift between imitation and goal inference"]),
        ("Chapter 3: differences between people", ["Uncertainty higher in a group or condition", "Uncertainty lower in a group or condition"]),
        ("Chapter 4: social behavior or attitudes", ["Social behavior or attitude changed"]),
        ("Brain (Chapter 1, neural underpinnings)", ["Brain activity only"]),
        ("Tested, no effect", ["No reliable effect"]),
        ("Not tested", ["Varied or measured, effect not tested", "In the model, no test reported"])]
SHORT = {"More accurate learning or prediction": "More accurate", "Less accurate learning or prediction": "Less accurate",
         "More exploration or less consistent choice": "More exploration", "Less exploration or more consistent choice": "Less exploration",
         "No reliable change in reliance": "No reliable change", "No reliable change in updating": "No reliable change",
         "Varied or measured, effect not tested": "Varied or measured, no test", "In the model, no test reported": "In the model only, no test",
         "Uncertainty higher in a group or condition": "Higher in a group or condition", "Uncertainty lower in a group or condition": "Lower in a group or condition"}
outs = [o for _, g in RGRP for o in g]
NOT_TESTED = set(RGRP[-1][1])
assert {x['outcome'] for x in d} <= set(outs), {x['outcome'] for x in d} - set(outs)
L = lambda x: (x['where_section'], x['where_detail'])
Mk = lambda x: (x['model_section'], x['enters_as_v2'])
left = [(s, k) for s, _, _ in SEC for k in DET[s]]
mids = [(s, k) for s in MSEC for k in MDET[s]]
F1 = collections.Counter((L(x), Mk(x), x['outcome'] in NOT_TESTED) for x in d)
F2 = collections.Counter((x['where_section'], Mk(x), x['outcome']) for x in d)
cnt = lambda key, f: sum(1 for x in d if f(x) == key)
gap, ggap, MINH = 2.2, 10.0, 4.5

def stack(groups, size):
    pos, head, y = {}, {}, 0
    for g, items in groups:
        y += ggap; head[g] = y - 4.2
        for k in items:
            pos[k] = y; y += max(size(k), MINH) + gap
    return pos, head, y

lp, lhead, lh = stack([(s, [(s, k) for k in DET[s]]) for s, _, _ in SEC], lambda k: cnt(k, L))
mp, mhead, mh = stack([(s, [(s, k) for k in MDET[s]]) for s in MSEC], lambda k: cnt(k, Mk))
rp, rhead, rh = stack(RGRP, lambda o: cnt(o, lambda x: x['outcome']))
H = max(lh, mh, rh); lo, mo, ro = (H - lh) / 2, (H - mh) / 2, (H - rh) / 2
fig, ax = plt.subplots(figsize=(18, 11)); X0, X1, X2, w = 0, 1, 2, .014

def band(xa, a, xb, b, v, c, alpha):
    m = (xa + xb) / 2
    verts = [(xa, a), (m, a), (m, b), (xb, b), (xb, b + v), (m, b + v), (m, a + v), (xa, a + v), (xa, a)]
    codes = [Path.MOVETO] + [Path.CURVE4] * 3 + [Path.LINETO] + [Path.CURVE4] * 3 + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=c, alpha=alpha, lw=0))

# left -> middle, colored by where the uncertainty sits; faded when the record has no test
min_ = {k: mp[k] + mo for k in mids}
for s, sl, c in SEC:
    ax.text(X0 - w - .012, lhead[s] + lo, sl, ha='right', va='center', fontweight='bold', color=INK)
    for k in DET[s]:
        yy = lp[(s, k)] + lo; v0 = cnt((s, k), L)
        ax.add_patch(plt.Rectangle((X0 - w, yy), w, v0, color=c, lw=0))
        ax.text(X0 - w - .012, yy + v0 / 2, f'{k}  ({v0})', ha='right', va='center', color=INK)
        for nt in (False, True):
            for mk in mids:
                v = F1[((s, k), mk, nt)]
                if not v: continue
                band(X0, yy, X1, min_[mk], v, c, .18 if nt else .6); yy += v; min_[mk] += v
# middle -> right, still colored by where the uncertainty sits
mout = {k: mp[k] + mo for k in mids}; rin = {o: rp[o] + ro for o in outs}
for mk in mids:
    for s, _, c in SEC:
        for o in outs:
            v = F2[(s, mk, o)]
            if not v: continue
            band(X1 + w, mout[mk], X2, rin[o], v, c, .18 if o in NOT_TESTED else .6); mout[mk] += v; rin[o] += v
for s in MSEC:
    ax.text(X1 + w / 2, mhead[s] + mo, MLAB.get(s, s), ha='center', va='center', fontweight='bold', color=INK,
            bbox=dict(boxstyle='square,pad=.15', fc='white', ec='none', alpha=.85))
    for k in MDET[s]:
        yy = mp[(s, k)] + mo; v0 = cnt((s, k), Mk)
        ax.add_patch(plt.Rectangle((X1, yy), w, v0, color=MUTED, lw=0))
        ax.text(X1 + w + .012, yy + v0 / 2, f'{k}  ({v0})', ha='left', va='center', color=INK, fontsize=8.8,
                bbox=dict(boxstyle='square,pad=.12', fc='white', ec='none', alpha=.8))
for g, os_ in RGRP:
    ax.text(X2 + w + .012, rhead[g] + ro, g, ha='left', va='center', fontweight='bold', color=INK)
    for o in os_:
        v0 = cnt(o, lambda x: x['outcome'])
        ax.add_patch(plt.Rectangle((X2, rp[o] + ro), w, v0, color=MUTED, lw=0))
        ax.text(X2 + w + .012, rp[o] + ro + v0 / 2, f'{SHORT.get(o, o)}  ({v0})', ha='left', va='center', color=INK)
ax.text(X0 - w - .012, -8, 'Where the uncertainty sits (Chapter 3)', ha='right', fontweight='bold', fontsize=10.5)
ax.text(X1 + w / 2, -8, 'Where it enters the model (Chapter 1)', ha='center', fontweight='bold', fontsize=10.5)
ax.text(X2 + w + .012, -8, 'What changed (learning over trials, Chapters 2 to 4)', ha='left', fontweight='bold', fontsize=10.5)
ax.set_xlim(-.92, 2.85); ax.set_ylim(H + 2, -13); ax.axis('off')
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig('writeups/figures/NF_uncertainty_flow4_2026-11-25.png')
with open('data/figure_pass_2026-11-05/uncertainty_model_entry_counts_v4_2026-11-25.csv', 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['where_section', 'model_section', 'enters_as_v2'] + outs)
    for s, _, _ in SEC:
        for mk in mids:
            row = [F2[(s, mk, o)] for o in outs]
            if sum(row): wr.writerow([s, *mk] + row)
print(len(d), len({x['study_id'] for x in d}), collections.Counter(x['model_section'] for x in d))
