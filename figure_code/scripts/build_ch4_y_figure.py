# -*- coding: utf-8 -*-
"""Chapter 4 figure: what social learning changed (rows, grouped by proposed Chapter 4 section) by where the change
was measured (columns). Cells = studies. Reads data/figure_pass_2026-11-05/y_pass_2026-11-25/y_codes_merged_2026-11-25.json
(coded from the extracted main_result of the 698 included studies).
    python3 scripts/build_ch4_y_figure.py
"""
import json, collections, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'Arial', 'font.size': 10, 'savefig.dpi': 240})
INK, MUTED = '#0b0b0b', '#52514e'
A = json.load(open('data/figure_pass_2026-11-05/y_pass_2026-11-25/y_codes_merged_2026-11-25.json'))
ROWS = [("In the learner", [("own_preference_value", "Own preferences and values"), ("own_choice_behavior", "Own choices"),
                            ("self_view", "Self-view"), ("affect_physiology", "Feelings and physiology"),
                            ("confidence_metacognition", "Confidence")]),
        ("About individuals", [("belief_about_individual", "Impressions of a person (trust, traits, intentions)")]),
        ("About groups", [("belief_about_group", "Group beliefs, stereotypes, norms, networks")]),
        ("Between people", [("behavior_toward_other", "Behavior toward others (helping, trusting, punishing, partner choice)")]),
        ("In the group", [("group_level", "Group-level patterns (convergence, conventions, transmission)")]),
        ("Learning only", [("task_knowledge_only", "Task knowledge or accuracy only"), ("neural_only", "Neural signal only")])]
COLS = [("within_task", "Within the\nlearning task"), ("post_test_same_session", "Later test,\nsame session"),
        ("transfer_new_task_or_people", "New task, people\nor domain"), ("later_session", "Later\nsession"), ("outside_lab", "Outside\nthe lab")]
M = collections.Counter((y, s) for a in A for y in a['y_changed'] for s in a['y_scope'])
tot = collections.Counter(y for a in A for y in a['y_changed'])
pers = collections.Counter(y for a in A if a.get('persistence_tested') for y in a['y_changed'])
rows = []
for g, items in ROWS:
    rows.append(('h', g, None))
    for k, lab in items: rows.append(('r', lab, k))
fig, ax = plt.subplots(figsize=(11.5, .42 * len(rows) + 1.8))
vmax = max(M.values())
y = 0
for kind, lab, k in rows:
    if kind == 'h':
        ax.text(-.6, y, lab, ha='right', va='center', fontweight='bold', color=INK); y += 1; continue
    ax.text(-.6, y, f'{lab}  ({tot[k]})', ha='right', va='center', color=INK, fontsize=9.3)
    for j, (c, _) in enumerate(COLS):
        v = M[(k, c)]
        a = 0 if v == 0 else .12 + .88 * (v / vmax) ** .5
        ax.add_patch(plt.Rectangle((j - .46, y - .4), .92, .8, color='#2f5d8a', alpha=a, lw=0) if v else
                     plt.Rectangle((j - .46, y - .4), .92, .8, fill=False, ec='#d8d6d0', lw=.8))
        ax.text(j, y, str(v) if v else '0', ha='center', va='center', fontsize=9, color='white' if a > .55 else (INK if v else '#b3b1ab'))
    v = pers[k]; j = len(COLS) + .25
    ax.text(j, y, str(v), ha='center', va='center', fontsize=9, color=INK if v else '#b3b1ab')
    y += 1
for j, (_, lab) in enumerate(COLS):
    ax.text(j, -1.0, lab, ha='center', va='bottom', fontsize=9, color=INK)
ax.text(len(COLS) + .25, -1.0, 'Lasting change\ntested', ha='center', va='bottom', fontsize=9, color=INK, fontweight='bold')
ax.set_xlim(-4.6, len(COLS) + .8); ax.set_ylim(y, -2.3); ax.axis('off')
ax.text(-4.55, y + .4, 'Cells: studies reporting that change measured there; a study can appear in several cells. Row totals in parentheses. '
        'Coded from the extracted results of the 698 included studies.', fontsize=8.3, color=MUTED)
fig.subplots_adjust(left=0, right=.99, top=.97, bottom=.03)
fig.savefig('writeups/figures/NF_ch4_y_by_scope_2026-11-25.png')
with open('data/figure_pass_2026-11-05/y_pass_2026-11-25/ch4_y_by_scope_counts.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['section', 'y_changed', 'total'] + [c for c, _ in COLS] + ['persistence_tested'])
    for g, items in ROWS:
        for k, _ in items: w.writerow([g, k, tot[k]] + [M[(k, c)] for c, _ in COLS] + [pers[k]])
print(dict(tot)); print('persistence', sum(bool(a.get('persistence_tested')) for a in A))
