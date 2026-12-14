# Navidi et al. (2023)

**Prosocial learning: Model-based or model-free?**

Navidi, P., Saeedpour, S., Ershadmanesh, S., Miandari Hossein, M., & Bahrami, B. (2023). Prosocial learning: Model-based or model-free? *PLoS ONE*, *18*(6), e0287563. https://doi.org/10.1371/journal.pone.0287563

2023 · peer-reviewed journal · [DOI: 10.1371/journal.pone.0287563](https://doi.org/10.1371/journal.pone.0287563)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Deciding on behalf of an observer did not shift the balance between model-based and model-free control; participants were predominantly goal-directed in both cases. This is a null result, and it suggests that who benefits from learning does not by itself determine which learning system is engaged.

**Research question (LLM generated):** Whether people rely on goal-directed rather than habitual learning strategies differently when the outcomes benefit another person.

**Study focus (LLM generated):** Prosocial learning — whether model-based vs. model-free reinforcement learning strategies differ when learning on behalf of self vs. another person.

**Task description:** In a two-step reinforcement learning task (Kool et al., 2016), participants chose between spaceships that deterministically traveled to one of two planets, with slowly drifting reward outcomes (Gaussian random walk, range -4 to +5). Participants completed the task in separate blocks for themselves and for a physically present observer/confederate who evaluated their performance.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; reward outcome on chosen spaceship/planet option (non-social) |
| Target (learns about) | World; reward structure of environment (which spaceship leads to higher payoff). Beneficiary (self vs. other) is manipulated but the learned content is the same environment structure. |
| f, model | hybrid model-based and model-free |
| θ, parameters | w, β, π, ρ named; further parameters (learning rate, eligibility trace of the Kool et al. 2016 model) implied but not enumerated |
| θ, social parameter | w |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (unfamiliar observer/confederate present and evaluating)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Modulators and contexts of learning; Prosocial and altruistic learning; Strategy arbitration and selection; Social presence and audience

**Agent goal:**

- Prediction: Predicting the drifting reward available at each planet given the chosen spaceship.
- Action / policy: Choosing between spaceships on each trial for self or for the observing partner.
- Simulation / planning: Planning first-stage spaceship choices using the deterministic spaceship-to-planet transition structure, i.e. the model-based component whose weight w is the study's key parameter.

**Partner type:** human (Participants were recruited in pairs; one member played while the real other member sat in the room as observer, filled in a paper evaluation of the player's performance, and received a variable payment tied to the 'other' blocks.)

**Setting:** lab

**Stimuli:** Abstract spaceships, colored planets, integer reward feedback (-4 to +5)

### Main results and effect sizes

- Main Results:
- Significant main effect of outcome valence on stay probability (F(1,35) = 246.45, p < .001)
- Significant interaction of outcome valence × stimulus type (F(1,35) = 6.80, p = .013)
- MB control dominant in both self (mean MB index = 0.360) and other (mean = 0.364) conditions; no significant difference (t = -0.09, df = 35, p = .93, CI = [-0.09, 0.08])
- Slight MF difference between self and other (t = -2.61, df = 35, p = .01, CI = [-0.10, -0.01]) but MF was the less dominant strategy
- MB strategy positively correlated with accuracy (r = 0.63, p = .001, 95% CI = [0.46, 0.75])
- MF strategy negatively correlated with accuracy (r = -0.29, p = .013, 95% CI = [-0.49, -0.06])
- Weighting parameter (w) positively correlated with corrected reward rate: self (r = 0.66, p = .001, 95% CI = [0.43, 0.81]); other (r = 0.38, p = .02, 95% CI = [0.06, 0.63])
- No significant difference in w parameter between self and other conditions (t = -1.39, df = 35, p = .17, CI = [-0.18, 0.03])
- MB control more strongly affected performance in self than other conditions (F(3,68) = 14.49, p = .0001)
- No significant correlation between BFNE-II social anxiety scores and MB control or w parameter in either condition
- No significant difference in accuracy, response time, or relative performance between self and other conditions

**Effect sizes:**

- Main Results:
- Significant main effect of outcome valence on stay probability (F(1,35) = 246.45, p < .001)
- Significant interaction of outcome valence × stimulus type (F(1,35) = 6.80, p = .013)
- MB control dominant in both self (mean MB index = 0.360) and other (mean = 0.364) conditions; no significant difference (t = -0.09, df = 35, p = .93, CI = [-0.09, 0.08])
- Slight MF difference between self and other (t = -2.61, df = 35, p = .01, CI = [-0.10, -0.01]) but MF was the less dominant strategy
- MB strategy positively correlated with accuracy (r = 0.63, p = .001, 95% CI = [0.46, 0.75])
- MF strategy negatively correlated with accuracy (r = -0.29, p = .013, 95% CI = [-0.49, -0.06])
- Weighting parameter (w) positively correlated with corrected reward rate: self (r = 0.66, p = .001, 95% CI = [0.43, 0.81]); other (r = 0.38, p = .02, 95% CI = [0.06, 0.63])
- No significant difference in w parameter between self and other conditions (t = -1.39, df = 35, p = .17, CI = [-0.18, 0.03])
- MB control more strongly affected performance in self than other conditions (F(3,68) = 14.49, p = .0001)
- No significant correlation between BFNE-II social anxiety scores and MB control or w parameter in either condition
- No significant difference in accuracy, response time, or relative performance between self and other conditions

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/loss from chosen option) [non-social] |
| Target type | world (reward structure of environment — which spaceship/planet yields higher payoff) [non-social] |
| Target content | not coded |

## Algorithmic level

**Winning model:** Hybrid MB/MF RL with weighting parameter w (SARSA(λ) for MF + Bellman equation for MB; softmax decision rule; parameters: β, w, π, ρ)

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Hybrid MB/MF

**Class:** Prediction error learning (hybrid MB/MF control)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- β (inverse temperature): controls randomness of choice. Prior: Gamma(4.82, 0.88). No mean fitted value reported.
- w (weighting parameter): relative contribution of MB vs MF control (w = 1 pure MB, w = 0 pure MF). No explicit mean reported but see Fig 4B — appears ~0.6-0.7 range across conditions. [Confidence: LOW — exact fitted mean not stated in text]
- π (choice stickiness): tendency to repeat (π > 0) or switch (π < 0) previous choice. Prior: N(0.15, 1.42). No mean fitted value reported.
- ρ (response stickiness): tendency to repeat (ρ > 0) or change (ρ < 0) previous key press. Prior: N(0.15, 1.42). No mean fitted value reported.

**Social parameter(s):** w (weighting parameter) — tested for self-other differences as key social comparison parameter. Not inherently a social parameter but used to test whether social context (beneficiary) modulates the MB/MF balance.

**Social parameter, fitted value:** w = 1

### Model comparison

- Only one model tested — the hybrid MB/MF model from Kool et al. (2016). No formal model comparison reported.
- [{"name": "Hybrid MB/MF (Kool et al. 2016)", "family": "Hybrid MB/MF RL", "n_params": 4, "metric": "MAP with empirical priors"}]

**Comparison metric:** N/A — no formal model comparison; single model fitted using MAP estimation with empirical priors.

**Fitting method:** individual-level-fit (MAP estimation with empirical priors, fitted to each participant's data separately)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 76 recruited (38 pairs); N = 36 analyzed (18 female; age: 24.39 ± 2.61); 2 excluded for missing trials/not understanding task. Note: only 1 member of each pair was the "player" — the other was the observer.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The presence of the partner might counteract and cancel the effect of making decisions for others
- participants were only informed about the beneficiary at the beginning of each block (not trial-by-trial), which may have imposed additional cognitive load
- the block design of the repetition of instructions could have imposed additional cognitive load
- the manipulation of effort may not have been adequately effective
- the player and observer were seated next to each other which could have manipulated perceived similarity, vicarious anxiety, and empathy factors
- participants did not know each other (unlike previous studies showing self-other differences with familiar pairs).

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (mean fitted values): LOW — exact mean fitted values for β, w, π, ρ not stated in text; only w is shown in Fig 4B without explicit numeric means
- social_param: MEDIUM — w is not inherently social but is the key comparison parameter
- all_models_tested: HIGH — paper explicitly only fits one model

## Task figure

![Task figure](../task_figures/af0d22b397299194d.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `af0d22b397299194d_s1` · [Open this study on the review website](../index.html#paper/navidi2023a)
