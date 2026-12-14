# Feng et al. (2020), Study 1 of 2

**Self- and other-regarding reinforcement learning in post-traumatic stress disorder with and without comorbid depression. In S. Feng, Self- and other-regarding reinforcement learning: Disruptions in mental disorders and oxytocin's modulating role in healthy people [Doctoral dissertation, Virginia Polytechnic Institute and State University], Paper II, pp. 74-116**

Feng, S., Christopoulos, G., Julien, J., Chiu, P. H., & King-Casas, B. (2020). Self- and other-regarding reinforcement learning in post-traumatic stress disorder with and without comorbid depression. In S. Feng, Self- and other-regarding reinforcement learning: Disruptions in mental disorders and oxytocin's modulating role in healthy people [Doctoral dissertation, Virginia Polytechnic Institute and State University], Paper II, pp. 74-116.

2020 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](feng2020b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Clinical or lesion, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Post-traumatic stress disorder was associated with slower updating about outcomes affecting another person while self-relevant learning was intact, and comorbid depression pushed self-relevant learning the other way. Learning about others can be impaired independently of learning about oneself, which supports treating other-regarding learning as a separable capacity rather than a byproduct of general motivation.

**Research question (LLM generated):** Whether trauma-related psychopathology selectively affects learning about outcomes for another person rather than for oneself.

**Study focus (LLM generated):** Other-regarding reinforcement learning in PTSD; self- and other-regarding reward learning in combat-exposed veterans with PTSD with and without comorbid depression

**Task description:** Participants chose between two abstract patterns across six conditions with different self-other allocation structures. Each pattern was associated with an 80% probability of a particular monetary allocation for the participant and an anonymous partner (30 trials per condition, 180 total).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own monetary outcomes) and other (anonymous partner's monetary outcomes) |
| Target (learns about) | World (stimulus-reward contingencies for self-other allocations); other (partner's reward contingencies) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_S, α_O, β, η, κ_S, κ_O |
| θ, social parameter | eta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (anonymous partner; passive recipient)

**Agent constellation:** Individual [medium confidence] (Full text of Paper III describes a single experiment (N=29); no distinct second study/sample was located in the corrected full text matching this manifest entry's non-oxytocin task description. The task structure it describes (same six-condition self/anonymous-partner abstract-pattern allocation task, 30 trials/condition) is identical to Paper III's single study, so the same constellation judgment is applied here; flagged because the manifest's task_description for this study_id omits the OT/placebo manipulation, so it may reflect a description carried over from the earlier (incorrect) file mapping and should be reconciled by the verification step.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting which of two abstract patterns carries the 80% probability of the better monetary allocation for oneself and/or for the anonymous partner in the current condition.
- Evaluation: Updating separate self-regarding and other-regarding expected values of each abstract pattern from trial-by-trial prediction errors, with a context-dependent model that also weights the other's outcome by the participant's cooperativeness or competitiveness.
- Action / policy: Choosing between the two abstract patterns on each of 30 trials per condition (180 trials total).

**Partner type:** human (An anonymous other person whose payoff depended on a random subset of trial outcomes. Participants were told they would never meet or know the other's identity and that the other would not perform any task affecting the participant's payoff. The text does not state whether a specific real partner was assigned, so the partner is human by framing and by payment but is entirely passive and never observed.)

**Setting:** lab

**Stimuli:** Abstract patterns, monetary point outcomes for self and other

**Keywords:** oxytocin, self-regarding learning, other-regarding learning, social value orientation, reinforcement learning, prediction error

### Main results and effect sizes

- PTSD was associated with decreased other-regarding learning rates (mu_slope1 = -2.56, 95% HDI: [-4.01, -1.31], P < 0.001)
- Comorbid depression was associated with increased self-regarding learning rates (mu_slope2 = 0.81, HDI: [0.29, 1.34], P = 0.001)
- Other-regarding surprise signals in right IPL were higher in depressed PTSD than controls (F(2,48) = 3.98, P = 0.025; DP > HC: t = -2.60, P = 0.012)
- IPL surprise signals negatively correlated with other-regarding learning rate (r = -0.30, P = 0.026) and positively with avoidance & numbing (r = 0.30, P = 0.025)
- No group differences in self-PE signals in ventral striatum (F(2,48) = 0.32, P = 0.73) or other-PE signals in ACC (F(2,48) = 0.07, P = 0.93)

**Effect sizes:**

- PTSD effect on other-regarding LR: mu_slope = -2.56, 95% HDI [-4.01, -1.31]
- Depression effect on self-regarding LR: mu_slope = 0.81, HDI [0.29, 1.34]
- IPL surprise group difference: F(2,48) = 3.98
- IPL surprise ~ other-LR: r = -0.30
- IPL surprise ~ avoidance & numbing: r = 0.30

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary points for self) [non-social] |
| Target type | world (stimulus-reward contingencies for self) [non-social] |
| Target content | stimulus (abstract pattern values for self) [non-social] |

## Algorithmic level

**Winning model:** Double angle distance model (6 params: alpha_S, alpha_O, beta, eta, kappa_S, kappa_O) - EV_S, t = EV_S, t-1 + alpha_S * ((1 + kappa_S * A_t-1) * V_S, t-1 - EV_S, t-1) - EV_O, t = EV_O, t-1 + alpha_O * ((eta + kappa_O * A_t-1) * V_O, t-1 - EV_O, t-1) - EV_t = EV_S, t + EV_O, t - Softmax: P_a, t = exp(beta * EV_a, t) / [exp(beta * EV_a, t) + exp(beta * EV_b, t)]

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (self- and other-regarding)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_S: self-regarding learning rate [0-1]; depression effect: increased (mu_slope2 = 0.81)
- alpha_O: other-regarding learning rate [0-1] [S]; PTSD effect: decreased (mu_slope1 = -2.56)
- beta: inverse temperature [>=0]; choice consistency
- eta: preferred allocation [-1 to 1] [S]; social preference parameter reflecting cooperativeness/competitiveness
- kappa_S: angle distance weight for self [-1 to 1]; modulates self-outcome transformation
- kappa_O: angle distance weight for other [-1 to 1] [S]; modulates other-outcome transformation

**Update rule (LLM generated):**

$$
EV_{S,t} = EV_{S,t-1} + \alpha _S * ((1 + \kappa _S * A_{t-1}) * V_{S,t-1} - EV_{S,t-1}); EV_{O,t} = EV_{O,t-1} + \alpha _O * ((\eta  + \kappa _O * A_{t-1}) * V_{O,t-1} - EV_{O,t-1}); EV_t = EV_{S,t} + EV_{O,t}
$$

**Social term (LLM generated):**

$$
EV_{O,t} = EV_{O,t-1} + \alpha _O * ((\eta  + \kappa _O * A_{t-1}) * V_{O,t-1} - EV_{O,t-1})
$$

**Social parameter(s):** eta (preferred allocation) — represents the individual's social preference/cooperativeness, transforming other's outcomes into subjective value. kappa_O (angle distance weight for other) — modulates how the discrepancy between preferred and actual allocations influences other-regarding learning. alpha_O (other-regarding learning rate) — rate of learning from other's outcomes.

**Social parameter, fitted value:** eta = -2.56

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic RL model (self-outcomes only) | Rescorla-Wagner | 2 | iBIC=12070.1, LOOIC=12167.4, WAIC=12166.3 |
| Gamma model | Rescorla-Wagner with social preference | 4 | iBIC=11208.3, LOOIC=11354.8, WAIC=11352.1 |
| Angle distance model | Rescorla-Wagner with angle distance | 5 | iBIC=10713.5, LOOIC=10965.8, WAIC=10970.6 |
| Double angle distance model | Rescorla-Wagner with double angle distance | 6 | iBIC=10693.2, LOOIC=10844.4, WAIC=10839.9 |
| Fehr-Schmidt model | Inequality aversion RL | 3 | iBIC=11091.5, LOOIC=11277.1, WAIC=11272.6 |
| Van Lange model | Social utility RL | 4 | iBIC=11007.4, LOOIC=11167.8, WAIC=11161.8 |

**Comparison metric:** iBIC (integrated Bayesian information criterion), LOOIC (leave-one-out cross-validation information criterion), WAIC (widely applicable information criterion)

**Fitting method:** individual-level-fit (hierarchical Bayesian estimation using Stan; individual parameters extracted from hierarchical model)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — trial-by-trial PE values from winning model entered as parametric modulators in GLMs

**Analysis type:** both (whole-brain for surprise signals + ROI for self-PE in VS, other-PE in ACC, surprise in IPL)

**Contrasts:**

- Self-PE parametric modulator at outcome event (VS ROI)
- Other-PE parametric modulator at outcome event (ACC ROI)
- Other-regarding surprise (unsigned other-PE) parametric modulator at outcome event (whole-brain + IPL ROI)
- Group differences: DP > NP > HC in right IPL surprise signals (F(2,48) = 3.98, P = 0.025)

**Key regions:** VS, striatum, ACC, MFG, parietal, SMA

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R Inferior parietal lobule (peak) | 48 | -51 | 48 |
| R Middle frontal gyrus | 45 | 39 | 27 |
| R/L Supplementary motor area | 6 | 21 | 45 |
| L Inferior parietal lobule | -42 | -45 | 42 |
| ACC ROI (a priori, from Lockwood et al., 2015 & Apps et al., 2015) | 5 | 31 | 12 |

## Study methodology, limitations and future directions

**Field of study:** Psychology, Neuroscience

**Method:** fMRI

**Population:** mixed (18–65)

**Sample size:** N=74 behavioral (15 HC, 29 NP nondepressed PTSD, 30 DP depressed PTSD); N=60 imaging (after motion exclusions); N=55 in group comparisons controlling for combat exposure (12 HC, 19 NP, 24 DP). Combat-exposed US military veterans; predominantly male (7 females total); ages 18-65, mean ~34.

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Since it is correlational rather than causal, we cannot exclude the possibility that the impaired social learning predisposes to PTSD initiation"
- "our participants did not include a depression only group, preventing us from testing PTSD and depression as two separate factors"
- "our participants were predominantly males and all were veterans
- therefore, our findings are yet to be replicated in females or other populations in future research

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- doi: LOW — not available for unpublished dissertation
- effect_size: MEDIUM — Bayesian HDIs reported rather than traditional effect sizes; correlation coefficients reported
- model_params mean fitted values: MEDIUM — group-level means shown in figures but exact fitted values per parameter not tabulated in accessible text
- preregistered: MEDIUM — not mentioned, assumed not preregistered

---

Study ID `a0f14a5ff011d1dc8_s2` · [Open this study on the review website](../index.html#paper/feng2020a)
