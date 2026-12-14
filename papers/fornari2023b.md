# Fornari et al. (2023), Study 2 of 2

**Neuro-computational mechanisms and individual biases in action-outcome learning under moral conflict**

Fornari, L., Ioumpa, K., Nostro, A. D., Evans, N. J., De Angelis, L., Speer, S. P. H., Paracampo, R., Gallo, S., Spezio, M., Keysers, C., & Gazzola, V. (2023). Neuro-computational mechanisms and individual biases in action-outcome learning under moral conflict. *Nature Communications*, *14*, 1218. https://doi.org/10.1038/s41467-023-36807-3

2023 · peer-reviewed journal (nature communications) · [DOI: 10.1038/s41467-023-36807-3](https://doi.org/10.1038/s41467-023-36807-3)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](fornari2023a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Surprise about another person's pain engaged the network involved in observing pain regardless of how selfishly the individual behaved, whereas ventromedial prefrontal responses scaled with their personal weighting of that harm. Registering another's outcome and valuing it appear to be separable stages of moral learning.

**Research question (LLM generated):** Whether the brain's response to learning that one's action harmed another depends on how much the individual cares about that harm.

**Study focus (LLM generated):** Neural correlates of learning action-outcome associations under moral conflict, with the fitted money and shock prediction errors as parametric regressors, and an external-validity test of the weighting parameter against costly helping.

**Task description:** Only the ConflictNoDropout condition, 6 blocks x 10 trials, plus four sessions of a separate Helping task (30 trials; participants endowed with 6 euros they may forgo to reduce a confederate's stimulation intensity). The Helping task's imaging results are reserved for a separate publication; only its donation measure is used here.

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

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Empathy and vicarious experience; Emotion inference; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Learning within each block which symbol predicts high money for the self and which predicts a painful shock to the confederate, with the model-derived prediction errors for money (PE_M) and shock (PE_S) used as parametric fMRI regressors.
- Inference: Inferring whether the confederate's stimulation was noxious from the videotaped facial reaction, the only cue to the shock outcome; this is the signal the pain-observation network tracks.
- Evaluation: Weighting expected self-money against expected other-shock via wf, fitted to this sample in its own right, and separately valuing money against the confederate's pain intensity when deciding how much of the 6 euro endowment to donate in the Helping task.
- Action / policy: Choosing the lucrative or considerate symbol on each of 60 Conflict trials, and choosing a donation amount on each of 30 Helping trials.

**Partner type:** human (A confederate (author S.G.) physically present in an adjacent room; lots were rigged so the confederate always took the pain role. Participants believed the video feed was live, though pre-recorded clips of the confederate's and the actor's reactions were shown. All participants rated the setup as believable (5 or higher on a 7-point scale) and were debriefed.)

**Setting:** lab

**Stimuli:** Abstract geometric symbols (pairs), pre-recorded videos of confederate receiving electrical stimulation (facial pain expressions), monetary reward amounts (euros).

### Main results and effect sizes

- The weighting parameter wf predicts costly helping in an independent task (Kendall tau = -0.47, BF10 = 63.6, p = 6.75e-4)
- Shock and money prediction-error networks are largely non-overlapping, with vmPFC the largest sub-threshold overlap cluster

**Effect sizes:**

- Kendall tau = -0.47, BF10 = 63.6 (wf x helping donation)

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

**Key regions:** Pain-observation network (AVPS) represented shock prediction errors independently of individual preferences (wf). Ventral vmPFC showed PES signals dependent on wf (moral preference bias in valuation). Dorsal vmPFC showed PES signals independent of wf. Left somatomotor cortex (BA4, BA3) had PES signals dependent on wf. Striatal and ventral prefrontal clusters for PEM independent of wf. Right cerebellum, ventral temporal lobe, hippocampus for PEM signals dependent on wf. Medial prefrontal cortex for PES × LRS (value updating).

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

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 27 (27 female, 0 male), 37 y +/- 17, recruited via social-media advertisements. Two were left-handed and performed the tasks off-line, so imaging analyses use 25 (35 y +/- 15); behavioral data exist for all 27. Preference subgroups: 13 Considerate, 3 Lucrative, 11 Ambiguous.

**Publication type:** peer-reviewed journal (nature communications)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We limited our model comparison to a number of hypotheses driven by RLT models. We did not test ratio or logarithmic ratio models of valuational representation"
- "some of them, may not use a RLT model at all. Instead, they may use rules such as 'choose a symbol randomly, and only switch if you encounter × unfavorable outcomes in a row'"
- "we used wf to address quantitative individual differences within our specific Conflict task"
- "our evidence that choices are dominated by separable but biased representations hinges on dropout trials in our Online experiment, and our request for probability reports. We introduced these trials to rigorously reveal the nature of the learning... However, we must consider the possibility that these very trials also influenced participants to separate their representations"
- "learning rates can be significantly recovered by M2Out, the correlation values are more modest than for wf and τ

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- model_mb_mf: MEDIUM confidence — The model is technically model-free RL (Rescorla-Wagner), but the authors note that devaluation sensitivity (dropout trials) is typically associated with model-based/goal-directed behavior. They suggest participants may represent the nature of outcomes while using model-free updating.
- Learning rate mean fitted values: MEDIUM confidence — exact mean/median values not explicitly reported in main text for all parameters; distributions shown in Supplementary Fig. 15 with median ~0.25 for LR.
- preregistered: LOW confidence — no mention of preregistration found in paper or supplement.

## Task figure

![Task figure](../task_figures/aa09d738ea4dd18f0.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa09d738ea4dd18f0_s2` · [Open this study on the review website](../index.html#paper/fornari2023b)
