# Lindström et al. (2018), Study 3 of 4

**Incidental ostracism emerges from simple learning mechanisms**

Lindström, B., & Tobler, P. N. (2018). Incidental ostracism emerges from simple learning mechanisms. *Nature Human Behaviour*, *2*(6), 405–414. https://doi.org/10.1038/s41562-018-0355-y

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0355-y](https://doi.org/10.1038/s41562-018-0355-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](lindstrom2018b.md) · [Study 2](lindstrom2018c.md) · Study 3 · [Study 4](lindstrom2018e.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Assigning each person a partner for the opening period made people more likely to keep interacting with that partner and lowered both measured and felt exclusion, as the learning account predicted in advance. Because a minimal change to who meets whom at the start alters how unequal the group becomes, the pattern is a property of the interaction history rather than of the excluded individuals.

**Research question (LLM generated):** Whether intervening on early interaction history causally changes how much exclusion a group produces.

**Study focus (LLM generated):** Causal test of path dependence in incidental ostracism: whether an experimentally imposed initial pairing changes the emergence of exclusion

**Task description:** Anonymous groups of six played the same iterated Prisoner's Dilemma with free partner choice, except that each player was first forced to interact with one assigned partner - for exactly one period (Experiment 3) or for an undisclosed number of periods (Experiment 4) - before free partner choice resumed for the remaining periods. As the model predicted, the imposed pairing raised the probability of continuing with that first partner and reduced objective ostracism relative to Experiment 1.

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

- Prediction: Predicting the payoff of interacting with each partner, updated by prediction errors, including for the initially imposed partner.
- Evaluation: Valuing each group member as an interaction partner after a forced first encounter with one of them.
- Action / policy: Selecting a partner in each free-choice period and choosing Cooperate or Defect as initiator and responder.

**Partner type:** human (Real anonymous co-participants in groups of six; no deception.)

**Setting:** lab

**Stimuli:** Abstract numbered player identifiers (Player 1–6), binary action choices (A/B), monetary payoff matrix outcomes.

### Main results and effect sizes

- Experiment 3 (n = 90) took the model's mechanism and used it as an intervention, pairing each player with another for the first period before allowing free partner selection for the remaining 35 periods, so that the group was deliberately set on a path
- The manipulation worked as intended: the proportion of periods in which players selected their first-period partner rose from 0.17 in Experiment 1 to 0.39 here (Welch t(101.34) = 5.47)
- Objective ostracism averaged across the experiment was significantly lower than in Experiment 1 (beta = -6.79, SE = 2.76, t = -2.46, p = .015) and remained lower in the final five periods (beta = -0.95, SE = 0.47, t = -2.04, p = .042), controlling for free-riding during the paired period, which by itself increased ostracism as the model predicted (beta = 7.93, SE = 1.81, t = 6.72)
- Inequality in ostracism fell as well, with a Gini coefficient of about .26 against Experiment 1 (bootstrapped 95% CI for the difference [-0.11, -0.006])
- Subjective ostracism fell too (beta = -0.66, SE = 0.17, t = -3.78, p < .001), so the intervention reached the experience and not only the network structure
- Supplementary analysis attributed the reduction to a stronger tendency to form lasting mutual dyads rather than to greater overall network interconnectedness
- The model with parameters estimated from Experiment 1 had predicted this reduction in advance (predicted beta = 3.7 for the free-riding effect), making this a genuine forward prediction rather than a post hoc fit

**Effect sizes:**

- Welch t(101.34) = 5.47; beta = -6.79, SE = 2.76, t = -2.46, p = .015; beta = -0.95, SE = 0.47, t = -2.04, p = .042; beta = 7.93, SE = 1.81, t = 6.72; beta = -0.66, SE = 0.17, t = -3.78, p < .001; predicted beta = 3.7 for the free-riding effect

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

**Sample size:** n = 90, in groups of six (Experiment 3 of 4; N = 456 total across the four experiments: Exp 1 n = 186, Exps 2-4 n = 90 each). 259 female overall, mean age ~24.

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

Study ID `a8269fcbdd859d7b8_s3` · [Open this study on the review website](../index.html#paper/lindstrom2018d)
