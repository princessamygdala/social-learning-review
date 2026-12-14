# Tomova et al. (2022)

**Acute isolation increases reward responsiveness in human adolescents**

Tomova, L., Towner, E., Thomas, K., Zhang, L., Palminteri, S., & Blakemore, S.-J. (2025). Acute isolation is associated with increased reward seeking and reward learning in human adolescents. *Communications Psychology*, *3*, 306. https://doi.org/10.1038/s44271-025-00306-6

2022 · preprint (research square, december 5, 2022) · [DOI: 10.1038/s44271-025-00306-6](https://doi.org/10.1038/s44271-025-00306-6) · [code/repository](https://osf.io/kbgsv)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, code available, fMRI · neural, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Isolation heightens the pull of reward, particularly when outcomes are signaled by social cues such as faces, and virtual interaction offsets this only partly while itself dampening learning from social feedback. The effects were larger in adolescents who were already lonelier, indicating that the response to isolation depends on baseline social circumstances.

**Research question (LLM generated):** How a period of acute social isolation changes reward seeking and reinforcement learning in adolescents, and whether virtual contact substitutes for face-to-face contact.

**Study focus (LLM generated):** Effects of acute social isolation on reward seeking and reinforcement learning in adolescents; probabilistic reversal learning of stimulus-reward contingencies where outcomes are signaled by socially-valenced cues versus non-social symbols, with no social agent evaluating the participant

**Task description:** Participants completed a probabilistic reversal learning task in which they chose between two slot machines, receiving either social feedback (smiling/neutral faces) or non-social feedback (+/0 symbols), with contingencies reversing every 7 trials. Separately, they completed an effort-based decision-making task where they chose whether to exert effort for high/low rewards in social/non-social contexts.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic feedback from slot machines delivered via social cues (faces) or non-social cues (symbols). |
| Target (learns about) | World; stimulus-reward contingencies (which slot machine pays more). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η_pos, η_neg, β |
| θ, social parameter | HIGH confidence |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner (feedback from pre-programmed stimuli).

**Agent constellation:** Individual (Both the probabilistic reversal learning task (social vs. non-social feedback = smiling/neutral faces vs. +/0 symbols) and the effort-based decision task use pre-programmed stimuli as feedback; there is no live or passive social agent/target in the task itself, only socially-framed feedback stimuli.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Social exclusion and isolation; Uncertainty and change; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting which of two slot machines will pay out (80/20 contingencies that reverse), including fictitious updating of the unchosen machine.
- Evaluation: Weighing a high or low reward against a high or low effort requirement in the effort-based decision-making task, in social and non-social contexts.
- Action / policy: Deciding whether to accept an effortful trial for the offered reward, and which slot machine to select after each reversal.

**Partner type:** none (No social counterpart at any point; the 'social' condition used pre-recorded smiling/neutral face images as feedback cues.)

**Setting:** lab

**Stimuli:** Slot machines with probabilistic outcomes; social feedback (averaged smiling/neutral faces); non-social feedback (plus/zero symbols); effort task with social pictures (people hugging/laughing) vs. nature pictures.

### Main results and effect sizes

- Isolation increased loneliness (iso total vs. start: d = 1.06; iso media vs. start: d = 0.68)
- Isolation increased reward seeking: faster RTs for high rewards in iso total vs. baseline (d = 0.60-0.82)
- Isolation increased learning from positive PEs, especially from social feedback (social: d = 12.38; non-social: d = 1.11)
- Virtual interactions partially remediated effects but decreased social learning (iso media social learning_pos vs. baseline: d = 2.36 decrease)
- Univariate neural reward sensitivity in OC predicted reward seeking after isolation (r = 0.53)
- Higher chronic loneliness associated with stronger isolation effects on reward seeking in social contexts (b = -0.07)

**Effect sizes:**

- MEDIUM confidence — implausibly large, may reflect hierarchical Bayesian estimation properties rather than meaningful behavioral difference

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (averaged face stimuli — smiling/neutral) [social] |
| Source content | outcome (positive/neutral facial feedback) [social] |
| Target type | world (slot machine reward contingencies) [non-social] |
| Target content | stimulus (which slot machine is more rewarding) [non-social] |

## Algorithmic level

**Winning model:** Fictitious Update model (separate learning rates: $\eta_{pos}$, $\eta_{neg}$; inverse temperature $\beta$; updates both chosen and unchosen options)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- MEDIUM confidence — mean fitted values not reported numerically in text

**Update rule (LLM generated):**

```text
Methods 'Computational modelling', Eqs. 4–5 (preprint p. 16/30; equations are images in the PDF, read from the rendered page): V_{c, t} = V_{c, t−1} + η^rew(O_{t−1} − V_{c, t−1}) if O_{t−1} > 0; V_{c, t} = V_{c, t−1} + η^pun(O_{t−1} − V_{c, t−1}) if O_{t−1} < 0 (4); V_{nc, t} = V_{nc, t−1} + η^pun(−O_{t−1} − V_{nc, t−1}) if O_{t−1} > 0; V_{nc, t} = V_{nc, t−1} + η^rew(−O_{t−1} − V_{nc, t−1}) if O_{t−1} < 0 (5); choice Eq. 6: p(A) = 1 / (1 + e^{−β(V_A − V_B)})
```

**Social parameter(s):** HIGH confidence — no dedicated social parameter in the model; social effects from condition-level comparison

**Social parameter, fitted value:** HIGH confidence

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Reward-Punishment (RP) | Rescorla-Wagner | 3 | LOOIC=6496.03, WAIC=6420.71, Stacking=0.137, Pseudo-BMA=0.033 |
| Experience-Weighted Attraction (EWA) | EWA | 3 | LOOIC=6547.52, WAIC=6445.72, Stacking=0.000, Pseudo-BMA=0.000 |
| EWA with separate LRs (EWArp) | EWA | 4 | LOOIC=6510.42, WAIC=6418.88, Stacking=0.330, Pseudo-BMA=0.025 |
| Fictitious Update (FU) | Rescorla-Wagner (counterfactual) | 3 | LOOIC=6388.75, WAIC=6315.90, Stacking=0.533, Pseudo-BMA=0.942 |

**Comparison metric:** LOOIC, WAIC, Bayesian Stacking, Pseudo-BMA

**Fitting method:** Individual-level fit via hierarchical Bayesian analysis (hBayesDM package; MCMC sampling with 4 chains, 1000 post-warmup iterations each)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Univariate GLM + MVPA (SVM classification) — applied to baseline MID task only, not to the reward learning task

**Analysis type:** ROI (atlas-based ROIs for individual differences analysis; whole-brain group contrast mentioned for MID task validation but coordinates not reported)

**Contrasts:**

- High reward anticipation > no reward anticipation (MID task)
- ROI-based extraction of univariate mean activation and multivariate decoding accuracy

**Key regions:** insula, AI, amygdala, midbrain, thalamus

### Peak coordinates (MNI)

LOW confidence — no original peak coordinates reported; ROIs from atlas/literature

## Study methodology, limitations and future directions

**Study design:** experiment (acute-isolation session (total isolation vs isolation-with-virtual-media vs baseline) crossed with social vs non-social reward-learning feedback)

**Field of study:** Neuroscience

**Method:** fMRI (baseline MID task only) + behavioral (reward learning and effort tasks across 3 sessions)

**Population:** adolescents (16–19)

**Sample size:** N = 40 (42 recruited, 2 dropped; ages 16-19; within-subjects design with 3 sessions: baseline, iso total, iso media)

**Publication type:** preprint (research square, december 5, 2022)

**Preregistered:** Yes (OSF: https://osf.io/kbgsv; deviations from preregistration documented in supplement Note 7)

**Role of modeling:** outcome / biomarker (RL parameters were compared across sessions: learning_pos increased after total isolation, especially for social feedback, and decreased for social feedback after isolation-with-media relative to baseline.)

**Code / repository:** [https://osf.io/kbgsv](https://osf.io/kbgsv)

**Limitations (from the paper):**

- Short duration of isolation
- participants knew isolation would end
- findings may not translate to chronic loneliness
- neural processes underlying isolation-induced changes during reward seeking and reward learning remain unexplored (no fMRI during reward tasks)
- unclear whether experimental findings translate to real-life chronic loneliness
- chronic and acute loneliness can have opposite effects on social behavior
- chronic loneliness was relatively low in the sample
- speculative interpretation of iso media effects on social learning.

**Future directions (from the paper):**

- First, the neural processes underlying isolation-induced changes during reward seeking and reward learning remain to be explored... direct experimental assessment in humans would provide further evidence of isolation-induced increases in reward responsiveness.
- Second, whether our experimental findings can be translated to the effects of real-life chronic loneliness is unknown.
- Further assessment of the relationship between acute and chronic loneliness should address fundamental questions concerning the nature, origins and interrelations between loneliness and mental health problems in adolescence.
- However, these interpretations are speculative and replication and further specification of these findings is needed.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | shared |

---

Study ID `a31e49169e6cf1741_s1` · [Open this study on the review website](../index.html#paper/tomova2022a)
