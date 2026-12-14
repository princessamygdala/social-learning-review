# Shin et al. (2019)

**Social noise interferes with learning in a volatile environment**

Shin, D. W., Kim, J., Jeong, B., Kim, K. W., Shim, G., & Yoon, T. (2019). Social noise interferes with learning in a volatile environment. *Scientific Reports*, *9*, 7574. https://doi.org/10.1038/s41598-019-44101-w

2019 · peer-reviewed journal · [DOI: 10.1038/s41598-019-44101-w](https://doi.org/10.1038/s41598-019-44101-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), MEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Irrelevant emotional information degraded belief updating itself rather than only biasing responses, and the degree of interference varied across individuals in a way that could be estimated as a parameter. The interference mattered most when the environment was otherwise learnable, suggesting emotional distraction competes with the precision assigned to genuine evidence.

**Research question (LLM generated):** Whether emotional expressions presented alongside feedback interfere with learning about a changing environment.

**Study focus (LLM generated):** Emotional interference ('social noise') in probabilistic associative learning under volatility: emotionally incongruent facial-expression feedback disrupts belief updating about cue-outcome contingencies and about volatility

**Task description:** Participants heard a high or low tone on each trial and predicted whether a female or male face would follow (probabilistic associative learning). The association probability changed dynamically across 300 trials. Feedback on correctness was accompanied by a randomly assigned happy or sad emotional face, creating emotionally congruent or incongruent feedback conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; correctness feedback on cue-outcome prediction, blurred by emotional face stimuli (other; social noise source) |
| Target (learns about) | World; probabilistic cue-outcome association and environmental volatility |
| f, model | hierarchical Gaussian filter |
| θ, parameters | omega_2, omega_3, τ, ζ (κ fixed to 1) |
| θ, social parameter | τ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner. Emotional faces are stimuli, not interactive agents.

**Agent constellation:** Individual (Emotional faces are non-contingent feedback stimuli overlaid on a probabilistic associative learning task; there is no live social partner or target being learned about.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting on each trial whether a female or a male face will follow the high or low tone, under a cue-outcome probability that changes dynamically across 300 trials.
- Inference: Inferring the hierarchically nested latent states of the HGF: the current cue-outcome association probability (level 2) and the volatility of that probability (level 3), with updating attenuated by perceptual uncertainty induced by incongruent facial feedback.

**Partner type:** none (No social counterpart. Happy and sad faces are randomly assigned stimuli accompanying correctness feedback; they are not produced by, and carry no information about, any agent.)

**Setting:** lab

**Stimuli:** Auditory tones (high/low), face images (male/female; happy/sad/neutral emotional expressions), binary correctness feedback ("X" mark), monetary incentive.

### Main results and effect sizes

- Social noise effect on decision change (SN_d) was significant under low irreducible uncertainty (t(33) = 2.221, p = 0.033) but not under high irreducible uncertainty (t(33) = -0.422, p = 0.676)
- HGF-S was the best-fitting model (exceedance probability = 0.993, protected exceedance probability = 0.993)
- Social noise parameter τ correlated with SN_d under low irreducible uncertainty (Spearman's ρ = 0.406, p = 0.018)
- Simulation with increased τ confirmed decreased belief fluctuation at all hierarchy levels and increased SN_d (t(33) = 3.09, p = 0.004)
- τ Cluster in MEG: individual differences in ERD difference (happy vs. sad faces) in left anterior insula and TPJ regions correlated with τ

**Effect sizes:**

- SN_d under low irreducible uncertainty: t(33) = 2.221
- Spearman's ρ = 0.406 (τ vs. SN_d)
- HGF-S exceedance probability = 0.993
- Simulation SN_d increase: t(33) = 3.09
- Note: Cohen's d, r-squared, or standardized betas not explicitly reported for main behavioral effects

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | world [non-social] |
| Target content | state (world state) [non-social] |

## Algorithmic level

**Winning model:** HGF-S (3-level Hierarchical Gaussian Filter with social noise; 3 perceptual params: ω₂, ω₃, τ; 1 response param: ζ)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Prediction error learning / Bayesian belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ω₂: tonic volatility at level 2 (free parameter). Recovery: Pearson's r = 0.985.
- ω₃: tonic volatility at level 3 / meta-volatility (free parameter). Recovery: Pearson's r = 0.190.
- τ: perceptual uncertainty / social noise parameter [S] — degree to which emotionally incongruent feedback induces perceptual uncertainty. Recovery: Pearson's r = 0.475.
- ζ: inverse decision noise (response model parameter). Recovery: Pearson's r = 0.933.
- κ: phasic component at level 2 (fixed to 1).
- Note: Mean fitted parameter values not reported in main text or supplement (Supplementary Table S1 referenced but actual values not extractable from .txt conversion).

**Update rule (LLM generated):**

```text
Eqs. (4)-(8), (11), Methods 'Computational modelling' (pp. 10-11): μ_2^(k) − μ_2^(k−1) = σ_2^(k) δ_1^(k) (4); δ_1^(k) = μ_1^(k) − μ̂_1^(k) (5); μ̂_1^(k) = s(μ_2^(k−1)) (6); μ_3^(k) − μ_3^(k−1) ∝ ψ_3^(k) δ_2^(k) = (π̂_2^(k)/π_3^(k)) δ_2^(k) (7); δ_2^(k) = [σ_2^(k) + (μ_2^(k) − μ_2^(k−1))²] / [σ_2^(k−1) + exp(κ μ_3^(k−1) + ω_2)] − 1 (8); μ_2^(k) = μ_2^(k−1) + σ_2^(k) δ_1^(k) (11); generative model Eqs. (1)-(3): p(x_1^(k)|x_2^(k)) = Bernoulli(x_1^(k); s(x_2^(k))), p(x_2^(k)|x_3^(k)) = N(x_2^(k); x_2^(k−1), exp(κ x_3^(k) + ω_2)), p(x_3^(k)) = N(x_3^(k); x_3^(k−1), ω_3); response model: p(y^(k)=1) = (μ̂_1^(k))^ζ / [(μ̂_1^(k))^ζ + (1 − μ̂_1^(k))^ζ]
```

**Social term (LLM generated):**

```text
Eqs. (9)-(10), Methods p. 11 (HGF-S): social noise from emotionally incongruent feedback modelled as perceptual uncertainty with variance exp(τ)/2: p(u^(k)|x_1^(k)) = N(u^(k); 1, exp(τ)/2)^{x_1^(k)} · N(u^(k); 0, exp(τ)/2)^{1−x_1^(k)} (9); level-1 update μ_1^(k) = exp(−(u^(k)−1)²/exp(τ)) μ̂_1^(k) / [exp(−(u^(k)−1)²/exp(τ)) μ̂_1^(k) + exp(−(u^(k)−0)²/exp(τ)) (1 − μ̂_1^(k))] (10); 'the update equation in the case of perceptual uncertainty was applied to the trials with emotionally incongruent feedback', otherwise μ_1^(k) = u^(k)
```

**Social parameter(s):** τ (social noise parameter) — represents the degree to which emotionally incongruent feedback induces perceptual uncertainty. Larger τ means greater social noise, leading to less belief updating at all hierarchical levels.

**Social parameter, fitted value:** τ = 0.475

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SK-1 (Sutton K1) | Kalman filter / adaptive learning rate | not specified (uses unit-square sigmoid response model) | Random-effects BMS (exceedance probability) |
| RW (Rescorla-Wagner) | Rescorla-Wagner | not specified (uses unit-square sigmoid response model) | Random-effects BMS (exceedance probability) |
| HGF-o (HGF original, no social noise) | Hierarchical Gaussian Filter | 3 (ω₂, ω₃, ζ; κ fixed to 1) | Random-effects BMS (exceedance probability) |
| HGF-S (HGF with social noise) | Hierarchical Gaussian Filter | 4 (ω₂, ω₃, τ, ζ; κ fixed to 1) | Random-effects BMS (exceedance probability) |

**Comparison metric:** Random-effects Bayesian model selection (exceedance probability and protected exceedance probability), implemented via VBA toolbox.

**Fitting method:** Individual-level fit (variational Bayes for each subject)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (MEG source analysis with time-frequency decomposition; not fMRI)

**Analysis type:** N/A (no fMRI; MEG source analysis used atlas-based parcellation with cluster-based permutation testing)

**Contrasts:**

- ERD difference: happy face vs. sad face in alpha frequency band (MEG source level)
- Cluster-based permutation t-test for significant ERD differences
- Correlation between ERD difference and τ parameter

**Key regions:** STS, insula

### Peak coordinates (MNI)

unavailable — not in main text or supplement (MEG source-level analysis reported at atlas parcellation level using Desikan-Killiany Atlas, not MNI coordinates)

## Study methodology, limitations and future directions

**Study design:** experiment (emotionally congruent vs incongruent facial feedback (social noise) during volatile probabilistic associative learning)

**Field of study:** Neuroscience

**Method:** MEG (separate emotional face perception task) + behavioral (PAL-S task)

**Population:** healthy adults

**Sample size:** N = 34 (from initial 40; 6 excluded due to MEG recording failures and digitizer failure); age mean = 23.94 +/- 3.37 years; male/female = 16/18; IQ mean = 121.18 +/- 10.45

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (HGF-S parameter tau quantified each individual's susceptibility to social noise; tau correlated positively with the behavioral social-noise effect on decision change (SN_d) and with alpha-band ERD differences to happy vs sad faces in right anterior insula/TPJ.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Neural responses were not measured during the PAL-S task itself, preventing direct assessment of social noise processing during learning
- the cross-regression of parameters from two independent experiments decreased expected effect size
- the possible effect of gender mismatch between selected gender and feedback face gender was not considered as a major factor
- time courses of correctness-gender association and button-gender association were not counterbalanced among subjects.

**Future directions (from the paper):**

- Further experiments investigating the neural correlates of social noise during PAL-S should be performed to clarify this hypothesis.
- From the perspective of computational psychiatry, future studies investigating the relationship between psychiatric diseases or history and the degree of social noise produced by distracting social information could be beneficial.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; source+target+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (mean fitted values): MEDIUM — Supplementary Table S1 referenced but values not extractable from .txt conversion
- `eligibility_flag`: MEDIUM — borderline social learning; social information acts as noise/distractor on non-social learning
- `all_models_tested` (n_params for SK-1 and RW): LOW — not explicitly stated in paper
- `τ-ERD correlation`: MEDIUM — did not survive Bonferroni correction across frequency bands
- `ω₃ parameter recovery`: HIGH concern — poor recovery (r = 0.190)

## Task figure

![Task figure](../task_figures/a4c798581c32b3068.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a4c798581c32b3068_s1` · [Open this study on the review website](../index.html#paper/shin2019a)
