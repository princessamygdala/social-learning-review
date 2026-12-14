# Dabas et al. (2025)

**Learning from imagined experiences via an endogenous prediction error**

Dabas, A., Bruckner, R., Schultz, H., Bergmann, F., & Benoit, R. G. (2025). Learning from imagined experiences via an endogenous prediction error. Nature Communications, 16, 10845. https://doi.org/10.1038/s41467-025-66396-2

2025 · peer-reviewed journal · [DOI: 10.1038/s41467-025-66396-2](https://doi.org/10.1038/s41467-025-66396-2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether merely imagined experiences generate an endogenous prediction error that updates preferences for acquaintances in the same way, and via the same ventral striatal mechanism, as experience-based reinforcement learning.

**Study focus (LLM generated):** Simulation-based (imagination-based) learning of preferences and attitudes toward personally familiar people. The paper asks whether prediction errors can arise endogenously, from merely imagined interactions rather than from actual or observed outcomes, and whether such endogenous prediction errors update the value of the imagined person through the same striatal-cortical machinery as experience-based reinforcement learning.

**Task description:** Participants first named 90 personally familiar people and rated their liking and familiarity; six neutrally liked people were assigned to high-reward (HR), low-reward (LR), and baseline conditions. In the scanner, on each of 96 trials participants chose between one HR and one LR person, then imagined interacting with the chosen person in a presented scenario (HR people appeared in pleasant scenarios on 80% of trials, LR people on 30%), and finally rated the pleasantness of the imagined interaction on a continuous slider.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self; own imagined episode, indexed by the self-rated pleasantness of the simulated interaction (binarized as reward) |
| Target (learns about) | other; the value/liking of a specific personally familiar person |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (softmax inverse temperature) |
| Y, fit to | choice behavior (trial-wise binary choice between an HR and an LR person); the reward term entering the model came from participants' self-report pleasantness ratings, and the resulting model-derived PE and Q time series were then regressed against neural activity (the model was not fit to the neural data) |

## Computational level

**Players:** Single agent (participant), multi-target (6 personally familiar others: 2 high-reward, 2 low-reward, 2 baseline); the others are imagined only, never present and never acting

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Social affiliation and relational value [medium confidence]

**Agent goal:**

- Prediction: Predicting which of two acquaintances (one high-reward, one low-reward) will yield the more pleasant imagined interaction on the next trial, tracked as Rescorla-Wagner Q-values updated by the endogenous prediction error (rated pleasantness minus current value).
- Evaluation: Updating the subjective value (liking) of each acquaintance from the prediction error of the imagined episodes, indexed by the pre-to-post shift in liking ratings for high-reward versus low-reward people.

**Partner type:** none (The six people were personally familiar acquaintances named by the participant (two each in high-reward, low-reward and baseline conditions). None was present, acted, or produced feedback; the reward was the participant's own rated pleasantness of the imagined interaction.)

**Setting:** lab

**Stimuli:** Names of the participant's own personally familiar acquaintances; 129 validated one-sentence naturalistic scenario descriptions (67 pleasant, 62 neutral-to-unpleasant, e.g. 'Sally wishes you well on your birthday', 'Sally returns your bike broken'); continuous pleasantness slider; continuous liking and familiarity rating spaces

### Main results and effect sizes

- Participants chose HR people above chance across the session, i.e. episodic simulations shifted preference (W = 1225, r = 0.87, 95% CI [0.80, Inf])
- Liking increased for HR people from pre to post, corrected for the baseline condition (W = 958, r = 0.49, 95% CI [0.02, Inf]), with no change for LR people (t(48) = 0.54, d = 0.08, 95% CI [-0.01, 0.03]); the HR increase exceeded the LR non-change (W = 875, r = 0.37, 95% CI [0.01, Inf])
- The acquired choice preference for HR people correlated across participants with the increase in liking for HR relative to LR people (robust skipped Spearman r_s = 0.40, 95% CI [0.13, 0.63]; uncorrected liking update r_s = 0.38, 95% CI [0.11, 0.61])
- The RW model fit best of five models (RW BIC = 62.17 +/- 5.13; RW-CK = 64.46 +/- 4.63; CK = 73.03 +/- 5.84; noisy WSLS = 111.48 +/- 1.65; Null = 134.96 +/- 0.77; RW favored in 32/49 participants; exceedance probability 0.999, model frequency 0.717)
- The RW model's AUC of estimated HR choice probability correlated with the external liking update (HR minus LR update: skipped Spearman r_s = 0.46, 95% CI [0.20, 0.66]; HR update alone: r_s = 0.41, 95% CI [0.16, 0.60])
- Decoded vividness of the simulations was above zero in both conditions (HR: t(48) = 11.6, d = 1.66, bootstrapped 95% CI [172.02, 240.98]; LR: t(48) = 6.93, d = 0.99, 95% CI [108.35, 192.86]) and higher for HR than LR (t(48) = 3.22, d = 0.46, 95% CI [22.74, 93.27])
- Ventral striatum ROI activity during the simulation period was parametrically modulated by the model-derived trial-wise prediction error (t(48) = 5.66, d = 0.81, 95% CI [0.07, Inf]); complementary whole-brain analysis yielded bilateral ventral striatum/nucleus accumbens extending into anterior cingulate, plus bilateral anterior hippocampi and parahippocampal cortices, paracingulate/retrosplenial cortex, and vmPFC
- dmPFC activity patterns were more similar across runs for the same imagined person than for different people (RSA, t(48) = 3.47, d = 0.50, 95% CI [0.02, Inf])
- dmPFC activity during the choice period was parametrically modulated by the model-derived value Q of the chosen person (t(48) = 2.47, d = 0.35, 95% CI [0.31, Inf])
- PPI seeded in ventral striatum showed prediction-error-dependent coupling with dmPFC (t(48) = 4.49, d = 0.64, 95% CI [0.10, Inf])

**Effect sizes:**

- r = 0.87 (preference for HR above chance); r = 0.49 (HR liking increase); d = 0.08 (LR liking, null); r = 0.37 (HR vs LR liking update); skipped Spearman r_s = 0.40 [0.13, 0.63] (preference shift x value update); r_s = 0.38 [0.11, 0.61] (uncorrected); r_s = 0.46 [0.20, 0.66] and r_s = 0.41 [0.16, 0.60] (RW-estimated AUC x liking update); d = 1.66, d = 0.99, d = 0.46 (decoded vividness); d = 0.81 (ventral striatum PE); d = 0.50 (dmPFC RSA); d = 0.35 (dmPFC value Q); d = 0.64 (ventral striatum-dmPFC PPI); BIC differences and exceedance probability 0.999 / model frequency 0.717 for RW. Scenario validation reported as unstandardized mixed-model betas only (pilot B = 0.37, SE = 4.5e-03; main study B = 0.46, SE = 5.0e-03). The trial-level vividness-by-pleasantness mixed model reports only t(3846) = 3.59 with a CI on the raw coefficient (8.58e-06 to 2.92e-05) and no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (the participant's own internally generated episodic simulation; no external agent and no environmental feedback is involved) [non-social] |
| Source content | outcome (the experienced pleasantness of an imagined social interaction with the chosen person, rated by the participant and binarized as the reward term r) [social] |
| Target type | other (a specific, personally familiar acquaintance named by the participant) [social] |
| Target content | state (the value/liking attached to that individual person, model variable Q; externally corroborated by pre-to-post liking ratings) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 learning rate alpha; softmax inverse temperature beta); Q_{t+1}^k = Q_t^k + alpha*delta_t, delta_t = r_t - Q_t^k, p_t^k = exp(beta*Q_t^k) / sum_i exp(beta*Q_t^i); Q initialized at 0.5; r = binarized pleasantness rating of the imagined episode

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning (value updating from an endogenous, internally generated reward signal), with softmax action selection

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, range 0-1, scales the extent to which the endogenous prediction error delta updates the expected value Q); beta (softmax inverse temperature; the paper states it ranges from 0 = completely random to 1 = deterministic choice of the most valued person). Q initialized at 0.5. Competing models add alpha_c and beta_c (choice-kernel learning rate and inverse temperature) and epsilon (WSLS stochasticity). NO fitted parameter values (means, medians, SDs or ranges) are reported anywhere in the main text or supplement; for the neural analyses the authors state only that they used the population median alpha and beta, without giving those numbers.

**Update rule (LLM generated):**

$$
Q_{t+1}^k = Q_t^k + \alpha \delta _t
$$

**Social term (LLM generated):**

```text
None: the standard two-parameter RW model is applied to choices between two personally familiar people, with the reward r_t being the binarized pleasantness of the imagined interaction with the chosen person (Methods, Eqs. 1-2); no social-specific parameter
```

**Social parameter(s):** None. No parameter in the winning model is social-specific: the model is a standard two-parameter Rescorla-Wagner applied to choices between two named people. The social content sits in the stimuli (the learning target is a real, personally familiar person) and in the reward term (pleasantness of an imagined social interaction), not in any dedicated parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner (RW) | Rescorla-Wagner | 2 | BIC = 62.17 +/- 5.13; LLmin = 26.52 +/- 2.51; favored in 32/49; exceedance probability 0.999; model frequency 0.717 (WINNER) |
| Combined Rescorla-Wagner and Choice Kernel (RW-CK) | Rescorla-Wagner + choice kernel | 4 | BIC = 64.46 +/- 4.63; LLmin = 23.10 +/- 2.31; favored in 6/49; exceedance probability 0; model frequency 0.106 |
| Choice Kernel (CK) | choice kernel (perseveration) | 2 | BIC = 73.03 +/- 5.84; LLmin = 31.95 +/- 2.92; favored in 11/49; exceedance probability <0.001; model frequency 0.168 |
| Noisy Win-Stay-Lose-Shift (WSLS) | heuristic win-stay-lose-shift | 1 | BIC = 111.48 +/- 1.65; LLmin = 53.46 +/- 0.83; favored in 0/49; exceedance probability 0; model frequency 0.004 |
| Null (random choice) | fixed-probability baseline | 0 | BIC = 134.96 +/- 0.77; LLmin = 65.2 +/- 0.33; favored in 0/49; exceedance probability 0; model frequency 0.004 |

**Comparison metric:** BIC (per-participant, from minimized negative log-likelihood; delta BIC relative to RW), number of participants favoring each model, and random-effects Bayesian model selection (expected model frequency and exceedance probability, VBA toolbox)

**Fitting method:** individual-level-fit (maximum likelihood; negative log-likelihood minimized with MATLAB fmincon, 50 random restarts to avoid local minima), followed by group-level random-effects Bayesian model selection over the individual fits

**Fitted data:** choice behavior (trial-wise binary choice between an HR and an LR person); the reward term entering the model came from participants' self-report pleasantness ratings, and the resulting model-derived PE and Q time series were then regressed against neural activity (the model was not fit to the neural data)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric modulation by RW-derived prediction error and value Q, SPM12), plus representational similarity analysis (RSA, ROI and whole-brain searchlight), psychophysiological interaction (PPI) seeded in ventral striatum, and application of a published whole-brain multivariate signature to decode trial-wise simulation vividness

**Analysis type:** both

**Contrasts:**

- Simulation period parametrically modulated by trial-wise prediction error (delta) > implicit baseline: ventral striatum a priori ROI (t(48) = 5.66, d = 0.81)
- exploratory whole-brain cluster in bilateral nucleus accumbens extending into anterior cingulate, plus anterior hippocampi/parahippocampal cortices, paracingulate/retrosplenial cortex and vmPFC
- Choice period parametrically modulated by model-derived chosen value Q: dmPFC ROI (t(48) = 2.47, d = 0.35)
- RSA: same-person > different-person pattern similarity across runs in dmPFC (Kendall tau, t(48) = 3.47, d = 0.50), plus whole-brain searchlight
- PPI: ventral striatum seed x trial-wise PE coupling with dmPFC target (t(48) = 4.49, d = 0.64)
- Model comparison of fMRI GLMs: 8 s boxcar for the simulation period fit striatal activity better than a transient-event regressor, arguing the signal reflects the unfolding internal simulation rather than the externally presented scenario cue

**Key regions:** Endogenous prediction error in ventral striatum/nucleus accumbens, extending to anterior hippocampus, parahippocampal cortex, paracingulate/retrosplenial cortex and vmPFC in the whole-brain analysis; dmPFC carries person-specific representational patterns and tracks the continuously updated value of the imagined person; prediction-error-dependent ventral striatum-dmPFC functional coupling.

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, PCC/precuneus, hippocampus, dlPFC, dmPFC, TPJ, insula, ACC, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| ventral striatum | 6 | 12 | -7 |
| ventral striatum | -4 | 7 | -7 |
| ventral striatum | -7 | 14 | -7 |
| ventral striatum | -4 | 12 | -4 |
| ventral striatum | -14 | 9 | -12 |
| Olfactory (L; cluster contains ventral striatum), 11223 voxels | -4 | 22 | -10 |
| Fusiform (L; cluster contains parahippocampal cortex) | -27 | -33 | -21 |
| Olfactory (R; cluster contains ventral striatum) | 1 | 12 | -7 |
| Precuneus (L; cluster contains paracingulate incl. retrosplenial cortex) | -7 | -58 | 18 |
| ParaHippocampal (L; cluster contains hippocampus) | -19 | -13 | -21 |
| Fusiform (R) | 28 | -38 | -15 |
| Frontal_Med_Orb (L; cluster contains vmPFC) | -9 | 47 | -12 |
| Postcentral (L), 8810 voxels | -39 | -30 | 62 |
| Precentral (L) | -27 | -23 | 70 |
| Frontal_Mid (L) | -24 | 29 | 48 |
| Cerebelum_8 (L) | -22 | -58 | -56 |
| Caudate (L) | -17 | 9 | 23 |
| Frontal_Inf_Orb (L) | -29 | 34 | -12 |
| Temporal_Inf (L) | -54 | -48 | -15 |
| Cerebelum_Crus2 (R) | 48 | -68 | -40 |
| Frontal_Inf_Orb (R) | 28 | 37 | -12 |
| Frontal_Mid (R) | 25 | 29 | 40 |
| dmPFC | 10 | 62 | 29 |
| Cerebelum_Crus2 (L) | -24 | -75 | -40 |
| SupraMarginal (R) | 60 | -35 | 29 |
| Putamen (R) | 30 | -18 | 4 |
| Cerebelum_Crus2 (R) | 20 | -75 | -37 |
| Temporal_Mid (L) | -54 | 2 | -15 |
| Insula (L) | -39 | 7 | 1 |
| Putamen (L) | -27 | 4 | 10 |
| Cingulum_Mid (R) | 8 | -21 | 42 |
| SupraMarginal (L) | -67 | -43 | 29 |
| Frontal_Mid (L) | -32 | 47 | 26 |
| Frontal_Sup_Medial (R; cluster contains dmPFC ROI) | 3 | 62 | 34 |
| Cingulum_Ant (R) | 1 | 24 | 29 |
| dmPFC | 6 | 60 | 20 |
| dmPFC | 7 | 65 | 21 |
| Occipital_Sup (L) | -22 | -73 | 37 |
| Temporal_Pole_Mid (R) | 41 | 11 | -34 |
| Temporal_Mid (L) | -42 | -54 | 14 |
| Cingulum_Mid (L) | -5 | -25 | 39 |
| Occipital_Mid (R) | 38 | -78 | 26 |
| Frontal_Sup (L) | -19 | 38 | 40 |
| Precuneus (R) | 16 | -47 | 13 |
| Cingulum_Post (L) | -9 | -45 | 24 |
| Cingulum_Ant (L) | -16 | 43 | 12 |
| Frontal_Sup_Medial (R; cluster contains dmPFC ROI) | 6 | 60 | 21 |
| Hippocampus (L) | -13 | -36 | 4 |
| Hippocampus (R) | 39 | -17 | -10 |
| Frontal_Med_Orb (L) | -1 | 52 | -8 |
| dmPFC | 3 | 62 | 26 |
| dmPFC | 3 | 67 | 26 |
| dmPFC | 6 | 57 | 15 |
| Frontal_Sup_Medial (L; cluster contains dmPFC ROI) | -7 | 62 | 32 |
| Temporal_Pole_Sup (L) | -39 | 22 | -29 |
| Temporal_Pole_Sup (R) | 48 | 22 | -26 |
| Supp_Motor_Area (L) | -4 | 12 | 54 |
| Frontal_Mid (L) | -42 | 4 | 51 |
| Occipital_Inf (L) | -44 | -73 | -15 |
| Calcarine (R) | 18 | -100 | -4 |
| Precuneus (L) | -4 | -55 | 10 |
| Olfactory (R) | 1 | 17 | -7 |
| Hippocampus (R) | 25 | -13 | -12 |
| Angular (L) | -52 | -75 | 26 |
| Hippocampus (L) | -24 | -16 | -12 |
| Caudate (L) | -14 | 12 | 12 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens SKYRA, 32-channel coil) plus behavioral rating tasks outside the scanner

**Population:** Healthy adults with no reported history of neurological or psychiatric disorders (community sample, Leipzig) (19-35 years (M = 27.6, SD = 4.8); stimulus-validation sample 19-35 years (M = 24.1, SD = 3.8))

**Sample size:** N = 49 analyzed (24 female, 25 male; age M = 27.6 y, SD = 4.8 y, range 19-35 y). 50 were recruited; 1 excluded for falling asleep in the scanner. Sample size was set a priori from d = 0.69 in a previous simulation-based learning study (ref. 19, Benoit et al., 2019), giving 90% power for the critical paired HR vs LR t tests at alpha = 0.001, one-tailed. A separate independent sample (n = 107; 57 female, 50 male; age M = 24.1 y, SD = 3.8 y, range 19-35 y) validated the scenario stimuli.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- An important avenue for future research will be to examine how features of the imagined episode influence the ensuing learning
- for example, in the majority of the scenarios, the imagined person did not cause the specific event, and learning may not only be stronger but also qualitatively different if the scenarios were to imply such causality or intentionality
- another avenue will be to further probe whether the described mechanism of simulation-based learning can also lead to a devaluation, i.e. a decrease in liking, since in the current study persons in the LR condition did not become more disliked at the end of the session although they experienced a number of unpleasant-to-neutral episodes
- this absence of evidence may suggest that simulation-based learning can only lead to an upward shift in value, however the authors believe it may be more accurately attributed to other factors, namely that simulations in the LR condition were less vivid and thus likely induced a lower experienced reward as a driver of learning, that the valence of the provided scenarios differed (whereas the majority of the scenarios in the HR condition were positive, they ranged more widely, from unpleasant to neutral, in the LR condition) and that a selection of more negative scenarios might also yield a more negative shift in liking, and that simulation-based learning can be based on two complementary mechanisms, a more specific one relying on the valence of the imagined episode and a generic mere-exposure-like one, with the latter possibly having offset any of the former effects in the LR condition
- the raw MRI images are available only under restricted access due to identifiable personal markers.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM. Parameter definitions and bounds are directly stated (HIGH), but no fitted values exist anywhere in the main text or supplement, so the field records definitions only and the 'population median alpha and beta' used for the fMRI analyses cannot be reported. | social_param: MEDIUM. The judgment that no parameter is social-specific is an inference from the full model space rather than an authors' statement; the authors never label any parameter social. | learning_mode_description source coding: LOW. Coding the source as non-social self with social content is a judgment call for an internally generated episode depicting another person; a different reviewer could code the source type as social (other) on the grounds that the simulated content is the person. Reasoning is written into the field. | eligibility_flag: MEDIUM. Whether an imagined, non-acting other counts as a social context is a boundary decision for the review, not something the paper settles. | model_mb_mf: MEDIUM. Coded MF because RW with a scalar reward and no transition or state model is model-free by construction; the authors never use the MB/MF vocabulary. | wc_rule8: MEDIUM. Scored Yes on the basis of Fig 2a, where the RW model's trial-wise estimated choice probabilities are overlaid on and track the participants' actual choice trajectory, plus the generalization test of model-derived AUC to the independent liking measure. This is a predictive check on estimated probabilities rather than a formal posterior predictive simulation of synthetic datasets, so a stricter reviewer could score Partial. | wc_rule3: MEDIUM. Simulation is documented (parameter recovery on 50 simulated datasets and model recovery confusion/inversion matrices, run before data collection), but the parameter space was revised after data collection, so the reported recovery does not correspond exactly to the final fitting bounds. | contrast and coordinates_peak whole-brain entries: MEDIUM. Whole-brain peaks are reported at p < 0.001 uncorrected with AAL labels; the authors' regional attributions (e.g. ventral striatum, vmPFC, retrosplenial cortex) come from their own footnotes about cluster contents rather than from the AAL peak label itself, and the largest PE cluster spans 11,223 voxels. | effect_size for the scenario-validation and vividness mixed models: MEDIUM. Only unstandardized betas or raw-coefficient CIs are given; no standardized effect sizes exist for those tests.

---

Study ID `5411b6096e42fd2fb_s1` · [Open this study on the review website](../index.html#paper/dabas2025a)
