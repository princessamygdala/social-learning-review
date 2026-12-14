# Khalvati (2021), Study 2 of 2

**A computational framework for modeling belief-based decision making**

Khalvati, K. (2021). *A computational framework for modeling belief-based decision making* [Doctoral dissertation, University of Washington]. University of Washington.

2021 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](khalvati2021a.md) · Study 2

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Most participants reached agreement by inferring the group's average preference and moving toward it, without modeling how their own choices would influence others. The minority who did reason about their influence obtained their preferred outcome more often, so conformity is the common strategy even though it is not the most effective one.

**Research question (LLM generated):** How members of a group converge on unanimous consensus, and how deeply they reason about the other members while doing so.

**Study focus (LLM generated):** Collective decision making; conformity; multi-level theory of mind

**Task description:** Groups of 4 or 6 players repeatedly chose between two options until unanimous consensus was reached; after each round players saw others' anonymous choices, with the game ending after round 10 with 25% probability per round if no consensus.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; anonymous choices of other group members each round |
| Target (learns about) | group; average group member's preference for each option (θ) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | λ (decay rate) |
| θ, social parameter | α₁ |
| Y, fit to | choice behavior (binary contribute/free-ride or option A/B choices each round) |

## Computational level

**Players:** Multi-agent (groups of 4 or 6), symmetric (anonymous)

**Agent constellation:** Group (Groups of 4 or 6 anonymous players simultaneously make choices toward unanimous consensus; no explicit graph/network structure is manipulated.)

**Topic (LLM generated):** Norms, conformity and collective influence; Mentalizing and social inference; Collective decision-making; Conformity and majority influence; Strategic and recursive reasoning

**Agent goal:**

- Prediction: Predicting how many of the other group members will pick option 1 on the next round, from the Beta belief (alpha_t, beta_t) over an average member's choice probability.
- Inference: Inferring theta, the average group member's preference for each option, given that each player's private BDM-auction valuation of the two items is unobserved.
- Action / policy: Choosing which of the two presented options to vote for each round, trading off holding out for one's own higher-valued item against securing consensus.
- Simulation / planning: Planning over remaining rounds in a POMDP that includes the 25% per-round chance of the game terminating without reward after round 10, with level-k players simulating level-(k-1) players split into two preference groups.

**Partner type:** human (Three or five real co-players per game whose individual choices were shown anonymously as red dot counts under each option; data re-analyzed from a published consensus decision-making experiment.)

**Setting:** unclear

**Stimuli:** Two consumer items (valued \$0-\$4 via BDM auction), visual display of others' choices as colored dots

### Main results and effect sizes

- Main Results:
- Level-0 ToM fitting accuracy: 78.0% (SD=0.093); level-1: 72.3% (SD=0.126)
- Mixed model (level 0+1) fitting accuracy: 79.1% (SD=0.092); LOOCV: 77.3% (SD=0.096)
- Q-learning fitting accuracy: 61.9% (SD=0.131), significantly worse than level-0 (Wilcoxon p=3.1e-16) and level-1 (p=2.3e-11)
- Q-learning LOOCV: 49.7% (SD=0.128), significantly worse than mixed model (p=9.9e-21)
- Level-1 ToM subjects obtained preferred choice 52.2% (SD=0.138) vs level-0 subjects 45.3% (SD=0.150); Mann-Whitney p=.011

**Effect sizes:**

- Effect sizes are reported as t-statistics and CIs but not as standardized effect sizes (Cohen's d, etc.). MEDIUM confidence.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other players, anonymous) [social] |
| Source content | action/policy (choice of option each round) [social] |
| Target type | group (average group member's preference) [social] |
| Target content | state (mental state; group preference parameter θ) [social] |

## Algorithmic level

**Winning model:** Level-0 ToM (Bayesian conformity, HMM formulation) best or equally good for 82/120 subjects (fit 78.0%, SD .093) vs level-1 (72.3%, SD .126); mixed level-0 + level-1 model best overall (fit 79.1%, LOOCV 77.3%); 1 free parameter, the decay rate lambda.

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
α_{t+1} = λ α_t + m_t and β_{t+1} = λ β_t + N − m_t, where m_t is the number of a1 actions in round t and 0 ≤ λ ≤ 1 is the decay rate; at round t the player chooses a1 with probability α_t/(α_t + β_t) (Section 6.2.1 'Bayesian conformity', p. 91–92)
```

**Social term (LLM generated):**

$$
P(m | \theta ) = C(N, m) \theta ^m (1 - \theta )^{N-m}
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

**Sample size:** N = 120; each played 40 games (20 in groups of 6, 20 in groups of 4); only games lasting more than one round analyzed. Secondary data from Suzuki et al. (2015), Neuron.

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
| Algorithmic | structural; source+target |
| Neural | no imaging |

---

Study ID `a9954ad15eee76513_s3` · [Open this study on the review website](../index.html#paper/khalvati2021b)
