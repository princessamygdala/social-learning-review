# Khalvati (2021), Study 1 of 2

**A computational framework for modeling belief-based decision making**

Khalvati, K. (2021). *A computational framework for modeling belief-based decision making* [Doctoral dissertation, University of Washington]. University of Washington.

2021 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](khalvati2021b.md)

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Choices were better captured by models in which players infer their neighbors' cooperative tendency and anticipate how their own actions will be interpreted, and players who reasoned one step deeper earned more. Recursive social inference is not merely a description of what people do but carries a practical advantage in sustaining group cooperation.

**Research question (LLM generated):** Whether repeated cooperation with neighbors in a network is better described by recursive reasoning about what those neighbors believe than by reinforcement learning over past payoffs.

**Study focus (LLM generated):** Cooperation learning; collective decision making; multi-level theory of mind in prisoner's dilemma

**Task description:** 144 participants played a 50-round prisoner's dilemma on a 4x4 lattice with 4 neighbors, choosing blue (cooperate) or yellow (defect) each round; in one session only actions were visible, in another both actions and rewards of neighbors were shown.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; neighbors' cooperation/defection choices (and rewards in one condition) |
| Target (learns about) | group; neighbors' average cooperation tendency (θ) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α1 (prior cooperation count), β1 (prior defection count), γ (decay rate) |
| θ, social parameter | α₁ |
| Y, fit to | choice behavior (binary contribute/free-ride or option A/B choices each round) |

## Computational level

**Players:** Multi-agent (lattice of 16 players), 4 direct neighbors per player

**Agent constellation:** Network (Prisoner's dilemma played on an explicit 4x4 lattice with each player having exactly 4 fixed neighbors; connectivity structure is central to the task and model, matching the Network category.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Norms, conformity and collective influence; Reciprocity; Cooperation, collaboration and coordination; Strategic and recursive reasoning; Conformity and majority influence

**Agent goal:**

- Prediction: Predicting how many of the four neighbors will choose blue (cooperate) on the next round, from the Beta belief over the average neighbor's cooperation probability theta.
- Inference: Inferring theta, the intention of an average neighbor to cooperate, and at higher ToM levels inferring the beliefs and reasoning depth of those neighbors.
- Action / policy: Choosing blue (cooperate) or yellow (defect) each round so as to maximize expected cumulative reward given the belief about neighbors.
- Simulation / planning: Solving a POMDP over the remaining rounds (horizon H = 85) in which one's own current choice changes neighbors' future beliefs and hence their future cooperation, with level-k agents simulating level-(k-1) agents.

**Partner type:** human (Four real human neighbors per player in a 4x4 connected lattice with von Neumann neighborhood; data re-analyzed from a published spatial Prisoner's Dilemma experiment.)

**Setting:** unclear

**Stimuli:** Binary choice (blue/yellow), feedback on neighbors' actions (and rewards in one condition)

### Main results and effect sizes

- Main Results:
- Level-0 fitting accuracy: 77.8% (SD=0.127, actions-only session) and 78.2% (SD=0.119, actions+reward session)
- Level-1 fitting accuracy: 83.3% (SD=0.092, actions-only) and 83.2% (SD=0.093, actions+reward)
- Mixed model (level 1+2) fitting accuracy: 85.4% (SD=0.088), significantly better than RL model 79.0% (SD=0.117); Mann-Whitney p=1.2e-6
- Higher-ToM subjects (level 2+) gained significantly more reward in actions-only session (Mann-Whitney p=0.0006 for level-2)
- No significant reward difference between sessions for level-1 subjects (p=0.35)

**Effect sizes:**

- Effect sizes are reported as t-statistics and CIs but not as standardized effect sizes (Cohen's d, etc.). MEDIUM confidence.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (4 neighbors in a lattice) [social] |
| Source content | action/policy (cooperation/defection choices each round) [social] |
| Target type | group (neighbors' cooperation tendency) [social] |
| Target content | state (mental state; cooperativeness parameter θ) [social] |

## Algorithmic level

**Winning model:** Multi-level Bayesian ToM POMDP; level-1 and level-2 win (mixed level-1+2 fitting accuracy 85.4%, SD .088, vs model-free RL 79.0%, SD .117; Mann-Whitney p = 1.2e-06); free params alpha_1, beta_1, gamma per level. Level-3 better for 47 subjects but almost always by only one extra round; no LOOCV possible.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** POMDP

**Class:** Belief updating / utility maximization / theory of mind modeling

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α₁ [S]: Prior belief parameter representing expected contributions/cooperation; integer 1-200; mean fitted value ~40-120 range for (α₁+β₁)/2; ratio α₁/β₁ between 0.5-2 for most subjects
- β₁ [S]: Prior belief parameter representing expected free-rides/defection; integer 1-200
- γ (or λ): Decay rate for belief updating; range 0-1 with precision 0.01; median 0.97, mean 0.93 (Study 1); reflects weight of prior vs recent observations
- (Consensus task only: λ tested at {0, 0.25, 0.5, 0.75, 1})

**Update rule (LLM generated):**

```text
Let the player's belief be Beta(α, β). If m other players choose a1, the belief of the player in the next round would be Beta(γα + m + 1, γβ + N − 1 − m) if their own action is also a1. However, the belief would be Beta(γα + m, γβ + N − m) if the player's own action is a2 (Section 6.2.2 'Meta-Bayesian Conformity', p. 93; γ = decay rate); level-k transition: if π*_{k−1, t} = a1 the next state is (λα + N, λβ, t + 1) for action a1 and (λα + N − 1, λβ + 1, t + 1) for a2 (Section 6.6 Methods 'Higher levels of ToM', p. 111)
```

**Social term (LLM generated):**

$$
R((\alpha , \beta , t), a) = R((N - 1) I(\pi *_{k-1,t} = a1), a)
$$

**Social parameter(s):** α₁ and β₁ — represent the agent's prior belief about the cooperativeness of the group (average probability of contribution/cooperation by a group member). The ratio α₁/β₁ captures optimism about group cooperation. γ/λ — decay rate controlling how quickly the agent updates beliefs about group behavior.

**Social parameter, fitted value:** α₁

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| POMDP (belief-based) | POMDP/Bayesian | 3 | fitting accuracy + LOOCV |
| Q-learning (model-free RL) | Q-learning | 5 | fitting accuracy + LOOCV |
| Linear two-factor descriptive model | logistic regression | 3 | fitting accuracy + LOOCV |
| Static prior POMDP (no updating) | POMDP/Bayesian | 3 | fitting accuracy |
| Level-0 ToM (Bayesian conformity) | HMM/Bayesian | 1-3 | fitting accuracy + LOOCV |
| Level-1 ToM (POMDP) | POMDP/Bayesian | 1-3 | fitting accuracy + LOOCV |
| Level-2 ToM (POMDP) | POMDP/Bayesian | 1-3 | fitting accuracy + LOOCV |
| Level-3 ToM (POMDP) | POMDP/Bayesian | 1-3 | fitting accuracy + LOOCV |
| Level-4 ToM (POMDP, PD only) | POMDP/Bayesian | 1-3 | fitting accuracy |
| Q-learning (model-free RL) | Q-learning | 3-4 | fitting accuracy + LOOCV |

**Comparison metric:** Only prediction accuracy used, no information-theoretic criteria (BIC/AIC). HIGH confidence this is all that was reported.

**Fitting method:** individual-level-fit (grid search over parameter space for each subject; action-by-action prediction)

**Fitted data:** choice behavior (binary contribute/free-ride or option A/B choices each round)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A — no neuroimaging. HIGH confidence.

## Study methodology, limitations and future directions

**Study design:** experiment (group decision-making game structure (multi-round public goods game, volunteer's dilemma, consensus decision, prisoner's dilemma) modeled across levels of theory of mind)

**Field of study:** Cognitive science

**Method:** behavioral

**Population:** healthy adults (M=22.97)

**Sample size:** N = 144 total, in two between-subject sessions: n = 80 (neighbors' actions + rewards visible) and n = 64 (actions only); each participant took part in one session only. Secondary data from Grujic & Lenaerts (2020).

**Publication type:** thesis

**Preregistered:** Not reported

**Role of modeling:** characterization (POMDP parameters were distributed across subjects and predicted choices, with higher theory-of-mind levels accounting for conformity in larger groups.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Mimicking human behavior does not guarantee that POMDP (or any model) is being implemented in the brain"
- framework assumes same prior across games for each subject
- subjects might explore before exploiting in early rounds (active inference not modeled)
- "mind of the average group member" assumption may break down when there is large variance between individuals
- computational cost of higher ToM levels is not penalized in model comparison
- combining computational approach with neuroimaging is "the most promising domain yet to be explored.

**Future directions (from the paper):**

- framework more useful in tasks with asymmetric reward/prior distribution
- change cost of observation gathering via stimulus properties or multiple tasks
- test different social games on the same subjects
- combine computational approach with neuroimaging to correlate beliefs with neural activity
- use group decision making framework to investigate neuropsychiatric diseases
- validate the model in animal and human experiments

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target |
| Neural | no imaging |

---

Study ID `a9954ad15eee76513_s2` · [Open this study on the review website](../index.html#paper/khalvati2021a)
