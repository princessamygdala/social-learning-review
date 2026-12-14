# Lindström et al. (2018), Study 2 of 4

**Incidental ostracism emerges from simple learning mechanisms**

Lindström, B., & Tobler, P. N. (2018). Incidental ostracism emerges from simple learning mechanisms. *Nature Human Behaviour*, *2*(6), 405–414. https://doi.org/10.1038/s41562-018-0355-y

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0355-y](https://doi.org/10.1038/s41562-018-0355-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](lindstrom2018b.md) · Study 2 · [Study 3](lindstrom2018d.md) · [Study 4](lindstrom2018e.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In a pure coordination setting where free-riding was impossible, the same concentration of interactions on a few group members appeared, matching predictions generated from the learning model fitted to the earlier experiment. This removes the account that exclusion is a response to being taken advantage of and supports its origin in the dynamics of value-based partner choice itself.

**Research question (LLM generated):** Whether exclusion still arises when the game offers no way to exploit anyone.

**Study focus (LLM generated):** Incidental ostracism without the possibility of free-riding: partner-choice exclusion in a pure coordination game

**Task description:** Anonymous groups of six played 35 periods of a two-action coordination game with free partner choice (matching actions paid 3 to both players, mismatching paid 0), so that exploitation and free-riding were impossible. Neither the degree nor the distribution of objective ostracism differed from the Prisoner's Dilemma experiment, and ostracism was again path dependent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own payoff outcomes from social interactions (monetary rewards from PD/coordination game). Source: self. |
| Target (learns about) | Other (specific partners); expected value of interacting with each partner, driving partner selection. Target: other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, C (all fixed at Experiment 1 median estimates; none fitted here) |
| θ, social parameter | ω |
| Y, fit to | choice behavior (partner selection choices, trial-by-trial) |

## Computational level

**Players:** Multi-agent (6-person groups), asymmetric roles (initiator/responder per period); dynamic partner selection.

**Agent constellation:** Network

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Groups, identity and social structure; Partner choice; Cooperation, collaboration and coordination; Social exclusion and isolation; Social networks

**Agent goal:**

- Prediction: Predicting the payoff of interacting with each specific group member, updated by payoff prediction errors after each coordination attempt.
- Evaluation: Valuing each of the five other players as a coordination partner, the quantity that drives partner choice and hence the distribution of popularity.
- Action / policy: Selecting one partner per period and choosing action A or B as initiator and as responder.

**Partner type:** human (Real anonymous co-participants in groups of six; no deception.)

**Setting:** lab

**Stimuli:** Abstract numbered player identifiers (Player 1–6), binary action choices (A/B), monetary payoff matrix outcomes.

### Main results and effect sizes

- Experiment 2 (n = 90) replaced the Prisoner's Dilemma with a pure coordination game (choosing sides), in which there is no tension between cooperation and selfishness and therefore no free-riding to punish, so the instrumental account makes no prediction at all while the emergence account predicts ostracism should arise exactly as before
- Ostracism was just as prevalent without the possibility of free-riding: neither the Gini coefficient (about .37; 95% CI for the difference from Experiment 1 [-0.02, .11]) nor the distribution of objective ostracism differed from Experiment 1 (K-S D = .06, p = .91)
- Objective ostracism again predicted subjective ostracism, controlling for total payoff (beta = 0.28, SE = 0.12, t = 2.3, p = .02; beta = 0.32, SE = 0.11, t = 2.86, p = .005 after removing one participant with a standardized residual above 2.5 SD)
- Ostracism was path dependent here too, with objective ostracism in the first five periods strongly predicting it in the final five (beta = 2.82, SE = 0.45, t = 6.63), controlling for coordination failures as both initiator and responder (smallest p = .18)
- The pattern held among participants who never failed to coordinate, whether as responder (N = 46; beta = 2.57, SE = 0.57, t = 4.5) or as initiator (N = 15; beta = 1.39, SE = 0.42, t = 3.29, p = 0.004)
- The emergence model calibrated on Experiment 1's Prisoner's Dilemma parameters generated out-of-sample predictions matching Experiment 2's coordination data well, a demanding test given the different paradigms, and one the instrumental model cannot be given because it makes no predictions where free-riding is impossible

**Effect sizes:**

- K-S D = .06, p = .91; beta = 0.28, SE = 0.12, t = 2.3, p = .02; beta = 0.32, SE = 0.11, t = 2.86, p = .005 after removing one participant with a standardized residual above 2.5 SD; beta = 2.82, SE = 0.45, t = 6.63; N = 46; beta = 2.57, SE = 0.57, t = 4.5; N = 15; beta = 1.39, SE = 0.42, t = 3.29, p = 0.004

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary payoffs from Prisoner's Dilemma or coordination game interactions) [non-social] |
| Target type | other (specific interaction partners in a 6-person group) [social] |
| Target content | action/policy (which partner to select for future interactions; value of each partner) [social] |

## Algorithmic level

**Winning model:** No model was refitted here: the Rescorla-Wagner emergence model with parameters calibrated on Experiment 1 generated out-of-sample predictions for coordination-game behavior, which the data matched; the instrumental model makes no predictions for this game at all.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α: learning rate (updates expected value of partner based on prediction error) — mean fitted value not reported in main text (see Supplementary Table 9 for relationship to ostracism)
- β: softmax inverse temperature (controls exploration vs. exploitation in partner choice)
- ω: weighting parameter for initiator vs. responder payoffs [S] (balances how much the agent values outcomes from interactions they initiated vs. responded to)  Note: All three parameters are fitted at the individual level. Exact mean fitted values are referenced in supplementary materials (Supplementary Table 9) which are not accessible in this text. The model uses standard Rescorla-Wagner update rule: V(partner) ← V(partner) + α × (outcome − V(partner)), with softmax action selection over partners.

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha (R(t) - Q_i(t))
$$

**Social term (LLM generated):**

```text
Values are indexed by partner: 'The predicted value associated with each PD action was represented as a vector of agent/action pairs of length k (k = [n−1]^2): (Q_Cooperate_j, Q_Defect_j, …, Q_Cooperate_{n−1}, Q_Defect_{n−1}) … the agents learned about the value of cooperating or defecting with each potential partner independently' (Supplementary Methods p. 6); R(t) = own game payoff from the interaction as initiator or responder. The rejected social RL variant adds a social weight: P_i = e^{[(1−ω)Q_i + ωS_i]/β} / Σ_j e^{[(1−ω)Q_j + ωS_j]/β}, S_i = proportion of players that selected player i in the preceding period (Supplementary Note 2, Eq. [4], p. 29)
```

**Social parameter(s):** ω — weighting of initiator vs. responder payoff outcomes [S]; this parameter captures how much the agent weights outcomes from self-initiated interactions vs. interactions initiated by others (a social structural parameter governing the social learning dynamics).

**Social parameter, fitted value:** ω

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Emergence model (RL) | Rescorla-Wagner | 3 | BIC/AIC |
| Instrumental model | Probabilistic grim/heuristic strategy | 3 | BIC/AIC |

**Comparison metric:** BIC (also AIC, with identical results); exceedance probability from random-effects Bayesian model selection.

**Fitting method:** individual-level-fit (models fitted to individual-level trial-by-trial choice data); then simulate-and-compare for generative validation.

**Fitted data:** choice behavior (partner selection choices, trial-by-trial)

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
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults

**Sample size:** n = 90, in groups of six, randomized payoff condition only, with no social information about other players' popularity.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our experimental model, which was stylized and based on economic games with monetary payoffs, does not directly speak to forms of instrumental ostracism targeted at individuals who are not free-riders in a standard sense"
- "evaluating the emergence models in other experimental situations, involving non-monetary payoffs, represents an important future direction"
- "Other forms of punitive ostracism, such as the silent treatment between spouses, fall outside our emergence account"
- "as our experiments were based on dyadic interactions, where the participants had no knowledge about the payoffs of group members they did not interact with, our findings do not speak to the role of welfare or group-level payoff concerns"
- "it is likely that additional factors contribute to ostracism in real-world social situations (e.g., prior information about other individuals, physical appearance)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact formulas and mean fitted values are in Supplementary Methods/Tables, not accessible in this text file
- social_param (ω): MEDIUM — described conceptually in main text but formula details in supplement
- wc_guidelines rules 5 & 6: MEDIUM — may be in supplement but cannot verify
- effect_size: HIGH — all reported directly in text
- learning_mode: HIGH — clearly described

---

Study ID `a8269fcbdd859d7b8_s2` · [Open this study on the review website](../index.html#paper/lindstrom2018c)
