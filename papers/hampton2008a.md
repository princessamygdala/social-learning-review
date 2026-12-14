# Hampton et al. (2008)

**Neural correlates of mentalizing-related computations during strategic interactions in humans**

Hampton, A. N., Bossaerts, P., & O'Doherty, J. P. (2008). Neural correlates of mentalizing-related computations during strategic interactions in humans. *Proceedings of the National Academy of Sciences, 105*(18), 6741-6746. doi:10.1073/pnas.0711099105

2008 · peer-reviewed journal · [DOI: 10.1073/pnas.0711099105](https://doi.org/10.1073/pnas.0711099105)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Strategic behavior is better explained by players representing their own influence on the opponent than by tracking the opponent's past choices alone, and this influence term maps onto superior temporal and dorsomedial prefrontal activity that is distinct from striatal reward errors. Learning about another agent includes representing oneself as a cause of that agent's behavior.

**Research question (LLM generated):** Whether people in competitive interaction learn not only what an opponent does but how their own actions change what the opponent will do next.

**Study focus (LLM generated):** Mentalizing learning; learning about opponent's strategy and how one's own actions influence the opponent's future behavior during competitive strategic interactions.

**Task description:** Two participants play a competitive "inspection game" (generalized matching pennies) in which one player is the "employer" who can inspect or not inspect, and the other is the "employee" who can work or shirk. Payoffs are asymmetric and competitive: when one player wins, the other loses. Players alternate roles across sessions of 100 trials each.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (opponent); opponent's actions and the influence one's own actions have on the opponent's strategy. |
| Target (learns about) | Other (opponent); opponent's strategy/mental state -- specifically, how the opponent adapts behavior in response to one's own actions. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β (exploration), α (learning rate), ω (influence weight) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (dyad), asymmetric (employer vs. employee roles, alternating across sessions)

**Agent constellation:** Dyadic-interactive (Two live human participants play a competitive inspection game (employer vs. employee) against each other, alternating roles across sessions; each player's action directly produces outcomes for both, constituting a genuine live two-way exchange.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Competition; Strategic and recursive reasoning; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting the opponent's next action (inspect/not inspect, or work/shirk) and the expected reward of one's own chosen action, tracked in mOFC, mPFC and right temporal pole.
- Inference: Inferring the opponent's current strategy (their probability of each action) and their beliefs about oneself from the observed action history.
- Evaluation: Computing the expected reward of the chosen action given the anticipated degree of influence, the signal that best fit mPFC and distinguished the influence model from fictitious play and RL.
- Action / policy: Selecting whether to switch or repeat an action to exploit the opponent's expected adaptation; switch versus non-switch expected-value predictions dissociated the influence model from the alternatives in mPFC.
- Simulation / planning: Simulating how one's own current action will change the opponent's strategy on future trials (the influence term), whose update error correlated with bilateral pSTS.

**Partner type:** human (Real human opponents; 16 scanned participants each paired with one of 16 non-scanned participants, pre-screened not to know each other. Roles (employer/employee) alternated across sessions.)

**Setting:** lab

**Stimuli:** Abstract binary choice options (inspect/not inspect; work/shirk), monetary outcomes (0-100 cents per trial)

**Keywords:** computational modeling, decision making, functional MRI, neuroeconomics

### Main results and effect sizes

- Main Results:
- Influence model fit behavior significantly better than RL or fictitious play models (P < 0.005, paired t-test; out-of-sample log-likelihood: Influence = 0.674 +/- 0.004, Fictitious = 0.685 +/- 0.003, RL = 0.687 +/- 0.003 -- lower is better)
- Expected reward signal from influence model correlated with mPFC activity significantly better than RL model (P < 0.005, ROI paired t-test)
- Influence update signal correlated with bilateral pSTS activity (P < 0.05 SVC)
- Prediction error signals correlated with bilateral ventral striatum (z = 4.97 and z = 4.73, P < 0.05 whole-brain corrected)
- Between-subject correlation: degree of influence-based strategizing covaried with influence signal in dmPFC (z = 4.09, P < 0.05 SVC)
- Interregion correlations: mPFC activity at outcome better predicted by linear combination of STS + ventral striatum than either alone (P < 10^-6)
- Switch vs. nonswitch BOLD difference in mPFC for employee > employer (P = 0.02)

**Effect sizes:**

- Main Results:
- Influence model fit behavior significantly better than RL or fictitious play models (P < 0.005, paired t-test; out-of-sample log-likelihood: Influence = 0.674 +/- 0.004, Fictitious = 0.685 +/- 0.003, RL = 0.687 +/- 0.003 -- lower is better)
- Expected reward signal from influence model correlated with mPFC activity significantly better than RL model (P < 0.005, ROI paired t-test)
- Influence update signal correlated with bilateral pSTS activity (P < 0.05 SVC)
- Prediction error signals correlated with bilateral ventral striatum (z = 4.97 and z = 4.73, P < 0.05 whole-brain corrected)
- Between-subject correlation: degree of influence-based strategizing covaried with influence signal in dmPFC (z = 4.09, P < 0.05 SVC)
- Interregion correlations: mPFC activity at outcome better predicted by linear combination of STS + ventral striatum than either alone (P < 10^-6)
- Switch vs. nonswitch BOLD difference in mPFC for employee > employer (P = 0.02)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (opponent) [social] |
| Source content | action/policy (opponent's observed actions and their responsiveness to one's own actions) [social] |
| Target type | other (opponent) [social] |
| Target content | state (mental state; opponent's strategy/intentions and how they are influenced by one's own actions) [social] |

## Algorithmic level

**Winning model:** Influence learning model: p*_{t+1} = p*_t + alpha_1 (P_t - p*_t) + alpha_2 * 4*beta*p*_t(1-p*_t)(Q_t - q**_t). Extends fictitious play with an influence update term tracking how one's own actions change the opponent's strategy. Parameters: alpha_1 (learning rate for opponent's actions), alpha_2 (weighting of influence update), beta (inverse temperature).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Fictitious play with influence extension (augmented belief-based learning)

**Class:** Prediction error learning / belief updating with influence tracking

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate for updating opponent's strategy estimate): Employer = 0.21, Employee = 0.038 [S]
- beta (inverse temperature / exploration-exploitation): Employer = 0.090, Employee = 0.059
- omega (influence weight parameter, alpha_2 in the influence term): Employer = 0.0011, Employee = 0.043 [S]  Note: The supplement Table S1 labels the parameters as beta (exploration), alpha (learning rate), and omega (influence weight). All parameters are social in nature as they govern learning about a social opponent, but omega is the key social parameter as it specifically captures influence on the opponent.

**Update rule (LLM generated):**

```text
p*_{t+1} = p*_t + η_1(P_t − p*_t) − η_2 4βp*_t(1 − p*_t)(Q_t − q**_t); q*_{t+1} = q*_t + η_1(Q_t − q*_t) + η_2 5βq*_t(1 − q*_t)(P_t − p**_t) (SI Methods, Eq. [7]; main text Table 1 writes the influence rule as p*_{t+1} = p*_t + η(P_t − p*_t) − κ(Q_t − q**_t))
```

**Social term (LLM generated):**

```text
Whole rule is over the opponent: prediction error (P_t − p*_t) between the opponent's action and expected strategy, and the influence update η_2 4βp*_t(1 − p*_t)(Q_t − q**_t), with second-order beliefs p**_t = 4/5 − (1/(5β)) log((1 − q*_t)/q*_t), q**_t = 1/2 + (1/(4β)) log((1 − p*_t)/p*_t) (SI Methods, Eqs. [7]-[8])
```

**Social parameter(s):** omega (influence weight) -- captures the degree to which a player's own actions influence the opponent's strategy update. This is the uniquely social parameter that distinguishes the influence model from standard fictitious play.

**Social parameter, fitted value:** alpha = 0.21

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Reinforcement Learning (RL) | Rescorla-Wagner | 2 | log-likelihood (out-of-sample) |
| Fictitious Play | Fictitious play (belief-based) | 2 | log-likelihood (out-of-sample) |
| RL + Fictitious (EWA) | Experience-weighted attraction | 3 | log-likelihood (out-of-sample) |
| Influence Model | Fictitious play with influence extension | 3 | log-likelihood (out-of-sample) |

**Comparison metric:** Log-likelihood (out-of-sample cross-validation: trained on first 70 trials, tested on last 30)

**Fitting method:** individual-level-fit (parameters fitted by maximizing logistic log-likelihood across all subjects simultaneously, with separate parameters for employer and employee roles)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- expected value from influence model used as parametric modulator at choice onset; prediction error and influence update signals used as parametric modulators at outcome.

**Analysis type:** both (whole-brain voxel-wise comparisons with small-volume correction for mentalizing network regions derived from Frith & Frith 2003 meta-analysis; plus ROI analysis in 8-mm sphere in mPFC)

**Contrasts:**

- Expected reward (influence model) at time of choice: mOFC (0, 36, -21
- z = 3.56), mPFC (-3, 63, 15
- z = 3.29, P < 0.05 SVC), right temporal pole (42, 15, -39
- z = 3.98)
- Influence model > RL model expected reward: mid-to-dorsal mPFC (-3, 57, 12
- z = 3.11, P < 0.05 SVC)
- Influence update signal at outcome: bilateral STS (-57, -54, 0
- z = 3.32 and 60, -54, 9
- z = 3.35, both P < 0.05 SVC)
- Between-subject influence covariation: dmPFC (-3, 51, 24
- z = 4.09, P < 0.05 SVC)
- Prediction error at outcome: bilateral ventral striatum (9, 6, -18
- z = 4.97 and -9, 9, -18
- z = 4.73, both P < 0.05 whole-brain corrected), mPFC (-9, 57, 6
- z = 4.35), paracingulate cortex (12, 36, 18
- z = 4.62)

**Key regions:** VS, striatum, mPFC, dmPFC, OFC, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, STS, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| mOFC (expected value, influence model) | 0 | 36 | -21 |
| mPFC (expected value, influence model) | -3 | 63 | 15 |
| Right temporal pole (expected value) | 42 | 15 | -39 |
| mPFC (influence > RL expected value) | -3 | 57 | 12 |
| Left STS (influence update) | -57 | -54 | 0 |
| Right STS (influence update) | 60 | -54 | 9 |
| dmPFC (between-subject influence covariation) | -3 | 51 | 24 |
| Right ventral striatum (prediction error) | 9 | 6 | -18 |
| Left ventral striatum (prediction error) | -9 | 9 | -18 |
| mPFC (prediction error) | -9 | 57 | 6 |
| Paracingulate cortex (prediction error) | 12 | 36 | 18 |

## Study methodology, limitations and future directions

**Study design:** experiment (two-player competitive inspection game (generalized matching pennies) with alternating employer/employee roles; model-based fMRI)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 32 total (16 scanned, 16 played outside scanner in pairs); one pair excluded for collusion, leaving N = 30 for behavioral analyses and N = 15 for fMRI. Age: 25 +/- 1 years; 7 female among scanned subjects.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Model signals were used as parametric fMRI regressors characterizing behavior/brain; influence-model expected value tracked mPFC, influence-update signal tracked pSTS, RL prediction error tracked ventral striatum. No experimental factor manipulated a parameter.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: humans always faced real human opponents, leaving open whether similar mechanisms engage when playing adaptive non-human computers
- unclear whether other animals besides humans have the capacity for sophisticated strategic computations of this sort
- the study addresses how players understand the effects of influencing the opponent but not how they could use that knowledge to alter the opponent's behavior to receive bigger future rewards (e.g., reputation building, teaching, or Stackelberg strategies).

**Future directions (from the paper):**

- A key outstanding issue is how they could use that knowledge to alter the opponent's behavior so as to receive bigger future rewards, such as reputation building and teaching, or Stackelberg strategies, in which one player commits to a certain strategy and forces the other player to follow suit.
- An interesting question for further study would be whether similar mechanisms are engaged in these areas when subjects are playing an intelligently adaptive but non-human computer.
- Another open question is whether other animals besides humans have the capacity for sophisticated strategic computations of this sort, or whether the capacity to engage in such high-level strategies is a uniquely human trait.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence -- parameters reported in supplement Table S1, but the paper fits parameters simultaneously across all subjects rather than reporting individual-level distributions. The labels (alpha, beta, omega) are inferred from context matching the supplement table ordering to the model equations.
- effect_size: MEDIUM confidence -- effect sizes are reported as z-scores and p-values from SPM analyses; no standard effect size measures (Cohen's d, r, etc.) for behavioral model comparisons.
- wc_guidelines rule 8: MEDIUM confidence -- scored as Partial based on Fig. 1D showing model-predicted vs. actual choice probabilities, which serves as an informal validation but is not a formal posterior predictive check.

---

Study ID `afdcf5615fc28780d_s1` · [Open this study on the review website](../index.html#paper/hampton2008a)
