# Schultner et al. (2025), Study 3 of 6

**Feature-based reward learning shapes human social learning strategies**

Schultner, D., Molleman, L., & Lindström, B. (2025). Feature-based reward learning shapes human social learning strategies. *Nature Human Behaviour*, *9*, 2183–2198. https://doi.org/10.1038/s41562-025-02269-4

2025 · peer-reviewed journal · [DOI: 10.1038/s41562-025-02269-4](https://doi.org/10.1038/s41562-025-02269-4) · [code/repository](https://osf.io/jry9x/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](schultner2025a.md) · [Study 2](schultner2025b.md) · Study 3 · [Study 4](schultner2025d.md) · [Study 5](schultner2025e.md) · [Study 6](schultner2025f.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When both others' choices and others' payoffs were displayed and only one predicted reward, only the predictive cue guided later choices. Social information is not automatically privileged; it competes for weight on the same terms as any other predictive feature.

**Research question (LLM generated):** Whether social cues compete with one another for predictive weight so that only the reward-predictive one comes to guide choice.

**Study focus (LLM generated):** Competition between two social features: only reward-predictive social features acquire weight

**Task description:** As in Experiments 1-2 but each trial displayed TWO social features simultaneously - others' choices and others' payoffs - with one feature reward-predictive (mean value 0.8) and the other random (binomially drawn, uncorrelated with reward) in a between-subjects design, position counterbalanced. The test phase pitted the two features against each other, each option carrying a high-payoff/low-frequency or a low-payoff/high-frequency feature.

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

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Copy strategies; Strategy arbitration and selection; Conformity and majority influence

**Agent goal:**

- Prediction: Predicting reward from two simultaneously displayed social features, only one of which (others' choices in the choice-congruent condition, others' payoffs in the payoff-congruent condition) is correlated with own reward.
- Evaluation: Assigning competing weights to two social features on the basis of own rewards, so that the non-predictive feature acquires little weight.
- Action / policy: Choosing, on a test trial where one option is majority-chosen but low-payoff and the other minority-chosen but high-payoff, which social feature to follow.

**Partner type:** artificial (Both social features were attributed to 100 ostensible previous participants but were computer generated; participants were debriefed.)

**Setting:** online

**Stimuli:** Colored squares (non-social features), bar charts showing others' choices or others' payoffs (social features), binary reward feedback

### Main results and effect sizes

- With two social features present (others' choices and others' payoffs, n = 362) and only one of them reward-predictive, participants chose the reward-predictive feature on the first trial of the test phase (logistic regression across the payoff-congruent and choice-congruent conditions: beta = 1.54, s.e. = 0.25, z = 6.15, 95% CI [1.05, 2.03])
- Only the feature that predicted reward acquired weight, as the model requires

**Effect sizes:**

- logistic regression across the payoff-congruent and choice-congruent conditions: beta = 1.54, s.e. = 0.25, z = 6.15, 95% CI [1.05, 2.03]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary reward feedback) [non-social] |
| Target type | other (group of demonstrators) [social] |
| Target content | action/policy (others' choices) and outcome (others' payoffs) as predictive features [social] |

## Algorithmic level

**Winning model:** SFL + prior (feature-weight vector now spanning the non-social cue plus both social features; alpha, beta, P), best by protected exceedance probability (Supplementary Fig. S5).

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

**Sample size:** n = 362 (Prolific; female = 94, male = 155, other = 6; M_age = 38.52, SD = 13.89). Pre-registered (aspredicted DCD_YB3).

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
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params fitted values: MEDIUM — exact fitted parameter values per experiment referenced as being in Supplementary Table S1 but specific numbers not fully extractable from the .txt conversion of the supplement (table rendered as image). The simulation parameters (α = 0.2, β = 0.1) and a priori ranges are reported.
- effect_size format: MEDIUM — paper reports unstandardized logistic regression coefficients (β) and Wilcoxon W statistics rather than Cohen's d or r; these are the primary effect sizes reported.

---

Study ID `a2f1bdf3bb71d19ad_s3` · [Open this study on the review website](../index.html#paper/schultner2025c)
