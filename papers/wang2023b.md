# Wang et al. (2023), Study 1 of 2

**Neurocomputational mechanisms underlying fear-biased adaptation learning in changing environments**

Wang, Z., Nan, T., Goerlich, K. S., Li, Y., Aleman, A., Luo, Y., & Xu, P. (2023). Neurocomputational mechanisms underlying fear-biased adaptation learning in changing environments. *PLoS Biology*, *21*(5), e3001724. https://doi.org/10.1371/journal.pbio.3001724

2023 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.3001724](https://doi.org/10.1371/journal.pbio.3001724) · [code/repository](https://osf.io/avhne/.HDI)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](wang2023c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Seeing a fearful face before a choice removed the normal tendency to learn faster in an unstable environment. Affective social cues can suppress the flexible tuning of learning rate even when the thing being learned about is not itself social.

**Research question (LLM generated):** Whether incidental fear cues interfere with people's ability to adjust how quickly they learn when the environment becomes more changeable.

**Study focus (LLM generated):** Fear-biased adaptation learning: whether fear induced by fearful facial expressions suppresses flexible adaptation to environmental volatility (behavioral sample)

**Task description:** Participants completed a cue-biased adaptation learning task using a 2 (cue valence: fearful vs neutral facial expression presented before each trial) x 2 (environmental volatility: frequent vs infrequent reversals) within-subject design, built on a probabilistic reward reversal learning framework, after a three-stage training task covering the probability and reversal components.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; reward outcome on chosen option (non-social) |
| Target (learns about) | World; reward contingency structure and environmental volatility (non-social) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_fear_freq, α_fear_infreq, α_neut_freq, α_neut_infreq, β_fear_freq, β_fear_infreq, β_neut_freq, β_neut_infreq |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner (facial expressions are cues, not interactive agents)

**Agent constellation:** Individual (Fearful/neutral facial expressions serve only as trial cues preceding a non-social probabilistic reversal learning task; faces do not act as interactive or responsive social partners.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of two options is currently rewarded, and tracking how fast the action-outcome contingency changes, expressed as a learning rate that should rise in the frequent-reversal (volatile) environment.
- Action / policy: Choosing between the two options within 2 s on each trial to maximize reward.

**Partner type:** none (No social counterpart. Fearful and neutral faces from the Taiwanese Facial Expression Image Database were presented as cues, gender-matched to the participant; they were never agents whose behavior or states were learned.)

**Setting:** lab

**Stimuli:** Fearful and neutral facial expressions (from TFEID), horizontal and vertical Gabor patches, binary reward feedback (+1 green / +0 red)

### Main results and effect sizes

- Experiment 1 (n = 21, behavioral) used a cue-biased adaptation learning task: 240 trials in a 2 x 2 within-subjects design crossing a fearful or neutral facial cue with environmental volatility, where frequent reversals occurred every 9 to 11 trials and infrequent reversals every 18 to 22, with trials from all four conditions intermixed within blocks
- Twelve reinforcement-learning models were compared and M1, an eight-parameter model allowing separate learning rates per condition, won on both leave-one-out and widely applicable information criteria (pseudo-R2 = 0.247, balanced accuracy 64.9%)
- Learning rates showed the predicted cue by volatility interaction (F = 19.095, partial eta2 = 0.24): under neutral cues participants raised their learning rate in the frequently reversing environment (F = 13.126, p = 0.004, partial eta2 = 0.18), replicating the standard adaptation-to-volatility result
- Under fearful cues that adjustment disappeared and if anything reversed, with a lower learning rate under frequent than infrequent reversals (F = 6.538, p = 0.079, partial eta2 = 0.10)
- Adding the inverse temperature as a covariate left the pattern unchanged, so the manipulations acted on learning rates specifically rather than on choice stochasticity
- Pooling the two experiments, participants also selected the optimal option more often on the third trial after a reversal in frequently than infrequently reversing environments under neutral cues (F = 9.622, p = 0.003, partial eta2 = 0.14), with the pattern reversing under fearful cues (F = 4.291, p = 0.043, partial eta2 = 0.07), so the modeled learning-rate bias has a visible behavioral cost

**Effect sizes:**

- F = 19.095, partial eta2 = 0.24; F = 13.126, p = 0.004, partial eta2 = 0.18; F = 6.538, p = 0.079, partial eta2 = 0.10; F = 9.622, p = 0.003, partial eta2 = 0.14; F = 4.291, p = 0.043, partial eta2 = 0.07

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/no reward) [non-social] |
| Target type | world (reward contingency / environmental volatility) [non-social] |
| Target content | state (reward probability structure) [non-social] |

## Algorithmic level

**Winning model:** RW with 4 separate learning rates (1 α per condition: fear×freq, fear×infreq, neut×freq, neut×infreq) + 4 β parameters (M1; 8 params total)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_fear_freq: learning rate for fearful cue, frequent reversals (0 < α < 1)
- α_fear_infreq: learning rate for fearful cue, infrequent reversals (0 < α < 1)
- α_neut_freq: learning rate for neutral cue, frequent reversals (0 < α < 1)
- α_neut_infreq: learning rate for neutral cue, infrequent reversals (0 < α < 1)
- β_fear_freq: inverse temperature for fearful cue, frequent reversals (0 < β < 10)
- β_fear_infreq: inverse temperature for fearful cue, infrequent reversals (0 < β < 10)
- β_neut_freq: inverse temperature for neutral cue, frequent reversals (0 < β < 10)
- β_neut_infreq: inverse temperature for neutral cue, infrequent reversals (0 < β < 10)  Note: Mean fitted parameter values are shown in violin plots (Fig 2C, 2D) but exact numeric values are not reported in text.  Additionally, a Bayesian Learner model was used for model-based fMRI (GLM2) to derive trial-by-trial subjective volatility, with parameters: V (reward probability), SV (subjective volatility), k (distrust parameter).

**Update rule (LLM generated):**

$$
V_{c,t} = V_{c,t-1} + \alpha (O_{t-1} - V_{c,t-1})
$$

**Social term (LLM generated):**

```text
No social term in the equations: the social variable (fearful vs neutral face cue) enters only by indexing condition-specific α and β in M1 (Methods, 'Computational modeling', Stage 1); no dedicated social parameter
```

**Social parameter(s):** None — no explicitly social parameter in the winning model

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 | Rescorla-Wagner (4 conditions, separate α and β) | 8 | LOOIC/WAIC |
| M2 | RW (volatility only, no cue effect) | 4 | LOOIC/WAIC |
| M3 | RW (4 α, shared β) | 5 | LOOIC/WAIC |
| M4 | RW (two-arm bandit, only chosen updated) | 8 | LOOIC/WAIC |
| M5 | RW + attentional lapse (ε) | 9 | LOOIC/WAIC |
| M6 | RW + shared forgetting (φ) | 9 | LOOIC/WAIC |
| M7 | RW + volatility-dependent forgetting | 10 | LOOIC/WAIC |
| M8 | RW + cue-dependent forgetting | 10 | LOOIC/WAIC |
| M9 | Hybrid RW + Pearce-Hall (shared ω) | 7 | LOOIC/WAIC |
| M10 | Hybrid RW + Pearce-Hall (cue-dependent ω) | 8 | LOOIC/WAIC |
| M11 | Hybrid RW + Pearce-Hall (cue-dependent κ) | 8 | LOOIC/WAIC |
| M12 | RW (linear relationship among 4 α) | 11 | LOOIC/WAIC |

**Comparison metric:** LOOIC, WAIC

**Fitting method:** individual-level-fit (hierarchical Bayesian estimation via MCMC with hBayesDM package)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + gPPI + DCM

**Analysis type:** both (ROI with SVC for a priori regions + exploratory whole-brain)

**Contrasts:**

- GLM1: [(fear&freq – fear&infreq) – (neut&freq – neut&infreq)] at outcome, regressed against learning rate bias
- GLM2: [(fear&freq – fear&infreq) – (neut&freq – neut&infreq)] parametric modulation of subjective volatility at outcome
- gPPI: dACC seed, subjective volatility × condition interaction
- DCM: 6 models testing effective connectivity between dACC and TPJ

**Key regions:** dACC, ACC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, hippocampus, dmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| PPC (whole-brain) | -50 | -60 | 50 |
| VS (ROI, learning rate) | 4 | 8 | -4 |
| HI (ROI, learning rate) | 28 | -16 | -22 |
| dACC (ROI, subjective volatility) | -2 | 32 | 32 |
| VS (ROI, subjective volatility) | 10 | 16 | -8 |
| TPJ (whole-brain, gPPI from dACC) | -64 | -52 | 36 |

## Study methodology, limitations and future directions

**Study design:** experiment (2x2 within-subject: emotional cue valence (fearful vs neutral face) x environmental volatility (frequent vs infrequent reversals))

**Field of study:** Neuroscience

**Method:** fMRI (Experiment 2) + behavioral (Experiment 1)

**Population:** healthy adults

**Sample size:** N = 21 (11 female; age 20.81 +/- 1.94). Right-handed healthy college students, Shenzhen University; no history of neurological or psychiatric disorder or head injury. IRB CBDCS202107080020.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were compared across the manipulated conditions: higher learning rate for frequent vs infrequent reversals under neutral cues, but this volatility adjustment was absent under fearful cues, and the fear-induced learning-rate bias correlated with alexithymia.)

**Code / repository:** [https://osf.io/avhne/.HDI](https://osf.io/avhne/.HDI)

**Limitations (from the paper):**

- Fear may induce suboptimal learning in both frequent and infrequent environments rather than specifically disrupting adaptation to volatility
- only classical Bayesian Learner model used without testing variants such as hierarchical Gaussian filter
- fear induction relied on subjective self-report without real-time physiological measures (e.g., electrocardiography, eye-tracking)

**Future directions (from the paper):**

- Future studies may benefit from taking stochasticity into account when constructing computational models to examine the relationship between learning rate and volatility.
- Future studies would be benefit from investigating whether fear influences adaption to volatility (differences between frequent and infrequent reversal environments) or fear induces suboptimal learning in environments both with frequent and infrequent reversals.
- We followed the most classical research on adaptation to volatility and only used Bayesian Learner model. Future studies would benefit from examining shared and distinct neural responses among these variants.
- future studies would benefit from real-time objective measures using physiological recordings (e.g., electrocardiography and eye-tracking) to examine the interaction between emotion swing and learning during uncertainty.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source+target+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak (MEDIUM): Text extraction artifacts make exact coordinate parsing uncertain — numbers run together without spaces in the .txt file. Coordinates were inferred from context (e.g., "[48–4]" interpreted as [4, 8, -4] for VS; "[–23232]" interpreted as [-2, 32, 32] for dACC). These should be verified against the original PDF.
- model_params (MEDIUM): Exact mean fitted values for α and β parameters not reported numerically in text; only shown in violin plots
- learning_mode (MEDIUM): Learning mode is non-social reward learning with social emotional cues — classification of social vs. non-social depends on how strictly "social context" is defined
- social_param (HIGH): No social parameter — confirmed from model equations

## Task figure

![Task figure](../task_figures/ae3764f1ded3fe415.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ae3764f1ded3fe415_s1` · [Open this study on the review website](../index.html#paper/wang2023b)
