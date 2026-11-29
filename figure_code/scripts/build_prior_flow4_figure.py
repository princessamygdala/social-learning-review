# -*- coding: utf-8 -*-
"""Paper-structure version of build_prior_flow3_figure.py (same rows and counts, headers follow Chapters 3, 1 and 4).
Where the starting belief comes from, how it enters the model, and how it changed social learning.
Same layout as scripts/build_uncertainty_figure_v3.py. Reads data/figure_pass_2026-11-05/priors_coded_2026-11-11.json.
Band width = study-result pairs (a study with two results contributes two bands).
    python3 scripts/build_prior_flow3_figure.py
"""
import json, collections, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
plt.rcParams.update({'font.family': 'Arial', 'font.size': 9.5, 'savefig.dpi': 240})
INK, MUTED = '#0b0b0b', '#52514e'
D = [x for x in json.load(open('data/figure_pass_2026-11-05/priors_coded_2026-11-11.json')) if x.get('keep')]

# Left column follows the X chapter: Agent, Source (social, environment), Target, Setting, plus no stated source.
LGRP = [("The Agent: Traits of the Agent", '#3f8f5b'), ("The Source: Source Characteristics", '#eb6834'),
        ("The Source: Non-Social Source Characteristics", '#1baf7a'), ("The Target: What People Learn About the Target", '#6250d6'),
        ("The Setting: A Joint Task or a Common Goal", '#b8860b'), ("When the Source Is Also the Target", '#c0407a'),
        ("No stated source", '#8a8985')]
_OLD = {'Agent': "The Agent: Traits of the Agent", 'Source: social': "The Source: Source Characteristics",
        'Source: environment': "The Source: Non-Social Source Characteristics", 'Target': "The Target: What People Learn About the Target",
        'Setting': "The Setting: A Joint Task or a Common Goal", 'No stated source': "No stated source"}
LCOL = dict(LGRP)
def xsec(x):
    g, k = _xsec(x)
    if k == "Earlier experience with the same person or group": return "When the Source Is Also the Target", k
    return _OLD[g], k
def _xsec(x):
    s, raw, tgt = x['prior_source_h'], x['prior_source'], x['prior_target']
    if s.startswith('Own'): return 'Agent', s
    if s == "Expectation of others reported before the task": return 'Agent', "Own expectation of others, reported before the task"
    if raw == "Partner's role or incentive alignment": return 'Setting', "Partner framed as collaborator or competitor"
    if s in ("Stereotype or group label", "Face or appearance"): return 'Target', s
    if s == "Description, role or reputation given by the experimenter": return 'Target', "Description or reputation of the person"
    if s == "Earlier partner or task phase":
        return ('Target', "Earlier experience with the same person or group") if tgt in ("Another person", "A group") \
            else ('Source: social', "Earlier partner or task phase")
    if s == "Advice or instruction": return 'Source: social', s
    if s == "Average of other people": return 'Source: social', "Other people's average ratings or choices"
    if s == "Information about the option": return 'Source: environment', s
    if s in ("Neutral or uninformative start", "No stated source"): return 'No stated source', s
    raise ValueError(s)
def lgroup(s):
    raise RuntimeError('use xsec')

MGRP = [("Prior, set before learning", ["Set from the participant's own ratings or choices", "Set from other participants' ratings",
                                 "Set from task information", "Fixed by the experimenter"]),
        ("Prior, fitted", ["Fitted free parameter", "Weighted mix of self and others, weight fitted"]),
        ("Update rule or value function: pull toward a reference", ["Pulled toward a reference on every trial, weight fitted"]),
        ("State space: carried across partners", ["Carried over from earlier partners", "Reset when social information arrives"]),
        ("Not in the model", ["Not in the model or not reported"])]
MSHORT = {"Set from the participant's own ratings or choices": "From the person's own ratings or choices",
          "Set from other participants' ratings": "From other participants' ratings", "Set from task information": "From task information",
          "Fixed by the experimenter": "Fixed by the experimenter", "Fitted free parameter": "Fitted starting value",
          "Weighted mix of self and others, weight fitted": "Weighted mix of self and others",
          "Pulled toward a reference on every trial, weight fitted": "Pulled toward a reference on every trial",
          "Carried over from earlier partners": "Carried over from earlier partners",
          "Reset when social information arrives": "Reset when social information arrives",
          "Not in the model or not reported": "Not in the model or not reported"}
mids_all = [m for _, g in MGRP for m in g]
assert {x['implemented_as_h'] for x in D} <= set(mids_all), {x['implemented_as_h'] for x in D} - set(mids_all)

RGRP = [("Learning over trials: the starting belief", ["Prior persisted or changed little", "Prior gave way as evidence accumulated",
                                                "Belief returned to the prior when the partner or task changed", "Prior compared across sessions",
                                                "Available social prior not used"]),
        ("Learning over trials: updating", ["How much people updated depended on the prior"]),
        ("Learning over trials: accuracy", ["Lower accuracy", "Higher accuracy", "No reliable difference in accuracy"]),
        ("Chapter 4: People's Own Choices", ["Own preference or self-view moved toward the other's",
                                             "Prior shaped which information people sought or sent"]),
        ("Chapter 4: Impressions and Moral Preferences", ["Belief about the other stayed tilted toward the self",
                            "Belief about the other was not tilted toward the self", "Prior combined own preference with others' average",
                            "Prior misjudged others' actual behavior"]),
        ("Chapter 4: Generalization to New People, Tasks and Cases", ["Prior carried over to new partners, members or people"]),
        ("Chapter 3: differences between people", ["Prior differed by group or condition", "Prior did not differ by group or condition",
                                        "Prior related to traits, symptoms, genes or brain"]),
        ("Not tested", ["Only the model fit shows the prior; no further analysis"])]
RSHORT = {"Prior persisted or changed little": "Persisted or changed little", "Prior gave way as evidence accumulated": "Gave way as evidence accumulated",
          "Belief returned to the prior when the partner or task changed": "Returned when the partner or task changed",
          "Prior carried over to new partners, members or people": "Carried over to new partners or members",
          "Prior compared across sessions": "Compared across sessions",
          "How much people updated depended on the prior": "Depended on the starting belief",
          "Own preference or self-view moved toward the other's": "Own preference moved toward the other's",
          "Belief about the other stayed tilted toward the self": "Belief about the other tilted toward the self",
          "Belief about the other was not tilted toward the self": "Belief about the other not tilted toward the self",
          "Prior combined own preference with others' average": "Combined own preference with others' average",
          "Prior differed by group or condition": "Differed by group or condition", "Prior did not differ by group or condition": "Did not differ by group or condition",
          "Prior related to traits, symptoms, genes or brain": "Related to traits, symptoms, genes or brain",
          "Prior shaped which information people sought or sent": "Shaped what information people sought or sent",
          "Prior misjudged others' actual behavior": "Misjudged others' actual behavior", "Available social prior not used": "Available social starting belief not used",
          "Only the model fit shows the prior; no further analysis": "In the model only, no further test"}
outs = [o for _, g in RGRP for o in g]
NOT_TESTED = set(RGRP[-1][1])

def results(x):
    r = set(x['what_happened_h'])
    o = x.get('outcome_h') or {}
    for k in ('early', 'late'):
        v = o.get(k)
        if not v: continue
        r.add('Lower accuracy' if v.startswith('Lower') else 'Higher accuracy' if v.startswith('Higher') else 'No reliable difference in accuracy')
    return sorted(r)
recs = [(x, r) for x in D for r in results(x)]
assert {r for _, r in recs} <= set(outs), {r for _, r in recs} - set(outs)

L = xsec
Mk = lambda x: next((g, x['implemented_as_h']) for g, items in MGRP if x['implemented_as_h'] in items)
LDET = {g: [k for k, _ in collections.Counter(xsec(x)[1] for x, _ in recs if xsec(x)[0] == g).most_common()] for g, _ in LGRP}
MDET = {g: [k for k in items if any(x['implemented_as_h'] == k for x, _ in recs)] for g, items in MGRP}
left = [(g, k) for g, _ in LGRP for k in LDET[g]]
mids = [(g, k) for g, _ in MGRP for k in MDET[g]]
F1 = collections.Counter((L(x), Mk(x), r in NOT_TESTED) for x, r in recs)
F2 = collections.Counter((L(x)[0], Mk(x), r) for x, r in recs)
cntL = collections.Counter(L(x) for x, _ in recs); cntM = collections.Counter(Mk(x) for x, _ in recs); cntR = collections.Counter(r for _, r in recs)
studiesL = collections.Counter(L(x) for x in D)
gap, ggap, MINH = 1.8, 9.0, 4.0

def stack(groups, size):
    pos, head, y = {}, {}, 0
    for g, items in groups:
        if not items: continue
        y += ggap; head[g] = y - 3.9
        for k in items:
            pos[k] = y; y += max(size(k), MINH) + gap
    return pos, head, y

lp, lhead, lh = stack([(g, [(g, k) for k in LDET[g]]) for g, _ in LGRP], lambda k: cntL[k])
mp, mhead, mh = stack([(g, [(g, k) for k in MDET[g]]) for g, _ in MGRP], lambda k: cntM[k])
rp, rhead, rh = stack([(g, [o for o in os_ if cntR[o]]) for g, os_ in RGRP], lambda o: cntR[o])
H = max(lh, mh, rh); lo, mo, ro = (H - lh) / 2, (H - mh) / 2, (H - rh) / 2
fig, ax = plt.subplots(figsize=(18.6, 11)); X0, X1, X2, w = 0, 1, 2, .014

def band(xa, a, xb, b, v, c, alpha):
    m = (xa + xb) / 2
    verts = [(xa, a), (m, a), (m, b), (xb, b), (xb, b + v), (m, b + v), (m, a + v), (xa, a + v), (xa, a)]
    codes = [Path.MOVETO] + [Path.CURVE4] * 3 + [Path.LINETO] + [Path.CURVE4] * 3 + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=c, alpha=alpha, lw=0))

min_ = {k: mp[k] + mo for k in mids}
for g, c in LGRP:
    if not LDET[g]: continue
    ax.text(X0 - w - .012, lhead[g] + lo, g, ha='right', va='center', fontweight='bold', color=INK)
    for k in LDET[g]:
        yy = lp[(g, k)] + lo; v0 = cntL[(g, k)]
        ax.add_patch(plt.Rectangle((X0 - w, yy), w, v0, color=c, lw=0))
        ax.text(X0 - w - .012, yy + v0 / 2, f'{k}  ({studiesL[(g, k)]})', ha='right', va='center', color=INK)
        for nt in (False, True):
            for mk in mids:
                v = F1[((g, k), mk, nt)]
                if not v: continue
                band(X0, yy, X1, min_[mk], v, c, .18 if nt else .6); yy += v; min_[mk] += v
mout = {k: mp[k] + mo for k in mids}; rin = {o: rp[o] + ro for o in outs if o in rp}
for mk in mids:
    for g, c in LGRP:
        for o in outs:
            v = F2[(g, mk, o)]
            if not v: continue
            band(X1 + w, mout[mk], X2, rin[o], v, c, .18 if o in NOT_TESTED else .6); mout[mk] += v; rin[o] += v
for g, _ in MGRP:
    if not MDET[g]: continue
    ax.text(X1 + w / 2, mhead[g] + mo, g, ha='center', va='center', fontweight='bold', color=INK,
            bbox=dict(boxstyle='square,pad=.15', fc='white', ec='none', alpha=.85))
    for k in MDET[g]:
        yy = mp[(g, k)] + mo; v0 = cntM[(g, k)]
        ax.add_patch(plt.Rectangle((X1, yy), w, v0, color=MUTED, lw=0))
        ax.text(X1 + w + .012, yy + v0 / 2, f'{MSHORT[k]}  ({len({id(x) for x, _ in recs if Mk(x) == (g, k)})})', ha='left', va='center', color=INK, fontsize=8.8,
                bbox=dict(boxstyle='square,pad=.12', fc='white', ec='none', alpha=.8))
for g, os_ in RGRP:
    shown = [o for o in os_ if o in rp]
    if not shown: continue
    ax.text(X2 + w + .012, rhead[g] + ro, g, ha='left', va='center', fontweight='bold', color=INK)
    for o in shown:
        ax.add_patch(plt.Rectangle((X2, rp[o] + ro), w, cntR[o], color=MUTED, lw=0))
        ax.text(X2 + w + .012, rp[o] + ro + cntR[o] / 2, f'{RSHORT.get(o, o)}  ({cntR[o]})', ha='left', va='center', color=INK)
ax.text(X0 - w - .012, -8, 'Where the starting belief comes from (Chapter 3)', ha='right', fontweight='bold', fontsize=10.5)
ax.text(X1 + w / 2, -8, 'How it enters the model (Chapter 1)', ha='center', fontweight='bold', fontsize=10.5)
ax.text(X2 + w + .012, -8, 'What it changed (learning over trials and Chapter 4)', ha='left', fontweight='bold', fontsize=10.5)
ax.text(X0 - .84, H + 3, 'Left numbers: studies. Right numbers and band widths: studies showing each result; a study can show several. Faded bands: no further test.',
        color=MUTED, fontsize=8.8)
ax.set_xlim(-.86, 2.98); ax.set_ylim(H + 5, -13); ax.axis('off')
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig('writeups/figures/NF_prior_flow4_2026-11-25.png')
with open('data/figure_pass_2026-11-05/prior_flow4_counts_2026-11-25.csv', 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['source_group', 'implementation_group', 'implemented_as'] + outs)
    for g, _ in LGRP:
        for mk in mids:
            row = [F2[(g, mk, o)] for o in outs]
            if sum(row): wr.writerow([g, *mk] + row)
print(len(D), 'studies', len(recs), 'study-result pairs')
