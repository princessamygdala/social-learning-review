# Spiering et al. (2025)

**Active disambiguation guides inferring controllability and cause in social interactions**

Spiering, L., Trier, H. A., O'Reilly, J. X., Kolling, N., Wittmann, M. K., Rushworth, M. F. S., & Scholl, J. (2025). Active disambiguation guides inferring controllability and cause in social interactions. *Nature Communications*, *16*, 11568. https://doi.org/10.1038/s41467-025-67853-8

2025 · peer-reviewed journal · [DOI: 10.1038/s41467-025-67853-8](https://doi.org/10.1038/s41467-025-67853-8)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Credit for an ambiguous joint outcome is apportioned in proportion to how much control people believe they have, and people do not simply wait for informative evidence: they deliberately perform badly to generate it, which sharpens their beliefs. Supramarginal gyrus tracked inferred control and its revision, indicating that actively seeking information about one's own causal role is part of the machinery of social learning rather than a strategic add-on.

**Research question (LLM generated):** How people work out how much of a shared outcome is due to their own performance rather than a partner's, and whether they act deliberately to find out.

**Study focus (LLM generated):** Social credit assignment / controllability inference in cooperative interactions. Participants learn how to attribute ambiguous joint outcomes to themselves versus another player, and learn their level of control over feedback through active disambiguation (deliberately performing badly to observe consequences).

**Task description:** Participants played simple games alongside a fictive other player and received a single parametric feedback score reflecting the weighted sum of their own and the other's performance (weighted by a control parameter). They rated their beliefs about self-performance, other-performance, and control on each trial, and could deliberately perform badly ("active disambiguation") to observe how feedback changed and thereby infer their controllability.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint feedback (weighted sum of self and other performance); self-performance and other-performance via parametric feedback scores. Source: joint (self + other). |
| Target (learns about) | Own performance level, other's performance level, and own controllability/agency over feedback. Target: self, other, self-other control relationship. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | mu_self, sigma_self, mu_other, sigma_other, mu_control (per participant, per block and per phase) |
| θ, social parameter | μ_control [S] |
| Y, fit to | choice behavior (trial-by-trial ratings of self, other, and control beliefs; feedback sequences) |

## Computational level

**Players:** Single agent (participant), dyadic (fictive other player; computer-generated based on real people's data). Multiple other players across task phases/blocks.

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant plays each game round simultaneously with one 'fictive other player' (computer-generated from real people's prior performance data, but framed to participants as another live simultaneous player); a single joint feedback score is the sum of both players' performances weighted by control. Coded as Dyadic-interactive since both parties' actions jointly determine a shared outcome each round, though the partner's performance is pre-determined/non-reactive rather than truly live, which is a judgment call.)

**Topic (LLM generated):** Mentalizing and social inference; Self in the social world; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Credit assignment in social settings; Competence and reliability as attributes; Self-efficacy and ability beliefs; Active versus passive learning; Uncertainty and change

**Agent goal:**

- Prediction: Forming an 'estimated feedback' expectation from the three belief ratings, whose discrepancy from the actual feedback generates a total prediction error that is then split into self and other prediction errors.
- Inference: Inferring three hidden latent causes: one's own performance level in the game, the new other player's performance level, and one's own degree of control over the shared feedback.
- Action / policy: Deciding when to engage in active disambiguation, i.e. deliberately performing badly in the game in order to observe how the shared feedback changes and thereby separate one's own contribution from the other player's.

**Partner type:** artificial (A fictive other player, described to participants as computer-generated but based on real people's previous performances in the game; a new other player was introduced in each block phase and real faces were shown in the task.)

**Setting:** lab

**Stimuli:** Simple games (rockslide, bouncing ball, slingshot, light game), parametric feedback scores (0-100), neutral female face stimuli for other players (Chicago Face Database)

### Main results and effect sizes

- Participants tracked feedback and improved accuracy over time (estimated feedback accuracy: F(1,65)=150.67, η²=0.54; control: F(1,65)=38.37, η²=0.25; other: F(1,65)=18.55, η²=0.16; self: F(1,65)=11.04, η²=0.06)
- Participants assigned credit proportional to control (tPE*Control on self updates: F(1,65)=42.56, η²=0.40; tPE*(1-Control) on other updates: F(1,65)=86.44, η²=0.57)
- AD reduced uncertainty (1 trial after AD: F(1,65)=301.54, η²=0.82; 2 trials after: F(1,65)=282.17, η²=0.81) and rating errors (1 trial after AD: F(1,65)=7.26, η²=0.10; 2 trials after: F(1,65)=12.56, η²=0.16)
- Participants inferred control from feedback difference * inverse self (β=0.14, 95%-CI=(0.09, 0.20))
- Active learner model matched participant behavior (Feedback difference*Inverse Self: Active learner β=0.22, 95%-CI=(0.19, 0.24); Passive learner β=−0.01, 95%-CI=(−0.04, 0.03); Ignorant learner β=−0.28, 95%-CI=(−0.32, −0.24))
- SMG tracked inferred control (t(30)=2.34, p=0.026), control update (t(30)=−3.79, p<0.001)
- SMG encoded feedback difference as normal vs AD (H1: t(30)=3.77, p<0.001; H2: t(30)=0.06, p=0.952)
- SMG tracked sPE (t(30)=2.55, p=0.016) and oPE (t(30)=2.34, p=0.026)
- Ventral striatum tracked feedback (t(30)=2.23, p=0.034) and feedback change (t(30)=2.48, p=0.019)

**Effect sizes:**

- Participants tracked feedback and improved accuracy over time (estimated feedback accuracy: F(1,65)=150.67, η²=0.54; control: F(1,65)=38.37, η²=0.25; other: F(1,65)=18.55, η²=0.16; self: F(1,65)=11.04, η²=0.06)
- Participants assigned credit proportional to control (tPE*Control on self updates: F(1,65)=42.56, η²=0.40; tPE*(1-Control) on other updates: F(1,65)=86.44, η²=0.57)
- AD reduced uncertainty (1 trial after AD: F(1,65)=301.54, η²=0.82; 2 trials after: F(1,65)=282.17, η²=0.81) and rating errors (1 trial after AD: F(1,65)=7.26, η²=0.10; 2 trials after: F(1,65)=12.56, η²=0.16)
- Participants inferred control from feedback difference * inverse self (β=0.14, 95%-CI=(0.09, 0.20))
- Active learner model matched participant behavior (Feedback difference*Inverse Self: Active learner β=0.22, 95%-CI=(0.19, 0.24); Passive learner β=−0.01, 95%-CI=(−0.04, 0.03); Ignorant learner β=−0.28, 95%-CI=(−0.32, −0.24))
- SMG tracked inferred control (t(30)=2.34, p=0.026), control update (t(30)=−3.79, p<0.001)
- SMG encoded feedback difference as normal vs AD (H1: t(30)=3.77, p<0.001; H2: t(30)=0.06, p=0.952)
- SMG tracked sPE (t(30)=2.55, p=0.016) and oPE (t(30)=2.34, p=0.026)
- Ventral striatum tracked feedback (t(30)=2.23, p=0.034) and feedback change (t(30)=2.48, p=0.019)

### Source and target

| Role | Coded value |
|---|---|
| Source type | **joint** (self + other) [social] |
| Source content | outcome (parametric feedback reflecting weighted sum of self and other performance) [non-social] |
| Target type | self, other, and self-other control relationship [social] |
| Target content | state (performance levels of self and other; controllability/agency) [social] |

## Algorithmic level

**Winning model:** Bayesian observer model ("Active learner") — Bayesian updating of beliefs about self, other, and control (5 fitted parameters per phase: μ_self, σ_self, μ_other, σ_other, μ_control). Uses correct knowledge of AD trials to update beliefs optimally.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / credit assignment

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- μ_self: mean self-performance estimate (prior centered on first trial rating, SD=30)
- σ_self: SD of self-performance (prior ~ N(0,5))
- μ_other: mean other-performance estimate (prior centered on first trial rating, SD=30)
- σ_other: SD of other-performance (prior ~ N(0,5))
- μ_control: mean control estimate [S] (prior centered on first trial rating, SD=0.3)  Note: All parameters updated via Bayesian updating (Stan/cmdstanr). No mean fitted values reported for model parameters explicitly.

**Update rule (LLM generated):**

```text
Methods, 'Bayesian observer models' / 'Modelling details', Eqs. 2-8 (p. 14): priors self_prior ~ N(self_rating t1, 30) (2); other_prior ~ N(other_rating t1, 30) (3); control_prior ~ N(control_rating t1, 0.3) (4); σ_self ~ N(0, 5) (5); σ_other ~ N(0, 5) (6); Active learner likelihood on normal trials: feedback(normal) ~ N(self·control + other·(1 − control), sqrt(σ²_self·control² + σ²_other·(1 − control)²)) (7); on AD trials: feedback(AD) ~ N(other·(1 − control), sqrt(σ²_other·(1 − control)²)) (8). 'The models then updated the prior parameters of self, other and control (both means and standard deviations) based on the observed feedback ... they updated their beliefs in the same manner and all followed Bayes' rule' (posterior sampled with cmdstanr, refit cumulatively trial by trial)
```

**Social term (LLM generated):**

```text
Eq. 7 (Methods, p. 14): feedback(normal) ~ N(self·control + other·(1 − control), sqrt(σ²_self·control² + σ²_other·(1 − control)²)), where 'other' is the other player's performance and 'control' the participant's control over the joint feedback; Eq. 8 for AD trials: feedback(AD) ~ N(other·(1 − control), sqrt(σ²_other·(1 − control)²))
```

**Social parameter(s):** μ_control [S] — the participant's belief about their level of control relative to the other player, determining how feedback is attributed to self vs other. Also, the credit assignment mechanism itself (splitting tPE into sPE and oPE according to control) is inherently social.

**Social parameter, fitted value:** μ_control [S] (SD = 0.3)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Active learner | Bayesian observer | 5 | Rating error comparison + behavioral regression fit |
| Ignorant learner | Bayesian observer | 5 | Rating error comparison + behavioral regression fit |
| Passive learner | Bayesian observer | 5 | Rating error comparison + behavioral regression fit |

**Comparison metric:** Qualitative comparison via behavioral regression fit (interaction effect Feedback difference * Inverse Self distinguishes models), rating error comparison (Active learner has lowest errors: F(2,130)=447.24, η²=0.83), and uncertainty comparison (F(2,130)=325.07, η²=0.79). No formal BIC/AIC/LOOIC model comparison reported.

**Fitting method:** individual-level-fit (fitted separately to each participant, each game block, and each task phase using cmdstanr with 4 chains and 10,000 iterations)

**Fitted data:** choice behavior (trial-by-trial ratings of self, other, and control beliefs; feedback sequences)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from Active learner model: uncertainty, sPE, oPE) + univariate GLM (whole-brain analysis) + ROI time-course analysis

**Analysis type:** both (whole-brain + ROI time-course analyses)

**Contrasts:**

- Uncertainty at time of action (parametric, from Active learner model) — SMG, area 7, lateral occipital
- Active disambiguation (AD) at time of action (binary) — bilateral SMG/TPJ, dlPFC, dmPFC, dACC, anterior insula, lOFC
- Control estimate at outcome (ROI-GLM1) — left SMG
- Control update at outcome (ROI-GLM1) — left SMG
- Feedback difference (normal vs AD, H1) at outcome (ROI-GLM2) — left SMG
- Inverse self at outcome (ROI-GLM2) — left SMG
- sPE at outcome (ROI-GLM3) — left SMG
- oPE at outcome (ROI-GLM4) — left SMG
- Feedback at outcome (ROI-GLM7) — ventral striatum (nucleus accumbens)

**Key regions:** VS, striatum, mPFC, dmPFC, dlPFC, OFC, dACC, ACC, TPJ, insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, STS, PCC/precuneus, dlPFC, dmPFC, vmPFC, insula, hippocampus, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Lateral occipital cortex, superior division | -38 | -80 | 32 |
| Supramarginal gyrus (SMG) | -66 | -24 | 36 |
| Lateral occipital cortex, inferior division | -50 | -66 | 2 |
| Postcentral gyrus | -50 | -38 | 58 |
| Area 7 | -12 | -64 | 66 |
| Superior parietal lobule | -38 | -46 | 64 |
| Intracalcarine cortex (deactivation) | 2 | -84 | 2 |
| Superior temporal gyrus, posterior division (deact.) | -56 | -34 | 4 |
| Lateral orbitofrontal cortex (deact.) | -50 | 22 | 0 |
| Occipital pole (deact.) | 16 | -90 | 14 |
| Dorsomedial prefrontal cortex (deact.) | -8 | 52 | 40 |
| Temporal pole (deact.) | -52 | 12 | -20 |
| Temporoparietal junction (TPJ, right) | 52 | -44 | 34 |
| SMG subpeak (right) | 64 | -34 | 30 |
| Dorsolateral prefrontal cortex (right) | 28 | 32 | 34 |
| Dorsolateral prefrontal cortex (left) | -44 | 38 | 28 |
| dmPFC subpeak | 0 | 40 | 34 |
| Precuneus | 2 | -50 | 46 |
| SMG (left) | -64 | -36 | 32 |
| Lateral frontal pole | 40 | 52 | 0 |
| Inferior frontal gyrus / lOFC (left) | 52 | 18 | -2 |
| Lateral occipital cortex, inferior (right) | 40 | -86 | -8 |
| Lateral occipital cortex, inferior (left) | -48 | -74 | 4 |
| Lingual gyrus | -6 | -78 | -6 |
| Cerebellum, uvula | -26 | -78 | -24 |
| Right lOFC, cluster 1 | 32 | 22 | -8 |
| Right lOFC, cluster 2 | 48 | 24 | -8 |
| Parahippocampal gyrus | 32 | -44 | -6 |
| Cerebellum, tonsil | -38 | -44 | -44 |
| Middle temporal gyrus | -64 | -46 | -2 |
| Anterior cingulate cortex | 10 | 50 | 12 |
| Cerebellum, anterior lobe | -32 | -60 | -32 |
| Area 4 (deact., left) | -42 | -14 | 50 |
| Area 4 (deact., right) | 44 | -8 | 58 |
| Supplementary motor area (deact.) | 0 | -4 | 60 |
| Left SMG | -62 | -24 | 36 |
| Left area 7 | -12 | -64 | 64 |

## Study methodology, limitations and future directions

**Study design:** experiment (task phase / latent cause to be inferred (Self-Other, Self-only, Control-Other phases) and level of participant control over feedback)

**Field of study:** Neuroscience

**Method:** fMRI + behavioral (online replication sample)

**Population:** healthy adults (18–33)

**Sample size:** N=67 (31 fMRI after exclusions [22 female, aged 18-33]; 36 online after exclusions [21 female, 1 diverse, aged 18-40]). Original: 36 fMRI recruited, 69 online recruited.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A Bayesian Active-learner model derived uncertainty and PEs whose assignment to self vs other scaled with the manipulated control level; model-derived uncertainty and sPE/oPE tracked supramarginal-gyrus activity, and participants' credit assignment matched the Active learner rather than Passive/Ignorant alternatives.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Metacognitive introspection disrupted by task design, which may differ from natural settings where metacognition contributes to control estimation
- only half of online participants exhibited AD, pointing to differences between lab-based and online data collection or individual differences in strategy use
- findings limited to dyadic interactions, unclear if generalizable to larger social groups
- participants rewarded for rating accuracy not joint performance, which may alter AD efficiency
- focus on healthy adults only.

**Future directions (from the paper):**

- Future work can investigate the degree to which our findings change when participants are rewarded not just for assigning credit correctly, but also for maximizing the joint feedback they receive.
- Furthermore, future studies should test whether our findings on AD behavior generalize beyond dyadic interactions to larger social groups.
- It would be an interesting future avenue to characterize the factors influencing why some individuals adopt active disambiguation readily while others do not.
- Understanding better how we come to understand our own levels of agency in a social context may shed light on how this estimation of ability, perhaps even self-worth, is altered in psychological illness and suggest new methods of treatment.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_comparison_metric: MEDIUM — no formal quantitative comparison metric (BIC/AIC/LOOIC); comparison via regression fits and error comparisons
- model_params (fitted values): LOW — mean fitted parameter values not reported
- preregistered: MEDIUM — not mentioned anywhere in paper or supplement

---

Study ID `a8a76a4289879e5d9_s1` · [Open this study on the review website](../index.html#paper/spiering2025a)
