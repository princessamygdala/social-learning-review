# Henco et al. (2020)

**Bayesian modelling captures inter-individual differences in social belief computations in the putamen and insula**

Henco, L., Brandi, M.-L., Lahnakoski, J. M., Diaconescu, A. O., Mathys, C., & Schilbach, L. (2020). Bayesian modelling captures inter-individual differences in social belief computations in the putamen and insula. *Cortex*, *131*, 221–236. https://doi.org/10.1016/j.cortex.2020.02.024

2020 · peer-reviewed journal · [DOI: 10.1016/j.cortex.2020.02.024](https://doi.org/10.1016/j.cortex.2020.02.024) · [code/repository](https://osf.io/keztf/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: code available, fMRI / eye tracking · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Without instruction, participants varied widely in how much weight they placed on the gaze cue, and this weighting was captured by a single model parameter that agreed with their own reports and with how often they followed the gaze. Tracking a social cue's reliability and tracking the reward structure ran in parallel, engaging partly overlapping striatal and insular regions, and the degree of social weighting behaved as a stable individual characteristic rather than a task-imposed strategy.

**Research question (LLM generated):** Whether people spontaneously use another's gaze as advice when nobody tells them to, and how much they differ in doing so.

**Study focus (LLM generated):** Social inference learning — spontaneous (uninstructed) integration of social gaze cues into probabilistic learning and decision-making; individual differences in weighting social vs non-social information.

**Task description:** Participants chose one of two cards (green or blue) on each of 120 trials to maximize reward, while a computer-generated face shifted its gaze toward one card as implicit advice; winning probabilities of cards and gaze accuracy varied independently across stable and volatile phases.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (computer-generated face gaze cue) and world (card color outcome feedback) |
| Target (learns about) | Other's advice reliability (social cue accuracy) and world (winning card probability) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | omega_2card, omega_2gaze, omega_3card, omega_3gaze, ζ (social cue weight), β (decision noise) |
| θ, social parameter | ζ |
| Y, fit to | Choice behavior (binary: followed gaze advice or not) |

## Computational level

**Players:** Single agent (participant), single social cue source (computer-generated face)

**Agent constellation:** Dyadic-observation (Participant chooses cards while a single computer-generated face provides implicit advice via gaze direction; the face does not respond to the participant's choices, so this is passive observation of one social cue source.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Social cue integration; Source credibility and expertise; Uncertainty and change; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which of the green or blue card will win on each trial, from both the learned card color probability and the gaze cue.
- Inference: Inferring the accuracy of the social gaze cue and the volatility of that accuracy as a hierarchical belief trajectory, without ever being instructed that the face carries information.
- Action / policy: Choosing one of two cards by combining the social and non-social belief trajectories with an estimated weighting factor, individual variation in which was the key predictor of putamen and insula activity at decision.

**Partner type:** artificial (A computer-generated face presented at screen center that raises its eyes and shifts gaze toward a card; participants were told only that the face made the task more interesting.)

**Setting:** lab

**Stimuli:** Computer-generated face with gaze shifts, colored cards (green/blue), binary feedback (correct/incorrect), reward values (1–9)

**Keywords:** Learning and decision-making, Social inference, Bayesian modelling, fMRI

### Main results and effect sizes

- Bayesian model selection: Three-level HGF with combined response model was the winning model (XP = .937, PXP = .627)
- Social weighting parameter ζ correlated with subjective report of gaze use (r_s(48) = .453, p = .001)
- ζ correlated with proportion of advice-following trials (r_s(48) = .487, p < .001)
- Main effect of task phase on advice-taking (F(2,96) = 57.05, η² = .543)
- Main effect of covariate ζ on advice-taking (F(1,48) = 17.54, η² = .268)
- Interaction ζ × task phase (F(2,96) = 6.832, η² = .125)
- Predicted gaze accuracy (μ̂₁, gaze) during choice: activity in R inferior temporal gyrus (T = 7.9), R putamen/pallidum, bilateral parietal regions
- Individual differences in social weighting (subjective report): differential activity in L/R putamen and L/R insula (T_peak = 4.78 L insula; T_peak = 4.65 R rectal gyrus/putamen)
- Negative social PE during wrong choices: R insula (T = 5.51), R IFG, R rolandic operculum, L posterior-medial frontal gyrus
- Non-social PE (|δ₁, card|) when advice correct: L insula, R middle cingulate cortex, bilateral posterior-medial frontal, ACC
- Non-social uncertainty (−σ̂₁, card) during choice: R insula, R rolandic operculum

**Effect sizes:**

- ζ ~ subjective gaze use: r_s(48) = .453
- ζ ~ gaze helpful: r_s(48) = .292
- ζ ~ advice following: r_s(48) = .487
- Task phase main effect: η² = .543
- ζ main effect on advice-taking: η² = .268
- ζ × task phase interaction: η² = .125
- High vs volatile phase advice-taking: d = 1.04
- Low vs volatile phase: d = 0.41
- Low vs high phase: d = 1.179

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer-generated face providing gaze cue) [social] |
| Source content | action/policy (gaze direction as implicit advice) [social] |
| Target type | other (accuracy/reliability of the social cue) [social] |
| Target content | state (mental state; inferred trustworthiness/accuracy of advice) [social] |

## Algorithmic level

**Winning model:** Three-level HGF with parallel social/non-social learning streams + response model combining log-volatility of both gaze and card with participant-specific decision noise β (Model 1: g(t) = β·exp(−½(μ̂₃, card + μ̂₃, gaze)); parameters: ω₂card, ω₂gaze, ω₃card, ω₃gaze, ζ, β)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (prediction error learning under hierarchical uncertainty)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ω₂card: evolution rate at level 2 for card (mean = −3.317, SD = 1.765) — governs how fast card contingency beliefs update
- ω₂gaze: evolution rate at level 2 for gaze (mean = −3.193, SD = 1.931) — governs how fast gaze contingency beliefs update
- ω₃card: evolution rate at level 3 for card volatility (mean = −5.889, SD = 0.326)
- ω₃gaze: evolution rate at level 3 for gaze volatility (mean = −6.000, SD = 0.091)
- ζ [S]: social cue weighting parameter — relative weight on precision of gaze vs card (mean = 1.402, SD = 0.776)
- β: inverse decision temperature / decision noise (mean = −1.343, SD = 2.609)

**Update rule (LLM generated):**

$$
\Delta \mu _i^(k) \propto  (\pi _{i-1}^(k) / \pi _i^(k)) \delta _{i-1}^(k)
$$

**Social term (LLM generated):**

$$
b^(t) = w_{gaze}^(t) \mu _{1,gaze}^(t) + w_{card}^(t) \mu _{1,card}^(t)
$$

**Social parameter(s):** ζ (zeta) — weighting parameter representing the relative sensitivity to social (gaze) input compared to non-social (card) input; higher ζ means stronger reliance on social cue precision during decision-making.

**Social parameter, fitted value:** ζ = 1.402 (SD = 0.776)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF + Response Model 1 (gaze+card volatility + β) | HGF | 6 | LME → BMS (XP=.937, PXP=.627, EXP_P=.464) |
| HGF + Response Model 2 (gaze volatility + β) | HGF | 5 | LME → BMS (EXP_P=.098, PXP=.067) |
| HGF + Response Model 3 (card volatility + β) | HGF | 5 | LME → BMS (EXP_P=.077, PXP=.067) |
| HGF + Response Model 4 (β only) | HGF | 5 | LME → BMS (EXP_P=.031, PXP=.067) |

**Comparison metric:** Log model evidence (LME) subjected to random-effects Bayesian Model Selection (BMS); reports exceedance probability (XP), protected exceedance probability (PXP), and expected posterior probability (EXP_P)

**Fitting method:** Individual-level fit (model inversion using quasi-Newton optimization per participant via TAPAS/HGF toolbox v4.1)

**Fitted data:** Choice behavior (binary: followed gaze advice or not)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors derived from HGF belief trajectories)

**Analysis type:** whole-brain (cluster-forming threshold p < .001 uncorrected, cluster-level FWE correction p < .05)

**Contrasts:**

- μ̂₁, gaze (predicted gaze accuracy) during choice > baseline → R ITG, R putamen/pallidum, bilateral parietal
- μ̂₁, gaze × subjective gaze use (individual differences) → L/R putamen, L/R insula
- μ̂₁, gaze × ζ (computational individual differences) → R inferior occipital gyrus
- −σ̂₁, card (negative non-social uncertainty) during choice > baseline → R insula, R rolandic operculum
- δ₁, gaze < 0 (negative social PE) during wrong choices > baseline → R insula (T=5.51), R IFG, R rolandic operculum, L posterior-medial frontal
- |δ₁, card| (non-social PE) when advice correct > baseline → L insula, R middle cingulate, bilateral posterior-medial frontal, ACC
- δ₁, gaze > 0 (positive social PE) during correct choices > baseline → R lingual gyrus, R middle occipital gyrus
- Face fixation proportion during choice → R STG, R IPL, R angular gyrus (at p < .005)

**Key regions:** putamen, ACC, insula, AI, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, vmPFC, striatum, insula, ACC, amygdala, PCC/precuneus, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R Inferior Temporal Gyrus | 52 | −60 | −6 |
| R Fusiform Gyrus | 40 | −72 | −18 |
| L SupraMarginal Gyrus | −58 | −24 | 36 |
| L Inferior Parietal Lobule | −54 | −36 | 50 |
| R Precentral Gyrus | 58 | 10 | 30 |
| L Precentral Gyrus | −34 | −10 | 58 |
| R Superior Frontal Gyrus | 26 | −6 | 68 |
| R Postcentral Gyrus | 54 | −22 | 34 |
| R SupraMarginal Gyrus | 62 | −16 | 28 |
| L Inferior Temporal Gyrus | −50 | −68 | −8 |
| R Putamen | 18 | 14 | −10 |
| R Pallidum | 22 | 2 | 0 |
| R Superior Orbital Gyrus | 18 | 22 | −18 |
| L Insula Lobe | −26 | 12 | −16 |
| L Putamen | −22 | 16 | 0 |
| R Rectal Gyrus | 20 | 18 | −12 |
| R Putamen | 30 | 10 | 0 |
| R Insula Lobe | 36 | 6 | 12 |
| R Rolandic Operculum | 46 | −2 | 14 |
| R Insula Lobe | 36 | 6 | 10 |
| R Rolandic Operculum | 52 | 8 | 4 |
| R Inferior Frontal Gyrus (p. Orbitalis) | 36 | 32 | −4 |
| L Posterior-Medial Frontal Gyrus | 0 | 4 | 64 |
| R Lingual Gyrus | 14 | −98 | −8 |
| L Insula Lobe | −42 | 14 | −2 |
| R Middle Cingulate Cortex | 8 | 20 | 38 |
| L Posterior-Medial Frontal Gyrus | −4 | 12 | 48 |
| R Inferior Frontal Gyrus (p. Orbitalis) | 34 | 24 | −8 |
| R Insula Lobe | 42 | 18 | −4 |
| R Inferior Occipital Gyrus | 36 | −74 | −6 |
| L Postcentral Gyrus | −18 | −32 | 68 |
| R Rectal Gyrus | 20 | 16 | −12 |
| R Putamen | 32 | 10 | 2 |
| R Insula Lobe | 38 | 6 | 12 |
| R Inferior Occipital Gyrus | 36 | −74 | −6 |
| L Postcentral Gyrus | −18 | −32 | 68 |
| R Caudate Nucleus | 12 | 16 | −8 |
| R Amygdala | 26 | 0 | −14 |
| L Middle Occipital Gyrus | −32 | −90 | 18 |
| L Precuneus | −8 | −58 | 14 |
| L Inferior Temporal Gyrus | −36 | −42 | −16 |
| R Middle Cingulate Cortex | 4 | −40 | 32 |
| L Putamen | −20 | 10 | −6 |
| L Mid Orbital Gyrus | −2 | 50 | −8 |
| R Superior Temporal Gyrus | 48 | −46 | 20 |
| R Inferior Parietal Lobule | 44 | −62 | 58 |
| R Angular Gyrus | 60 | −60 | 36 |

## Study methodology, limitations and future directions

**Study design:** experiment (systematically varied probability/volatility schedule of the social (gaze) and non-social (card) cues within a probabilistic learning task)

**Field of study:** Neuroscience

**Method:** fMRI (with simultaneous eye-tracking)

**Population:** healthy adults (18–48)

**Sample size:** N = 50 (25 female; mean age 24.8 ± 5 years, range 18–48; from 55 recruited, 5 excluded); eye-tracking analysis: N = 44 (6 excluded for poor signal); individual differences fMRI analysis with questionnaire: N = 48 (2 missing questionnaire data)

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "No part of the study procedures or analyses were pre-registered prior to the research being conducted.")

**Role of modeling:** mediator / correlate (Individual differences in the social-weighting parameter z (from the winning HGF) correlated with putamen/insula activity and with advice-taking behavior; belief and social prediction-error trajectories were regressed against BOLD.)

**Code / repository:** [https://osf.io/keztf/](https://osf.io/keztf/)

**Limitations (from the paper):**

- We did not have a non-social control condition, for instance in form of an arrow pointing to one of the cards. Therefore, we cannot fully determine whether individual differences in social cue weighting associated with insula and putamen activity can be attributed to purely social or more general learning processes"
- co-activation of putamen and insula has been found in non-social cueing tasks
- social prediction errors did not activate mentalization regions (TPJ, dmPFC), possibly due to uninstructed nature reducing statistical power as subgroup of participants did not use social information.

**Future directions (from the paper):**

- We did not have a non-social control condition... Therefore, we cannot fully determine whether individual differences in social cue weighting associated with insula and putamen activity can be attributed to purely social or more general learning processes.
- These findings raise the potential of our method for studying aberrant social inference in psychiatric disorders... It would be interesting to investigate whether this would be reflected in processing abnormalities in the insula and putamen.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+context |
| Neural | shared |

## Fields flagged low or medium confidence

- PXP of winning model is .627, which is moderate (MEDIUM confidence that this is clearly the best model)
- Sutton K1 and RW model n_params not explicitly stated — inferred from model descriptions (MEDIUM)
- Social degree not explicitly rated in paper (extraction-specific field)

---

Study ID `a80de13010a4dd07a_s1` · [Open this study on the review website](../index.html#paper/henco2020a)
