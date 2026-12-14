# Levorsen et al. (2021)

**Testing the reinforcement learning hypothesis of social conformity**

Levorsen, M., Ito, A., Suzuki, S., & Izuma, K. (2021). Testing the reinforcement learning hypothesis of social conformity. *Human Brain Mapping*, *42*(5), 1328–1342. https://doi.org/10.1002/hbm.25296

2021 · peer-reviewed journal · [DOI: 10.1002/hbm.25296](https://doi.org/10.1002/hbm.25296)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Conflict with the group and reward prediction error activated overlapping regions on average, but multivariate analyses showed the underlying activity patterns were distinguishable rather than shared, and individual conformity was unrelated to individual learning rate. Overlap in averaged activation is weak evidence for a common mechanism, and the reinforcement learning account of conformity was not supported.

**Research question (LLM generated):** Whether conforming to a group opinion relies on the same neural mechanism as reinforcement learning from reward.

**Study focus (LLM generated):** Social conformity — testing whether social conformity and nonsocial reinforcement learning share a common neural mechanism

**Task description:** In the social conformity task, participants rated the attractiveness of female faces on a 10-point scale and then observed group ratings that were systematically manipulated to differ from their own; they later re-rated the faces without group feedback to measure conformity. In the reinforcement learning task, participants chose between two slot machines with drifting reward probabilities to maximize wins.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group opinion (social conformity task); reward outcome on chosen slot machine (RL task) |
| Target (learns about) | Own attractiveness preferences / alignment with group (social conformity task); reward probabilities of slot machines (RL task) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature) |
| Y, fit to | choice behavior (RL task only) |

## Computational level

**Players:** Single agent (participant), group context (fictitious group of university students providing ratings in conformity task); single agent (participant) in RL task

**Agent constellation:** Group [medium confidence] (The single study combines a social conformity task, in which the participant passively observes a rating attributed to 'another group of people' (crowd feedback, no live back-and-forth), with a separate individual (non-social) reinforcement learning slot-machine task used as a within-subject control/comparison. Coded as Group because that is the socially-relevant paradigm central to the paper's hypothesis; the RL task itself would be Individual in isolation.)

**Topic (LLM generated):** Norms, conformity and collective influence; Conformity and majority influence

**Agent goal:**

- Prediction: In the reinforcement-learning task, predicting which of two slot machines will pay out under gradually drifting reward probabilities, yielding signed and unsigned reward prediction errors used as the comparison signals.
- Evaluation: Rating the attractiveness of 100 female faces on a 10-point scale and revising those evaluations toward the group mean at the later unannounced re-rating.

**Partner type:** artificial (Group ratings were presented as the mean rating of other University of Southampton students but were systematically manipulated (matching the participant on only 17.5-25% of trials, deviating by at most 3 points otherwise); two participants who explicitly disbelieved the group ratings were excluded.)

**Setting:** lab

**Stimuli:** Female face photographs (100 Caucasian women), 10-point attractiveness scale, group ratings (social conformity task); colored slot machine images with binary win/loss outcomes (reinforcement learning task)

**Keywords:** fMRI, MVPA, prediction error, reinforcement learning, social conformity

### Main results and effect sizes

- Significant social conformity effect: second ratings influenced by group rating after controlling for regression-to-mean (t[24] = 2.18, p = .02, d = 0.43)
- Significant regression-to-mean effect (t[24] = -15.81, p < .001, d = 3.16)
- RL task: participants selected higher-probability option 59.9% of trials, significantly above chance (t[24] = 6.22, p < .001, d = 1.24)
- BMS: RL model had 100% exceedance probability over fixed-probability model
- No correlation between conformity effects and learning rate (r[23] = -.09, p = .66)
- Univariate fMRI: Activation overlaps in pMFC, bilateral insula (social conflict + unsigned PE), and striatum (social conflict + signed PE)
- Correlation-based MVPA: No significant positive correlations in any of the 7 overlapped regions (all ps > .41)
- Classifier-based MVPA: dmPFC (accuracy = 59%, p = .004) and right putamen (accuracy = 56%, p = .016) showed significantly distinct patterns between social conflict and prediction error
- Searchlight MVPA: 9 significant clusters showing distinct (not shared) patterns; no clusters showing shared patterns

**Effect sizes:**

- d = 0.43 (conformity effect), d = 3.16 (regression-to-mean), d = 1.24 (RL above chance), exceedance probability = 100% (RL model vs. fixed model), MVPA classification accuracies: 59% dmPFC, 56% right putamen (both significantly above 50%)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward win/loss in RL task) [non-social] |
| Target type | world (slot machine reward probabilities) [non-social] |
| Target content | outcome (expected reward value) [non-social] |

## Algorithmic level

**Winning model:** Q-learning (1 α, 1 β; MAP estimation with Beta(2,2) prior on α, Gamma(2,3) prior on β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): constrained 0–1, Beta(2,2) prior; fitted values not reported [S: No — applies to RL task only]
- β (inverse temperature): constrained positive, Gamma(2,3) prior; fitted values not reported  Note: The computational model was applied to the reinforcement learning task only, not to the social conformity task. The social conformity effect was assessed via multiple regression (gap and first rating predicting rating change), not via a computational model. No social parameters were estimated.

**Update rule (LLM generated):**

```text
δ = R − Q(A); Q(A) ← Q(A) + αδ, 'where R denotes the reward outcome (coded 1 for reward and 0 for no reward)' and 'the parameter α is the learning rate'; choice q(A) = 1/[1 + exp(−β(Q(A) − Q(B)))] [Section 2.6 'Computational model', Hum Brain Mapp 42: 1331-1332]
```

**Social parameter(s):** None — the computational model was fit only to the nonsocial RL task. The social conformity task used regression analysis, not a computational model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning model | Q-learning | 2 | Laplace approximated log model evidence / BMS |
| Fixed-probability model | Descriptive | 1 | Laplace approximated log model evidence / BMS |

**Comparison metric:** Laplace approximated log model evidence with Bayesian Model Selection (BMS; random effects)

**Fitting method:** individual-level-fit (MAP estimation per participant)

**Fitted data:** choice behavior (RL task only)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + MVPA (correlation-based and classifier-based)

**Analysis type:** both (ROI-based within anatomical ROIs + whole-brain outside ROIs)

**Contrasts:**

- Social conformity task: absolute gap (|participant rating − group rating|) as parametric modulator at feedback onset
- RL task: signed PE and unsigned PE (from Q-learning model) as parametric modulators at feedback onset
- MVPA: cross-task classification (social conflict vs. unsigned PE in pMFC/insula
- social conflict vs. signed PE in striatum)

**Key regions:** NAcc, putamen, striatum, mPFC, dmPFC, ACC, insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, insula, vmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC | 8 | 48 | 38 |
| Right anterior insula | 38 | 22 | -4 |
| Left anterior insula | -34 | 20 | -16 |
| Pre-SMA | 12 | 20 | 68 |
| Left striatum (caudate body) | -18 | -8 | 20 |
| Left caudate tail | -14 | -20 | 22 |
| Left putamen | -32 | -16 | 6 |
| Left caudate head | -18 | 22 | 14 |
| Left NAcc | -18 | 10 | -8 |
| Right striatum (caudate head) | 14 | 28 | 0 |
| Right caudate body | 20 | 16 | 20 |
| Right putamen | 36 | -8 | -4 |
| Right caudate tail | 22 | -24 | 22 |
| Right NAcc | 16 | 10 | -12 |
| mPFC | 16 | 64 | 2 |
| Pre-SMA/dmPFC | -2 | 16 | 54 |
| Left anterior insula | -44 | 16 | -10 |
| Right anterior insula | 38 | 18 | -4 |
| Left putamen | -34 | -4 | 2 |
| Right putamen | 32 | -6 | 14 |
| Left NAcc | -12 | 14 | -4 |
| dmPFC | 8 | 28 | 44 |
| Pre-SMA | 6 | 16 | 62 |
| Right anterior insula | 38 | 22 | -4 |
| Left anterior insula | -36 | 20 | -8 |
| Right posterior putamen | 32 | -12 | 2 |
| Left posterior putamen | -30 | -12 | 6 |
| Left NAcc | -18 | 10 | -8 |
| dmPFC | 16 | 24 | 60 |
| dACC | -2 | 30 | 38 |
| Pre-SMA | 4 | 16 | 66 |
| Right anterior insula | 44 | 20 | -12 |
| Left anterior insula 1 | -28 | 24 | 0 |
| Left anterior insula 2 | -42 | 16 | -4 |
| Left posterior putamen | -24 | 10 | -4 |
| Right NAcc | 4 | 12 | -4 |
| Left anterior putamen | -32 | 2 | 4 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** undergraduates (M=22.1)

**Sample size:** N = 29 recruited (right-handed females); N = 25 final sample (4 excluded: 1 excessive head movement, 2 strong doubts about manipulation, 1 technical problems); mean age = 22.1 years

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Social conformity is not a unitary phenomenon and some forms may be more similar to RL than the paradigm tested here
- the face attractiveness rating task captures motivation for social approval or self-concept maintenance but not accuracy motivation
- the paradigm may not generalize to situations where group opinion can serve as a strong teaching signal
- results may not generalize to other social conformity tasks where social conflict functions as a teaching signal

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params`: MEDIUM — mean fitted values of α and β not reported in paper
- `social_param`: HIGH — confirmed no social parameter (model fit to RL task only)
- `eligibility_flag`: HIGH — computational model not applied to social learning component
- `ecological_validity`: MEDIUM — assessment based on task description

## Task figure

![Task figure](../task_figures/a18b63d00c750fecf.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a18b63d00c750fecf_s1` · [Open this study on the review website](../index.html#paper/levorsen2021a)
