# Bray & Doherty (2007)

**Neural coding of reward-prediction error signals during classical conditioning with attractive faces**

Bray, S., & O'Doherty, J. (2007). Neural coding of reward-prediction error signals during classical conditioning with attractive faces. *Journal of Neurophysiology*, 97(4), 3036–3045. https://doi.org/10.1152/jn.01211.2006

2007 · peer-reviewed journal · [DOI: 10.1152/jn.01211.2006](https://doi.org/10.1152/jn.01211.2006)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Neutral images paired with attractive faces became more pleasant and produced prediction error responses in the nucleus accumbens, most clearly for opposite-sex faces. Facial attractiveness acts as a reward within ordinary associative learning, supporting the view that social and non-social rewards share valuation machinery.

**Research question (LLM generated):** Whether seeing an attractive face functions as a reward that can condition value onto an arbitrary cue.

**Study focus (LLM generated):** Classical conditioning with attractive faces; learning conditioned value of neutral stimuli paired with socially rewarding faces (facial attractiveness as visual reward)

**Task description:** Participants viewed abstract fractal images (CS) that were paired with attractive or unattractive male and female faces (UCS) in a classical conditioning paradigm, with 50% reinforcement after an initial fully-reinforced period. They indicated which side of the screen the fractal appeared on via button press; pleasantness ratings and preference rankings for fractals were collected pre- and post-conditioning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (attractive/unattractive faces as social reward outcomes); source: social stimuli (faces) |
| Target (learns about) | World; conditioned reward-predictive value of neutral fractal cues |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (one per trial type: attractive female, attractive male, unattractive female, unattractive male; selected at the group level) |
| Y, fit to | response times (behavioral) and neural activity (fMRI parametric regressors) |

## Computational level

**Players:** Single agent (participant), no interactive partners (faces are static stimuli)

**Agent constellation:** Individual (Faces serve as unconditioned stimuli in a classical (Pavlovian) conditioning paradigm; they are static images that never respond to or interact with the participant, so despite the socially relevant content (facial attractiveness as reward) there is no live social partner or target in the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social affiliation and relational value [low confidence]

**Agent goal:**

- Prediction: Predicting, from each fractal CS, whether an attractive or unattractive face will follow under a 50% reinforcement schedule.
- Evaluation: Acquiring conditioned value for the previously neutral fractals, measured as pre- to post-conditioning change in pleasantness ratings and preference rankings.

**Partner type:** none (Faces were static photographs serving as unconditioned stimuli; there was no counterpart, interaction or feedback from any agent.)

**Setting:** lab

**Stimuli:** Abstract fractal images (CS), photographs of attractive and unattractive male and female faces (UCS), pleasantness rating scale (-10 to +10), preference ranking via pairwise comparisons

### Main results and effect sizes

- Pleasantness ratings for fractals paired with attractive female faces increased significantly post-conditioning (Z = 2.169, N = 28)
- Male subjects showed significantly greater preference increase for fractals paired with attractive vs. unattractive female faces (Z = 2.428, N = 13)
- RW model fit to reaction times: Attractive female α = 0.026 (R² = 0.59), Attractive male α = 0.04 (R² = 0.43), Unattractive female α = 0.038 (R² = 0.48), Unattractive male α = 0.04 (R² = 0.57)
- Prediction error for attractive > unattractive faces: bilateral NAcc (left: Z = 3.38; right: Z = 3.12)
- Opposite-sex attractive > unattractive: left NAcc (Z = 3.52), bilateral medial OFC (left Z = 3.63; right Z = 3.22), right caudate (Z = 3.37)
- Amygdala showed positive PE correlations for both attractive and unattractive faces

**Effect sizes:**

- RW fit to RT: R² = 0.59 (attractive female), R² = 0.43 (attractive male), R² = 0.48 (unattractive female), R² = 0.57 (unattractive male)
- NAcc PE contrast (attractive vs. unattractive, opposite sex, heterosexual males): t = 3.01, dof = 8
- NAcc PE contrast (attractive vs. unattractive, opposite sex, heterosexual females): t = 3.16, dof = 12
- NAcc PE contrast (opposite sex, pooled): t = 4.31, dof = 21

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (face stimuli — attractive/unattractive faces) [social] |
| Source content | outcome (face presentation or omission as reward/non-reward) [social] |
| Target type | world (fractal cue–face associations; conditioned value of arbitrary stimuli) [non-social] |
| Target content | stimulus (reward-predictive value of fractal cues) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 α per condition, derived from RT; δ = R − V; V = V + αδ). Also tested TD extension for ROI analysis.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) — derived per trial type from RT regression: α = 0.026 (attractive female), α = 0.04 (attractive male), α = 0.038 (unattractive female), α = 0.04 (unattractive male)
- R (outcome value): R = 1 (face presented), R = 0 (face omitted)
- δ (prediction error): δ = R − V
- V (expected value): updated trial-by-trial

**Update rule (LLM generated):**

```text
δ = R – V; V = V + αδ ('Prediction error signals', Methods, J Neurophysiol 97:3036-3045, p. 8-9; R = 1 for face presented, R = 0 for face omitted); a temporal-difference extension was used only in a follow-up NAcc ROI analysis
```

**Social parameter(s):** None explicitly designated as social. The social content is in the UCS (faces) rather than in a dedicated model parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner | Rescorla-Wagner | 1 | R² fit to group-averaged RT |

**Comparison metric:** R² (regression of model-derived learning signal against group-averaged reaction times)

**Fitting method:** params-calculated-independently (learning rates derived from group-averaged RT data via regression over a range of α values, then applied to fMRI)

**Fitted data:** response times (behavioral) and neural activity (fMRI parametric regressors)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — prediction error signal from RW model entered as parametric regressor in GLM

**Analysis type:** ROI (a priori ROIs: striatum, OFC, amygdala; small volume correction applied)

**Contrasts:**

- PE attractive > PE unattractive (NAcc bilateral)
- PE opposite-sex attractive > PE opposite-sex unattractive (NAcc, mOFC, caudate)
- PE attractive faces alone (positive correlation
- right NAcc)
- PE unattractive faces alone (negative correlation
- left NAcc)
- PE attractive faces (amygdala, positive correlation)
- PE unattractive faces (amygdala, positive correlation)
- Main effect attractive > unattractive faces (mOFC, NAcc, cingulate)

**Key regions:** NAcc, caudate, mPFC, OFC, ACC, AI, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, striatum, ACC, vmPFC, amygdala, hippocampus, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right inferior frontal gyrus | 39 | 30 | 18 |
| Left inferior frontal gyrus | -36 | 33 | 15 |
| Left nucleus accumbens | -9 | 15 | -3 |
| Right inferior frontal gyrus | 36 | 30 | 18 |
| Left inferior frontal gyrus | -39 | 30 | 18 |
| Left nucleus accumbens | -9 | 15 | -6 |
| Left medial OFC | -6 | 33 | -9 |
| Right medial OFC | 9 | 33 | -12 |
| Right caudate | 9 | 15 | 6 |
| Right NAcc (PE attractive alone) | 6 | 15 | -12 |
| Left NAcc (PE unattractive alone) | -6 | 12 | -3 |
| Right amygdala (PE attractive) | 24 | 0 | -25 |
| Right amygdala (PE unattractive) | 18 | -6 | -21 |
| Left amygdala (PE unattractive) | -18 | -6 | -18 |
| Right inferior frontal gyrus | 39 | 24 | 18 |
| Left inferior frontal gyrus | -39 | 36 | 15 |
| Left nucleus accumbens | -9 | 15 | -6 |
| Medial anterior cingulate | 0 | 36 | 12 |
| Medial posterior cingulate | -3 | -30 | 30 |
| Medial OFC (main effect) | 12 | 39 | -9 |

## Study methodology, limitations and future directions

**Study design:** experiment (classical conditioning pairing neutral fractal CS with attractive vs unattractive face UCS (attractiveness x gender categories))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–27)

**Sample size:** N = 28 (15 female, 13 male; ages 18–27, mean 20.8 ± 2.24); N = 25 for imaging analysis (3 excluded for technical issues); N = 27 for RT analysis; N = 27 for preference data

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A Rescorla-Wagner model with best-fit learning rate generated a trial-by-trial prediction error regressor for fMRI; the PE for attractive vs unattractive faces correlated with ventral striatum/nucleus accumbens activity.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the study does not distinguish between primary and secondary reinforcer accounts of striatal function
- the nature of unconditioned responses to different reinforcer types needs further investigation
- the behavioral effect was primarily observed for attractive female faces and in male subjects, limiting generalizability
- the longer UCS duration (1.5s) compared to prior conditioning studies may affect comparability.

**Future directions (from the paper):**

- Differences in the nature of the unconditioned responses produced by different reinforcers could potentially account for differential activity in the striatum
- future studies will be needed to investigate this possibility further.
- This raises the question as to the nature of the difference between reinforcers that leads to such divergent response profiles in ventral striatum.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- `eligibility_flag`: MEDIUM — the paper uses faces as reward stimuli but the social context is borderline; faces function more as visual reinforcers than social agents
- `learning_mode target_type`: MEDIUM — coded as "world" (conditioned value of cues) but could arguably be "stimulus" under a different interpretation
- `social_param`: HIGH — no explicitly social parameter exists in the model
- `model_comparison_metric`: MEDIUM — R² used descriptively for RT fit, not as formal model comparison
- `how_model_fit`: MEDIUM — described as regression over range of α values on group-averaged data; coded as "params-calculated-independently

---

Study ID `abbaa5732e78c069d_s1` · [Open this study on the review website](../index.html#paper/bray2007a)
