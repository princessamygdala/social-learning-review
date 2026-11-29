# -*- coding: utf-8 -*-
"""Chapter 1 figure: which model feature carries the social variable, per study.
Reads NEW_social_param_slot (primary) and sps_<slot> (primary or secondary) from data/clean/social_slots.csv,
studies with NEW_include_in_figures == '1'. Bars: studies with the slot as primary (dark) and as secondary only (light).
    python3 scripts/build_ch1_slot_figure.py
"""
import csv, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'Arial', 'font.size': 10, 'savefig.dpi': 240})
INK, MUTED, DARK, LIGHT = '#0b0b0b', '#52514e', '#2f5d8a', '#a9c3dc'
R = [r for r in csv.DictReader(open('data/clean/social_slots.csv')) if r.get('NEW_include_in_figures') == '1']
GROUPS = [("Inputs", [("source_model", "Model of how the source produces its information")]),
          ("State space", [("belief_state", "The other's trait, intent or policy is the hidden state")]),
          ("Estimates", [("uncertainty", "Uncertainty or volatility about the other or the source")]),
          ("Update rule", [("learning_rate", "Social or socially modulated learning rate"),
                           ("prediction_error", "Social prediction error term")]),
          ("Value function", [("value", "Social term in value (other-regarding weight, inequity, social reward)")]),
          ("Parameters", [("prior", "Prior or initial value set by social information"),
                          ("integration_weight", "Weight on social information against one's own")]),
          ("Response rule", [("decision", "Social bias or temperature at the choice")]),
          ("Strategies (Chapter 2)", [("recursion", "Depth of reasoning about the other")]),
          ("Other", [("other", "Social element fits none of these features")]),
          ("No social term", [("none", "Model has no social term")])]
N = len(R)
prim = collections.Counter(r['NEW_social_param_slot'] for r in R)
anyc = {s: sum(r.get('sps_' + s) == '1' or r['NEW_social_param_slot'] == s for r in R) for _, items in GROUPS for s, _ in items}
rows = []
for g, items in GROUPS:
    rows.append(('head', g, None))
    for s, lab in items: rows.append(('bar', lab, s))
fig, ax = plt.subplots(figsize=(10.5, 0.36 * len(rows) + 1.2))
y = 0; yt = []
for kind, lab, s in rows:
    if kind == 'head':
        ax.text(-2, y, lab, ha='right', va='center', fontweight='bold', color=INK); y += 1; continue
    p = prim.get(s, 0); sec = max(anyc[s] - p, 0)
    ax.barh(y, p, height=.62, color=DARK, lw=0); ax.barh(y, sec, left=p, height=.62, color=LIGHT, lw=0)
    ax.text(-2, y, lab, ha='right', va='center', color=INK, fontsize=9.3)
    ax.text(p + sec + 2, y, f'{p}' + (f' + {sec}' if sec else ''), ha='left', va='center', color=MUTED, fontsize=9)
    y += 1
ax.set_ylim(y, -1); ax.set_xlim(0, max(anyc.values()) * 1.15)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(MUTED); ax.tick_params(axis='y', left=False, labelleft=False); ax.tick_params(axis='x', colors=MUTED)
ax.set_xlabel('Studies', color=MUTED)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=DARK, label='Main place the social variable enters'), Patch(color=LIGHT, label='Also enters here (secondary)')],
          loc='lower right', frameon=False, fontsize=9)
ax.set_title(f'Where the social variable enters the model ({N} studies; 1 not yet classified)', loc='left', fontsize=11, fontweight='bold', x=-.62)
fig.subplots_adjust(left=.47, right=.97, top=.94, bottom=.08)
fig.savefig('writeups/figures/NF_ch1_social_slot_2026-11-25.png')
with open('data/figure_pass_2026-11-05/ch1_social_slot_counts_2026-11-25.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['chapter1_feature', 'slot', 'primary', 'primary_or_secondary'])
    for g, items in GROUPS:
        for s, _ in items: w.writerow([g, s, prim.get(s, 0), anyc[s]])
print(N, dict(prim), anyc)
