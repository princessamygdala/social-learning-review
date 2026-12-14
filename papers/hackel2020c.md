# Hackel et al. (2020)

**Shifting prosocial intuitions: Neurocognitive evidence for a value-based account of group-based cooperation**

Hackel, L. M., Wills, J. A., & Van Bavel, J. J. (2020). Shifting prosocial intuitions: Neurocognitive evidence for a value-based account of group-based cooperation. *Social Cognitive and Affective Neuroscience*, *15*(4), 371–381. https://doi.org/10.1093/scan/nsaa055

2020 · peer-reviewed journal · [DOI: 10.1093/scan/nsaa055](https://doi.org/10.1093/scan/nsaa055) · [code/repository](https://osf.io/hfngs/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Cooperation reflects a valuation process that is already tilted by disposition, with prosocial and selfish people showing opposite value signals for the same act of giving. Learned group norms do not overwrite that tilt: they move behavior by recruiting control-related prefrontal activity and its coupling with valuation when the norm and the person's default disagree, while expectations about how many others will give are tracked separately.

**Research question (LLM generated):** Whether learning that a group tends to cooperate changes cooperation by changing what people value, and how learned norms interact with a person's own prosocial or selfish disposition.

**Study focus (LLM generated):** Cooperation learning / norm learning — How prosocial tendencies and descriptive social norms shape the neural value computations underlying cooperation in a public goods game.

**Task description:** Participants played one-shot public goods games (PGGs) with students from two fictitious universities while undergoing fMRI. In each trial, participants chose to give \$8 to a group pot (doubled and split 4 ways) or keep it, then received feedback about the other three players' decisions, with one university having 70% givers (prosocial norm) and the other 30% (antisocial norm).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group members); action/policy (cooperation/defection decisions providing descriptive norm information) |
| Target (learns about) | Group (university groups); state (descriptive cooperation norms / expected number of givers) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), d (learning-rate decay), c (constant term), β (weight on expected number of givers) |
| θ, social parameter | beta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 other players per trial; 2 groups/universities)

**Agent constellation:** Group (One-shot Public Goods Games with 3 co-players per trial from one of two fictitious universities; simultaneous multi-partner exposure without an explicit network/graph or hierarchy structure.)

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Groups, identity and social structure; Norm learning; Cooperation, collaboration and coordination; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting how many of the three co-players from the current university will contribute to the pot on this trial.
- Evaluation: Valuing giving vs keeping given one's own prosocial tendency and the prevailing group norm (tested as vmPFC value signals and dlPFC-vmPFC connectivity).
- Action / policy: Choosing to give the \$8 to the group pot or keep it on each one-shot public goods trial.

**Partner type:** artificial (Feedback about three co-players per trial was scripted by the experimenters to realize fixed 70%/30% giving base rates for two fictitious universities; participants were told the responses came from real students.)

**Setting:** lab

**Stimuli:** University emblems, binary give/keep decisions, monetary outcome feedback showing each player's contribution and payout

**Keywords:** cooperation, fMRI, preferences, norms, prosocial, social neuroscience

### Main results and effect sizes

- Main Results:
- Prosociality x Decision interaction in vmPFC: prosocial participants showed greater vmPFC for give vs keep, selfish participants the reverse (t(33) = 4.99, k = 53, p_cluster < .001)
- Keep > Give x Prosociality in right dlPFC: selfish participants showed greater dlPFC when cooperating, prosocial participants when free-riding (k = 13, p_cluster = .050)
- dlPFC-vmPFC connectivity moderated by prosociality: greater connectivity for non-dominant choices (r(33) = -0.23, bootstrapped 95% CI: [-0.56, -0.04])
- Norm detection moderated dlPFC-vmPFC connectivity during deviant decisions (r(33) = 0.50, bootstrapped 95% CI: [0.22, 0.69])
- dlPFC-vmPFC connectivity during deviant decisions predicted norm-compliant cooperation (OR = 1.97, 95% CI: [1.26, 3.10], Wald chi-squared(1) = 8.72)
- Descriptive norms impacted cooperation: more cooperation with prosocial school (OR = 2.15, Wald chi-squared(1) = 26.4)
- Norm detection effect on cooperation (d = 0.67)
- Expected number of givers (from computational model) associated with rTPJ activation (peak z = 4.59, k = 55)
- Emotional preference replication: vmPFC (t(33) = 5.33, k = 101); dlPFC (t(33) = 5.62, k = 36)

**Effect sizes:**

- Main Results:
- Prosociality x Decision interaction in vmPFC: prosocial participants showed greater vmPFC for give vs keep, selfish participants the reverse (t(33) = 4.99, k = 53, p_cluster < .001)
- Keep > Give x Prosociality in right dlPFC: selfish participants showed greater dlPFC when cooperating, prosocial participants when free-riding (k = 13, p_cluster = .050)
- dlPFC-vmPFC connectivity moderated by prosociality: greater connectivity for non-dominant choices (r(33) = -0.23, bootstrapped 95% CI: [-0.56, -0.04])
- Norm detection moderated dlPFC-vmPFC connectivity during deviant decisions (r(33) = 0.50, bootstrapped 95% CI: [0.22, 0.69])
- dlPFC-vmPFC connectivity during deviant decisions predicted norm-compliant cooperation (OR = 1.97, 95% CI: [1.26, 3.10], Wald chi-squared(1) = 8.72)
- Descriptive norms impacted cooperation: more cooperation with prosocial school (OR = 2.15, Wald chi-squared(1) = 26.4)
- Norm detection effect on cooperation (d = 0.67)
- Expected number of givers (from computational model) associated with rTPJ activation (peak z = 4.59, k = 55)
- Emotional preference replication: vmPFC (t(33) = 5.33, k = 101); dlPFC (t(33) = 5.62, k = 36)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members from fictitious universities) [social] |
| Source content | action/policy (cooperation vs. defection decisions of other players) [social] |
| Target type | group (university group norms of cooperation) [social] |
| Target content | state (descriptive norms; expected cooperation rate of each group) [social] |

## Algorithmic level

**Winning model:** Delta-rule learning model with decaying learning rate (alpha, decay d, constant c, choice weight beta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (alpha): learning rate; best-fitting group estimate = 1- d: learning rate decay parameter (0-1); best-fitting group estimate = 0.7- c: constant term; best-fitting group estimate = 0.94- beta: weight on expected number of givers; best-fitting group estimate = 0.80

**Update rule (LLM generated):**

$$
G_t = G_{t-1} + \alpha \delta
$$

**Social term (LLM generated):**

```text
The learned quantity G is 'the expected number of givers' from the other group members, updated from the observed Number of Givers (Eq. 2–3), with separate estimates of G held for each university (Methods, p. 374); β is a weight on the expected number of givers in the choice rule (Eq. 1)
```

**Social parameter(s):** beta — weight on the expected number of givers (social expectations about group cooperation); the entire model is inherently social as it tracks expectations of others' cooperation.

**Social parameter, fitted value:** beta = 1

### Model comparison

- [{"name": "Delta-rule with decaying learning rate", "family": "Rescorla-Wagner", "n_params": 4, "metric": "MLE"}]
- Note: Only one model reported. No formal model comparison was conducted.

**Comparison metric:** N/A — only one model tested; parameters fit via maximum likelihood estimation (MLE) at group level (fixed effects).

**Fitting method:** group-level-fit (fixed effects; all participants fit simultaneously due to some participants having invariant choices)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + univariate GLM + PPI

**Analysis type:** both (ROI with small volume corrections for vmPFC/dlPFC analyses; whole-brain corrected for computational model parametric modulator analysis)

**Contrasts:**

- Give > Keep x Mean Cooperation (vmPFC): prosociality moderates value signal (t(33) = 4.99, k = 53)
- Keep > Give x Mean Cooperation (right dlPFC): prosociality moderates executive control (k = 13)
- PPI: right dlPFC-vmPFC connectivity x prosociality during Give vs Keep (r = -0.23)
- PPI: right dlPFC-vmPFC connectivity x norm detection during deviant vs compliant decisions (r = 0.50)
- Parametric modulator: expected number of givers during choice (rTPJ
- z = 4.59, k = 55)

**Key regions:** vmPFC, mPFC, dlPFC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, ACC, dlPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| vmPFC (Give > Keep x Cooperation) | -3 | 53 | -17 |
| vmPFC (Give > Keep x Cooperation, cluster 2) | 0 | 44 | -5 |
| vmPFC (Give > Keep x Cooperation, cluster 3) | 6 | 56 | -8 |
| vmPFC (secondary cluster) | -3 | 26 | -2 |
| vmPFC (secondary cluster) | 0 | 14 | -2 |
| Right dlPFC (Keep > Give x Cooperation) | 45 | 38 | 25 |
| Right dlPFC (Keep > Give x Cooperation, cluster 2) | 45 | 20 | 25 |
| Right TPJ (expected number of givers) | 63 | -37 | 34 |

## Study methodology, limitations and future directions

**Study design:** experiment (descriptive social norm (prosocial 70% vs antisocial 30% cooperation feedback from fictitious universities))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** undergraduates (M=20.85 (SD=2.60))

**Sample size:** N = 47 recruited (32 female); N = 42 after exclusions; N = 35 for main fMRI prosociality analyses (7 excluded for invariant choices); N = 34 for norm analyses. Ages M = 20.85, SD = 2.60. University students from 16 northeastern colleges.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (exclusion criteria defined prior to data collection, but no formal preregistration mentioned)

**Role of modeling:** mediator / correlate (The RL model tracked each participant's trial-by-trial expected number of cooperators for each norm group, and this model-derived expectation correlated with right TPJ activity during choice.)

**Code / repository:** [https://osf.io/hfngs/](https://osf.io/hfngs/)

**Limitations (from the paper):**

- We found no clear evidence that decisions to conform were more valued than decisions to deviate"
- "we did not observe any activation in vmPFC or the ventral striatum" for prediction errors — authors speculate "limitations in our task design contributed to this null result" noting "our task involves only four discrete feedback outcomes and may be insufficiently sensitive to detect this variability"
- "cooperation is complex and draws on a widely distributed network of neural systems" beyond vmPFC and dlPFC
- the computational model was fit at group level because "some subjects had no variability in their choices"
- "small variations in learning rates do not generally change the conclusions of this sort of fMRI analysis

**Future directions (from the paper):**

- Our findings raise questions about how people model the dynamic shifts in norms that vary over time and between groups.
- In conclusion, more flexible models are needed to specify when, and for whom, cooperation is intuitive or deliberative.
- Cooperation is complex and draws on a widely distributed network of neural systems
- for instance, other reward-related regions, such as caudate, are involved in prosocial choices and may show differential patterns of activation across individuals with strong vs weak prosocial preferences.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- all_models_tested: LOW confidence — only one model tested, no alternatives compared; unclear if other models were considered
- model_params (alpha = 1): MEDIUM confidence — ceiling value directly reported in Table S2 but raises questions about parameter identifiability
- analysis_type: HIGH confidence — explicitly stated as ROI with small volume corrections for primary analyses and whole-brain corrected for computational model analysis

---

Study ID `ac2232886939a29e2_s1` · [Open this study on the review website](../index.html#paper/hackel2020c)
