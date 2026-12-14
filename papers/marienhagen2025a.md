# Marienhagen et al. (2025)

**Bridging reinforcement-learning and drift-diffusion modeling to uncover the cognitive processes underlying collective foraging. [Preprint/Manuscript]**

Marienhagen, J., Blum Moyse, L., Schakowski, A., Kahl, B., Davidson, J., El Hady, A., Kurvers, R. H. J. M., & Deffner, D. (2025). Bridging reinforcement-learning and drift-diffusion modeling to uncover the cognitive processes underlying collective foraging. [Preprint/Manuscript].

2025 · preprint (no journal name, no doi; references cite 2024/2025 works; appears to be an unpublished manuscript/preprint)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Groups did better than lone searchers when rewards were sparse and patches differed clearly, so social information helps most where individual search is least reliable. The methodological point is arguably the more important one: two standard modeling frameworks fit the same behavior equally well yet disagreed about whether social information alters learned values or biases the decision, which shows that fit alone cannot settle the mechanism.

**Research question (LLM generated):** Whether groups searching a shared environment outperform individuals, and how observing others' locations and successes enters the individual's learning.

**Study focus (LLM generated):** Collective foraging; social information integration; value shaping vs. decision biasing

**Task description:** Participants controlled avatars in an immersive virtual fishing environment, freely switching between two lakes with different fish-catch probabilities over 36 trials (75-105 seconds each). They foraged either alone, in groups of 5 observing only others' locations, or in groups of 5 observing both locations and catches.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (other co-foragers); observed foraging locations and fish catches |
| Target (learns about) | World; patch quality (which lake has higher catch probability) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_P, −, α_P, +, β_Q, β_H, σ_VS, l, r, α_VS, l, r (VS_l VS_r RL model, catches condition) |
| θ, social parameter | σ_VS, l, r |
| Y, fit to | choice behavior (RL: second-by-second location choices; DDM: accuracy trajectories over time) |

## Computational level

**Players:** Multi-agent (groups of 5), symmetric; also single agent (alone condition)

**Agent constellation:** Group (Participants forage in an immersive VR environment either alone or in live groups of 5, in the group conditions simultaneously observing (and in one sub-condition also observing the catches of) co-foragers in real time; multiple co-present, live agents acting simultaneously with no explicit network/hierarchy structure, matching Group. The manifest bundles the solitary-forager ('alone') condition into the same single study entry; those trials alone would be Individual, but Group best represents the paper's primary social manipulation.)

**Topic (LLM generated):** Social exchange; Learning strategies, modalities and selection; Collective foraging and resource sharing; Individual versus social learning trade-off; Observational learning; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting the per-second catch probability of each of the two lakes under the current Maximum Catch and Catch Ratio settings.
- Inference: Inferring which lake is currently the better patch from the observed locations and, in the Catches condition, the observed catch events of the other four foragers.
- Evaluation: Updating the value of each lake by integrating personal catch history with others' choices and payoffs (value shaping) versus adding a transient social term at the decision stage (decision biasing).
- Action / policy: Deciding continuously whether to stay at the current lake or switch to the other one during each 75-105 s round.

**Partner type:** human (Real co-participants foraging simultaneously in the same virtual environment, in 18 independent groups of five.)

**Setting:** lab

**Stimuli:** Virtual lake environment with avatar characters; fish catch symbols (fish appearing above avatars); binary catch/no-catch feedback

### Main results and effect sizes

- Groups outperformed solitary foragers in environments with sparse rewards and large patch differences, sometimes exceeding optimal Bayesian agents (posterior contrast catches vs. alone at Catch Ratio=0.5: .04 [.01, .08])
- RL framework: Value-shaping model (environment-specific) won for No Catches condition (elpd_diff = -263.82 for asocial vs. flexible VS); VS_l VS_r won for Catches condition (elpd_diff = 0)
- DDM framework: Value-shaping model won for No Catches condition; DB_l DB_r won for Catches condition (F = 0.032)
- Both frameworks accurately reproduced empirical learning trajectories across conditions
- Frameworks diverged on cognitive mechanism for catch integration: RL supported value shaping, DDM supported decision biasing

**Effect sizes:**

- Bayesian logistic regression posterior contrasts (90% HPDI): Catch Ratio 0.5 vs. 0.95: .32 [.23, .40]; Max Catch 0.9 vs. 0.5: .08 [.04, .17]
- No Catches vs. Alone (Catch Ratio=0.5): .04 [.01, .07]; Catches vs. Alone: .04 [.01, .08]
- RL model comparison (elpd_diff): Flexible VS_l vs. Asocial (NC): -263.82 (SE=25.99); VS_l VS_r vs. DB_l DB_r (C): -196.21 (SE=24.88)
- DDM fitness values: Asocial F=0.037; VS (NC) F=0.028; DB_l DB_r (C) F=0.032

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (4 other co-foragers) [social] |
| Source content | actions (observed foraging locations) and outcomes (observed fish catches) [social] |
| Target type | world (patch quality / resource distribution) [non-social] |
| Target content | state (which patch has higher catch probability) [non-social] |

## Algorithmic level

**Winning model:** RL: Alone = Asocial RW (α_P, -, α_P, +, β_Q, β_H); NC = Flexible VS_l RW (environment-specific α_VS, l); C = VS_l VS_r RW (α_VS, l via σ, α_VS, l, r). DDM: Alone = Asocial DDM (µ, B, y_b, τ_y); NC = VS DDM (α_VS, l, η); C = DB_l DB_r DDM (α_DB, l, η, α_DB, r)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning; evidence accumulation

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- RL winning models:
- α_P, - : personal learning rate for negative RPE (Alone: 0.16 [0.13, 0.19]; C VS_l VS_r: 0.15 [0.12, 0.17])
- α_P, + : personal learning rate for positive RPE (Alone: 0.07 [0.06, 0.08]; C: 0.04 [0.03, 0.05])
- β_Q : inverse temperature (Alone: 8.50 [7.63, 9.29]; C: 9.01 [8.06, 9.92])
- β_H : persistence (Alone: 3.52 [3.37, 3.65]; C: 3.61 [3.48, 3.73])
- σ_VS, l, r [S]: relative weight of catches vs. locations in VS (C: 0.37 [0.22, 0.50])
- α_VS, l, r [S]: social learning weight for combined VS (C: 0.04 [0.03, 0.04]) DDM winning models:
- µ : foraging cost (Alone: 1.4 s^-1; NC VS: 1.2 s^-1; C DB_l DB_r: 2.2 s^-1)
- B : noise amplitude (Alone: 0.15 s^-1; NC VS: 0.47 s^-1; C: 1.8 s^-1)
- y_b : initial patch inference (Alone: 0.42; NC: 0.38; C: 0)
- τ_y : timescale of patch inference (Alone: 5.6 s; NC: 5.1 s; C: 11 s)
- α_VS, l [S] (NC): 0.5 s^-1; η (NC): 0.61
- α_DB, l [S] (C): 0.13 s^-1; η_l (C): 0.13; α_DB, r [S] (C): 17 s^-1
- θ: decision threshold (fixed at -5)

**Update rule (LLM generated):**

```text
Q_i^k(t) = (1−α_P, i, −) × Q_i^k(t−1) + α_P, i, − × R_i^k(t−1) if L_i(t−1) = k & δ_i^k(t−1) < 0; (1−α_P, i, +) × Q_i^k(t−1) + α_P, i, + × R_i^k(t−1) if L_i(t−1) = k & δ_i^k(t−1) ≥ 0; Q_i^k(t−1) otherwise (Eq. 5); δ_i^k(t−1) = R_i^k(t−1) − Q_i^k(t−1) (Eq. 6); π_i^k(t) = softmax(β_Q, i × Q_i^k(t) + β_H, i × H_i^k(t)) (Eq. 7) (Methods 4.3.1.1, 'Asocial reinforcement-learning model'); DDM framework: dx_i(t) = (r_i(t) − ω_i^k(t) μ) dt + √(2B) dW_i(t) (Eq. 18)
```

**Social term (LLM generated):**

```text
Value shaping: Q_i^k(t) = (1−α_VS, l, i) × Q_i^k(t) + α_VS, l, i × C_l, i^k(t−1) (Eq. 10) with C_l^k(t−1) = (n_l^k(t−1) − 1)/(N − 1) the proportion of group members at patch k (Eq. 9); catches: Q_i^k(t) = (1−α_VS, r, i) × Q_i^k(t) + α_VS, r, i × C_r, i^k(t−1) (Eq. 13/14) with C_r^k(t) = n_r^k(t)/n_l^k(t) (Eq. 11); when both are used via VS the coupling terms are first combined C_l, r, i^k(t) = (1−σ_VS, l, r, i) × C_l, i^k(t) + σ_VS, l, r, i × C_r, i^k(t−1) (Eq. 16 form, Methods 4.3.1.1). DDM decision biasing (winning DDM): θ_i^k(t) = θ − α_DB C_i^k(t) (Eq. 22); DDM value shaping: dx_i(t) = (r_i(t) − ω_i^k(t) μ) dt + α_VS, l C_l^k(t) dt + √(2B) dW_i(t) (Eq. 23)
```

**Social parameter(s):** - α_VS, l [S]: social learning weight for integrating others' locations via value shaping (RL) - α_VS, r [S]: social learning weight for integrating others' catches via value shaping (RL) - σ_VS, l, r [S]: relative weight of catches vs. locations in combined social coupling (RL) - α_VS, l [S] (DDM NC): strength of social evidence accumulation from locations - α_DB, l, α_DB, r [S] (DDM C): social decision-biasing weights for locations and catches

**Social parameter, fitted value:** σ_VS, l, r = 0.37 (range 0.22–0.50)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Asocial RL (ARL_H, ±) | RW | 4 | PSIS-LOO (elpd) |
| ARL_H, ±[m] | RW | 4+env | PSIS-LOO |
| ARL_H, ±[m, r] | RW | 4+env | PSIS-LOO |
| DB_l (NC) | social RW | 5 | PSIS-LOO |
| VS_l (NC) | social RW | 5 | PSIS-LOO |
| Flexible VS_l[m, r] (NC) | social RW | 5+env | PSIS-LOO |
| Flexible DB_l[m, r] (NC) | social RW | 5+env | PSIS-LOO |
| VS_l VS_r (C) | social RW | 6 | PSIS-LOO |
| DB_l DB_r (C) | social RW | 6 | PSIS-LOO |
| VS_r (C) | social RW | 5 | PSIS-LOO |
| DB_l (C) | social RW | 5 | PSIS-LOO |
| DB_l VS_r (C) | social RW | 6 | PSIS-LOO |
| DB_r (C) | social RW | 5 | PSIS-LOO |
| VS_l (C) | social RW | 5 | PSIS-LOO |
| VS_l DB_r (C) | social RW | 6 | PSIS-LOO |
| Asocial DDM | DDM | 4 | loss function F |
| VS DDM (NC) | social DDM | 6 | loss F |
| DB DDM (NC) | social DDM | 6 | loss F |
| DB_l DB_r DDM (C) | social DDM | 7 | loss F |
| VS_l DB_r DDM (C) | social DDM | 7 | loss F |
| DB_l VS_r DDM (C) | social DDM | 7 | loss F |
| VS_l VS_r DDM (C) | social DDM | 7 | loss F |
| Bayesian optimal forager | Bayesian | 0 | benchmark |

**Comparison metric:** PSIS-LOO (elpd; for RL models); simulation-based curve-fitting loss function F (for DDM models)

**Fitting method:** RL: individual-level-fit (hierarchical Bayesian via Stan/HMC); DDM: simulate-and-compare (CMA-ES optimization of loss function between simulated and observed accuracy trajectories)

**Fitted data:** choice behavior (RL: second-by-second location choices; DDM: accuracy trajectories over time)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social-information condition (Alone / No-Catches / Catches) crossed with environment (maximum catch probability 0.5/0.7/0.9 and catch ratio 0.5/0.65/0.8/0.95) in an immersive collective foraging task)

**Field of study:** Psychology

**Method:** behavioral (immersive-reality lab experiment)

**Population:** healthy adults

**Sample size:** N=90 (58 female, 31 male, 1 non-binary; M_age=27.01, SD_age=6.84; organized in 18 groups of 5); 294,840 unique data points

**Publication type:** preprint (no journal name, no doi; references cite 2024/2025 works; appears to be an unpublished manuscript/preprint)

**Preregistered:** Not reported

**Role of modeling:** characterization (Social-learning weights applied only in group conditions and were estimated per condition and environment; the winning mechanism carrying social influence depended on condition and framework (RL value shaping won for locations, catches were value-shaped in the Catches condition, whereas in the DDM framework catches were best fit by decision biasing).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Inferences drawn from computational models about the broader underlying theory thereby necessarily depend on the explicit or implicit assumptions encoded in their structure"
- "the timescale and granularity of the model necessarily does not match the timescale and granularity of the data used to evaluate it" (for DDMs)
- equifinality as constraint on inference from aggregated summary statistics
- "several competing processes can be compatible with the same empirical pattern"
- DDMs could not be fitted using likelihood-based inference
- "Future research could use larger behavioral datasets and simulation-based inference with neural networks that can be more sensitive to subtle differences between alternative generative processes

**Future directions (from the paper):**

- Future work could further elucidate how the cognitive processes of foragers scale up to shape collective outcomes and address how the complex interactions between individual and group might differ if considered within different modeling frameworks.
- Future research could use larger behavioral datasets and simulation-based inference with neural networks that can be more sensitive to subtle differences between alternative generative processes and might be better able to distinguish between value shaping and decision biasing in the drift-diffusion framework.
- It is essential to test competing modeling frameworks within the same experimental paradigm and to identify the hidden consequences of their assumptions, rather than only comparing variants of the same model type.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- doi (LOW: no DOI found in manuscript text; likely preprint without assigned DOI)
- publication_type (MEDIUM: inferred as preprint from absence of journal name and DOI)
- wc_rule10 (MEDIUM: no explicit data/code availability statement found)
- model_params for flexible VS RL in NC condition (MEDIUM: environment-specific parameters not individually reported; only noted that α_VS, l[m, r] < 0.02)

---

Study ID `ae00c17dc7e148cca_s1` · [Open this study on the review website](../index.html#paper/marienhagen2025a)
