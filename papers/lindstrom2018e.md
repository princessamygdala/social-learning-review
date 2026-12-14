# Lindström et al. (2018), Study 4 of 4

**Incidental ostracism emerges from simple learning mechanisms**

Lindström, B., & Tobler, P. N. (2018). Incidental ostracism emerges from simple learning mechanisms. *Nature Human Behaviour*, *2*(6), 405–414. https://doi.org/10.1038/s41562-018-0355-y

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0355-y](https://doi.org/10.1038/s41562-018-0355-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](lindstrom2018b.md) · [Study 2](lindstrom2018c.md) · [Study 3](lindstrom2018d.md) · Study 4

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Extending the imposed pairing strengthened the tendency to stay with the assigned partner and further reduced exclusion, in line with the idea that early experience accumulates into durable partner preferences. How long people are made to interact at the outset determines how much of the group's later structure is already fixed.

**Research question (LLM generated):** Whether a longer period of enforced interaction with an assigned partner has a stronger effect on subsequent exclusion than a brief one.

**Study focus (LLM generated):** Causal test of path dependence with a longer imposed initial pairing: whether five forced periods with an assigned partner reduce incidental ostracism

**Task description:** Anonymous groups of six played the same iterated Prisoner's Dilemma with free partner choice, except that each player was first forced to interact with one assigned partner for five initial periods before being allowed to select partners freely for the remaining 35 periods.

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

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Groups, identity and social structure; Partner choice; Reciprocity; Social exclusion and isolation; Social networks

**Agent goal:**

- Prediction: Predicting the payoff of interacting with each partner, updated by prediction errors over the five forced and then freely chosen interactions.
- Evaluation: Valuing each group member as an interaction partner after an extended forced partnership with one of them.
- Action / policy: Selecting a partner in each free-choice period and choosing Cooperate or Defect as initiator and responder.

**Partner type:** human (Real anonymous co-participants in groups of six; no deception.)

**Setting:** lab

**Stimuli:** Abstract numbered player identifiers (Player 1–6), binary action choices (A/B), monetary payoff matrix outcomes.

### Main results and effect sizes

- Experiment 4 (n = 90) strengthened the same manipulation, imposing the initial pairing for five periods rather than one before allowing 35 free-choice periods, to test whether a longer forced pairing produces a larger reduction
- The manipulation was stronger as intended, with the first-period partner selected on 0.5 of periods against 0.17 in Experiment 1 (Welch t(98.76) = 7.48) and slightly more than in Experiment 3 (t(175.6) = 1.96, p = .049)
- Objective ostracism was lower than in Experiment 1 across the whole experiment (beta = -7.712, SE = 2.82, t = -2.74, p = .007) and in the final five periods (beta = -1.08, SE = 0.47, t = -2.27, p = .024), again controlling for free-riding during the paired periods
- The reduction did not differ significantly from Experiment 3 (p = .76), although it was in the predicted direction, so lengthening the imposed pairing from one period to five did not measurably add to the effect
- Inequality fell to a Gini coefficient of about .25 (bootstrapped 95% CI for the difference from Experiment 1 [-0.11, -0.02]) and subjective ostracism fell (beta = -0.7, SE = 0.17, t = -4.0)
- Together with Experiment 3 this shows path dependence, the signature of incidental rather than instrumental ostracism, can be turned into an intervention that reduces both the network-level exclusion and the felt experience of being excluded

**Effect sizes:**

- Welch t(98.76) = 7.48; t(175.6) = 1.96, p = .049; beta = -7.712, SE = 2.82, t = -2.74, p = .007; beta = -1.08, SE = 0.47, t = -2.27, p = .024; beta = -0.7, SE = 0.17, t = -4.0

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary payoffs from Prisoner's Dilemma or coordination game interactions) [non-social] |
| Target type | other (specific interaction partners in a 6-person group) [social] |
| Target content | action/policy (which partner to select for future interactions; value of each partner) [social] |

## Algorithmic level

**Winning model:** No model refitting: simulations of the Rescorla-Wagner emergence model using parameters estimated from Experiment 1 predicted a priori that the forced-pairing manipulation would increase persistence with the initial partner (Exp 1: 0.17, Exp 3: 0.39, Exp 4: 0.5) and reduce ostracism, which the data confirmed.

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

**Sample size:** n = 90 (15 groups of six).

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

Study ID `a8269fcbdd859d7b8_s4` · [Open this study on the review website](../index.html#paper/lindstrom2018e)
