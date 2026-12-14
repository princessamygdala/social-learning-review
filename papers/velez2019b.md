# Velez et al. (2019), Study 2 of 3

**Integrating incomplete information with imperfect advice**

Velez, N., & Gweon, H. (2019). Integrating incomplete information with imperfect advice. *Topics in Cognitive Science*, *11*(2), 299-315. https://doi.org/10.1111/tops.12388

2019 · peer-reviewed journal · [DOI: 10.1111/tops.12388](https://doi.org/10.1111/tops.12388)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](velez2019a.md) · Study 2 · [Study 3](velez2019c.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learners inferred the rule the advisor was following rather than only how often she was correct, including learning to invert advice that was reliably wrong. Evaluating an informant involves modeling how their advice is generated, which is what makes a systematically misleading source usable.

**Research question (LLM generated):** Whether people can learn from experience whether an advisor is helpful, systematically misleading, or uninformative, and respond appropriately.

**Study focus (LLM generated):** learning an advisor's helpfulness (reliability) from experience and using advice accordingly

**Task description:** Participants played the same card game with an advisor, Alice, who always saw only the hidden card, and had to learn from experience whether her advice was Helpful, systematically Opposite, or Random (between subjects). Before and after the game they estimated, for each hidden card value, how likely Alice was to say 'switch'.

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

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Advice taking; Source credibility and expertise; Intention and goal inference

**Agent goal:**

- Prediction: In the likelihood-estimation task, predicting the chance that Alice will say 'switch' for each possible value of the hidden card, before and after playing.
- Inference: Inferring the value of the hidden card from Alice's advice, and jointly inferring how helpful or adversarial she is from the accumulated outcomes.
- Evaluation: Comparing the inferred expected value of the hidden card against the visible card's value to decide whether switching pays.
- Action / policy: Choosing to stay or switch on each trial given the advice and the visible card.

**Partner type:** artificial (Scripted advisor 'Alice' generating advice from a logistic choice function with m_A = 1.5 (Helpful), -1.5 (Opposite) or 0 (Random).)

**Setting:** online

**Stimuli:** Abstract cards with integer values (+1 to +8), binary advice ("stay"/"switch")

**Keywords:** Social learning, Theory of mind, Decision making, Bayesian inference, Computational models

### Main results and effect sizes

- Experiment 2 (N = 150 across three between-subjects conditions) removed the instruction that the advisor is helpful and required participants to learn from experience how Alice selects advice: Helpful (N = 56), Opposite (N = 50), or Random (N = 44)
- A likelihood estimation task run before and after the card game showed participants began with a prior belief that the advisor is helpful and revised it to match their experience, with the revision happening early in the game
- Advice use followed helpfulness and paid off asymmetrically: participants earned more in the Helpful than the Random condition (M = 627.86, SE = 5.17 versus 609.52, SE = 5.54; W = 534) but, although they showed a weak tendency to go against the Opposite advisor, they did not earn more than in the Random condition (M = 615.08, SE = 5.02; W = 903.5, p = .137), even though the Opposite advisor's advice was exactly as informative as the Helpful advisor's
- The Mental-state Reasoning model captured more variance than the Accuracy Heuristic (r(46) = .961, R2 = .92 versus r(46) = .912, R2 = .83; difference t = 3.95), the latter failing partly because its estimated accuracy weight in the Random condition (mode 0.41, 95% CI [0.38, 0.44]) fell below the advisor's observed accuracy (49.9%), leading it to predict participants would actively oppose random advice
- Both models assume static beliefs about the advisor, which the likelihood estimation data show is wrong, and this motivated Experiment 3

**Effect sizes:**

- M = 627.86, SE = 5.17 versus 609.52, SE = 5.54; W = 534; M = 615.08, SE = 5.02; W = 903.5, p = .137; r(46) = .961, R2 = .92 versus r(46) = .912, R2 = .83; difference t = 3.95

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (advice to stay or switch) [social] |
| Target type | world (hidden card value) [non-social] |
| Target content | state (world state; value of hidden card) [non-social] |

## Algorithmic level

**Winning model:** Bayesian Mental-state Reasoning model (inferring m_A and b_A of the advisor's advice-selection function), r(46) = .961, R-squared = .92, outperforming the Accuracy Heuristic model (r(46) = .912, R-squared = .83)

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

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 150 on Amazon Mechanical Turk, randomly assigned to Helpful (N = 56), Opposite (N = 50) or Random (N = 44); 8 blocks x 14 = 112 card-game trials plus 2 x 8 Likelihood Estimation trials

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

Study ID `a29f8f737795fdfad_s2` · [Open this study on the review website](../index.html#paper/velez2019b)
