# Toyokawa et al. (2018)

**Social learning strategies regulate the wisdom and madness of interactive online crowds**

Toyokawa, W., Whalen, A., & Laland, K. N. (2018). Social learning strategies regulate the wisdom and madness of interactive online crowds. *bioRxiv*, 326637. https://doi.org/10.1101/326637

2018 · preprint · [DOI: 10.1101/326637](https://doi.org/10.1101/326637) · [code/repository](https://github.com/WataruToyokawa/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Collective performance is not a property of group size on its own but of how strongly individuals weight the popularity of others' choices. Mild copying lets larger groups pool information effectively, while strong conformity locks groups onto options that have stopped being good, which is how the same mechanism yields both collective wisdom and collective error.

**Research question (LLM generated):** Whether the social learning strategies individuals adopt determine when interacting crowds perform well and when they settle collectively on poor options.

**Study focus (LLM generated):** Social learning strategies in collective decision-making; frequency-dependent social learning and conformity bias in multi-armed bandit tasks; relationship between individual social learning strategies and collective outcomes (swarm intelligence vs. maladaptive herding).

**Task description:** Participants played a 70-round three-armed bandit task online in groups of varying size (1-30), choosing between slot machines that yielded noisy monetary rewards. At round 41, one poor option became the best option (environmental change). Each round, participants saw the frequency distribution of other group members' choices from the preceding round.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group; frequency distribution of other group members' choices (social); own reward outcomes from chosen slot (non-social) |
| Target (learns about) | World; which of three slot machines provides the highest expected monetary reward |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_i, β*_i0, ε_i, σ*_i0, δ_i, θ_i |
| θ, social parameter | σ*_i,0 |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (groups of 1–30 participants), symmetric

**Agent constellation:** Group (Participants play in online groups of 1-30 and each round see the aggregate frequency distribution of other group members' prior choices; multiple others exposed simultaneously with no explicit network/graph structure or fixed sequential-chain ordering.)

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Conformity and majority influence; Social transmission and cascades; Copy strategies; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which of three slot machines currently has the highest mean payoff, including after round 41 when a previously poor option abruptly becomes the best.
- Evaluation: Updating the value of each slot machine from one's own noisy monetary returns (asocial reinforcement learning component of the choice rule).
- Action / policy: Deciding on each round how far to weight the group's choice frequencies against one's own value estimates (social learning weight sigma) and how strongly to overweight the most common choice (conformity exponent theta).

**Partner type:** human (Real participants playing simultaneously in interactive online groups of 1-30; each round every member saw the frequency distribution of the other members' choices from the preceding round.)

**Setting:** online

**Stimuli:** Three abstract slot machines, monetary reward feedback, social frequency information (bar chart of others' choices)

**Keywords:** swarm intelligence, herding, social learning, computational modelling, web-based experiment, hierarchical Bayesian approach

### Main results and effect sizes

- Main Results:
- Conformity exponent increased with task uncertainty (95% Bayesian CI = [0.38, 1.41])
- Social learning weight increased with group size (95% Bayesian CI = [0.15, 0.93])
- Social learning weight decreased with task uncertainty (95% Bayesian CI = [-0.98, -0.22])
- Proportion using positive frequency-dependent copying decreased with task uncertainty (95% Bayesian CI = [-1.88, -0.25])
- When conformity exponent was high (theta-bar = 3.0 in Moderate-uncertainty), larger groups got stuck on suboptimal options after environmental change
- When conformity exponent was low (theta-bar = 1.65 in Low-uncertainty), larger groups maintained swarm intelligence advantage
- Parameter recovery: at least 93% of true individual parameter values correctly recovered within 95% Bayesian CI

**Effect sizes:**

- Main Results:
- Conformity exponent increased with task uncertainty (95% Bayesian CI = [0.38, 1.41])
- Social learning weight increased with group size (95% Bayesian CI = [0.15, 0.93])
- Social learning weight decreased with task uncertainty (95% Bayesian CI = [-0.98, -0.22])
- Proportion using positive frequency-dependent copying decreased with task uncertainty (95% Bayesian CI = [-1.88, -0.25])
- When conformity exponent was high (theta-bar = 3.0 in Moderate-uncertainty), larger groups got stuck on suboptimal options after environmental change
- When conformity exponent was low (theta-bar = 1.65 in Low-uncertainty), larger groups maintained swarm intelligence advantage
- Parameter recovery: at least 93% of true individual parameter values correctly recovered within 95% Bayesian CI

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other group members) [social] |
| Source content | action/policy (frequency distribution of others' choices) [social] |
| Target type | world (which slot machine yields highest reward) [non-social] |
| Target content | stimulus (option value / expected reward) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner + frequency-dependent social influence with conformity exponent (6 params per individual: alpha_i, beta*_i0, epsilon_i, sigma*_i0, delta_i, theta_i), fitted via hierarchical Bayesian method

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with social influence (frequency-dependent copying)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_i: learning rate (0 <= α <= 1), weight given to new experience in Q-value updating. Fitted global means: Low-uncertainty group = 0.99, Moderate = 0.90, High = 0.61 [confidence: HIGH]
- β*_i,0: initial inverse temperature (exploitation vs. exploration in asocial softmax). Fitted global means: Low = 1.84, Moderate = 1.68, High = 1.38 [confidence: HIGH]
- ε_i: slope of inverse temperature over time (β_i, t = β*_i,0 + ε_i * t/70). Fitted global means: Low = 3.70, Moderate = 3.01, High = 2.97 [confidence: HIGH]
- σ*_i,0 [S]: initial social learning weight (logit-transformed intercept of sigmoid). Fitted global means: Low = -1.55, Moderate = -2.37, High = -2.16 [confidence: HIGH]
- δ_i [S]: slope of social learning weight over time. Fitted global means: Low = -1.39, Moderate = -1.55, High = -1.87 [confidence: HIGH]
- θ_i [S]: conformity exponent controlling frequency-dependent copying. Fitted global means: Low = 1.65, Moderate = 3.00, High = 2.67 [confidence: HIGH]

**Update rule (LLM generated):**

```text
Q_{i, t+1}(m) = Q_{i, t}(m) + α_i 𝟙(m, m_{i, t}) (r_{i, t}(m) − Q_{i, t}(m)) (Material and methods 4.1, Eq. 3; 𝟙(m, m_{i, t}) = 1 if m = m_{i, t} or t = 1, else 0, Eq. 4)
```

**Social term (LLM generated):**

$$
P_{i,t}(m) = \sigma _{i,t} S_{i,t}(m) + (1 - \sigma _{i,t}) A_{i,t}(m)
$$

**Social parameter(s):** θ_i (conformity exponent) — controls degree of frequency-dependent bias in copying others' choices; values > 1 indicate conformity bias (disproportionate influence of majority). σ_i, t (social learning weight) — controls relative weight of social vs. asocial influence on choice probability; δ_i controls its temporal dynamics.

**Social parameter, fitted value:** σ*_i,0 = -1.55

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW + frequency-dependent social learning (time-independent theta) | Rescorla-Wagner + social influence | 6 | parameter recovery / post-hoc simulation |
| RW + frequency-dependent social learning (time-dependent theta) | Rescorla-Wagner + social influence | 7 | parameter recovery |

**Comparison metric:** Parameter recovery test (proportion of true values within 95% Bayesian CI); post-hoc simulation accuracy (visual comparison of simulated vs. observed decision trajectories). No formal model comparison metric (e.g., BIC, WAIC) reported between competing models.

**Fitting method:** individual-level-fit (hierarchical Bayesian method using Stan/MCMC with 4+ parallel chains; individual parameters estimated within group-level hyperparameter distributions)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (task uncertainty (low/moderate/high) and group size)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N=699 (573 in group condition, 126 solitary); from initial N=755. Three between-subject uncertainty conditions: Low (N=113), Moderate (N=132), High (N=454). Mean age = 34.33 (SD = 10.9); 354 female, 377 male, 2 other, 22 unspecified.

**Publication type:** preprint

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The fitted conformity exponent theta increased with task uncertainty, and the social learning weight sigma increased with group size.)

**Code / repository:** [https://github.com/WataruToyokawa/](https://github.com/WataruToyokawa/)

**Limitations (from the paper):**

- There are always questions about the validity of participants' behaviour when deploying the web-based method"
- the conformity exponent parameter recovery was limited — could not reliably detect weak positive frequency dependence (0 < theta <= 1) due to statistical power limitations
- some individuals with true conformity in this range would have been misclassified as random choice strategists
- the time-dependent theta model's slope parameter gamma_i was not reliably recovered.

**Future directions (from the paper):**

- Research that explores the factors that can induce higher social learning weights in humans, in order to understand under which circumstances herd behavior would dominate, would be valuable.
- Our approach of combining individual-based simulation and experimentation could potentially prove a powerful tool with which to explore decision-making in other animals.
- Integrating the wisdom of crowds with social learning and collective dynamics research will facilitate the more tractable use of swarm intelligence in a temporary changing world.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric: LOW — no formal information criterion reported; model selection based on parameter recovery
- wc_guidelines Rule 7: MEDIUM — no formal model comparison, though parameter recovery was used as basis for model selection
- publication_type: HIGH — clearly stated as bioRxiv preprint; should check for published version (potential duplicate risk)

---

Study ID `a6e7df7b5f83f3b8c_s1` · [Open this study on the review website](../index.html#paper/toyokawa2018a)
