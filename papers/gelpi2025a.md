# Gelpi (2025)

**Belief revision as a socially situated rational process**

Gelpi, R. A. (2025). *Belief revision as a socially situated rational process* [Doctoral dissertation, University of Toronto]. University of Toronto.

2025 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Belief trajectories were best described by a process that carries only a couple of candidate hypotheses at a time, and the order in which conflicting testimony arrived had no consistent effect. Learning from what others say looks like a resource-limited approximation to rational updating rather than the exact computation.

**Research question (LLM generated):** Whether people revise beliefs from a sequence of others' testimony as an ideal Bayesian observer would, or through a limited approximation of it.

**Study focus (LLM generated):** The only Chapter 4 experiment using explicitly SOCIAL testimony: trial-by-trial belief tracking while observing a sequence of judges' votes, with evidence order manipulated to dissociate resource-rational from ideal Bayesian trajectories

**Task description:** Participants read that two films were finalists for a fictional People's Choice Award, one leading in 80% of preliminary polls, and that judges cast votes after privately seeing an audience final vote. They were told either a small minority (10%, Deserving) or the vast majority (90%, Conspiracy) of judges had a personal vendetta against one director, then reported their belief before any evidence and after each judge's vote, with rule-follower and exception votes ordered either Exceptions Last or Exceptions First.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (judges); sequential social testimony (judge votes) |
| Target (learns about) | World; ground truth outcome (which movie truly won audience vote) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (N = 2 particles, k = 1 rejuvenation step are fixed hyperparameters) |
| Y, fit to | choice behavior (belief ratings over trials) |

## Computational level

**Players:** Single agent (participant), multi-target (fictional judges as informants)

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Social cue integration

**Agent goal:**

- Inference: Inferring which of the two films truly won the hidden audience final vote from a sequence of eleven judge votes, given that a stated proportion of judges is conspiring to distort their vote.

**Partner type:** artificial (Judges were fictional agents described in a vignette; there was no real counterpart. 'Artificial' is the closest available value ('none' would understate that a social informant is represented in the task).)

**Setting:** online

**Stimuli:** Text-based scenario descriptions, sequential binary judge votes

### Main results and effect sizes

- Main Results:
- Deserving condition: 49% became more certain vs 36% less certain; Conspiracy: 27% more certain vs 57% less certain (descriptive statistics only, given the smaller sample)
- Effect strongest with Exceptions First: 61% more certain in Deserving, 75% less certain in Conspiracy
- Average belief change was a modest increase, b = 8.04, SE = 4.94, 95% Bayesian CI [-1.70, 17.60]
- No consistent effect of data order (b = 3.64, 95% CI [-15.68, 23.07]) or condition (b = -7.37, 95% CI [-21.68, 6.67])
- The 2-particle / 1-step model best fit choices, outperforming all others (all log BF01 > 22.7)
- Individual fits heterogeneous: 54% best fit by a 2-particle model, 22% by 5 particles, 24% by 10 particles

**Effect sizes:**

- Deserving condition: 49% became more certain vs 36% less certain; Conspiracy: 27% more certain vs 57% less certain (descriptive statistics only, given the smaller sample)
- Effect strongest with Exceptions First: 61% more certain in Deserving, 75% less certain in Conspiracy
- Average belief change was a modest increase, b = 8.04, SE = 4.94, 95% Bayesian CI [-1.70, 17.60]
- No consistent effect of data order (b = 3.64, 95% CI [-15.68, 23.07]) or condition (b = -7.37, 95% CI [-21.68, 6.67])
- The 2-particle / 1-step model best fit choices, outperforming all others (all log BF01 > 22.7)
- Individual fits heterogeneous: 54% best fit by a 2-particle model, 22% by 5 particles, 24% by 10 particles

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (judges as informants) [social] |
| Source content | action/policy (judge votes as testimony) [social] |
| Target type | world (which movie won audience vote) [non-social] |
| Target content | state (world state; ground truth outcome) [non-social] |

## Algorithmic level

**Winning model:** Resource-rational particle filter / SIS with adaptive resampling (N = 2 particles, k = 1 rejuvenation step)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Particle filter (Sequential Importance Sampling with adaptive resampling)

**Class:** Belief updating (resource-rational approximate Bayesian inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- MEDIUM confidence -- no free parameters are fitted; all are fixed hyperparameters. The "model parameters" are hyperparameter choices, not estimated values.

**Update rule (LLM generated):**

$$
w^{(i)}_{t+1} = w^{(i)}_t P(y_t | \theta ^{(i)}_t) / \Sigma _{j=1}^{N} w^{(j)}_t P(y_t | \theta ^{(j)}_t)
$$

**Social term (LLM generated):**

```text
No separate equation: the social variable is the trust node T of the three-node causal model (Figure 3.1a, H → D ← T; 'a trusted source is likely to present evidence that is consistent with the ground truth, but if a source is believed to systematically distort data ... evidence that seemingly contradicts a hypothesis can be explained away', Section 4.3, p. 62); it enters the likelihood P(y_t | θ) of Eq. 3.4 through the conditional probability table P(D | H, T) for the judges' votes (Table C.1)
```

**Social parameter(s):** MEDIUM confidence -- no explicitly social free parameter; trust variable T is part of causal model structure

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Ideal Bayesian (N=1000) | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=2, k=1 | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=2, k=10 | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=5, k=1 | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=5, k=10 | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=10, k=1 | Particle filter / SIS | 0 | BIC / Bayes factor |
| Resource-rational N=10, k=10 | Particle filter / SIS | 0 | BIC / Bayes factor |

**Comparison metric:** BIC, approximate Bayes factor (Kass & Raftery, 1995 criteria)

**Fitting method:** simulate-and-compare (10,000 simulations per parameterization; no parameters fitted directly to data)

**Fitted data:** choice behavior (belief ratings over trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 63 analyzed of 64 in the main-chapter version (1 excluded for not answering all trials), from 147 U.S. adults recruited on Prolific (M_age 35.7, SD 12.3) split across this version and a separate "Varying domains" version (N = 83) reported in Appendix C. Deserving n = 72, Conspiracy n = 75 across both versions. No preregistration URL given for Experiment 3.

**Publication type:** thesis

**Preregistered:** Yes (https://osf.io/8ys4f for model development; https://osf.io/sr5y4 for Experiment 1)

**Code / repository:** not reported

**Limitations (from the paper):**

- Due to the smaller sample size, I report only descriptive statistics for these findings
- as such, the results should be interpreted with caution"
- participants may have perceived judges' testimony as dependent rather than independent, reducing informativeness
- "a mixture of these models captures participants' choices better than assuming that all participants had similar resource constraints

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `ab13df8717184ccee_s3` · [Open this study on the review website](../index.html#paper/gelpi2025a)
