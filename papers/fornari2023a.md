# Fornari et al. (2023), Study 1 of 2

**Neuro-computational mechanisms and individual biases in action-outcome learning under moral conflict**

Fornari, L., Ioumpa, K., Nostro, A. D., Evans, N. J., De Angelis, L., Speer, S. P. H., Paracampo, R., Gallo, S., Spezio, M., Keysers, C., & Gazzola, V. (2023). Neuro-computational mechanisms and individual biases in action-outcome learning under moral conflict. *Nature Communications*, *14*, 1218. https://doi.org/10.1038/s41467-023-36807-3

2023 · peer-reviewed journal (nature communications) · [DOI: 10.1038/s41467-023-36807-3](https://doi.org/10.1038/s41467-023-36807-3)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](fornari2023b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants maintained separate expectations for their own money and for the other person's pain and combined them with an individual weighting, and that weighting predicted their explicit reports of the contingencies and their generosity in an unrelated helping task. The moral trade-off is a stable personal quantity that the model captures better than trait empathy questionnaires do.

**Research question (LLM generated):** How people learn action-outcome associations when their own monetary gain comes at the cost of pain to someone else.

**Study focus (LLM generated):** Learning action-outcome associations under moral conflict, where one symbol yields high money to the participant and a painful shock to a confederate; behavioral experiment including devaluation (dropout) trials and an explicit probability-report task.

**Task description:** Probabilistic reinforcement-learning task with two abstract symbols, one lucrative (high money to self, noxious shock to the confederate at 80%) and one considerate (low money, non-painful shock), with money and shock outcomes drawn independently per trial. Conditions run online only: ConflictNoDropout and NoConflictNoDropout (4 blocks x 10 trials each), an explicit report task, and four dropout conditions (4 x (10+10) each). Shock outcomes shown as pre-recorded videos of the actor's facial reaction; the co-participant cover story was fictitious and participants were debriefed.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate's pain expression via video) and self (monetary reward outcome). Source: self + other. |
| Target (learns about) | World: symbol-outcome contingency probabilities for both self-money and other-shocks. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | wf, LRM, LRS, τ |
| θ, social parameter | wf |
| Y, fit to | Choice behavior (binary symbol choices) |

## Computational level

**Players:** Single agent (participant), single target (confederate receiving shocks via pre-recorded videos). Online: N=79; fMRI: N=27.

**Agent constellation:** Dyadic-interactive (Participant learns action-outcome (money for self / shock for other) associations while a single confederate's shock outcomes are shown via pre-recorded video; confederate is passive and never responds to or is affected by the participant's choices in real time.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Empathy and vicarious experience; Emotion inference

**Agent goal:**

- Prediction: Learning, within the first 10 trials of each block, the probability that each symbol leads to high money for the self and to a painful shock for the other, tracked as separate expected values with separate prediction errors; explicit probability reports (0-100) were collected for both outcomes in this experiment only.
- Inference: Inferring from the actor's videotaped facial reaction whether the delivered stimulation was noxious or non-noxious, which is the only available cue to the shock outcome.
- Evaluation: Weighting expected self-money against expected other-shock through the individual valuation parameter wf, which biases the combined value toward the favored outcome and sorts participants into Considerate, Lucrative and Ambiguous preference groups.
- Action / policy: Choosing the lucrative or the considerate symbol on each trial, including the critical 11th trial after being told that either the money or the shock will be dropped from the outcome.

**Partner type:** human (Participants were told a second participant was present in the lab receiving the shocks their choices produced; in reality there was none and outcomes were pre-recorded videos of a human actor (author A.N.) receiving stimulation. Belief in the cover story was measured and participants were debriefed about the deception.)

**Setting:** online

**Stimuli:** Abstract geometric symbols (pairs), pre-recorded videos of confederate receiving electrical stimulation (facial pain expressions), monetary reward amounts (euros).

### Main results and effect sizes

- Choices best described by M2Out (RL model with separable expected values for money and shocks, weighted at outcome phase): M2Out outperformed M1 and M2Dec at predicting 11th trial devaluation choices (log-likelihood comparison; no overlap in posterior distributions across 4000 draws)
- Preference subgroups: 37% Considerate, 30% Lucrative, 33% Ambiguous (Online); 48% Considerate, 11% Lucrative, 41% Ambiguous (fMRI)
- Explicit report bias correlated with choice preference (Pearson's r = 0.51)
- wf correlated with proportion of considerate choices: Kendall's Tau = -0.82 (Online), Tau = -0.84 (fMRI)
- wf predicted donation in independent helping task: Kendall's Tau = -0.47, BF10 = 76
- wf predicted helping better than IRI or MAS trait questionnaires: BF_incl = 11.74 for wf; all other BF_incl < 0.7
- PES loaded significantly on AVPS: t(24) = -5.46, BF10 = 1703; loading did not depend on wf (BF10 = 0.257, evidence of absence)
- PES and PEM both loaded positively on Reward Signature: PES: t(24) = 3.28, BF10 = 12.7; PEM: t(24) = 2.82, BF10 = 4.96
- vmPFC (ventral cluster) showed PES signals dependent on wf; dorsal vmPFC showed PES signals independent of wf
- Parameter recovery: r(wf_simulated, wf_estimated) = 0.69, BF10 > 10^6

**Effect sizes:**

- Explicit report bias ~ considerate choices: r = 0.51
- wf ~ considerate choices: Kendall's Tau = -0.82 (Online), -0.84 (fMRI)
- wf ~ helping task donation: Kendall's Tau = -0.47, BF10 = 76
- PES on AVPS: BF10 = 1703
- PES on RS: BF10 = 12.7
- PEM on RS: BF10 = 4.96
- Explicit report bias (Considerate, Conflict shock-money diff): Cohen's d = 1.54
- wf BF_incl for predicting helping: 11.74

### Source and target

| Role | Coded value |
|---|---|
| Source type | self — monetary reward outcomes [non-social] |
| Source content | outcomes (monetary gains) [non-social] |
| Target type | world — symbol-outcome contingencies for money [non-social] |
| Target content | stimulus (abstract symbol associations) [non-social] |

## Algorithmic level

**Winning model:** M2Out — Rescorla-Wagner with separate EVs for money (EVM) and shock (EVS), weighting factor (wf) applied at outcome phase. PEM = OutM × wf - EVM; PES = OutS × (1-wf) - EVS; EVM = EVM + LRM × PEM; EVS = EVS + LRS × PES; Decision: softmax(τ × [EVM + EVS across options]).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with separable outcome representations and individual preference weighting)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- wf [S]: weighting factor (0-1), captures relative weight of money vs. shock in learning; wf close to 0 = considerate (minimize harm), wf close to 1 = lucrative (maximize money). Distribution shown across participants: Online median ~0.5 (range 0-1); fMRI median ~0.3.
- LRM: learning rate for money outcomes (0-1). Median ~0.25 (Online).
- LRS: learning rate for shock outcomes (0-1). Median ~0.25 (Online).
- τ: inverse temperature (0-5), controls choice stochasticity.

**Update rule (LLM generated):**

```text
M2Out, outcome phase if symbol chosen: PE_M = (Out_M ∗ wf) − EV_M; PE_S = (Out_S ∗ (1−wf)) − EV_S; EV_M = EV_M + LR_M ∗ PE_M; EV_S = EV_S + LR_S ∗ PE_S; decision phase: cat_logit(τ ∗ [EV_M + EV_S, EV_M + EV_S]) (Fig. 5a 'Model formalization', p. 8; also written in the text as Σ[wf·LR_M·PE_M] + Σ[(1−wf)·LR_S·PE_S], Results p. 7)
```

**Social term (LLM generated):**

```text
wf enters the outcome scaling: PE_M = (Out_M ∗ wf) − EV_M and PE_S = (Out_S ∗ (1−wf)) − EV_S (Fig. 5a), where 'wf captures the value of the monetary outcome for self relative to the shock outcome for the other person ... a wf closer to zero would correspond to more considerate choices' (Results, p. 7); LR_S is the learning rate for the other's shock outcomes
```

**Social parameter(s):** wf [S] — weighting factor that balances the relative importance of self-money (wf) vs. other-shock (1-wf) in computing prediction errors. Captures individual moral preferences under conflict.

**Social parameter, fitted value:** wf (range 0–1)

### Model comparison

- | Model | Family | n_params | Metric |
- |

**Comparison metric:** LOOIC (leave-one-out information criterion) for first 10 trials; direct log-likelihood of 11th trial (not included in fitting) for devaluation predictions. Bayesian hierarchical model comparison.

**Fitting method:** Individual-level fit within hierarchical Bayesian framework (RStan, hierarchical Bayesian approach with population-level hyperparameters). Fitted using RStan version 2.18.2, adapted from hBayesDM package.

**Fitted data:** Choice behavior (binary symbol choices)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) — PES and PEM from M2Out entered as parametric modulators of the outcome regressor; EVS and EVM as parametric modulators of the decision regressor. Also multivariate neural signature analysis (AVPS, RS dot-product with parameter estimate maps).

**Analysis type:** Both (whole-brain FWE cluster-corrected analyses + multivariate neural signature analyses [AVPS, RS])

**Contrasts:**

- Outcome > 0 (main effect of outcome phase)
- PES > 0 (positive prediction error for shock, after wf-normalization)
- PEM > 0 (positive prediction error for money, after wf-normalization)
- r(PES, 1-wf): PES signals that depend on moral preference
- r(PEM, wf): PEM signals that depend on moral preference
- PES × LRS > 0: shock value updating signal
- PES loading on AVPS (affective vicarious pain signature)
- PES and PEM loading on RS (reward signature)
- -EVS (decision phase)

**Key regions:** vmPFC, mPFC, AI, hippocampus, cerebellum

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, insula, ACC, STS, hippocampus, striatum, dlPFC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| PES × (1-wf) — ventral vmPFC / mid orbital gyrus (right) | 6 | 36 | -14 |
| PES × (1-wf) — right insula | 28 | 14 | -18 |
| PES × (1-wf) — right rectal gyrus | 20 | 18 | -12 |
| PES × (1-wf) — left precentral gyrus (Area 4a) | -36 | -28 | 66 |
| PES × (1-wf) — left postcentral gyrus (Area 4p) | -38 | -22 | 52 |
| PES constant — dorsal vmPFC / right middle frontal gyrus (Area Fp1) | 26 | 50 | 4 |
| PES constant — left ACC | -4 | 50 | -2 |
| PES constant — left middle frontal gyrus | -36 | 52 | 4 |
| PES constant (p<0.01) — right MCC | 14 | -14 | 50 |
| PES constant — right superior temporal gyrus (Area TE 1.1) | 40 | -32 | 14 |
| PES constant — right insula (Area Ig1) | 38 | -20 | 4 |
| PEM constant — left thalamus (temporal) | -12 | -32 | 6 |
| PEM constant — right thalamus (temporal) | 8 | -20 | 14 |
| PEM constant — left parahippocampal gyrus | -16 | -20 | -20 |
| PEM constant — left cerebellum (Lobule VIIa crus I) | -14 | -72 | -32 |
| PEM constant — right IFG (p. Orbitalis) | 32 | 38 | -10 |
| PEM constant — right putamen | 30 | 6 | -6 |
| PEM constant — left MCC | 0 | -4 | 34 |
| PEM × wf — right cerebellum (Lobule VI) | 8 | -68 | -16 |
| PEM × wf — right fusiform gyrus (Area FG3) | 40 | -48 | -22 |
| temporal) | 20 | -34 | 2 |
| PES × LRS — left posterior-medial frontal | -6 | -12 | 72 |
| PES × LRS — right superior frontal gyrus | 24 | 38 | 36 |
| PES × LRS — right IFG (Area 45) | 56 | 30 | 16 |
| PES × LRS — left ACC | -12 | 52 | 26 |
| PES × LRS — left middle frontal gyrus | -22 | 34 | 40 |
| Main effect outcome — left middle occipital gyrus | -44 | -80 | -2 |
| Main effect outcome — right insula | 42 | 20 | -2 |
| Main effect outcome — right superior medial gyrus | 4 | 32 | 52 |
| Main effect outcome — right ACC | 6 | 4 | 28 |

## Study methodology, limitations and future directions

**Study design:** experiment (Conflict vs NoConflict blocks, and outcome devaluation (Dropout: money vs shock withheld) in action-outcome learning under moral conflict; fMRI replication)

**Field of study:** Neuroscience

**Method:** fMRI (Study 2) + behavioral/online (Study 1)

**Population:** healthy adults

**Sample size:** N = 79 (39 female, 40 male), 25 y +/- 7, recruited via Prolific. Powered for 80% power to detect |rho| = 0.3 at alpha = .05. Preference subgroups: 29 Considerate, 24 Lucrative, 26 Ambiguous.

**Publication type:** peer-reviewed journal (nature communications)

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The individual wf tracked personal preference (correlated r=0.51 with proportion of considerate choices) and predicted choices in an independent costly-helping task; vmPFC reflected the wf-biased expected value while the pain network coded shock PE independently of preference. wf is an individual-difference parameter, not manipulation-dependent.)

**Code / repository:** not reported

**Limitations (from the paper):**

- We limited our model comparison to a number of hypotheses driven by RLT models. We did not test ratio or logarithmic ratio models of valuational representation"
- "some of them, may not use a RLT model at all. Instead, they may use rules such as 'choose a symbol randomly, and only switch if you encounter × unfavorable outcomes in a row'"
- "we used wf to address quantitative individual differences within our specific Conflict task"
- "our evidence that choices are dominated by separable but biased representations hinges on dropout trials in our Online experiment, and our request for probability reports. We introduced these trials to rigorously reveal the nature of the learning... However, we must consider the possibility that these very trials also influenced participants to separate their representations"
- "learning rates can be significantly recovered by M2Out, the correlation values are more modest than for wf and τ

**Future directions (from the paper):**

- In the future, fitting alpha to each participant's specific devaluation behavior may enable quantifying how much a given participant's preference pervades their expected value representations under conflict.
- Future experiments could be optimized to explore whether alternative ways to combine values, such as ratio or logarithmic ratio models, may be more appropriate under certain moral conflicts.
- Some participants may not use a RLT model at all but instead use heuristics, and future studies may benefit from studying how well such heuristics may perform.
- Future experiments may wish to address whether the weighting factor reflects stable moral preferences or is specific to similar situations, and whether different individuals may be best captured using qualitatively different models, particularly when including participants with psychiatric disorders affecting social functioning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_mb_mf: MEDIUM confidence — The model is technically model-free RL (Rescorla-Wagner), but the authors note that devaluation sensitivity (dropout trials) is typically associated with model-based/goal-directed behavior. They suggest participants may represent the nature of outcomes while using model-free updating.
- Learning rate mean fitted values: MEDIUM confidence — exact mean/median values not explicitly reported in main text for all parameters; distributions shown in Supplementary Fig. 15 with median ~0.25 for LR.
- preregistered: LOW confidence — no mention of preregistration found in paper or supplement.

## Task figure

![Task figure](../task_figures/aa09d738ea4dd18f0.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa09d738ea4dd18f0_s1` · [Open this study on the review website](../index.html#paper/fornari2023a)
