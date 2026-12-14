# Hauke et al. (2024)

**Altered perception of environmental volatility during social learning in emerging psychosis**

Hauke, D. J., Wobmann, M., Andreou, C., Mackintosh, A. J., de Bock, R., Karvelis, P., Adams, R. A., Sterzer, P., Borgwardt, S., Roth, V., & Diaconescu, A. O. (2024). Altered perception of environmental volatility during social learning in emerging psychosis. *Computational Psychiatry*, *8*(1), 1-22. https://doi.org/10.5334/cpsy.95

2024 · peer-reviewed journal · [DOI: 10.5334/cpsy.95](https://doi.org/10.5334/cpsy.95) · [code/repository](https://osf.io/6rdjc/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants with first-episode psychosis were better described by a model in which beliefs about the adviser drift back toward a fixed expectation instead of following the evidence, and they adapted less to changes in how volatile the adviser was. The parameter differences did not survive full correction, so this is a suggestive account of paranoid social learning rather than an established one.

**Research question (LLM generated):** Whether emerging psychosis changes how people learn about an adviser whose helpfulness shifts over time.

**Study focus (LLM generated):** Learning from advice / social learning under volatility in emerging psychosis (paranoid delusions). How first-episode psychosis (FEP) and clinical high-risk (CHR-P) individuals learn about a social partner's changing intentions.

**Task description:** Participants predicted the outcome of a binary lottery on each trial. They received two information sources: a non-social cue displaying the true winning probabilities and a social cue (prerecorded video of a human adviser giving a recommendation). The adviser's helpfulness changed over time across stable and volatile phases.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); advice accuracy (helpful vs. misleading social cue) |
| Target (learns about) | Other (adviser); adviser's intentions/fidelity and the volatility of those intentions |
| f, model | hierarchical Gaussian filter |
| θ, parameters | κ2, ω2, μ2(0), μ3(0), m3, ζ, ν |
| θ, social parameter | mu2 |
| Y, fit to | choice behavior (binary: go with or against advice) |

## Computational level

**Players:** Single agent (participant), dyadic (adviser -- prerecorded videos from prior human-human interaction)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the outcome of the binary lottery on each trial, and predicting whether the adviser's next recommendation will be accurate.
- Inference: Inferring the adviser's fidelity (tendency to give helpful versus misleading advice) and the volatility of the adviser's intentions, at the second and third levels of the hierarchical belief model.
- Action / policy: Deciding whether to go with or against the advice on each trial, weighting the belief in the adviser against the displayed lottery probabilities via the parameter zeta.

**Partner type:** human (Prerecorded videos of a real human adviser, taken from trials of a previous human-human version of the task in which the adviser genuinely tried to help or to deceive the player; participants were truthfully told the adviser had privileged information and might pursue a different agenda.)

**Setting:** lab

**Stimuli:** Binary lottery, pie chart (non-social cue showing outcome probability), prerecorded videos of human adviser giving recommendations

### Main results and effect sizes

- Main Results:
- Significant group-by-volatility interaction on advice-taking (F = 5.275, p = 0.008)
- HC vs FEP group-by-phase interaction (F = 8.520, p = 0.006)
- HC vs CHR-P group-by-phase interaction (F = 7.745, p = 0.009)
- BMS: Standard HGF won in HC (phi = 96.63%, f = 95.93%); Mean-reverting HGF won in FEP (phi = 99.95%, f = 95.92%); heterogeneous in CHR-P (phi = 84.50%, f = 60.24%)
- Drift equilibrium point m3 significantly different across groups (eta-squared = 0.142, p_uncorr = 0.020); FEP > HC (eta-squared = 0.212, p = 0.017 Bonferroni-corrected for 3 group comparisons)
- Coupling strength kappa2 group effect (eta-squared = 0.138, p_uncorr = 0.022); FEP < HC (eta-squared = 0.217, p = 0.016 Bonferroni-corrected for 3 group comparisons)
- Neither m3 nor kappa2 effects survived Bonferroni correction for number of parameters (n = 7)
- Trend correlation: m3 with PANSS positive symptoms (tau = 0.203, p_uncorr = 0.038; not significant after Bonferroni)
- Trend correlation: kappa2 with PANSS negative symptoms (tau = -0.253, p_uncorr = 0.011; not significant after Bonferroni)
- Trend correlation: m3 with PCL frequency (tau = 0.201, p_uncorr = 0.034; not significant after Bonferroni)

**Effect sizes:**

- Main Results:
- Significant group-by-volatility interaction on advice-taking (F = 5.275, p = 0.008)
- HC vs FEP group-by-phase interaction (F = 8.520, p = 0.006)
- HC vs CHR-P group-by-phase interaction (F = 7.745, p = 0.009)
- BMS: Standard HGF won in HC (phi = 96.63%, f = 95.93%); Mean-reverting HGF won in FEP (phi = 99.95%, f = 95.92%); heterogeneous in CHR-P (phi = 84.50%, f = 60.24%)
- Drift equilibrium point m3 significantly different across groups (eta-squared = 0.142, p_uncorr = 0.020); FEP > HC (eta-squared = 0.212, p = 0.017 Bonferroni-corrected for 3 group comparisons)
- Coupling strength kappa2 group effect (eta-squared = 0.138, p_uncorr = 0.022); FEP < HC (eta-squared = 0.217, p = 0.016 Bonferroni-corrected for 3 group comparisons)
- Neither m3 nor kappa2 effects survived Bonferroni correction for number of parameters (n = 7)
- Trend correlation: m3 with PANSS positive symptoms (tau = 0.203, p_uncorr = 0.038; not significant after Bonferroni)
- Trend correlation: kappa2 with PANSS negative symptoms (tau = -0.253, p_uncorr = 0.011; not significant after Bonferroni)
- Trend correlation: m3 with PCL frequency (tau = 0.201, p_uncorr = 0.034; not significant after Bonferroni)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (advice accuracy -- helpful vs. misleading recommendations) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; adviser's intentions/fidelity -- tendency to help vs. deceive) [social] |

## Algorithmic level

**Winning model:** Mean-reverting HGF (3-level HGF with AR(1) drift at 3rd level; free params: kappa2, omega2, mu2(0), mu3(0), m3, zeta, nu; fixed: theta = 0.5, phi3 = 0.1, sigma2(0) = 1, sigma3(0) = 1). Won in FEP and CHR-P groups; standard HGF won in HC.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical prediction error learning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- kappa2: coupling strength between 2nd and 3rd level [S -- governs impact of volatility of adviser's intentions on belief update]; prior mean = 0.5, prior var = 1, logit-transformed, free
- omega2: evolution rate at 2nd level [S -- drift rate of adviser fidelity belief]; prior mean = -2, prior var = 4, free
- mu2(0): prior expectation about adviser's fidelity [S]; prior mean = 0, prior var = 1, free
- mu3(0): prior expectation about volatility of adviser's intentions [S]; prior mean = 1, prior var = 1, free
- m3: drift equilibrium point at 3rd level [S -- key social parameter: altered perception of volatility of adviser's intentions]; prior mean = 1, prior var = 1, free
- zeta: social information weight [S -- weight on advice vs. non-social cue]; prior mean = 0.5, prior var = 1, logit-transformed, free
- nu: decision noise (volatility-independent); prior mean = 48, prior var = 1, log-transformed, free
- theta: meta-volatility (fixed = 0.5)
- phi3: drift rate (fixed = 0.1)
- sigma2(0): initial uncertainty about adviser fidelity (fixed = 1)
- sigma3(0): initial uncertainty about volatility (fixed = 1)

**Update rule (LLM generated):**

```text
p(x_1^(k) | x_2^(k)) = s(x_2^(k))^{x_1^(k)} (1 − s(x_2^(k)))^{1 − x_1^(k)} ~ Bernoulli(x_1^(k); s(x_2^(k))) (Eq. 1); s(z) = 1 / (1 + e^{−z}) (Eq. 2); p(x_2^(k) | x_2^(k−1), x_3^(k), κ_2, ω_2) ~ N(x_2^(k); x_2^(k−1), exp(κ_2 x_3^(k) + ω_2)) (Eq. 3); p(x_3^(k) | x_3^(k−1), ϑ) ~ N(x_3^(k); x_3^(k−1), ϑ) (Eq. 4); Δμ_i^(k) ∝ (π̂_{i−1}^(k) / π_i^(k)) δ_{i−1}^(k) (Eq. 5); mean-reverting HGF: p(x_3^(k) | x_3^(k−1), ϑ, φ_3, m_3) ~ N(x_3^(k); x_3^(k−1) + φ_3 (m_3 − x_3^(k−1)), ϑ) (Eq. 6) (Methods, 'Hypothesis I: HGF and Hypothesis II: mean-reverting HGF', pp. 5–6)
```

**Social term (LLM generated):**

$$
b^(k) = \zeta  \mu _1^(k) + (1 - \zeta ) c^(k)
$$

**Social parameter(s):** m3 (drift equilibrium point) -- determines whether an individual perceives the adviser's intentions as increasingly volatile (m3 > mu3(0)) or stable (m3 < mu3(0)) over time. FEP showed significantly higher m3 than HC. Also zeta (social information weight) -- how much participants rely on social vs. non-social information.

**Social parameter, fitted value:** mu2 = 0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard 3-level HGF (Hypothesis I) | HGF / Bayesian belief updating | 6 | BMS protected exceedance probability |
| Mean-reverting HGF (Hypothesis II) | HGF with AR(1) drift / Bayesian belief updating | 7 | BMS protected exceedance probability |
| Control model I (fixed perceptual params, standard HGF) | HGF / Bayesian belief updating | 2 | BMS protected exceedance probability |
| Control model II (fixed perceptual params, mean-reverting HGF) | HGF with AR(1) drift / Bayesian belief updating | 2 | BMS protected exceedance probability |

**Comparison metric:** Random-effects Bayesian model selection (BMS) with protected exceedance probabilities (Rigoux et al., 2014; Stephan et al., 2009)

**Fitting method:** individual-level-fit (variational Bayes via TAPAS HGF toolbox v3.0)

**Fitted data:** choice behavior (binary: go with or against advice)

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (behavioral study only; paper notes neuroimaging data were collected as part of a larger study but only behavioral results are presented here)

### Peak coordinates (MNI)

N/A -- no neuroimaging results reported

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** mixed (M=33.44)

**Sample size:** N = 56 (19 HC, 19 CHR-P, 18 FEP); FEP mean age 33.44 [SD 11.70], HC mean age 21.37 [SD 2.52], CHR-P mean age 21.05 [SD 3.52]. FEP were short-term medicated (5.44 +/- 2.79 days).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no mention of preregistration in the paper)

**Code / repository:** [https://osf.io/6rdjc/](https://osf.io/6rdjc/)

**Limitations (from the paper):**

- Small sample size due to selective inclusion criteria regarding medication
- cannot assess specificity to social domain since no non-social control task was included
- cannot speak to diagnostic specificity since no clinical control group was included
- similar results have been reported in autism populations

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- kappa2 parameter recovery: MEDIUM confidence -- authors themselves note recovery criterion met only 55% of simulations
- Symptom-parameter correlations: MEDIUM confidence -- all reported as trend-level, none survived multiple comparison correction

---

Study ID `af2e673d18005bef0_s1` · [Open this study on the review website](../index.html#paper/hauke2024a)
