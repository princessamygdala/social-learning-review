# Schultner et al. (2025), Study 6 of 6

**Feature-based reward learning shapes human social learning strategies**

Schultner, D., Molleman, L., & Lindström, B. (2025). Feature-based reward learning shapes human social learning strategies. *Nature Human Behaviour*, *9*, 2183–2198. https://doi.org/10.1038/s41562-025-02269-4

2025 · peer-reviewed journal · [DOI: 10.1038/s41562-025-02269-4](https://doi.org/10.1038/s41562-025-02269-4) · [code/repository](https://osf.io/jry9x/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](schultner2025a.md) · [Study 2](schultner2025b.md) · [Study 3](schultner2025c.md) · [Study 4](schultner2025d.md) · [Study 5](schultner2025e.md) · Study 6

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Cues that had been trained in the presence of social information were preferred over equally rewarded cues trained without it, at least among the high-value options, in a transfer test with no feedback and no social information present. This is consistent with social features taking on value in their own right rather than only directing attention during learning.

**Research question (LLM generated):** Whether options merely presented alongside social information acquire value of their own, tested within the same participants.

**Study focus (LLM generated):** Within-participant test that social features are learned from experience: social vs individual training plus transfer

**Task description:** In a within-participants design with randomized order, participants completed a 'combined' condition equivalent to the Experiment 1 congruent condition (cues A/B, A favored by 80% of demonstrators and rewarded with P=0.8) and a structurally identical 'single' condition with novel cues C/D and no social feature displayed. An incentivized transfer test then presented the high-value pair (A vs C) and the low-value pair (B vs D) without social features and without feedback, testing preference for cues trained alongside social information.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own binary reward outcomes experienced after choosing among options presented with social features (others' choices or payoffs) |
| Target (learns about) | Others (group of demonstrators); the predictive value of social features (others' choices, payoffs) for own rewards — i.e., learning which social features reliably predict reward |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, P |
| θ, social parameter | P |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (100 computer-simulated demonstrators)

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Individual versus social learning trade-off; Copy strategies

**Agent goal:**

- Prediction: Predicting reward from the color cue (and, in the combined condition, additionally from the majority's choices).
- Evaluation: Assigning weights to non-social color features when a social feature does or does not compete for associative strength, read out as preference between reward-matched colors in the transfer test.
- Action / policy: Choosing between the reward-matched colors from the combined and single conditions in the high-value (A vs C) and low-value (B vs D) transfer pairs.

**Partner type:** artificial (The choice frequencies shown in the combined condition were attributed to ostensible previous participants but were computer generated; the single condition had no social counterpart at all.)

**Setting:** online

**Stimuli:** Colored squares (non-social features), bar charts showing others' choices or others' payoffs (social features), binary reward feedback

### Main results and effect sizes

- A within-participant test of whether one mechanism handles social and non-social features (n = 309), comparing a condition in which only a color predicted reward against one in which a color and a social feature both did
- As predicted by feature competition, participants preferred the color from the single condition over the equally reward-predictive color from the combined condition in the high-value pair (multilevel logistic regression: beta = 0.618, s.e. = 0.14, z = 4.59, 95% CI [0.34, 0.89])
- They preferred the color from the combined condition in the low-value pair (beta = -0.25, s.e. = 0.116, z = -2.11, p = 0.035, 95% CI [-0.48, -0.02])
- Social and non-social features therefore compete for associative weight, as a single learning process implies

**Effect sizes:**

- multilevel logistic regression: beta = 0.618, s.e. = 0.14, z = 4.59, 95% CI [0.34, 0.89]; beta = -0.25, s.e. = 0.116, z = -2.11, p = 0.035, 95% CI [-0.48, -0.02]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary reward feedback) [non-social] |
| Target type | other (group of demonstrators) [social] |
| Target content | action/policy (others' choices) and outcome (others' payoffs) as predictive features [social] |

## Algorithmic level

**Winning model:** SFL + prior (alpha, beta, P), best by protected exceedance probability (Supplementary Fig. S5); out-of-sample transfer predictions generated from Experiment 1 median parameters (high- vs low-value pair effect, p = 0.035).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning (feature-based reinforcement learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) [0 ≤ α ≤ 1]: governs weight update magnitude
- β (softmax temperature) [β > 0]: governs exploration vs. exploitation
- P (prior weight) [S]: initial value of social feature weight w_others; captures pre-experimental bias toward social information
- w_others [S] (learned, not free): weight of social feature (others' choices), learned through experience
- w_payoff [S] (learned, not free): weight of social feature (others' payoffs), learned through experience
- w_colour (learned, not free): weight of non-social feature  Fitted parameter values (from Supplementary Table S1, Experiment 1 median): Not directly available in extracted text; paper states parameters were estimated via MLE individually per participant and median values from Exp 1 used for out-of-sample predictions. Simulation parameters for ABM: α = 0.2, β = 0.1. A priori simulation ranges: α = U(0.001, 0.4), β = U(0.0001, 0.2), P = U(0, 0.2).

**Update rule (LLM generated):**

```text
Eq. 3, Methods 'Computational model' (p. 2193): w_{t+1} = w_t + α(R_t − Q(s, a)) x(a_t) [bold w and x denote vectors; 'The SFL model updates the feature weights (that is, learns) through a standard Rescorla–Wagner update']; value: Eq. 1 (p. 2184): Q(a = hunt rabbit) = s_rabbit w_rabbit + s_others w_others; choice: Eq. 2: P(s, a_i) = e^{Q(s, a_i)/β} / Σ_{j=1}^{k} e^{Q(s, a_j)/β}
```

**Social term (LLM generated):**

```text
Eq. 1 (p. 2184): Q(a = hunt rabbit) = s_rabbit w_rabbit + s_others w_others, 'where s indicates the feature values (for example, s = 0.8 if 80% of others hunt rabbit) and w the weights'; the social feature weight w_others is learned by Eq. 3 like any other feature weight; SFL + prior: 'the initial value of the social feature weight was estimated as a free parameter, P' (Methods, p. 2193)
```

**Social parameter(s):** P (prior weight) [S] — initial value of social feature weight, capturing pre-experimental bias toward social information; w_others [S] — learned weight of others' choices feature; w_payoff [S] — learned weight of others' payoffs feature. These social parameters are not structurally distinct from non-social weights; they emerge from the same learning mechanism applied to social features.

**Social parameter, fitted value:** P

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SFL | Rescorla-Wagner with linear function approximation | 2 | AIC / protected exceedance probability |
| SFL + prior | Rescorla-Wagner with linear function approximation | 3 | AIC / protected exceedance probability |
| SFL (separate α) | Rescorla-Wagner with linear function approximation | 3 | AIC / protected exceedance probability |
| Fixed Heuristics (decision biasing) | Q-learning + fixed social weight | 4 | AIC / protected exceedance probability |
| Value Shaping | Q-learning + social pseudo-reward | 3 | AIC / protected exceedance probability |
| Value Shaping + prior | Q-learning + social pseudo-reward | 4 | AIC / protected exceedance probability |

**Comparison metric:** AIC (individual-level), with Bayesian random-effects model comparison (protected exceedance probability). Out-of-sample prediction using generalization criterion method (log-likelihood from Exp 1 parameters applied to Exps 2–6).

**Fitting method:** individual-level-fit (maximum likelihood estimation with 20 random starting points per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Anthropology / Cultural evolution

**Method:** online / behavioral

**Population:** healthy adults (M=33.8 (SD=11.96))

**Sample size:** n = 309 (Prolific; female = 127, male = 174, other = 4; M_age = 32.89, SD = 10.81). Pre-registered (aspredicted D6S_PMP).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Experiments 1–4 and 6 pre-registered at AsPredicted; Experiment 5 not pre-registered)

**Code / repository:** [https://osf.io/jry9x/](https://osf.io/jry9x/)

**Limitations (from the paper):**

- The SFL model focuses on observable social cues and does not address inferential forms of social learning important for teaching
- simple linear feature representations were used rather than multidimensional or abstract features
- experiments used simplified computerized tasks rather than naturalistic data
- agent-based simulations did not cover the entire mosaic of social learning strategies
- the model does not address scenarios with delayed rewards (though could be extended with temporal-difference learning)
- confirmatory developmental evidence would require intensive longitudinal studies of children's everyday social-reward environments

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params fitted values: MEDIUM — exact fitted parameter values per experiment referenced as being in Supplementary Table S1 but specific numbers not fully extractable from the .txt conversion of the supplement (table rendered as image). The simulation parameters (α = 0.2, β = 0.1) and a priori ranges are reported.
- effect_size format: MEDIUM — paper reports unstandardized logistic regression coefficients (β) and Wilcoxon W statistics rather than Cohen's d or r; these are the primary effect sizes reported.

---

Study ID `a2f1bdf3bb71d19ad_s6` · [Open this study on the review website](../index.html#paper/schultner2025f)
