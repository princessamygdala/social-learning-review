# Wang et al. (2023), Study 2 of 2

**Neurocomputational mechanisms underlying fear-biased adaptation learning in changing environments**

Wang, Z., Nan, T., Goerlich, K. S., Li, Y., Aleman, A., Luo, Y., & Xu, P. (2023). Neurocomputational mechanisms underlying fear-biased adaptation learning in changing environments. *PLoS Biology*, *21*(5), e3001724. https://doi.org/10.1371/journal.pbio.3001724

2023 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.3001724](https://doi.org/10.1371/journal.pbio.3001724) · [code/repository](https://osf.io/avhne/.HDI)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](wang2023b.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The behavioral suppression was accompanied by altered tracking of volatility in striatal and insular regions and by changed coupling between cingulate and temporoparietal cortex. This places the effect of an emotional social cue at the level of the machinery that sets learning rate, rather than at the level of the choice itself.

**Research question (LLM generated):** Where in the brain fear cues interrupt the adjustment of learning to environmental volatility.

**Study focus (LLM generated):** The same fear-biased adaptation learning effect with fMRI, localizing the neural mechanisms by which fear suppresses volatility-driven adaptation

**Task description:** Participants completed a cue-biased adaptation learning task using a 2 (cue valence: fearful vs neutral facial expression presented before each trial) x 2 (environmental volatility: frequent vs infrequent reversals) within-subject design, built on a probabilistic reward reversal learning framework, after a three-stage training task covering the probability and reversal components. Participants performed the task while undergoing fMRI.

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

**Agent constellation:** Individual

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which option is currently rewarded under frequent versus infrequent reversals, with the learning rate expected to adapt to environmental volatility; prediction-related signals were localized to ventral striatum, hippocampus and dACC.
- Action / policy: Two-alternative choice on each trial within a 2 s response window.

**Partner type:** none (No social counterpart; gender-matched fearful and neutral face photographs served as trial cues.)

**Setting:** lab

**Stimuli:** Fearful and neutral facial expressions (from TFEID), horizontal and vertical Gabor patches, binary reward feedback (+1 green / +0 red)

### Main results and effect sizes

- Experiment 2 (43 scanned; 40 analyzed behaviorally and 37 for imaging) repeated the same task during fMRI, replicating the behavioral result and localizing it
- The same model M1 won by both information criteria (pseudo-R2 = 0.189, balanced accuracy 61.1%), and the cue by volatility interaction in learning rates replicated (F = 22.509, partial eta2 = 0.16), with adaptation present under neutral cues (F = 22.667, partial eta2 = 0.16) and absent under fearful ones (F = 3.799, p = 0.322, partial eta2 = 0.03)
- Individual differences in the behavioral learning-rate bias correlated with a matching neural bias at the outcome stage in ventral striatum (peak 4, 8, -4; r = 0.578), hippocampus (peak 28, -16, -22; r = 0.606) and, in a whole-brain analysis, posterior parietal cortex (peak -50, -60, 50; r = 0.586), with no significant effects in amygdala, dorsal anterior cingulate or orbitofrontal cortex
- Model-based analysis using trial-wise subjective volatility from a Bayesian Learner model found the interaction in dorsal anterior cingulate (peak -2, 32, 32; F = 14.609, partial eta2 = 0.29) and ventral striatum (peak 10, 16, -8; F = 15.274, partial eta2 = 0.30): both tracked volatility under neutral cues (dACC F = 13.272, p = 0.001; VS F = 8.191, p = 0.007) and not under fearful ones (dACC F = 1.833, p = 0.184; VS F = 3.966, p = 0.054)
- Generalized psychophysiological interaction analysis with dACC as seed showed functional connectivity with temporoparietal junction (peak -64, -52, 36, k = 263) carrying the same interaction (F = 26.551, partial eta2 = 0.42), rising with volatility under neutral cues (F = 11.306, p = 0.002) and falling under fearful ones (F = 4.748, p = 0.036)
- Dynamic causal modeling over six candidate architectures selected one with a driving effect from TPJ and reciprocal modulatory effects between TPJ and dACC (exceedance probability about 0.6); the driving effect on TPJ carried the cue by volatility interaction (F = 8.321, p = 0.007, partial eta2 = 0.19), present under neutral cues (F = 9.827, p = 0.003) and absent under fearful ones (F = 0.064), and correlated with the dACC subjective-volatility bias (r = 0.371, p = 0.024), locating the interference at a relatively early stage of bottom-up processing
- Across both experiments the bias was stronger in more alexithymic individuals (BVAQ total r = 0.351, p = 0.006), specifically on the cognitive dimension (BVAQ-C r = 0.291, p = 0.023, FDR corrected) rather than the affective one (r = 0.227, p = 0.078), and held controlling for anxiety and depression
- Two supplementary control experiments extended the finding to a punishment context and showed no equivalent interaction for happy faces, indicating the effect is driven by fear experience rather than by the attention-grabbing property of an emotional expression

**Effect sizes:**

- F = 22.509, partial eta2 = 0.16; F = 22.667, partial eta2 = 0.16; F = 3.799, p = 0.322, partial eta2 = 0.03; peak 4, 8, -4; r = 0.578; peak 28, -16, -22; r = 0.606; peak -50, -60, 50; r = 0.586; peak -2, 32, 32; F = 14.609, partial eta2 = 0.29; peak 10, 16, -8; F = 15.274, partial eta2 = 0.30; dACC F = 13.272, p = 0.001; VS F = 8.191, p = 0.007; dACC F = 1.833, p = 0.184; VS F = 3.966, p = 0.054; F = 26.551, partial eta2 = 0.42; F = 11.306, p = 0.002; F = 4.748, p = 0.036; F = 8.321, p = 0.007, partial eta2 = 0.19; F = 9.827, p = 0.003; F = 0.064; r = 0.371, p = 0.024; BVAQ total r = 0.351, p = 0.006; BVAQ-C r = 0.291, p = 0.023, FDR corrected; r = 0.227, p = 0.078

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
No social term in the equations: the social variable (fearful vs neutral face cue) enters only by indexing condition-specific α and β in M1 (Methods, 'Computational modeling'); no dedicated social parameter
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

**Key regions:** Fear-biased adaptation to volatility encoded in VS and HI (learning rate bias); dACC and VS encoded subjective volatility modulation by fear; dACC-TPJ functional connectivity modulated by fear × volatility; DCM showed TPJ driving effect on fear-biased adaptation.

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

**Field of study:** Neuroscience

**Method:** fMRI / behavioral

**Population:** healthy adults

**Sample size:** N = 40 analyzed behaviorally (18 female; age 21.75 +/- 2.13) and N = 37 for fMRI (16 female; age 21.57 +/- 2.06), of 43 recruited. Exclusions: 1 for impatience, 2 for missing more than 10% of the 240 trials, 3 for excessive head motion (>10% of scans with framewise displacement > 0.5).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://osf.io/avhne/.HDI](https://osf.io/avhne/.HDI)

**Limitations (from the paper):**

- Fear may induce suboptimal learning in both frequent and infrequent environments rather than specifically disrupting adaptation to volatility
- only classical Bayesian Learner model used without testing variants such as hierarchical Gaussian filter
- fear induction relied on subjective self-report without real-time physiological measures (e.g., electrocardiography, eye-tracking)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source+context |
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

Study ID `ae3764f1ded3fe415_s2` · [Open this study on the review website](../index.html#paper/wang2023c)
