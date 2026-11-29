# -*- coding: utf-8 -*-
"""What changes social learning (Chapter 3 parts and subsections) and which model feature changed (Chapter 1 and 2).
Left: each coded contrast placed under the Chapter 3 subsection that discusses it. Contrasts about the person
(section Source or Target) from studies the chapter discusses under "When the Source Is Also the Target" go to that
part. Right: the model feature that differed. Band width = tested contrasts; faded = no reliable difference or no test.
    python3 scripts/build_x_to_features_figure.py <sot_studies.json> <out.png>
sot_studies.json maps study_id -> list of "When the Source Is Also the Target" subsections citing the study.
"""
import json, sys, collections, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
plt.rcParams.update({'font.family': 'Arial', 'font.size': 9.5, 'savefig.dpi': 240})
MUTED = '#52514e'
SRC = 'data/figure_pass_2026-11-05/source_target_coded_2026-11-11.json'
D = [d for d in json.load(open(SRC)) if d['effect'] != 'unclear']
SOT = json.load(open(sys.argv[1]))
OUT = sys.argv[2]

PARTS = [("The Agent", '#3f8f5b'), ("The Source", '#eb6834'), ("The Target", '#6250d6'),
         ("The Setting", '#b08a1e'), ("When the Source Is Also the Target", '#c0407a')]
SUBS = {
 "The Agent": ["Traits of the Agent", "States of the Agent"],
 "The Source": ["Source Characteristics", "Beyond a Single Social Source", "Non-Social Source Characteristics"],
 "The Target": ["Who the Target Is", "What People Learn About the Target", "How Self and Other Relate"],
 "The Setting": ["A Joint Task or a Common Goal", "Instructions and Task Frame"],
 "When the Source Is Also the Target": ["Learning How Good a Source Is", "Agreement With a Source", "Cooperation and Competition",
                                        "Partners Who Respond to the Learner", "Learning About a Group From Its Members"]}
C = {  # (section, characteristic) -> (part, subsection)
 ('Setting', 'Learner trait or group'): ("The Agent", "Traits of the Agent"),
 ('Setting', 'Learner age'): ("The Agent", "Traits of the Agent"),
 ('Setting', "Learner's assumed shared belief in own network"): ("The Agent", "Traits of the Agent"),
 ('Setting', 'Drug or brain stimulation'): ("The Agent", "States of the Agent"),
 ('Setting', 'Learner brain lesion (vmPFC)'): ("The Agent", "States of the Agent"),
 ('Setting', 'Valence of outcome'): ("The Source", "Non-Social Source Characteristics"),
 ('Setting', 'Stakes'): ("The Source", "Non-Social Source Characteristics"),
 ('Setting', 'Dataset (sampling procedure and network size)'): ("The Source", "Beyond a Single Social Source"),
 ('Setting', 'Advantageous or disadvantageous inequity'): ("The Setting", "A Joint Task or a Common Goal"),
 ('Setting', 'Cooperative or competitive'): ("The Setting", "A Joint Task or a Common Goal"),
 ('Setting', 'Forced initial partner assignment'): ("The Setting", "A Joint Task or a Common Goal"),
 ('Setting', "Instruction about the partners' role"): ("The Setting", "Instructions and Task Frame"),
 ('Setting', 'Instruction about opponent'): ("The Setting", "Instructions and Task Frame"),
 ('Setting', "Instruction about the competitor's strategy"): ("The Setting", "Instructions and Task Frame"),
 ('Setting', 'Instruction to ignore stereotypes'): ("The Setting", "Instructions and Task Frame"),
 ('Setting', 'Social or non-social task frame'): ("The Setting", "Instructions and Task Frame"),
 ('Source', 'Group norm or majority'): ("The Source", "Beyond a Single Social Source"),
 ('Source', 'Group size'): ("The Source", "Beyond a Single Social Source"),
 ('Source', 'Network structure'): ("The Source", "Beyond a Single Social Source"),
 ('Source', 'Number of transmission pathways'): ("The Source", "Beyond a Single Social Source"),
 ('Source', 'Generation in a transmission chain'): ("The Source", "Beyond a Single Social Source"),
 ('Source', 'Social or non-social cue or feedback'): ("The Source", "Non-Social Source Characteristics"),
 ('Source', 'Social or own-experience information'): ("The Source", "Non-Social Source Characteristics"),
 ('Target', 'Self or other'): ("The Target", "Who the Target Is"),
 ('Target', 'Who benefits (friend, stranger, group)'): ("The Target", "Who the Target Is"),
 ('Target', 'Closeness or familiarity'): ("The Target", "Who the Target Is"),
 ('Target', 'Ingroup or outgroup'): ("The Target", "Who the Target Is"),
 ('Target', 'Human or computer'): ("The Target", "Who the Target Is"),
 ('Target', 'Whether human or bot identity is disclosed'): ("The Target", "Who the Target Is"),
 ('Target', 'Anonymity of the partner'): ("The Target", "Who the Target Is"),
 ('Target', 'Social group or non-social symbol'): ("The Target", "Who the Target Is"),
 ('Target', 'Valence of feedback'): ("The Target", "How Self and Other Relate"),
 ('Target', "Other's evaluation of the self (like, dislike, neutral)"): ("The Target", "How Self and Other Relate"),
 ('Target', 'Cooperative or competitive'): ("The Setting", "A Joint Task or a Common Goal"),
}
for c in ['Moral character (harmful or helpful)', 'Generosity of the other (high vs low sharing)', 'Stereotype or reputation',
          'Race or ethnicity', "Partner's socioeconomic status", "Partner's psychiatric diagnosis", "Other's preference (patient or impulsive)",
          "Receiver's preference (punish or compensate)", 'Threat or hostility of the opponent', 'Prior trait congruent with new evidence (halo)']:
    C[('Target', c)] = ("The Target", "What People Learn About the Target")
for c in ['Human or computer', 'Age', 'Closeness or familiarity', 'Ingroup or outgroup', 'Reputation or stereotype', 'Stereotype or reputation',
          'Facial expression or appearance', "Demonstrator's empathy level", "Other's preference (patient or impulsive)", 'Skill or accuracy',
          'Reliability or consistency over time', "Demonstrator's degree of bias", 'Helpful or misleading intentions',
          'Framed cause of invalid advice (intentions or game rules)', 'Riskiness of the advice',
          'Responsiveness to the learner (e.g. mimicry, adaptive opponent)']:
    C[('Source', c)] = ("The Source", "Source Characteristics")
SOT_BY_CHAR = {'Skill or accuracy': "Learning How Good a Source Is", 'Reliability or consistency over time': "Learning How Good a Source Is",
               'Helpful or misleading intentions': "Learning How Good a Source Is", 'Framed cause of invalid advice (intentions or game rules)': "Learning How Good a Source Is",
               'Social or own-experience information': "Learning How Good a Source Is", 'Reputation or stereotype': "Learning How Good a Source Is",
               'Facial expression or appearance': "Learning How Good a Source Is",
               "Other's preference (patient or impulsive)": "Agreement With a Source", "Demonstrator's empathy level": "Agreement With a Source",
               'Cooperative or competitive': "Cooperation and Competition",
               'Responsiveness to the learner (e.g. mimicry, adaptive opponent)': "Partners Who Respond to the Learner",
               'Group norm or majority': "Learning About a Group From Its Members"}

def place(d):
    sub = SOT.get(d['study_id'])
    if sub and d['section'] in ('Source', 'Target'):
        s = SOT_BY_CHAR.get(d['characteristic'])
        if s is None or s not in sub:
            s = sub[0] if len(sub) == 1 else s or sub[0]
        return ("When the Source Is Also the Target", s)
    k = (d['section'], d['characteristic'])
    if k not in C: raise ValueError(k)
    return C[k]

# right side: Chapter 1 model features, in chapter order, then Chapter 2 strategy, then null rows
RIGHT = [("Estimates", ["Uncertainty or volatility"]),
         ("Update rule", ["Higher learning rate", "Lower learning rate", "Learning rate differed by outcome valence"]),
         ("Value function", ["Value placed on outcomes or on the partner"]),
         ("Parameters", ["Prior or initial value", "Higher weight on social information", "Lower weight on social information"]),
         ("Response rule", ["Choice consistency or response process"]),
         ("Strategy (Chapter 2)", ["Different strategy or best-fitting model"]),
         ("Mixed", ["Opposite directions across conditions"]),
         ("Tested, no effect", ["No reliable difference"]),
         ("Not tested", ["Values reported without a test"])]
FADED = {"No reliable difference", "Values reported without a test"}
G = {}
def g(label, *effects):
    for e in effects: G[e] = label
g("Higher weight on social information", "More reliance on the source")
g("Lower weight on social information", "Less reliance on the source", "More reliance on own performance", "More reliance on own past choice")
g("Higher learning rate", "More updating"); g("Lower learning rate", "Less updating")
g("Learning rate differed by outcome valence", "Larger positivity bias in updating", "Larger valence effect in updating", "More learning from losses relative to gains",
  "Separate valenced learning rates fit best", "Smaller positivity bias in updating", "Larger negativity bias in updating")
g("Opposite directions across conditions", "Mixed (say which in note)")
g("No reliable difference", "No reliable difference"); g("Values reported without a test", "Not formally tested")
g("Different strategy or best-fitting model", "Different strategy or model", "Separate parameters per target fit best", "Less depth of reasoning",
  "More weight on avoiding the opponent", "More weight on deviating from the opponent", "Less model-based control", "Self-other mergence present",
  "More expected influence", "Less attribution to the group", "More transmission")
g("Prior or initial value", "More positive starting belief", "More negative starting belief", "Stronger group-based prior", "Higher initial norm",
  "Higher prior expectation of zapping", "More hostile belief", "Less trust (lower investment bias)", "Lower bias to invest")
g("Uncertainty or volatility", "More uncertainty", "Less uncertainty", "Stronger volatility coupling", "Weaker volatility coupling",
  "Larger drug effect on volatility", "Narrower reference dispersion", "Less use of uncertainty in judgments", "Higher kappa for bad trustee")
g("Value placed on outcomes or on the partner", "Higher value placed on outcomes", "Lower value placed on outcomes", "More weight on generosity relative to reward",
  "Social reward tracked partner cooperation", "Expectation tracked partner cooperation more", "More sensitivity to unfairness",
  "Higher inferred money sensitivity", "Smaller inferred moral cost", "Weaker aversion to zapping", "Stronger preference for close targets",
  "Less weight on comparative payoff", "Weaker preference for cooperation")
g("Choice consistency or response process", "More consistent choices", "Less consistent choices", "Lower response caution", "Wider threshold",
  "Longer non-decision time")

recs = []
for d in D:
    if d['effect'] not in G: raise ValueError(d['effect'])
    recs.append((place(d), G[d['effect']], d['study_id'], d['characteristic']))
recs = list(dict.fromkeys(recs))
M = collections.Counter((k, e) for k, e, _, _ in recs)
outs = [o for _, os_ in RIGHT for o in os_]
left = [(p, s) for p, _ in PARTS for s in SUBS[p] if any(k[0] == (p, s) for k in M)]
lv = {k: sum(v for (a, b), v in M.items() if a == k) for k in left}
rv = {o: sum(v for (a, b), v in M.items() if b == o) for o in outs}
ls = {k: len({st for kk, e, st, _ in recs if kk == k}) for k in left}
gap, ggap, MINH = 1.6, 7.0, 3.2
def stack(groups, size):
    pos, head, y = {}, {}, 0
    for grp, items in groups:
        items = [i for i in items if size(i)]
        if not items: continue
        y += ggap; head[grp] = y - 3.0
        for k in items: pos[k] = y; y += max(size(k), MINH) + gap
    return pos, head, y
lp, lhead, lh = stack([(p, [(p, s) for s in SUBS[p]]) for p, _ in PARTS], lambda k: lv.get(k, 0))
rp, rhead, rh = stack(RIGHT, lambda o: rv.get(o, 0))
H = max(lh, rh); lo, ro = (H - lh) / 2, (H - rh) / 2
fig, ax = plt.subplots(figsize=(13, 1.2 + .055 * H)); w = .014; rin = {o: rp[o] + ro for o in rp}
for p, c in PARTS:
    if p not in lhead: continue
    ax.text(-w - .012, lhead[p] + lo, p, ha='right', va='center', fontweight='bold', color=c)
    for s in SUBS[p]:
        k = (p, s)
        if k not in lp: continue
        y = lp[k] + lo
        ax.add_patch(plt.Rectangle((-w, y), w, lv[k], color=c, lw=0))
        ax.text(-w - .012, y + lv[k] / 2, f'{s}  ({ls[k]})', ha='right', va='center')
        for o in outs:
            v = M[(k, o)]
            if not v: continue
            a, b = y, rin[o]
            verts = [(0, a), (.5, a), (.5, b), (1, b), (1, b + v), (.5, b + v), (.5, a + v), (0, a + v), (0, a)]
            codes = [Path.MOVETO] + [Path.CURVE4] * 3 + [Path.LINETO] + [Path.CURVE4] * 3 + [Path.CLOSEPOLY]
            ax.add_patch(PathPatch(Path(verts, codes), facecolor=c, alpha=.15 if o in FADED else .6, lw=0)); y += v; rin[o] += v
for grp, os_ in RIGHT:
    shown = [o for o in os_ if o in rp]
    if not shown: continue
    ax.text(1 + w + .012, rhead[grp] + ro, grp, ha='left', va='center', fontweight='bold')
    for o in shown:
        ax.add_patch(plt.Rectangle((1, rp[o] + ro), w, rv[o], color=MUTED, lw=0))
        ax.text(1 + w + .012, rp[o] + ro + rv[o] / 2, f'{o}  ({rv[o]})', ha='left', va='center')
ax.text(-w - .012, -5, 'What changes social learning (Chapter 3)', ha='right', fontweight='bold', fontsize=10.5)
ax.text(1 + w + .012, -5, 'Which model feature changed (Chapters 1 and 2)', ha='left', fontweight='bold', fontsize=10.5)
ax.text(-.95, H + 3, 'Left numbers: studies. Right numbers and band widths: tested contrasts. Faded: no reliable difference, or values reported without a test.',
        fontsize=8.6, color=MUTED)
ax.set_xlim(-.97, 2.0); ax.set_ylim(H + 5, -8); ax.axis('off')
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(OUT)
with open(OUT.replace('.png', '_placement.csv'), 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['part', 'subsection', 'study_id', 'characteristic', 'model_feature'])
    for (p, s), e, st, ch in recs: wr.writerow([p, s, st, ch, e])
print(len(recs), 'contrasts', len({r[2] for r in recs}), 'studies')
for k in left: print(k, ls[k], lv[k])
