# Charpentier et al. (2024), Study 2 of 2

**Heterogeneity in strategy use during arbitration between experiential and observational learning**

Charpentier, C. J., Wu, Q., Min, S., Ding, W., Cockburn, J., & O'Doherty, J. P. (2024). Heterogeneity in strategy use during arbitration between experiential and observational learning. *Nature Communications*, *15*, 4436. https://doi.org/10.1038/s41467-024-48548-y

2024 · peer-reviewed journal · [DOI: 10.1038/s41467-024-48548-y](https://doi.org/10.1038/s41467-024-48548-y) · [code/repository](https://github.com/ccharpen/OL_EL_)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](charpentier2024a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same mixture of strategies reappeared, again with no single model fitting the majority. Between-person variation in how experience and observation are combined is a stable property of the population rather than noise, which matters both for how such tasks are used as individual-difference measures and for how group-level model comparison is interpreted.

**Research question (LLM generated):** Whether the heterogeneity in how people combine experiential and observational learning replicates in a large independent sample.

**Study focus (LLM generated):** Large independent replication powering the characterization of between-person heterogeneity in experiential/observational strategy use and its link to transdiagnostic symptom dimensions

**Task description:** Participants completed a 160-trial online task in which they first watched another player choose between two fractal-marked boxes to obtain an orange or blue token, then chose a token themselves for points. The other player was said to know which token was valuable, so observing their choice allowed inference, while participants' own outcomes gave direct experience. Reward probability (with reversals), transition probability and reward variance were manipulated to create alternating low- and high-uncertainty periods.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes from chosen tokens) and other (observed partner's box choices); source: self + other |
| Target (learns about) | World (which token is currently more valuable/rewarding); target: world |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_exp, β_exp, μ, α_obs, β_obs, ω_OL>EL |
| θ, social parameter | - α_obs |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single observed agent (simulated partner whose actions were replayed)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Strategy arbitration and selection; Observational learning; Individual versus social learning trade-off; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting reward for the chosen token from one's own outcome history, generating the experiential prediction error used in arbitration.
- Inference: Inferring the observed player's goal token from their box choice and the observed box-to-token transition, generating the observational prediction error.
- Action / policy: Choosing between the orange and blue token on each trial using a reliability-weighted mixture of the experiential and observational value estimates.

**Partner type:** artificial (Same model-generated partner actions replayed as if from a previous human participant.)

**Setting:** online

**Stimuli:** Abstract fractals (boxes), colored tokens (blue/orange), monetary reward outcomes (0–99 points)

### Main results and effect sizes

- Main Results:
- Accuracy above chance: 0.604 +/- 0.083 (t(492) = 26.08, d = 1.25)
- Learning after reversals: F(1,3423) = 96.14 (eta-squared = 0.027)
- Hybrid strategy use: experiential 0.519 +/- 0.025 (t(77960) = 20.74); observational 0.241 +/- 0.012 (t(77960) = 19.60)
- Uncertainty-driven switching: OL F(1,3234) = 149.88 (eta-squared = 0.044); EL F(1,3234) = 268.27 (eta-squared = 0.077)
- No single winning model; max frequency 32.5% (fixed mixture). Group sizes: Baseline 83, ExpLearn 24, ObsLearn 95, FixedMixture 160, DynamicArbitration 131
- Arbitration index by group F(4,465) = 80.55 (eta-squared = 0.409)

**Effect sizes:**

- Accuracy above chance: 0.604 +/- 0.083 (t(492) = 26.08, d = 1.25)
- Learning after reversals: F(1,3423) = 96.14 (eta-squared = 0.027)
- Hybrid strategy use: experiential 0.519 +/- 0.025 (t(77960) = 20.74); observational 0.241 +/- 0.012 (t(77960) = 19.60)
- Uncertainty-driven switching: OL F(1,3234) = 149.88 (eta-squared = 0.044); EL F(1,3234) = 268.27 (eta-squared = 0.077)
- No single winning model; max frequency 32.5% (fixed mixture). Group sizes: Baseline 83, ExpLearn 24, ObsLearn 95, FixedMixture 160, DynamicArbitration 131
- Arbitration index by group F(4,465) = 80.55 (eta-squared = 0.409)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward obtained from chosen token) [non-social] |
| Target type | world [non-social] |
| Target content | state (which token is currently more valuable/rewarding) [non-social] |

## Algorithmic level

**Winning model:** No single winning model across all participants. Five models compared; participants classified by best-fitting individual model. Dynamic arbitration model: ω_OL>EL(t) = σ(R_OL(t) − R_EL(t) + δ_OL>EL), where reliability is computed from unsigned prediction errors; P(or) = ω_OL>EL * P_obs(or) + (1 − ω_OL>EL) * P_exp(or). (6 params: α_exp, β_exp, μ, α_obs, β_obs, δ_OL>EL)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning; dynamic strategy arbitration

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- EL model: α_exp (experiential learning rate), β_exp (inverse temperature), μ (magnitude boosting effect)
- OL model: α_obs (observational learning rate) [S], β_obs (observational inverse temperature) [S]
- Fixed mixture: α_exp, β_exp, μ, α_obs [S], β_obs [S], ω_OL>EL [S] (fixed weight for OL over EL)
- Dynamic arbitration: α_exp, β_exp, μ, α_obs [S], β_obs [S], δ_OL>EL [S] (bias parameter for OL over EL in arbitration)
- Baseline: color bias, left-right bias, sticky action bias, action imitation bias [S]
- Mean fitted values not reported in main text.

**Update rule (LLM generated):**

$$
EL: TokV_{exp},ch(t) = TokV_{exp},ch(t-1) + \alpha _{exp}  eRPE(t)
$$

**Social term (LLM generated):**

$$
ActV_{obs},ch(t) = ActV_{obs},ch(t-1) + \alpha _{obs}  oSPE(t)
$$

**Social parameter(s):** - α_obs: observational learning rate governing how quickly the agent updates beliefs about box-token transition probabilities from observing the partner's choices [S] - ω_OL>EL / δ_OL>EL: weight/bias parameter governing reliance on observational vs experiential learning [S]

**Social parameter, fitted value:** - α_obs

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Baseline | Heuristic (color bias, L/R bias, sticky action, action imitation) | 4 | AIC, OOS accuracy, model frequency (hierarchical Bayesian) |
| Experiential Learning (EL) | Rescorla-Wagner with magnitude boost | 3 | AIC, OOS accuracy, model frequency |
| Observational Learning (OL) | Rescorla-Wagner (transition learning) | 2 | AIC, OOS accuracy, model frequency |
| Fixed Mixture | Weighted combination of EL + OL with fixed ω | 6 | AIC, OOS accuracy, model frequency |
| Dynamic Arbitration | Reliability-weighted mixture of EL + OL | 6 | AIC, OOS accuracy, model frequency |

**Comparison metric:** AIC, out-of-sample predictive accuracy (leave-one-block-out cross-validation), hierarchical Bayesian model frequency (via cbm toolbox), individual model responsibility values

**Fitting method:** individual-level-fit (individual fits followed by hierarchical Bayesian fitting via cbm toolbox with Laplace approximation)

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

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** online / behavioral

**Population:** healthy adults (M=32.84)

**Sample size:** N = 493 analyzed (no participant met the >25% missed-trial criterion). 290 female, 199 male, 4 non-binary; M_age 28.48 +/- 9.90. UK Prolific. N = 489 for analyses controlling for education.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/ccharpen/OL_EL_](https://github.com/ccharpen/OL_EL_)

**Limitations (from the paper):**

- Pooling two datasets for the factor analysis is a limitation warranting replication in future large-scale studies
- OL and EL strategies may not be matched in complexity, working memory demands, or cognitive processes
- uncertainty conditions were asymmetric across strategies by design
- trial-level uncertainty definition was based on immediately preceding trials and could involve more sophisticated definitions over longer timescales
- other factors than uncertainty (e.g., partner expertise, cooperative vs competitive context, stakes) could drive arbitration
- the interpretability of behavior in the baseline non-learner group is limited as more than one strategy was included and strategies aren't necessarily reflective of underlying cognitive mechanisms
- no assessment of whether other reliability computations might perform better

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params mean fitted values: LOW — not reported in main text or accessible supplement; "Formula not available for mean parameter values"
- model_mb_mf: MEDIUM — classified as MF but the OL component involves learning transition probabilities (which has model-based features); the paper does not explicitly label the models as MB or MF in the EL/OL context
- learning_about target type: MEDIUM — classified as "world" (which token is valuable) but could also be argued as learning about self (own reward contingencies); the paper frames it as learning which token is currently valuable

---

Study ID `afd5b711e4d35db97_s2` · [Open this study on the review website](../index.html#paper/charpentier2024b)
