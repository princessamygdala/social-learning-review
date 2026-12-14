# Velez et al. (2019), Study 3 of 3

**Integrating incomplete information with imperfect advice**

Velez, N., & Gweon, H. (2019). Integrating incomplete information with imperfect advice. *Topics in Cognitive Science*, *11*(2), 299-315. https://doi.org/10.1111/tops.12388

2019 · peer-reviewed journal · [DOI: 10.1111/tops.12388](https://doi.org/10.1111/tops.12388)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](velez2019a.md) · [Study 2](velez2019b.md) · Study 3

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants responded differently to a cautious and a bold advisor whose accuracy was matched, which tracking accuracy alone cannot explain. Judging an informant involves representing their decision policy, so two equally accurate sources are not interchangeable.

**Research question (LLM generated):** Whether people distinguish advisors who are equally accurate but follow different rules for when to recommend a change.

**Study focus (LLM generated):** reasoning about how an advisor selects advice (advisor strategy/bias) rather than her accuracy

**Task description:** Participants played the same card game with an advisor who saw only the hidden card and whose advice-selection rule was manipulated between subjects while holding her accuracy constant: a Conservative advisor mostly recommended 'stay' unless the hidden card was very high, whereas a Risky advisor mostly recommended 'switch'. This design pits mental-state reasoning about the advisor's decision rule against a simple accuracy-tracking heuristic.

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

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Advice taking; Source credibility and expertise; Intention and goal inference [medium confidence]

**Agent goal:**

- Prediction: Estimating the likelihood that Alice will say 'switch' for each hidden card value, before and after the card game.
- Inference: Inferring the advisor's advice-selection rule (steepness and shift of her choice function) and, jointly, the value of the hidden card given her recommendation.
- Evaluation: Comparing the inferred expected value of the hidden card with the visible card to decide whether to switch.
- Action / policy: Choosing stay or switch on each trial, weighting the same advice differently depending on which advisor gave it.

**Partner type:** artificial (Scripted advisor 'Alice' with m_A = 5 and b_A = -10 (Conservative) or +10 (Risky); participants received a one-line prompt that she tends to say 'stay' or 'switch' often.)

**Setting:** online

**Stimuli:** Abstract cards with integer values (+1 to +8), binary advice ("stay"/"switch")

**Keywords:** Social learning, Theory of mind, Decision making, Bayesian inference, Computational models

### Main results and effect sizes

- Experiment 3 (N = 150) matched two advisors on overall accuracy but gave them different strategies: a Conservative advisor (N = 83) who mostly said stay unless the hidden card was very high, and a Risky advisor (N = 67) who mostly said switch unless it was very low; both recommended the correct action on 71.2% of trials
- This is the design that separates the two models, because an account based only on tracking accuracy predicts no difference between conditions while an account based on inferring how the advisor selects advice predicts a difference
- Participants followed the two advisors equally often overall (W = 2201.5, p = .052) and earned the same in both conditions (W = 2524, p = .484), but used the advice differently: they were more likely to follow the Risky advisor when she said stay and the Conservative advisor when she said switch, a tendency present within the first two blocks that strengthened over time
- The Mental-state Reasoning model explained more variance than the Accuracy Heuristic (r(46) = .966, R2 = .93 versus r(44) = .924, R2 = .85; difference t = 2.22, p < .035), which is the paper's evidence that simple sensitivity to accuracy fails where advisors are matched on accuracy but differ in strategy
- Likelihood estimation responses showed participants had learned the advisor's choice function, though they already diverged before the game because of the short verbal prompt describing each advisor

**Effect sizes:**

- W = 2201.5, p = .052; W = 2524, p = .484; r(46) = .966, R2 = .93 versus r(44) = .924, R2 = .85; difference t = 2.22, p < .035

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (advice to stay or switch) [social] |
| Target type | world (hidden card value) [non-social] |
| Target content | state (world state; value of hidden card) [non-social] |

## Algorithmic level

**Winning model:** Bayesian Mental-state Reasoning model, r(46) = .966, R-squared = .93, outperforming the Accuracy Heuristic model (r(44) = .924, R-squared = .85; difference between correlations t = 2.22); the Accuracy Heuristic fails to predict the condition difference in advice use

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

**Sample size:** N = 150 on Amazon Mechanical Turk, randomly assigned to Conservative (N = 83) or Risky (N = 67); procedure as in Experiment 2 (112 card-game trials plus pre/post Likelihood Estimation)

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

Study ID `a29f8f737795fdfad_s3` · [Open this study on the review website](../index.html#paper/velez2019c)
