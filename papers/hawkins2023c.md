# Hawkins et al. (2023)

**Flexible social inference facilitates targeted social learning when rewards are not observable**

Hawkins, R. D., Berdahl, A. M., Pentland, A., Tenenbaum, J. B., Goodman, N. D., & Krafft, P. M. (2023). Flexible social inference facilitates targeted social learning when rewards are not observable. *Nature Human Behaviour*, *7*(10), 1767–1776. https://doi.org/10.1038/s41562-023-01682-x

2023 · peer-reviewed journal · [DOI: 10.1038/s41562-023-01682-x](https://doi.org/10.1038/s41562-023-01682-x) · [code/repository](https://github.com/hawkrobe/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Groups outperform individuals even when nobody can observe anyone else's payoff, because observers read behavior as evidence about hidden reward. Social learning does not require access to others' outcomes, only a working model of how others act when they are being rewarded.

**Research question (LLM generated):** Whether people foraging together can infer that others have found something from movement alone, and whether that inference explains why larger groups do better.

**Study focus (LLM generated):** Targeted social learning / collective sensing when others' rewards are unobservable; group-size benefits from inferred exploitation

**Task description:** Participants controlled avatars in a shared 2D web arena containing a hidden, slowly drifting circular high-scoring region, clicking a destination to move and receiving private binary feedback (a halo visible only to themselves) about whether they were currently scoring. They could see other players' avatars and trajectories but never their scores, and played one continuous 5-minute session in a group of size 1 to 6, paid in proportion to points earned.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (group members); observable movement trajectories (stopping/slowing/spinning as cues to hidden reward) |
| Target (learns about) | world; spatial location of hidden high-scoring region |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | ε (noise: probability of failing to exploit when rewarded) |
| θ, social parameter | ε |
| Y, fit to | choice behavior (movement trajectories, group-level average scores) |

## Computational level

**Players:** Multi-agent (groups of 1–6 human participants in Exp 1 & 3; single agent with 4 artificial bots in Exp 2), symmetric (Exp 1 & 3) / asymmetric with bots (Exp 2).

**Agent constellation:** Group [medium confidence] (Manifest combines 3 experiments under one study_id. Exp 1 & 3 involve groups of 1-6 participants moving simultaneously in a shared virtual environment, observing each other's trajectories live (no explicit graph/network structure, not a fixed sequential chain) - fits Group. Exp 2 uses a single participant with 4 fixed artificial bots (more dyadic/multi-target asymmetric) which is a partial mismatch; Group was chosen as the closest single label capturing the dominant multi-agent simultaneous-exposure structure across the combined study.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Social exchange; Copy strategies; Individual versus social learning trade-off; Belief and knowledge inference; Collective foraging and resource sharing; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting how another player would move if they were currently earning reward (slowing or stopping) versus not, the forward generative model that the social inference account inverts.
- Inference: Inferring from another player's visible movement trajectory whether they are currently inside the hidden high-scoring region, i.e. which players know where reward is.
- Action / policy: Choosing at each moment among exploring independently, exploiting a known high-scoring location, and moving toward another player judged to be exploiting.

**Partner type:** human (Other live Amazon Mechanical Turk participants moving avatars in the same arena in real time, in groups of 1 to 6.)

**Setting:** online

**Stimuli:** Virtual spatial environment (480 × 285 pixels), avatar triangles, hidden binary or gradient score field, movement trajectory cues (stopping/slowing/spinning).

### Main results and effect sizes

- Experiment 1 (N = 682 participants in 294 complete games, groups of one to six) put people in a shared virtual environment where each could see others' locations and headings in real time but never their scores, so any social learning had to run through inferences about behavior rather than observed reward
- Performance rose with group size in the second half of the session (t(6.6) = 2.9, P = 0.024, b = 0.87, 95% CI [0.26, 1.44]), from a mean score of 0.17 (95% CI [0.15, 0.18]) for solo players to 0.23 (95% CI [0.20, 0.25]) for groups of six, alongside a large main effect of practice (t(205.7) = 9.5, b = 4.3) and an interaction indicating the two halves differed less across group sizes (t(198.6) = 2.1, P = 0.039)
- The size of the gain is what discriminates the models: an asocial agent predicts no improvement at all (m = 0.15) and both heuristic strategies, naive-copy and move-to-center, plateau below m = 0.2 for groups up to six even at their best-fitting parameter values, a ceiling exceeded only in much larger groups of 16 to 32, whereas the social inference model already exceeds 0.2 at group size three
- The model's core assumption was validated directly: participants moved roughly half as fast when reward was present as when it was absent (2.6 versus 5.1 pixels per tick; t(1360) = 38.9, difference 2.5, 95% CI [2.37, 2.62]), so slowing is a genuine outward signature of exploiting
- Fitting the social inference model to human data required substantial noise (epsilon = 0.15) and the optimally executed model outperforms human participants, reflecting limitations in attention and motor control that the idealized agents do not face

**Effect sizes:**

- t(6.6) = 2.9, P = 0.024, b = 0.87, 95% CI [0.26, 1.44]; t(205.7) = 9.5, b = 4.3; t(198.6) = 2.1, P = 0.039; m = 0.15; 2.6 versus 5.1 pixels per tick; t(1360) = 38.9, difference 2.5, 95% CI [2.37, 2.62]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members / artificial agents) [social] |
| Source content | action/policy (movement trajectories — stopping, slowing, spinning behavior) [social] |
| Target type | world (spatial location of hidden reward region) [non-social] |
| Target content | state (world state; location of high-scoring region) [non-social] |

## Algorithmic level

**Winning model:** Bayesian social inference model: inverts a generative model of others' behavior to infer P(reward | trajectory state), i.e. that a stopped agent is exploiting, and copies selectively; compared by simulation at best-fitting parameter values against an asocial model, a move-to-center heuristic (theta_hat = 0.3) and a naive-copy heuristic (theta_hat = 0.1). Only the social inference model reproduced the observed magnitude of the group-size effect.

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Social inference / belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ε (epsilon): noise parameter reflecting probability of failing to exploit when receiving reward. Best quantitative fit at ε = 0.15. [S] — governs social inference reliability.
- θ_exp (independent explore probability): free parameter for heuristic models governing frequency of independent exploration vs social heuristic. Best-fitting: θ̂_exp = 0.3 (move-to-center), θ̂_exp = 0.1 (naive-copy).

**Update rule (LLM generated):**

```text
P(s|o) = P(o|s) P(s) / P(o) (Bayes' rule for the posterior over hidden states s given observations o; Introduction, 'Social inference', p. 1768); an agent's belief about another agent i's private reward from its public trajectory, P(r_i^t | τ_i^{0:t}), integrates the prior P(r_i^t) with the likelihood P(τ_i^t | r_i^t) (p. 1769)
```

**Social term (LLM generated):**

```text
P(τ_i^t = exploit | τ_i^{0:t−1}, r_i^t = 1) = P(τ_i^t = exploit | r_i^t = 1) = 1 − ε ≫ P(τ_i^t = exploit | r_i^t = 0) ≈ 0; applying Bayes' rule, the observer's posterior that the exploiting agent is receiving reward is P(r_i^t = 1 | τ_i^t = exploit) ≈ 1 − ε (Introduction, 'Task formulation', p. 1769)
```

**Social parameter(s):** ε (epsilon) — noise parameter reflecting how reliably agents' exploiting behavior signals underlying reward, which determines the quality of social inference about others' hidden success.

**Social parameter, fitted value:** ε = 0.15

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Social inference model | Bayesian belief updating | 1 | qualitative simulation comparison |
| Asocial model | random exploration | 1 | qualitative simulation comparison |
| Move-to-center heuristic | heuristic | 1 | qualitative simulation comparison |
| Naive-copy heuristic | heuristic | 1 | qualitative simulation comparison |

**Comparison metric:** Qualitative comparison of simulated group performance curves against empirical data (no formal BIC/AIC — models compared by whether simulated performance at best-fitting parameter values could account for magnitude of empirical group size effect).

**Fitting method:** simulate-and-compare

**Fitted data:** choice behavior (movement trajectories, group-level average scores)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (group size (Exp1), scripted artificial bots plus local vs distant score-field interventions (Exp2), environmental noise level (Exp3))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 682 analyzed in 294 complete games (group sizes 1-6), from 781 recruited on Amazon Mechanical Turk (US); exclusions for failing instructions, disconnection, inactivity and ping latency >125 ms

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Models were compared to characterize behavior; only the social-inference (Bayesian) model reproduced the empirical group-size performance gains that heuristic models could not, but no fitted parameter was tied to a condition as an outcome measure.)

**Code / repository:** [https://github.com/hawkrobe/](https://github.com/hawkrobe/)

**Limitations (from the paper):**

- Our initial power analysis did not take into account the stronger three-way interaction needed to test the difference between these interactions
- hence, better estimating the baseline variability of clicks in non-social environments is likely to be a fruitful target for future work using a more highly powered sample"
- "Extending our model to a more granular level of analysis, including human attention patterns, is an exciting direction for future work"
- the interaction between noise condition and group size in Exp 3 was weak and authors caution about over-interpreting it given imbalances in sample sizes across noise conditions.

**Future directions (from the paper):**

- Extending our model to a more granular level of analysis, including human attention patterns, is an exciting direction for future work.
- better estimating the baseline variability of clicks in non-social environments is likely to be a fruitful target for future work using a more highly powered sample.
- Due to relatively low power to detect the interaction at the group-level unit of analysis... we are cautious about over-interpreting this effect but believe it merits further investigation in future work.
- These results clarify the interaction between human social-learning strategies and environmental conditions, and raise interesting questions about the robustness of social-inference-based copying.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric: MEDIUM confidence — no formal statistical metric used; comparison is qualitative (simulated vs empirical performance curves)
- winning_model parameters: MEDIUM confidence — ε = 0.15 mentioned as giving reasonable fit but no formal fitting procedure described
- wc_guidelines rule 4 (fit parameters): MEDIUM — parameters identified via grid search over simulations, not formal fitting to individual data
- preregistered: LOW — not mentioned anywhere in paper or supplement

---

Study ID `ae1b28d9682e98d8a_s1` · [Open this study on the review website](../index.html#paper/hawkins2023c)
