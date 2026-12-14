# Kobza & Bellebaum (2015)

**Processing of action- but not stimulus-related prediction errors differs between active and observational feedback learning**

Kobza, S., & Bellebaum, C. (2015). Processing of action- but not stimulus-related prediction errors differs between active and observational feedback learning. *Neuropsychologia*, *66*, 75–87. https://doi.org/10.1016/j.neuropsychologia.2014.10.036

2015 · peer-reviewed journal · [DOI: 10.1016/j.neuropsychologia.2014.10.036](https://doi.org/10.1016/j.neuropsychologia.2014.10.036)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Prediction errors split into two kinds: those tied to the outcome regardless of who acted were present whether people acted or watched, whereas those tied to one's own action were weaker in observers. Observational learning can reach a comparable level of performance while relying on a partly different signal, so behavioral equivalence should not be taken as mechanistic equivalence.

**Research question (LLM generated):** Whether learning by watching someone else recruits the same prediction error signals as learning from one's own actions.

**Study focus (LLM generated):** Observational learning — comparing neural coding of action-dependent vs. action-independent prediction errors in active vs. observational feedback learning

**Task description:** Participants saw one of five card cues and guessed whether a hidden number was high or low, receiving +50c or -50c feedback. Active learners chose themselves; observational learners watched the choices and outcomes of a yoked active learner, then both groups were tested with active choices and no feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's (observed) or own actions and monetary outcomes (win/loss feedback to card guesses) |
| Target (learns about) | World; stimulus-response-outcome associations (which guess for each card cue maximizes reward) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate) per cue x learning block (5 cues x 2 blocks), calculated from test-block accuracy; δ = 0.2 fixed |
| Y, fit to | choice behavior (test trial accuracy used to derive learning rates; model-derived PEs used as parametric modulators in fMRI GLM) |

## Computational level

**Players:** Multi-agent (yoked pairs), asymmetric — single agent (participant) learns actively or by observing one other participant's choices and outcomes

**Agent constellation:** Dyadic-observation [medium confidence] (Between-subjects design comparing active learners (who choose and receive feedback themselves -- an Individual condition) against observational learners (who passively watch exactly the cues, responses, and outcomes of one yoked active learner, with no exchange back to that learner). Coded as Dyadic-observation because the study's socially relevant arm and its defining manipulation is the observational-learning condition; the active-learner arm alone would be Individual.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Observational learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a high or low guess to each of five card cues will yield the +50c outcome, tracked by action-independent prediction errors (outcome minus cue subjective value) and action-dependent prediction errors (outcome minus action value).
- Evaluation: Computing subjective values of the five card cues and action values of the left/right responses (fictive updating of both chosen and unchosen actions), plus trial-by-trial estimation uncertainty.
- Action / policy: Selecting the high or low guess for the presented card in learning trials (active group) and in the feedback-free test trials completed by both groups.

**Partner type:** human (Each observational learner watched the recorded choices and outcomes of one real active learner, selected by drawing an ID from a box; participants were explicitly told the observed guesses and outcomes were genuine and not computer-generated.)

**Setting:** lab

**Stimuli:** Abstract card symbols (circle, triangle, square, star, hexagon), directional arrows, monetary feedback (+50c / -50c)

**Keywords:** Reward, Learning, Observation, Striatum, Prediction error, Cerebellum

### Main results and effect sizes

- Action-dependent PE activations (striatum, ACC, insula, cerebellum) were stronger in active than observational learners
- Action-independent PE activations (putamen, globus pallidus, insula) did not differ between groups
- Uncertainty-related cerebellar activations found only in observational learners
- Learning performance (test trial accuracy) was comparable between groups (no significant GROUP main effect, F not reported; PROBABILITY x GROUP interaction F[2,58] = 4.346, p = .028, driven by chance-condition response bias)

**Effect sizes:**

- PROBABILITY main effect on learning accuracy: F[2,30] = 3.682, p = .037
- BLOCK main effect on test accuracy: F[1,29] = 6.452, p = .017
- PROBABILITY main effect on test accuracy: F[2,58] = 8.358, p = .002
- PROBABILITY x GROUP interaction on test: F[2,58] = 4.346, p = .028
- Correlation active learners learning-test block 1: r = .721; block 2: r = .783
- Between-group correlation difference: z = 1.99 (block 1), z = 2.28 (block 2)
- VIF for action-independent PE: 3.024
- Note: No Cohen's d, eta-squared, or standardized betas reported; only F-statistics, t-values, Z-scores, and correlation coefficients available

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent) / self [social in observation group; non-social in active group] |
| Source content | outcome (monetary win/loss feedback) [non-social] |
| Target type | world (stimulus-response-outcome contingencies) [non-social] |
| Target content | action/policy (which response to each card maximizes reward) [non-social] |

## Algorithmic level

**Winning model:** Fictive reinforcement learning model with separate SV and AV updates (δ = 0.2 fixed learning rate weight for SV; individual α per subject/block/cue for AV); action-independent PE = R(t) - V_s(t); action-dependent PE = R(t) - Q_{s, j}(t)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): individually estimated per subject, block, and cue from test block accuracy. No mean fitted value reported.
- δ = 0.2 (fixed weight for SV uncertainty-adjusted learning rate)
- V_s(t): subjective value of cue s at trial t
- Q_{s, j}(t): action value for action j given cue s at trial t [S — in observation condition, reflects observed action values]
- U(t): uncertainty (variance of outcome predictions, RL approximation of Kalman filter)
- R(t): outcome (+50 or -50 cents)

**Update rule (LLM generated):**

$$
V_s(t+1) = V_s(t) + \delta  \cdot  sqrt(U(t)/U(1)) \cdot  (R(t) - V_s(t))
$$

**Social parameter(s):** No explicitly social parameter. The same model structure is applied to both active and observational learning groups; the "social" aspect is in the between-subjects design (observing another's choices), not a model parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fictive RL with SV and AV updates (Prevost et al., 2011 adaptation) | Rescorla-Wagner / delta rule | 1 per subject/block/cue (α); δ = 0.2 fixed | N/A — single model, parameters calculated from test block performance |

**Comparison metric:** N/A — only one model used; no formal model comparison

**Fitting method:** params-calculated-independently (learning rates derived from test block choice proportions, not fitted via MLE/Bayesian)

**Fitted data:** choice behavior (test trial accuracy used to derive learning rates; model-derived PEs used as parametric modulators in fMRI GLM)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors — SV, uncertainty, AV difference, action-independent PE, action-dependent PE as parametric modulators in GLM)

**Analysis type:** whole-brain (Monte Carlo cluster-size corrected, p < .001 voxel, 25 voxel extent) with ROI interpretation framework (predefined bilateral putamen, caudate, globus pallidus, ACC, hippocampus, cerebellum, PFC)

**Contrasts:**

- Action-dependent PE: active > observational learners — right putamen/caudate, medial globus pallidus, ventral ACC, right insula, bilateral cerebellum
- Action-independent PE: no significant between-group differences
- active learners: left putamen extending to nucleus accumbens, left globus pallidus, right cerebellum, bilateral insula
- observational learners: bilateral insula
- Uncertainty: observational > active in right middle frontal gyrus
- active > observational in right medial frontal gyrus
- observational only: bilateral cerebellum declive
- AV following response: active only: left putamen
- SV of cue: active only: right medial frontal gyrus

**Key regions:** caudate, putamen, ACC, insula, AI, cerebellum

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, insula, vmPFC, hippocampus, dlPFC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left putamen | -24 | 8 | 0 |
| Left putamen | -16 | 12 | -6 |
| Right insula (BA 13) | 38 | 2 | 12 |
| Right caudate head | 10 | 10 | -8 |
| Right putamen | 16 | 6 | -12 |
| Right cerebellum declive | 2 | -66 | -24 |
| Left cerebellum culmen | -4 | -70 | -16 |
| Left inferior frontal gyrus (BA 47) | -30 | 34 | -10 |
| Right parahippocampal gyrus (BA 36) | 34 | -34 | -16 |
| Left cerebellum anterior lobe | -20 | -44 | -30 |
| Right medial globus pallidus | 12 | 2 | -4 |
| Right ventral ACC (BA 25) | 6 | 8 | -10 |
| Right putamen | 16 | 6 | -12 |
| Right insula (BA 13) | 42 | -2 | 8 |
| Right cerebellum declive | 0 | -66 | -24 |
| Left cerebellum fastigium | -6 | -60 | -28 |
| Right postcentral gyrus (BA 2) | 46 | -26 | 44 |
| Left putamen | -18 | 8 | 0 |
| Left lateral globus pallidus | -26 | -16 | 4 |
| Right cerebellum pyramis | 18 | -70 | -38 |
| Left inferior frontal gyrus (BA 46) | -44 | 42 | 12 |
| Right insula (BA 13) | 34 | -10 | 22 |
| Left insula (BA 13) | -38 | -8 | 16 |
| Left insula (BA 13) | -38 | -20 | 12 |
| Right insula | 40 | -16 | 2 |
| Right cerebellum declive | 20 | -74 | -20 |
| Left cerebellum declive | -42 | -60 | -26 |
| Right middle frontal gyrus (BA 46) | 42 | 36 | 26 |
| Left middle frontal gyrus (BA 9) | -36 | 30 | 30 |
| Right middle frontal gyrus (BA 10) | 36 | 36 | 26 |
| Right medial frontal gyrus (BA 9) | 4 | 50 | 28 |

## Study methodology, limitations and future directions

**Study design:** experiment (active vs. observational feedback learning, between-subjects (observers yoked to active learners' cues/choices/outcomes))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (20–34)

**Sample size:** N = 31 (16 active learners [6 female; M age = 25.1, SD = 3.7]; 15 observational learners [9 female; M age = 23.9, SD = 4.5]); ages 20-34; 2 excluded for data acquisition problems from original 33

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were comparable between active and observational groups, but model-derived action-dependent PE signals in striatum/ACC were greater for active than observational learners; action-independent PE activity did not differ.)

**Code / repository:** not reported

**Limitations (from the paper):**

- EPI not tilted, potentially reducing sensitivity for OFC
- no clear picture for medial temporal lobe role
- did not find regions more strongly involved in action-dependent PE coding in observational than active learning
- learning strategies may differ between groups but not investigated
- brain structures beyond reward system supporting observational learning not identified
- right-hand bias in active learners for chance condition complicates interpretation

**Future directions (from the paper):**

- Learning strategies regarding e.g. memorizing stimulus-response-outcome associations may differ between groups
- both of these aspects need to be addressed further in future research.
- We did not find regions being more strongly involved in action-dependent PE coding in observational than active learning
- this question requires further investigation in the future.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_comparison_metric: LOW — no model comparison performed; single model used
- social_param: MEDIUM — no explicit social parameter; social dimension is between-subjects manipulation
- effect_size: MEDIUM — no standardized effect sizes (Cohen's d, eta-squared) reported; only F-stats, t-values, Z-scores, correlations
- how_model_fit: MEDIUM — unusual fitting approach (calculated from test accuracy rather than fitted)
- model_params mean fitted values: LOW — individual learning rates not reported as group means

## Task figure

![Task figure](../task_figures/acf9caf573646169b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `acf9caf573646169b_s1` · [Open this study on the review website](../index.html#paper/kobza2015a)
