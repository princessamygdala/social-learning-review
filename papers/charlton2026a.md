# Charlton et al. (2026)

**Neural Dynamics of Social Cognition: A Single-Trial Computational Analysis of Learning Under Uncertainty**

Charlton, C. E., Hauke, D. J., Litvak, V., Wobmann, M., de Bock, R., Andreou, C., Borgwardt, S., Roth, V., & Diaconescu, A. O. (2026). Neural dynamics of social cognition: A single-trial computational analysis of learning under uncertainty. Human Brain Mapping, 47(1), e70433. https://doi.org/10.1002/hbm.70433

2026 · peer-reviewed journal · [DOI: 10.1002/hbm.70433](https://doi.org/10.1002/hbm.70433)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), EEG · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How the brain updates hierarchical beliefs about an adviser's intentions when the reliability of that advice changes across stable and volatile phases, and whether single-trial EEG responses follow the temporal sequence of prediction-error and precision computations predicted by the hierarchical Gaussian filter.

**Study focus (LLM generated):** Learning from advice under volatility: hierarchical Bayesian inference on a pre-recorded adviser's intentions (advice fidelity and the volatility of that fidelity), the temporal sequence of prediction-error and precision signals in single-trial EEG, and their relationship to psychosocial functioning (GF: Social, GF: Role) in healthy controls

**Task description:** On each of 170 trials the participant predicted the outcome of a binary lottery, integrating a pie-chart cue showing the true winning probabilities with a recommendation from an adviser shown in a pre-recorded video who had privileged but incomplete (80% accurate) information and whose incentive to help or mislead changed across an initial stable phase (34 trials), a volatile phase (102 trials) and a final stable phase (34 trials). The outcome was shown after each prediction and prediction accuracy determined a monetary bonus (10 or 20 CHF for silver or gold accuracy targets on top of 25 CHF per hour).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (pre-recorded human adviser): advice recommendation evaluated against the lottery outcome (advice accuracy); plus non-social pie-chart cue |
| Target (learns about) | adviser's fidelity (intention to help vs mislead) and the volatility of that intention over time |
| f, model | hierarchical Gaussian filter |
| θ, parameters | mu2(0) (prior mean belief about adviser fidelity), mu3(0) (prior mean log-volatility), kappa2 (coupling between fidelity and volatility levels), omega2 (tonic evolution rate), m3 (equilibrium of the volatility drift), ζ (advice weight), ν (inverse decision temperature); phi3 = 0.1 and θ = 0.5 fixed |
| Y, fit to | choice behavior (trial-wise advice-following decisions); the fitted model's trajectories were then used as regressors on single-trial EEG amplitudes |

## Computational level

**Players:** Single agent (participant), dyadic (one pre-recorded human adviser presented via video; participants were told the advice was pre-recorded, no live interaction)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the outcome of each binary lottery from the pie-chart probability and the adviser's recommendation (predicted advice accuracy mu-hat-1 and integrated belief b_t).
- Inference: Inferring the adviser's fidelity (tendency to give helpful vs misleading advice, x2) and the volatility of the adviser's intentions (x3) from the sequence of advice-outcome congruences.
- Action / policy: Deciding on each trial whether to follow or disregard the advice, with the decision slope scaled by estimated volatility of the adviser's intentions.

**Partner type:** human (Advice replayed from pre-recorded videos of real human advisers who had genuinely tried to help or mislead in a prior face-to-face version of the task; participants were told the advice was pre-recorded, not live.)

**Setting:** lab

**Stimuli:** pie-chart probability cues, pre-recorded video clips of a human adviser recommending a lottery colour, binary lottery outcome feedback, monetary bonus

### Main results and effect sizes

- Model comparison: the mean-reverting 3-level HGF (model 2a) won random-effects Bayesian model selection over the standard HGF and two Bayes-optimal control models (protected exceedance probability = 99.9%, relative model frequency f = 0.778); it also won when a 2-level HGF and a Rescorla-Wagner model were added (Figure S6).
- Social bias parameter zeta: mean 0.428 (SD 0.150), significantly below 0.5 (t(42) = -3.14), so participants on average relied more on the non-social cue than on the advice.
- Phase effects on outcome-locked ERPs (sensor level): initial stable vs volatile phase, peak effect at 297 ms in parietal-occipital electrodes (F(1,84) = 25.81) and a frontal cluster at 328 ms (F(1,84) = 18.15); initial stable vs final stable, peak at 293 ms parietal-occipital (F(1,84) = 23.99) and frontal cluster at 250 ms (F(1,84) = 19.18); no volatile vs final stable difference.
- Phase effects at source level: reduced amplitude in the initial stable phase relative to the final stable phase in left fusiform gyrus (t(1,84) = 3.73, 215 ms) and left IPL (t(1,84) = 3.42, 258 ms); greater amplitude in the initial stable phase in bilateral PCC (left t = 3.62 at 145 ms; right t = 3.60 at 141 ms) and, relative to the volatile phase, in right V1 (t = 3.22, 266 ms).
- HGF trajectories in single-trial EEG (sensor level, central-parietal electrodes): absolute advice PE delta1 352-550 ms, peak 445 ms (F42 = 41.49); cue PE 418-473 ms, peak 441 ms (F42 = 29.30); outcome PE 426-550 ms, peak 535 ms (F42 = 44.68); volatility PE delta2 500-550 ms, peak 535 ms, parietal (F42 = 36.42); volatility precision pi3 frontal cluster 320-332 ms (F42 = 19.17); no effect of advice precision pi2. The ordering (low-level PEs before the volatility PE) matches the hierarchical sequence predicted by the HGF.
- Source analysis of the model regressors showed no significant F-test effects (only one-sample t-test effects in right insula, left MCC and right lingual gyrus, reported with caution, Table S6).
- Psychosocial functioning: the advice-precision (pi2) EEG effect correlated negatively with GF: Social at 129 ms in temporal electrodes (t41 = 5.4; F41 = 28.92) and with GF: Role at 449 ms frontocentral (t41 = 4.79, not confirmed by F-test); in source space the volatile-minus-stable difference waveform in left fusiform gyrus at 398 ms correlated positively with social (t41 = 3.95) and role functioning (t41 = 4.40); left IPL (final stable minus initial stable) correlated with role functioning (t41 = 3.47); bilateral PCC expression of advice PE (t41 = 4.18 left, 4.30 right, 379 ms) and volatility PE correlated positively with functioning; left fusiform advice-PE expression correlated negatively with role functioning (t41 = 3.94, 430 ms).
- Parameter-level: inverse decision temperature nu correlated positively with social functioning (Kendall tau = 0.246); no other parameter-functioning correlation reported as significant.
- Cannabis covariate: one significant effect for volatility PE at 434 ms (F41 = 34.35); no other effects.

**Effect sizes:**

- Relative model frequency f = 0.778 and PEP = 99.9% for the winning model; mean zeta = 0.428 (SD 0.150), t(42) = -3.14 vs 0.5; Kendall tau = 0.246 (nu with GF: Social); parameter recovery r: m3 mean r = 0.842 (SD 0.028), mu2(0) r = 0.649, mu3(0) r = 0.427, kappa2 r = 0.573; kappa2-omega2 parameter correlation r = 0.77. EEG effects are reported only as F and t test statistics; Tables S5 and S6 carry a Cohen's f2 column header but no f2 values appear in the supplement text.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser; pre-recorded video of a real human adviser from a prior face-to-face session) [social] |
| Source content | action/policy (advice recommendation) evaluated against outcome (non-social lottery outcome, which reveals advice accuracy u_t) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state: adviser fidelity/intention x2 and the volatility of that intention x3) [social] |

## Algorithmic level

**Winning model:** Mean-reverting 3-level binary HGF (tapas_hgf_ar1_binary): x1 ~ Bernoulli(s(x2)); x2(t) ~ N(x2(t-1), exp(kappa2*x3(t) + omega2)); x3(t) ~ N(x3(t-1) + phi3*(m3 - x3(t-1)), theta) with phi3 = 0.1 and theta = 0.5 fixed. Response model: b(t) = zeta*mu1hat(t) + (1-zeta)*c(t); p(y=1) = b^beta / (b^beta + (1-b)^beta), beta = exp(-mu3hat(t) + nu). Free parameters (7): mu2(0), mu3(0), kappa2, omega2, m3, zeta, nu. Mean fitted values (Table S12, n = 43): mu2(0) = 0.0793, mu3(0) = 0.9407, m3 = 1.6124, kappa2 = 0.4401, omega2 = 4.3703, zeta = 0.4284, nu = 24.2404.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (3-level binary HGF with mean-reverting / AR(1) drift at the third level; hierarchical Bayesian)

**Class:** precision-weighted prediction error belief updating about another agent's intention and its volatility; weighted integration of social advice and non-social cue evidence in a volatility-dependent softmax response model

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Free (7): mu2(0) [S] prior mean of belief about adviser fidelity (mean 0.0793); mu3(0) [S] prior mean of log-volatility of adviser intentions (0.9407); kappa2 [S] coupling between adviser-fidelity level and volatility level (0.4401); omega2 [S] evolution rate / tonic learning rate for adviser fidelity (4.3703); m3 [S] equilibrium point of the drift in perceived volatility of adviser intentions (1.6124); zeta [S] advice (social) weight in the integration of advice-based and cue-based predictions (0.4284); nu inverse decision temperature / decision noise (24.2404). Fixed: theta (meta-volatility, variance of x3) = 0.5; phi3 (drift rate) = 0.1. Priors (Table S11): kappa2 logit-space (0.5, 1); omega2 (-2, 4); mu2(0) (0, 1); mu3(0) (1, 1); m3 (1, 1); zeta logit-space (0.5, 1); nu log-space (log(48), 1).

**Update rule (LLM generated):**

```text
Generative model: p(x1(t) | x2(t)) = s(x2(t))^{x1(t)} (1 − s(x2(t)))^{1−x1(t)} ~ Bernoulli(x1(t); s(x2(t))) (1), with s(z) ≝ 1/(1 + exp(−x)) (2); p(x2(t) | x2(t−1), x3(t), κ2, ω2) ~ N(x2(t); x2(t−1), exp(κ2 x3(t) + ω2)) (3); p(x3(t) | x3(t−1), ϑ) ~ N(x3(t); x3(t−1), ϑ) (4); mean-reverting third level (the winning perceptual model): p(x(t) | x3(t−1), ϑ, ϕ3, m3) ~ N(x3(t); x3(t−1) + ϕ3 (m3 − x3(t−1)), ϑ) (5). Update rule: Δμi(t) ∝ (π̂i−1(t) / πi(t)) δi−1(t) (equation (6), Methods 2.4.3 'Model Inversion: The Update Equations'), with μ1(t) = u(t) = x1(t) (7); δ1(t) = u(t) − μ̅1(t) (8); Δμ2(t) = (1/π2(t)) δ1(t) (9); Δμ3(t) ∝ (1/π3(t)) δ2(t) (10); Δμ3(t) = (1/2) (γ2(t)/π3(t)) δ2(t) (11), with γ2(t) = κ ν2(t) π2(t) (12) and ν2(t) = exp(κ μ3(t−1) + ω) (13); μ̅1(t+1) = s(μ2(t)) = 1/(1 + exp(−μ2(t))) (14). Free parameters (7): μ2(0), μ3(0), κ2, ω2, m3, ζ, ν; ϑ fixed to 0.5 and ϕ3 fixed to 0.1.
```

**Social term (LLM generated):**

```text
Every perceptual state is social: x2 is the adviser's fidelity and x3 the volatility of the adviser's intentions, so δ1(t) = u(t) − μ̅1(t) (equation (8)) is a social (advice) prediction error. The explicit social weight is in the response model: μb(t) = ζ μ̅1(t) + (1 − ζ) c̃(t) (equation (17)) and b(t) = ζ μ̅1(t) + (1 − ζ) c(t) (equation (22)), "with ζ being the participant-specific social (advice) weight parameter" (Methods 2.4.3-2.4.4); p(y(t) = 1 | b(t)) = b(t)^β / (b(t)^β + (1 − b(t))^β) (23) with β = exp(−μ̅3(t) + ν) (24). Mean fitted values (Table S12, n = 43): μ2(0) = 0.0793, μ3(0) = 0.9407, m3 = 1.6124, κ2 = 0.4401, ω2 = 4.3703, ζ = 0.4284, ν = 24.2404.
```

**Social parameter(s):** zeta: advice (social) weight, the weight given to the belief in the adviser's accuracy relative to the non-social pie-chart cue in forming the prediction (mean 0.428, SD 0.150; below 0.5 = greater reliance on the non-social cue). All perceptual parameters (mu2(0), mu3(0), kappa2, omega2, m3) also describe beliefs about the adviser, and mu3hat (estimated volatility of the adviser's intentions) modulates the response-model slope beta.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1a: standard 3-level binary HGF, free perceptual parameters | HGF (hierarchical Bayesian) | 6 | random-effects BMS: protected exceedance probability, relative model frequency |
| Model 1b: standard 3-level HGF with Bayes-optimal (fixed) perceptual parameters, free response parameters only | HGF (hierarchical Bayesian), control/null | 2 | random-effects BMS: protected exceedance probability, relative model frequency |
| Model 2a: mean-reverting 3-level HGF (drift at level 3), free perceptual parameters (WINNER: PEP 99.9%, f = 0.778) | HGF (hierarchical Bayesian, AR(1) drift) | 7 | random-effects BMS: protected exceedance probability, relative model frequency |
| Model 2b: mean-reverting HGF with Bayes-optimal (fixed) perceptual parameters, free response parameters only | HGF (hierarchical Bayesian, AR(1) drift), control/null | 2 | random-effects BMS: protected exceedance probability, relative model frequency |
| Model 3 (supplementary): non-hierarchical 2-level HGF | HGF (2-level) | not stated (priors said to follow Hauke et al. 2024 Table S1) | random-effects BMS (Figure S6) |
| Model 4 (supplementary): Rescorla-Wagner | Rescorla-Wagner | not stated (priors said to follow Hauke et al. 2024 Table S1) | random-effects BMS (Figure S6) |

**Comparison metric:** Random-effects Bayesian model selection (VBA toolbox) on log model evidences: protected exceedance probability (PEP) and relative model frequency (f); model recovery via simulated-data BMS confusion matrix

**Fitting method:** individual-level-fit (variational Bayesian inversion in the TAPAS HGF toolbox v3.0 with informative priors from Hauke et al. 2024)

**Fitted data:** choice behavior (trial-wise advice-following decisions); the fitted model's trajectories were then used as regressors on single-trial EEG amplitudes

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no fMRI); EEG: model-based single-trial GLM with HGF trajectories as parametric regressors at the sensor level (SPM12 scalp x time SPMs) and MSP source reconstruction restricted to 37 predefined cortical sources from prior fMRI studies of the same task

**Analysis type:** both (sensor level: whole-scalp x time SPM with FWE correction; source level: restricted to 37 predefined ROI locations from prior fMRI studies of the task)

**Contrasts:**

- Task phase (outcome-locked ERP): Stable1 vs Volatile (parietal-occipital peak 297 ms, F(1,84) = 25.81
- frontal cluster 328 ms, F = 18.15)
- Stable1 vs Stable2 (parietal-occipital 293 ms, F = 23.99
- frontal cluster 250 ms, F = 19.18)
- Volatile vs Stable2 n.s.
- Source-level phase: Stable1 < Stable2 in left FG (t = 3.73, 215 ms) and left IPL (t = 3.42, 258 ms)
- Stable1 > Stable2 in left PCC (t = 3.62, 145 ms) and right PCC (t = 3.60, 141 ms)
- Stable1 > Volatile in right V1 (t = 3.22, 266 ms)
- Parametric HGF regressors (sensor level, F-tests): cue PE delta_c (441 ms, F42 = 29.30), outcome PE delta_b (535 ms, F42 = 44.68), |advice PE| delta1 (445 ms, F42 = 41.49
- second peak 441 ms, F = 35.50), signed advice PE (527 ms, F = 36.56
- 512 ms, F = 29.12), volatility PE delta2 (535 ms, F42 = 36.42
- 531 ms, F = 25.64), volatility precision pi3 (frontal cluster 328 ms, F42 = 19.17, cluster-level only)
- advice precision pi2 n.s.
- Source-level HGF regressors: no significant F-tests
- one-sample t-tests only: right insula (+|advice PE|, t = 3.47, 391 ms), left MCC (-volatility PE, t = 3.34, 266 ms), right lingual gyrus (-volatility precision, t = 3.42, 137 ms)
- Functioning covariates: GF: Social x advice precision (temporal electrodes 129 ms, t41 = 5.38)
- GF: Role x advice precision (frontocentral 449 ms, t41 = 4.79)
- source-level correlations of phase difference waveforms and HGF regressors with GF: Social / GF: Role in FG, PCC, IPL, V1, cuneus, lingual gyrus, IOG (Tables S7, S9, S10)

**Key regions:** Sensor level: central-parietal electrodes for advice, cue and outcome PEs (~440-535 ms); parietal electrodes for volatility PE (~535 ms); frontal electrodes for volatility precision (~328 ms) and phase (FRN-latency) effects; parietal-occipital electrodes for stable vs volatile phase effects. Source level (predefined priors): left fusiform gyrus and left IPL (phase effects and functioning correlations), bilateral posterior cingulate cortex (phase effects; positive correlation of advice PE and volatility PE expression with functioning), right V1; visual regions (cuneus, lingual gyrus, IOG) in functioning correlations; right insula, left MCC and right lingual gyrus only in uncorroborated t-tests.

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, insula, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left fusiform gyrus (predefined MSP source) | -38 | -50 | -18 |
| Left inferior parietal lobule (predefined MSP source) | -24 | -68 | 40 |
| Left posterior cingulate cortex (predefined MSP source) | -8 | -46 | 28 |
| Right posterior cingulate cortex (predefined MSP source) | 8 | -46 | 28 |
| Right primary visual cortex (predefined MSP source) | 18 | -80 | -12 |
| Right insula (predefined MSP source; t-test only) | 38 | 18 | -5 |
| Left midcingulate cortex (predefined MSP source; t-test only) | 0 | -10 | 28 |
| Right lingual gyrus (predefined MSP source; t-test only) | 6 | -70 | 10 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** EEG (64-channel single-trial model-based EEG with MSP source reconstruction) + behavioral

**Population:** healthy adults (healthy controls from an early psychosis study; includes adolescents from age 15) (15 years and above; mean 22.9 (SD 6.8))

**Sample size:** N = 43 healthy controls (20 female / 23 male); mean age 22.9 (SD 6.8), inclusion from age 15; 5 left-handed; 27/43 cannabis users; recruited as controls for an early psychosis study (patients excluded here for insufficient EEG data); median 166 artifact-free EEG trials of 170

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The experimental design did not fully capture the recursive nature of social inference
- the advice was conveyed via pre-recorded videos from past adviser-player interactions, which may have restricted social cognition to basic theory of mind inference and confines our conclusions to a specific level of social inference
- although the task primarily targeted volatility while aiming to hold stochasticity constant, advice validity varied more widely in the volatile than in the stable phase, which limited a clean dissociation between policy change (volatility) and within-policy consistency (stochasticity), so some effects may partly reflect learning about noise rather than volatility alone
- the HGF framework does not explicitly represent trustworthiness as a latent construct
- source localization is limited by the spatial resolution of EEG
- the data was collected from an early psychosis study using a functioning assessment not designed for broader populations
- reliance on statistical thresholding methods to ascertain a temporal hierarchy

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | general; source+context |
| Neural | shared |

## Fields flagged low or medium confidence

- learning_mode_description (MEDIUM: source content is a mix of the adviser's recommendation and the non-social lottery outcome that reveals its accuracy; coded as social action/policy evaluated against a non-social outcome); coordinates_peak (MEDIUM: MNI values are the predefined MSP source-prior locations from Table S1, not data-derived peaks; sensor peaks are in scalp mm/ms space); analysis_type (MEDIUM: sensor analysis is whole-scalp, source analysis is ROI-restricted; coded as both); n_params for supplementary models 3 and 4 (LOW: not stated in this paper, priors referenced to Hauke et al. 2024); model_params omega2 mean 4.3703 (MEDIUM: transcribed from Table S12 but implausibly far from the prior; could be a reporting issue); wc_rule3 (MEDIUM: simulations were performed for recovery using empirical estimates, not clearly before fitting as an exploration of model behavior); wc_rule8 (MEDIUM: no posterior predictive check of behavior is described; the EEG regressor analysis is not a behavioral validation); effect_size (HIGH that no standardized effect sizes are reported for EEG effects; the f2 column in Tables S5/S6 is empty in the docx text); sample overlap with Karvelis et al. 2024 (MEDIUM: same initial N = 43 HC, but reported mean ages differ); population_age_range (HIGH for mean/SD; range upper bound not given)

---

Study ID `40c906dedac5c4b53_s1` · [Open this study on the review website](../index.html#paper/charlton2026a)
