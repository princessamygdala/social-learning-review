# Harada (2023)

**Exploring the effects of risk-taking, exploitation, and exploration on divergent thinking under group dynamics**

Harada, T. (2023). Exploring the effects of risk-taking, exploitation, and exploration on divergent thinking under group dynamics. *Frontiers in Psychology*, *13*, 1063525. https://doi.org/10.3389/fpsyg.2022.1063525

2023 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2022.1063525](https://doi.org/10.3389/fpsyg.2022.1063525)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Which learning style accompanied better idea generation depended on group size, with exploitation favorable for individuals and exploration favorable for the largest groups, while general learning efficiency was associated with creative output throughout. The design is correlational and only a single model was fitted to the bandit data, and the task itself was not social, so this is best read as a suggestion that group context changes which decision style pays off.

**Research question (LLM generated):** Whether individual differences in exploration, exploitation and risk attitude relate to divergent thinking, and whether that relationship changes when people work alone, in pairs or in threes.

**Study focus (LLM generated):** Creativity/divergent thinking — examining how risk attitudes and the exploitation/exploration trade-off (estimated via Q-learning on a two-armed bandit task) relate to divergent thinking performance across individuals, dyads, and triads.

**Task description:** Participants (as individuals, dyads, or triads) completed an Alternative Use Test (AUT) measuring divergent thinking and a two-armed bandit (TAB) task where they chose between two boxes across 100 trials to maximize rewards (+10 or -10 points), with reward probabilities switching twice. Q-learning parameters from the TAB were then regressed on AUT scores.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; binary reward outcomes (+10/-10) in two-armed bandit task. Source: self (individuals) / group (dyads, triads) |
| Target (learns about) | World; which bandit arm yields higher expected reward (optimal choice policy). Target: world |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_plus, alpha_minus, μ, ν, λ, φ, β |
| Y, fit to | choice behavior (binary choices in two-armed bandit) |

## Computational level

**Players:** Single agent (individual, N=78), multi-agent dyads (N=85 dyads, 170 participants), multi-agent triads (N=61 triads, 183 participants)

**Agent constellation:** Group [low confidence] (Single study has a mixed between-subjects design where the decision-making unit itself is either an individual, a dyad, or a triad jointly performing the two-armed bandit task together; no single spec category cleanly covers all three arms (individual = Individual; dyad = Dyadic-interactive; triad = small Group), so Group was chosen as the closest umbrella label for the multi-agent conditions that are the paper's main focus, but this is a judgment call given the mixed design.)

**Topic (LLM generated):** Social exchange; Exploration and exploitation; Cooperation, collaboration and coordination [medium confidence]

**Agent goal:**

- Evaluation: Estimating the action values of the two boxes (Q values, with asymmetric gain/loss learning rates) from +10/-10 outcomes whose probabilities switch twice across 100 choices.
- Action / policy: Choosing (individually or as a dyad/triad) which of two boxes to select on each trial, indexed by the inverse temperature as the exploitation/exploration balance.

**Partner type:** human (Fellow undergraduate participants forming dyads (85) or triads (61); 78 participants worked alone. No deception.)

**Setting:** lab

**Stimuli:** Two boxes (two-armed bandit) with binary reward outcomes (+10 or -10 points); three common objects (shoes, buttons, keys) for the AUT

**Keywords:** risk-taking, exploitation, exploration, Q learning, divergent thinking, loss aversion, computational approach

### Main results and effect sizes

- Main Results:
- For individuals: risk-seeking for gains (μ: β = -10.47, p < 0.01), risk aversion for losses (ν: β = -15.02, p < 0.01), exploitation (inverse temperature β: coefficient = 1.13, p < 0.05), and loss aversion (λ: β = 8.26, p < 0.01) significantly predicted divergent thinking
- For dyads: no significant effects of risk attitudes or inverse temperature on divergent thinking; loss aversion negatively related (λ: β = -6.73, p < 0.05); positive learning rate significant (α+: β = 11.63, p < 0.01)
- For triads: risk aversion for gains (μ: β = 16.02, p < 0.01), risk aversion for losses (ν: β = -13.66, p < 0.01), and exploration (inverse temperature β: coefficient = -0.83, p < 0.10) significantly predicted divergent thinking; negative learning rate significant (α−: β = -14.20, p < 0.01)
- TAB performance (learning efficiency) positively predicted divergent thinking across all group sizes (individuals: β = 0.16, p < 0.10; dyads: β = 0.24, p < 0.05; triads: β = 0.52, p < 0.01)
- Triads outperformed individuals and dyads on divergent thinking (mean AUT: triads = 67.56, dyads = 49.02, individuals = 53.54; Kruskal-Wallis χ² = 7.15, p = 0.03)
- Note: Only Poisson regression coefficients and p-values reported; no standardized effect sizes (Cohen's d, r², η²) provided

**Effect sizes:**

- Main Results:
- For individuals: risk-seeking for gains (μ: β = -10.47, p < 0.01), risk aversion for losses (ν: β = -15.02, p < 0.01), exploitation (inverse temperature β: coefficient = 1.13, p < 0.05), and loss aversion (λ: β = 8.26, p < 0.01) significantly predicted divergent thinking
- For dyads: no significant effects of risk attitudes or inverse temperature on divergent thinking; loss aversion negatively related (λ: β = -6.73, p < 0.05); positive learning rate significant (α+: β = 11.63, p < 0.01)
- For triads: risk aversion for gains (μ: β = 16.02, p < 0.01), risk aversion for losses (ν: β = -13.66, p < 0.01), and exploration (inverse temperature β: coefficient = -0.83, p < 0.10) significantly predicted divergent thinking; negative learning rate significant (α−: β = -14.20, p < 0.01)
- TAB performance (learning efficiency) positively predicted divergent thinking across all group sizes (individuals: β = 0.16, p < 0.10; dyads: β = 0.24, p < 0.05; triads: β = 0.52, p < 0.01)
- Triads outperformed individuals and dyads on divergent thinking (mean AUT: triads = 67.56, dyads = 49.02, individuals = 53.54; Kruskal-Wallis χ² = 7.15, p = 0.03)
- Note: Only Poisson regression coefficients and p-values reported; no standardized effect sizes (Cohen's d, r², η²) provided

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (individuals) / group (dyads, triads) [non-social for individuals; joint for dyads/triads] |
| Source content | outcome (reward feedback: +10 or -10 points) [non-social] |
| Target type | world (which bandit arm yields higher reward) [non-social] |
| Target content | action/policy (optimal choice strategy; exploitation vs. exploration trade-off) [non-social] |

## Algorithmic level

**Winning model:** Q-learning with prospect utility function and asymmetric learning rates (α+, α−, μ, ν, λ, φ, β); 7 free parameters. Only one model tested — no model comparison performed.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** Prediction error learning (reinforcement learning with prospect theory integration)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+ (positive learning rate): mean = 0.47 (pooled); bounded [0, 1]; beta prior
- α− (negative learning rate): mean = 0.48 (pooled); bounded [0, 1]; beta prior
- μ (risk aversion parameter for gains): mean = 0.54 (pooled); non-negative; gamma prior [S — when applied to group decision-making in dyads/triads]
- ν (risk-seeking parameter for losses): mean = 0.49 (pooled); non-negative; gamma prior [S — when applied to group decision-making]
- λ (loss aversion): mean = 0.50 (pooled); non-negative; gamma prior [S — when applied to group decision-making]
- β (inverse temperature; exploitation/exploration ratio): mean = 2.53 (pooled); non-negative; gamma prior [S — when applied to group decision-making]
- φ (autocorrelation control): mean = -5.61 (pooled); unbounded

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha ^{+}\delta (t) + \phi  if \delta (t) \geq  0; Q_i(t) + \alpha ^{-}\delta (t) + \phi  if \delta (t) < 0
$$

**Social parameter(s):** No explicitly social parameter in the model. The same Q-learning model is applied to individual, dyadic, and triadic group behavior without a dedicated social parameter. The group-level application means all parameters implicitly reflect collective decision-making in dyads/triads, but no parameter specifically models social influence.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning with prospect utility | Q-learning | 7 | N/A — single model, no comparison |

**Comparison metric:** N/A — only one model tested; no model comparison performed

**Fitting method:** individual-level-fit (MAP estimation per subject/group)

**Fitted data:** choice behavior (binary choices in two-armed bandit)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (group size (individual vs dyad vs triad) working on a two-armed bandit and creativity task)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults (18–20)

**Sample size:** N = 431 total (171 female); 78 individuals, 170 participants in 85 dyads, 183 participants in 61 triads; age range 18–20 (mean = 18.92, SD = 0.77)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Q-learning parameters were estimated from bandit behavior and entered as predictors of divergent-thinking (AUT) scores in per-group regressions; the sign and significance of parameter effects (e.g., risk-seeking/exploitation for individuals vs risk-aversion/exploration for triads) differed by group size, so parameters correlated with the outcome and were moderated by the group-size manipulation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Results may not generalize across cultural and generational backgrounds
- sample limited to narrow age range (18–20 years) and divergent thinking changes with age
- results depend on specific creativity task (AUT) and learning task (TAB)
- AUT alone is not sufficient for measuring creativity as it consists of convergent and divergent thinking
- learning properties measured through TAB are task-specific

**Future directions (from the paper):**

- The robustness of the results should be further examined in future studies as cultural and generational backgrounds could influence them.
- These possible trends should be verified in future studies comprising a sample with a wide age range and education status, since the sample was limited to a very narrow age range of 18 to 20 years.
- Further investigation is obviously required regarding creativity under collective decision-making and group dynamics.
- One of our future challenges is to integrate the diverse neural processes associated with creativity with these balancing forces in a simple Q-learning framework.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `social_param`: LOW — no explicitly social parameter in the model; the "social" element is only that dyads/triads make collective choices
- `eligibility_flag`: MEDIUM — borderline social learning; the Q-learning model treats groups as single agents with no social learning mechanism
- `learning_mode`: MEDIUM — the learning in the bandit task is essentially non-social; the social context is only in group decision-making, not in what is learned or the learning mechanism
- `effect_size`: LOW — no standardized effect sizes; only unstandardized Poisson regression coefficients reported
- `model_comparison_metric`: HIGH — explicitly N/A, only one model tested

---

Study ID `a02c7c89a2ee718ad_s1` · [Open this study on the review website](../index.html#paper/harada2023a)
