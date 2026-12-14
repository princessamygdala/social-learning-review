# Reiter et al. (2021)

**Human aging alters social inference about others' changing intentions**

Reiter, A. M. F., Diaconescu, A. O., Eppinger, B., & Li, S.-C. (2021). Human aging alters social inference about others' changing intentions. *Neurobiology of Aging*, 103, 98–108. https://doi.org/10.1016/j.neurobiolaging.2021.01.034

2021 · peer-reviewed journal · [DOI: 10.1016/j.neurobiolaging.2021.01.034](https://doi.org/10.1016/j.neurobiolaging.2021.01.034)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Older adults or lifespan, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Older adults started out expecting advisers to be less reliable and more changeable, and updated more from each new piece of evidence. Age differences in social learning showed up in prior beliefs about other people and in how much change is expected of them, rather than in an inability to learn from advice.

**Research question (LLM generated):** Whether older and younger adults differ in how they infer an adviser's shifting intentions when advice quality changes over time.

**Study focus (LLM generated):** Learning from advice; social inference about an adviser's changing intentions and fidelity under volatility, across younger and older adults

**Task description:** In a binary lottery game (120 trials), participants decided whether to bet on blue or green. Before choosing, they saw a pie chart showing true winning probabilities and a video of an adviser recommending a color; advice validity shifted across stable-volatile-stable phases, and participants had to track the adviser's changing fidelity.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); adviser's accuracy/inaccuracy of advice (social) |
| Target (learns about) | Other (adviser); adviser's fidelity (probability of accurate advice) and volatility of intentions (social) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ϑ (meta-volatility), ω, κ, ζ (social weight), β (decision noise), μ2_0, μ3_0 |
| θ, social parameter | ϑ |
| Y, fit to | choice behavior (binary decisions: follow advice or not) |

## Computational level

**Players:** Single agent (participant), dyadic (pre-recorded adviser; within-subject: younger and older adviser)

**Agent constellation:** Dyadic-observation (Participant watches a pre-recorded video of a single adviser's recommendation each trial and updates beliefs about the adviser's changing fidelity/volatility; the adviser is pre-recorded and does not respond to the participant, so there is no live exchange back and forth.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which color (blue or green) will win, and predicting whether the adviser's next recommendation will be accurate.
- Inference: Inferring the adviser's fidelity (probability of giving accurate advice) and, at the higher level, the volatility of the adviser's intentions across stable-volatile-stable phases.
- Evaluation: Weighting the social cue (advice) against the non-social cue (pie chart of true winning probabilities) to arrive at a decision value.
- Action / policy: Deciding on each of 120 trials whether to bet on the advised color or the color favored by the pie chart.

**Partner type:** artificial (Advice was delivered by pre-recorded videos of a younger or older adviser; the trial-by-trial validity sequence was fixed for all participants and simulated from an optimal Bayesian learner (based on strategies real advisers had used in Diaconescu et al., 2014). No live interaction.)

**Setting:** lab

**Stimuli:** Pie charts (color probabilities), pre-recorded video of adviser holding up a colored card, binary feedback (correct/incorrect color)

**Keywords:** Theory of mind, Social cognition, Social learning, Aging, Lifespan development, Bayesian cognitive modeling

### Main results and effect sizes

- Main Results:
- Significant main effect of participants' age group on HGF parameters (MANOVA: F = 6.40, p < 0.001)
- OA had lower a priori fidelity beliefs (μ₂₀) than YA (F = 23.83, p < 0.001)
- OA had higher a priori volatility beliefs (μ₃₀) than YA (F = 6.90, p = 0.01)
- OA had lower meta-volatility parameter ϑ than YA (F = 6.69, p = 0.012)
- OA showed higher precision (π₃) in volatility beliefs than YA (χ² = 5.31, p = 0.021)
- OA had higher trial-by-trial learning rate α₂ than YA (χ² = 3.98, p = 0.046)
- YA assigned higher volatility to OA advisers than to YA advisers (χ² = 2.24, p = 0.03)
- YA assigned higher fidelity to OA advisers in the first stable phase (z ratio = 3.00, p = 0.003)
- Significant interaction of participants' age group × phase on advice-following (χ² = 12.60, p = 0.002)

**Effect sizes:**

- Effect sizes reported as F-statistics and χ² from MANOVA and mixed models; no Cohen's d, r², or η² reported. [MEDIUM — effect sizes are test statistics only, not standardized effect sizes]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (advice accuracy — whether the adviser's recommendation matched the outcome) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; intentions — adviser's fidelity and volatility of intentions) [social] |

## Algorithmic level

**Winning model:** 3-level HGF with volatility-influenced decision noise and social weighing parameter (5 free params: κ, ω, ϑ, ζ, β)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical prediction error learning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- κ (kappa): coupling between 2nd and 3rd level — how much volatility influences fidelity updating. Prior mean = 0, variance = 1. [No mean fitted value reported per group]
- ω (omega): tonic log-volatility on second level — degree of fidelity belief updating independent of volatility. Prior mean = −2, variance = 1. [No mean fitted value reported per group]
- ϑ (theta) [S]: meta-volatility — speed of volatility updating (governs 3rd level updating). Prior mean = 0, variance = 1. OA had significantly lower values than YA (F = 6.69, p = 0.012).
- ζ (zeta) [S]: social weighing parameter — weight of social (advice) vs. non-social (pie chart) information. Prior mean = 0, variance = 1.
- β (beta): inverse decision temperature — choice stochasticity; varies as function of estimated volatility in winning model. Prior mean = 48, variance = 1.
- μ₂₀: initial fidelity belief (prior on 2nd level). Prior mean = 0, variance = 1. OA significantly lower than YA (F = 23.83, p < 0.001).
- μ₃₀: initial volatility belief (prior on 3rd level). Prior mean = 1, variance = 1. OA significantly higher than YA (F = 6.90, p = 0.01). Note: μ₂₀, σ₂₀, μ₃₀, σ₃₀ are initial state values estimated per participant but listed separately from the 5 "free parameters" in Table 1. The paper reports MANOVA on "all seven free parameters." Mean fitted values per group are not numerically reported (shown in Fig. 3 cat-eye plots only).

**Update rule (LLM generated):**

$$
p(x_2^(k) | x_2^(k-1), x_3^(k), \kappa , \omega ) = N(x_2^(k); x_2^(k-1), exp(\kappa  x_3^(k) + \omega )); p(x_3^k | x_3^(k-1), \vartheta ) = N(x_3^(k); x_3^(k-1), \vartheta ); \Delta \mu _i^(k) \propto  (\pi _{i-1}^(k) / \pi _i^(k)) \delta _{i-1}^(k); \alpha 2 := s(\mu _2^(k))(1 - s(\mu _2^(k))) \sigma _2^(k)
$$

**Social term (LLM generated):**

```text
μ_b^(k) = ζ μ̂_1^(k) + (1 − ζ) ĉ^(k) (Supp. Eq. 7), where μ̂_1^(k) is the belief that the adviser offers valid advice and ĉ^(k) the pie-chart probability; p(y^(k) = 1 | μ_b^(k)) = μ_b^(k)^β / (μ_b^(k)^β + (1 − μ_b^(k))^β) (Supp. Eq. 8) (Supplementary Methods)
```

**Social parameter(s):** ζ (zeta) — weighing parameter for social vs. non-social information; ϑ (theta) — meta-volatility of the adviser's intentions (governs how quickly beliefs about the adviser's volatility are updated; showed significant age group differences)

**Social parameter, fitted value:** ϑ = 0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 3-level HGF + volatility decision noise + integrated (advice+cue) | HGF | 5 | BMS (exceedance probability) |
| 3-level HGF + volatility decision noise + advice only | HGF | 4 | BMS |
| 3-level HGF + volatility decision noise + cue only | HGF | 4 | BMS |
| 3-level HGF + fixed decision noise + integrated | HGF | 5 | BMS |
| 3-level HGF + fixed decision noise + advice only | HGF | 4 | BMS |
| 3-level HGF + fixed decision noise + cue only | HGF | 4 | BMS |
| 2-level HGF + integrated | HGF (reduced) | 3 | BMS |
| 2-level HGF + advice only | HGF (reduced) | 2 | BMS |
| 2-level HGF + cue only | HGF (reduced) | 2 | BMS |
| RW + integrated | Rescorla-Wagner | 2 | BMS |
| RW + advice only | Rescorla-Wagner | 1 | BMS |
| RW + cue only | Rescorla-Wagner | 1 | BMS |

**Comparison metric:** Random-effects Bayesian Model Selection (BMS) using negative variational free energy as approximation of log model evidence; exceedance probability (XP) and protected exceedance probability (PXP); family-level BMS

**Fitting method:** individual-level-fit (maximum a posteriori estimates via variational Bayesian inversion for each participant)

**Fitted data:** choice behavior (binary decisions: follow advice or not)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (behavioral study; discussion references prior work linking 2nd-level PE to dopaminergic midbrain and 3rd-level PE to cholinergic basal forebrain, but no neural data collected in this study)

### Peak coordinates (MNI)

N/A — no neuroimaging data collected

## Study methodology, limitations and future directions

**Study design:** mixed (adviser age (younger vs older, within-subject) and volatility phase (stable/volatile) manipulated within the advice-taking task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** mixed (18–30)

**Sample size:** N = 67 (34 younger adults, age range 18–30, mean = 24.35, SD = 3.11, 21 female; 33 older adults, age range 65–80, mean = 71.97, SD = 3.95, 20 female). Original N = 82; exclusions for dementia screening (4), psychiatric conditions (3), neurological diagnosis (2), color discrimination problems (2), technical errors (5), implausible model trajectories (3).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Winning-model HGF parameters were compared across participant age groups; older adults had lower prior fidelity (μ2_0), higher prior volatility (μ3_0), and lower meta-volatility (ϑ) than younger adults.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The videos used in the present study might have reduced the social aspect of the task and thus the ecological validity"
- "Future studies could include a direct non-social comparison task to investigate the specificity of the social effects"
- age-related changes in neuromodulation (dopaminergic/cholinergic) are discussed but not measured — "Future pharmacoimaging studies are needed to investigate the relationship between aging-related changes in neuromodulation and changes in dynamic social inference learning"

**Future directions (from the paper):**

- It appears important that future age comparative studies more explicitly take this dynamic nature of social inference into account.
- Future studies could include a direct non-social comparison task to investigate the specificity of the social effects.
- Future pharmacoimaging studies are needed to investigate the relationship between aging-related changes in neuromodulation and changes in dynamic social inference learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size [MEDIUM]: Only F and χ² statistics reported; no standardized effect sizes (d, η², etc.)
- model_params fitted values [MEDIUM]: Mean MAP estimates per group not numerically reported; shown only in Fig. 3 cat-eye plots
- wc_guidelines rule 3 [MEDIUM]: Parameter recovery was done but no explicit pre-data design simulation described
- wc_guidelines rule 8 [MEDIUM]: Simulated-vs-empirical comparison shown in supplement but no formal posterior predictive check

## Task figure

![Task figure](../task_figures/aeaf67e5f3994f403.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aeaf67e5f3994f403_s1` · [Open this study on the review website](../index.html#paper/reiter2021b)
