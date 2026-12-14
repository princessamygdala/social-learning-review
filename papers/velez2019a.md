# Velez & Gweon (2019), Study 1 of 3

**Integrating incomplete information with imperfect advice**

Velez, N., & Gweon, H. (2019). Integrating incomplete information with imperfect advice. *Topics in Cognitive Science*, *11*(2), 299-315. https://doi.org/10.1111/tops.12388

2019 · peer-reviewed journal · [DOI: 10.1111/tops.12388](https://doi.org/10.1111/tops.12388)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](velez2019b.md) · [Study 3](velez2019c.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People treated advice as the product of another person's reasoning from limited information and extracted value from it even when that information was partial. In this experiment a simpler account that just tracks how often the advisor is right fit equally well, so the design does not yet separate the two explanations.

**Research question (LLM generated):** Whether people take account of what an advisor could and could not see when deciding how far to rely on her advice.

**Study focus (LLM generated):** learning from advice / integrating an advisor's incomplete information access with one's own partial information

**Task description:** In an online card game participants saw the value of one card and could keep it or switch to a hidden card, after receiving a 'stay' or 'switch' recommendation from an advisor who was explicitly described as always trying to be helpful. Across blocks the advisor's information access varied (she saw neither card, both cards, or only the hidden card), and participants were reminded of and quizzed on her access at the start of each block.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (advisor); advisor's advice (stay/switch) based on partial card information |
| Target (learns about) | world; value of the hidden card to maximize payoff |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | m_A (steepness of advisor's inferred choice function), b_A (shift of advisor's choice function), m_L (learner softmax temperature) |
| θ, social parameter | m_A |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (simulated advisor)

**Agent constellation:** Dyadic-observation (Single participant receives one-directional advice from a single simulated (non-live, fixed-strategy) advisor before each decision; no reciprocal exchange or response from the advisor to the participant's choices.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Advice taking; Social cue integration; Belief and knowledge inference

**Agent goal:**

- Inference: Inferring the value of the hidden card from the advisor's 'stay' or 'switch' recommendation, conditioned on which cards the advisor could see.
- Evaluation: Comparing the expected value of the hidden card, E[C_H | A, C_V], against the known value of the visible card.
- Action / policy: Choosing to stay with the visible card or switch to the hidden card on each of 168 trials, via a softmax over the two options.

**Partner type:** artificial (Simulated advisor whose recommendations were generated from a logistic choice function (m_A = 1.5, b_A = 0 in the Hidden condition); the authors note the advisor was 'a simulated agent with static strategies'.)

**Setting:** online

**Stimuli:** Abstract cards with integer values (+1 to +8), binary advice ("stay"/"switch")

**Keywords:** Social learning, Theory of mind, Decision making, Bayesian inference, Computational models

### Main results and effect sizes

- Experiment 1 (N = 50) varied within participants whether an advisor in a card game could see both cards, neither card, or only the hidden card, and told participants the advisor was always trying to be helpful
- Advice use tracked information access: participants almost entirely ignored the advisor who saw nothing, followed the advisor who saw both cards closely, and, critically, were still influenced by the advisor who saw only the hidden card, whose recommendation is informative but not sufficient because it ignores the visible card
- Participants earned more with that partially informed advisor than with the uninformed one (total score M = 312.16, SE = 1.31 versus M = 304.54, SE = 1.58; W = 637.5, paired Wilcoxon), so incomplete advice was genuinely integrated with their own incomplete knowledge rather than merely followed or ignored
- Both the Mental-state Reasoning model, which infers the advisor's belief about the hidden card from her choice function, and the simpler Accuracy Heuristic model fit equally well (r(44) = .981 and .980, both R2 = .96; difference between correlations t = 0.25, p < .80), so this experiment cannot distinguish reasoning about the advisor's mind from tracking her reliability

**Effect sizes:**

- total score M = 312.16, SE = 1.31 versus M = 304.54, SE = 1.58; W = 637.5, paired Wilcoxon; r(44) = .981 and .980, both R2 = .96; difference between correlations t = 0.25, p < .80

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (advice to stay or switch) [social] |
| Target type | world (hidden card value) [non-social] |
| Target content | state (world state; value of hidden card) [non-social] |

## Algorithmic level

**Winning model:** Bayesian Mental-state Reasoning model (joint inference over the advisor's choice function, parameters m_A and b_A, and the hidden card value), hierarchical Bayesian estimation; r(44) = .981, R-squared = .96 - statistically indistinguishable from the Accuracy Heuristic model (r(44) = .980, R-squared = .96), so this experiment does not select a winner

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (mental-state inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- m_A [S]: steepness of advisor's inferred choice function (advisor's sensitivity to hidden card value). Hierarchical prior: m_A ~ N(mu_m, sigma_m). No mean fitted value reported for individual participants.
- b_A [S]: horizontal shift of advisor's inferred choice function (advisor's bias toward stay/switch). Hierarchical prior: b_A ~ N(mu_b, sigma_b). No mean fitted value reported.
- m_L: softmax temperature for learner's choice. Hierarchical prior: m_L ~ Gamma(k, theta). No mean fitted value reported.  For Accuracy Heuristic (alternative model):
- acc: estimated advisor accuracy, acc ~ Beta(a_acc, b_acc)
- m_L: softmax temperature, m_L ~ Gamma(k, theta)

**Update rule (LLM generated):**

```text
P(C_H | A, C_V) ∝ P(C_H | C_V) P(A | C_H) [Eq. 2, Section 2.2 'Mental-state reasoning model': 'PðC_H jA; C_V Þ ∝ PðC_H jC_V ÞPðAjC_H Þ'], with the advisor's choice function P(A = Switch | C_H) = 1 / (1 + e^{−(m_A · (C_H − C_med) + b_A)}) [Eq. 1, Section 2.1]; choice: P(L = Switch | A, C_V) = 1 / (1 + e^{−m_L · (E[C_H | A, C_V] − C_V)}) [Eq. 3]
```

**Social term (LLM generated):**

```text
Likelihood of the advice given the advisor's inferred belief and choice function: P(A = Switch | C_H) = 1 / (1 + e^{−(m_A · (C_H − C_med) + b_A)}) [Eq. 1], entering the posterior P(C_H | A, C_V) ∝ P(C_H | C_V) P(A | C_H) [Eq. 2]; 'The model jointly infers the parameters of the advisor's choice function (m_A and b_A) and the value of the hidden card (C_H)' [Section 2.2]
```

**Social parameter(s):** m_A (steepness of advisor's inferred choice function -- captures how the advisor's advice depends on the hidden card value); b_A (bias in advisor's choice function -- captures advisor's strategy/tendency toward stay or switch)

**Social parameter, fitted value:** m_A

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Mental-state Reasoning | Bayesian belief updating | 3 | posterior predictive correlation (R^2) |
| Accuracy Heuristic | Heuristic/softmax | 2 | posterior predictive correlation (R^2) |

**Comparison metric:** Posterior predictive correlation (R^2 between model posterior predictive and observed human behavior); comparison between model correlations using t-test on correlation coefficients

**Fitting method:** group-level-fit (hierarchical Bayesian model with MCMC via Metropolis-Hastings; 750,000 samples over 3 chains; posterior predictives generated from 10,000 posterior samples)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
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

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 50 (Amazon Mechanical Turk, US IP addresses; \$2 plus up to \$2 performance bonus); 6 blocks x 28 = 168 trials, within-subject access conditions

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We used a simulated agent with static strategies as the 'advisor' and did not consider learning"
- "real human advisors may show richer, more complex behaviors"
- "advisors might change their strategies over time or even tailor their advice based on the learner's behavior"
- "one might wonder whether inferring the value of the hidden card 'qualifies' as mental-state reasoning"
- "participants failed to capitalize on the Opposite advisor's advice"
- "communication between the learner and the advisor was unidirectional"
- "access to information was fixed throughout

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM confidence -- the models are static (not learning over time), but participants demonstrably learn about the advisor early in the task; borderline case
- model_params (fitted values): LOW confidence -- individual or group mean fitted parameter values not reported in main text; posterior distributions referenced in supplement (Fig. S5) which is not accessible
- wc_guidelines rule 3: MEDIUM confidence -- pilot experiment and posterior predictives exist but no explicit simulate-before-fitting protocol described

---

Study ID `a29f8f737795fdfad_s1` · [Open this study on the review website](../index.html#paper/velez2019a)
