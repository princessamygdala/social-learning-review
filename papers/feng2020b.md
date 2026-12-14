# Feng et al. (2020), Study 2 of 2

**The effects of oxytocin on self- and other-regarding reinforcement learning. In S. Feng, Self- and other-regarding reinforcement learning: Disruptions in mental disorders and oxytocin's modulating role in healthy people [Doctoral dissertation, Virginia Polytechnic Institute and State University], Paper III, pp. 117-152**

Feng, S., Christopoulos, G., Chiu, P. H., & King-Casas, B. (2020). The effects of oxytocin on self- and other-regarding reinforcement learning. In S. Feng, Self- and other-regarding reinforcement learning: Disruptions in mental disorders and oxytocin's modulating role in healthy people [Doctoral dissertation, Virginia Polytechnic Institute and State University], Paper III, pp. 117-152.

2020 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](feng2020a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Pharmacology, Neuroscience, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Oxytocin slowed updating about the other person's outcomes and reduced the accompanying cingulate prediction error signal, leaving self-relevant learning unchanged. This runs against a simple prosocial account of the hormone and fits the view that its effects depend on context and on a person's existing social orientation.

**Research question (LLM generated):** Whether oxytocin changes how healthy men learn about outcomes that affect another person.

**Study focus (LLM generated):** Effects of oxytocin on self- and other-regarding reinforcement learning in healthy males

**Task description:** In a double-blind, placebo-controlled, within-participant design, healthy males chose between two abstract patterns across six conditions with different self-other allocation structures after intranasal oxytocin or placebo. Each pattern was associated with an 80% probability of a particular monetary allocation for the participant and an anonymous partner (30 trials per condition).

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

**Agent constellation:** Individual [medium confidence] (Same rationale as study s1: Paper III's oxytocin/placebo self-other allocation task involves a passive, non-responding anonymous partner with no live exchange, closest fit is Dyadic-observation despite the reversed direction (participant allocates to partner rather than observing partner's actions).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Motivation and social value orientation; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting which of two abstract patterns carries the 80% probability of the better allocation for oneself and/or the anonymous partner in the current condition.
- Evaluation: Updating separate self- and other-regarding expected values from prediction errors; other-regarding learning rates decreased under oxytocin relative to placebo while self-regarding learning rates did not change significantly.
- Action / policy: Choosing between the two abstract patterns on each of 30 trials per condition.

**Partner type:** human (The same anonymous, never-met, passive other whose payoff depended on a random subset of trial outcomes; the other performed no task affecting the participant.)

**Setting:** lab

**Stimuli:** Abstract patterns, monetary point outcomes for self and other

**Keywords:** oxytocin, self-regarding learning, other-regarding learning, social value orientation, reinforcement learning, prediction error

### Main results and effect sizes

- OT decreased other-regarding learning rates (mu_slope = -0.93, 95% HDI: [-1.98, -0.04], P = 0.020)
- No significant OT effect on self-regarding learning rates or other parameters
- Cooperative participants showed decreased SVO-congruent choices after OT in condition 3 (F(1,17) = 4.84, P = 0.042)
- Preferred allocations (eta) correlated with SVO (r = 0.48, P = 0.009)
- Positive-eta group showed decreased preferred allocations after OT (t(16) = -2.68, P = 0.017)
- Other-PE signals in ACC decreased after OT (t(24) = -2.19, P = 0.039)
- Self-PE signals in VS not different between drug conditions (t(24) = -0.04, P = 0.80)

**Effect sizes:**

- OT effect on other-regarding LR: mu_slope = -0.93, 95% HDI [-1.98, -0.04]
- SVO ~ eta correlation: r = 0.48
- SVO-congruent choices drug effect: F(1,17) = 4.84
- Positive eta group, OT on eta: t(16) = -2.68
- ACC other-PE, OT vs PL: t(24) = -2.19
- OT effect on other-LR in positive eta group: t(16) = -4.75
- OT effect on other-LR in negative eta group: t(11) = -5.65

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

- alpha_S: self-regarding learning rate [0-1]; no OT effect
- alpha_O: other-regarding learning rate [0-1] [S]; OT effect: decreased (mu_slope = -0.93)
- beta: inverse temperature [>=0]; choice consistency; no OT effect
- eta: preferred allocation [-1 to 1] [S]; social preference; OT decreased in cooperative participants
- kappa_S: angle distance weight for self [-1 to 1]; no OT effect
- kappa_O: angle distance weight for other [-1 to 1] [S]; no OT effect

**Update rule (LLM generated):**

$$
EV_{S,t} = EV_{S,t-1} + \alpha _S * ((1 + \kappa _S * A_{t-1}) * V_{S,t-1} - EV_{S,t-1}); EV_{O,t} = EV_{O,t-1} + \alpha _O * ((\eta  + \kappa _O * A_{t-1}) * V_{O,t-1} - EV_{O,t-1}); EV_t = EV_{S,t} + EV_{O,t}
$$

**Social term (LLM generated):**

$$
EV_{O,t} = EV_{O,t-1} + \alpha _O * ((\eta  + \kappa _O * A_{t-1}) * V_{O,t-1} - EV_{O,t-1})
$$

**Social parameter(s):** eta (preferred allocation) — represents the individual's social preference/cooperativeness. kappa_O (angle distance weight for other) — modulates how discrepancy between preferred and actual allocations influences other-regarding learning. alpha_O (other-regarding learning rate) — rate of learning from other's outcomes.

**Social parameter, fitted value:** eta = -0.93

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic RL model (self-outcomes only) | Rescorla-Wagner | 2 | iBIC=8897.5, LOOIC=8975.4, WAIC=8974.1 |
| Gamma model | Rescorla-Wagner with social preference | 4 | iBIC=8106.3, LOOIC=8216.1, WAIC=8213.3 |
| Angle distance model | Rescorla-Wagner with angle distance | 5 | iBIC=7724.2, LOOIC=7886.9, WAIC=7879.6 |
| Double angle distance model | Rescorla-Wagner with double angle distance | 6 | iBIC=7715.9, LOOIC=7876.9, WAIC=7868.9 |
| Fehr-Schmidt model | Inequality aversion RL | 3 | iBIC=7901.6, LOOIC=8053.7, WAIC=8047.6 |
| Van Lange model | Social utility RL | 4 | iBIC=7856.2, LOOIC=8002.5, WAIC=7993.5 |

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

**Analysis type:** ROI

**Contrasts:**

- Self-PE parametric modulator at outcome event (VS ROI): no OT effect (t(24) = -0.04, P = 0.80)
- Other-PE parametric modulator at outcome event (ACC ROI): OT decreased other-PE signals (t(24) = -2.19, P = 0.039)

**Key regions:** VS, striatum, ACC

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| ACC ROI (a priori, from Lockwood et al., 2015 & Apps et al., 2015) | 5 | 31 | 12 |

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Neuroscience, Psychology

**Method:** fMRI

**Population:** healthy adults (18–45)

**Sample size:** N=29 behavioral (healthy males; age range 18-45, mean = 26.72 +/- 7.27); N=25 imaging (after exclusions for head motion and outlier). Within-participant design (each participant completed both OT and PL conditions).

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- the variations of the four outcomes were relatively small and could not cover all angles in a Cartesian coordinate system"
- "the social partner in the task was an anonymous person. Whether social familiarity would modulate OT's effects was not specifically examined"
- "we only recruited males
- therefore, the effects of OT on learning for others in females are yet to be explored in future research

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
- effect_size: MEDIUM — Bayesian HDIs reported rather than traditional effect sizes
- model_params mean fitted values: MEDIUM — group-level means shown in figures but not tabulated
- preregistered: MEDIUM — not mentioned

---

Study ID `a0f14a5ff011d1dc8_s3` · [Open this study on the review website](../index.html#paper/feng2020b)
