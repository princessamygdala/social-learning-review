# Naito et al. (2022)

**Insights about the common generative rule underlying an information foraging task can be facilitated via collective search**

Naito, A., Katahira, K., & Kameda, T. (2022). Insights about the common generative rule underlying an information foraging task can be facilitated via collective search. *Scientific Reports*, *12*, 8047. https://doi.org/10.1038/s41598-022-12126-3

2022 · peer-reviewed journal · [DOI: 10.1038/s41598-022-12126-3](https://doi.org/10.1038/s41598-022-12126-3)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Computer science / AI

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Social information can improve learning at the level of abstract structure, not just at the level of specific choices: paired searchers converged on more accurate assumptions about how rewards were spatially organized, and that insight carried over to new environments. The benefit depends on moderate copying, since heavy imitation removes the independent sampling that makes pooling useful.

**Research question (LLM generated):** Whether seeing where a partner searches helps people learn the underlying structure of a reward environment rather than only the locations of good options.

**Study focus (LLM generated):** Social learning in collective search; across-task generalization learning; exploration-exploitation in spatially correlated environments

**Task description:** Participants completed six sessions of a 165-armed bandit task (11x15 grid) with spatially correlated rewards generated from a Gaussian process. In each session they made 25 choices, receiving point rewards; paired participants could observe the location of their partner's preceding choice but not the reward.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); partner's preceding choice location (spatial position in grid) |
| Target (learns about) | World; common generative rule (spatial correlation structure) of reward landscapes |
| f, model | Gaussian process |
| θ, parameters | λ̂ (spatial-correlation belief), β (uncertainty premium), γ (imitation bias), τ (softmax temperature) |
| θ, social parameter | lambda-hat |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (anonymous partner); solo condition (n=47) and pair condition (n=74, 37 pairs)

**Agent constellation:** Dyadic-observation [medium confidence] (Study includes a solo condition (Individual, n=47) and a pair condition (n=74; 37 pairs) in which two live participants each make their own choices across trials in the same spatially-correlated 165-armed bandit environment while observing their partner's immediately preceding choice location (but not the partner's obtained reward). Coded as Dyadic-interactive to reflect the paired condition's mutual, reciprocal-influence structure (both partners actively search and observe each other over repeated rounds), which is the study's key social manipulation and its main computational modeling target (imitation-bias parameter); the solo condition alone would be Individual.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning; Individual versus social learning trade-off; Imitation; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting the mean and standard deviation of the reward at each of the 165 unsampled grid locations via Gaussian Process regression from the rewards sampled so far.
- Action / policy: Selecting where to sample next under an Upper Confidence Bound policy that adds an uncertainty premium (beta) to the predicted mean, plus an imitation bias (gamma) toward options near the partner's last choice, passed through a softmax with temperature tau.
- Rule acquisition: Acquiring the common generative rule shared by the six reward landscapes, formalized as the subjective length-scale parameter lambda-hat governing how far spatial correlation of rewards extends; accuracy of this belief improved across sessions and was correlated within actual pairs.

**Partner type:** human (A real anonymous co-participant in the pair condition (37 pairs); no communication was permitted and only the partner's preceding choice location, not their reward, was displayed.)

**Setting:** lab

**Stimuli:** 11x15 colored grid (165 boxes), point rewards (0 to random max in [80,120]), visual cue of partner's chosen box location

### Main results and effect sizes

- Pair condition outperformed solo across all sessions (LMM, condition mean = 3.28, 95% CI [1.41, 5.16])
- Session x condition interaction: advantage grew across sessions (mean = 1.21, 95% CI [0.31, 2.06])
- Subjective generative rule parameter closer to true value in pair (median = 1.59) vs solo (median = 1.86) (LMM mean = -0.72, 95% CI [-1.21, -0.25])
- Generative rule parameter correlated within real pairs (Spearman rho = 0.39, P < 0.01) but not other parameters
- Generative rule parameter converged more in real vs shuffled pairs (Mann-Whitney U = 1006.0, P = 0.02)
- Imitation bias follows inverted U-shape: moderate gamma beneficial, extreme detrimental

**Effect sizes:**

- Condition on performance: mean = 3.28 (95% CI [1.41, 5.16])
- Session x condition: mean = 1.21 (95% CI [0.31, 2.06])
- Condition x trial: mean = 0.26 (95% CI [0.04, 0.47])
- Lambda-hat difference (condition): mean = -0.72 (95% CI [-1.21, -0.25])
- Within-pair lambda-hat correlation: rho = 0.39
- Migration length between conditions: d = -0.32 (95% CI [-0.94, 0.14])
- Real vs shuffled pair lambda-hat: U = 1006.0, P = 0.02

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (paired partner) [social] |
| Source content | action/policy (partner's preceding choice location) [social] |
| Target type | world (environmental structure) [non-social] |
| Target content | state (generative rule / spatial correlation parameter of reward landscape) [non-social] |

## Algorithmic level

**Winning model:** UCB+S: V(x) = m(x) + beta * s(x) + gamma * k_RBF(x, x_partner), with GP regression (lambda-hat) and softmax (tau). 4 free parameters: lambda-hat, beta, gamma, tau.

**Family:** Gaussian process

**Family, as the paper names it (from the paper):** Gaussian process + UCB

**Class:** Bayesian function learning + imitation bias

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- lambda-hat [S]: subjective belief about spatial correlation (generative rule); pair median = 1.59, solo median = 1.86 (true = 1.5)
- beta: uncertainty premium (directed exploration weight); no significant condition difference (mean = -0.01, 95% CI [-0.13, 0.12]); pair median = 0.07
- tau: softmax temperature (random exploration); no significant condition difference (mean = 0.00, 95% CI [-0.01, 0.01]); pair median = 0.07
- gamma [S]: imitation bias magnitude; pair median = 0.18

**Update rule (LLM generated):**

```text
Gaussian process regression: 'they make predictions about the expected mean m(x) and the associated uncertainty s(x) (estimated as a standard deviation) for each option x, conditioned on the previous observations of rewards y_t = [y_1, y_2, ..., y_t]^T at inputs X_t = [x_1, x_2, ..., x_t] ... updated trial-by-trial according to the Bayes rule', with kernel k_RBF(x, x′) = exp(−‖x − x′‖² / [·]) (denominator with the length-scale λ is illegible in both text extractions of the PDF) (Methods, 'Computational models', Eq. 1; λ̂ = participant's subjective belief about the generative length-scale); UCB(x) = m(x) + β · s(x) (Eq. 2)
```

**Social term (LLM generated):**

$$
V(x) = UCB(x) + \gamma  \cdot  k_{RBF}(x, x_{partner})
$$

**Social parameter(s):** gamma [S]: imitation bias parameter governing value of options near partner's preceding choice; lambda-hat [S]: subjective belief about generative rule, improved through social interaction

**Social parameter, fitted value:** lambda-hat = 1.59

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| UCB+S | GP-UCB + social | 4 | AIC (mean = 966.89) |
| Pure-Exploit+S | GP + exploit + social | 3 | AIC (mean = 969.51) |
| Pure-Explore+S | GP + explore + social | 3 | AIC (mean = 1295.08) |
| UCB | GP-UCB | 3 | AIC (mean = 1031.30) |
| Pure-Exploit | GP + exploit | 2 | AIC (mean = 1027.67) |
| Pure-Explore | GP + explore | 2 | AIC (mean = 1515.13) |
| Random | uniform | 0 | AIC (mean = 1531.78) |

**Comparison metric:** AIC

**Fitting method:** individual-level-fit (MLE with Differential Evolution algorithm, fitted separately per participant)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (solo vs pair (social learning) condition across six spatially-correlated foraging environments)

**Field of study:** Computer science / AI

**Method:** behavioral

**Population:** healthy adults (M=21.4)

**Sample size:** N=121 (61 female; mean age 21.4 +/- 0.2 years); solo condition n=47, pair condition n=74 (37 pairs). 3 participants had partial data (only first 3 sessions due to computer failure).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The lambda-hat parameter (understanding of the common generative rule) was closer to the true value and more correlated/converged within real pairs in the pair condition than in the solo condition, while exploration parameters did not differ.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The identity of the critical interaction element in this process remains unknown"
- "the amounts or kinds of information exchanged during interaction may be critical"
- "the key environmental parameter lambda that generated each search space was fixed to be the same (= 1.5) across the sessions"
- "we estimated a participant's subjective understanding about the generative rule by collapsing across all six sessions — this analysis precluded seeing how lambda-hat may have evolved across the six sessions"
- "neither parameter estimation converged due to the small number of samples (25 x 3 = 75 trials)"
- "introducing other environmental structures will be important to further test the possibility of across-task learning through social interaction

**Future directions (from the paper):**

- examine how/when amounts and kinds of social information facilitate across-task learning
- develop fine-grained model of trial-by-trial interaction
- test with bots
- vary the generative-rule parameter systematically
- increase trials per session to track how rule understanding evolves
- introduce other environmental structures (spatial vs temporal correlation)

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size (MEDIUM): some effects reported as Bayesian credible intervals rather than standardized effect sizes
- model_params (MEDIUM): median values reported from figures rather than exact means/SDs for all parameters

---

Study ID `a753ce0a16a71460a_s1` · [Open this study on the review website](../index.html#paper/naito2022a)
