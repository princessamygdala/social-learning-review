# Müller-Pinzler et al. (2022)

**Neurocomputational mechanisms of affected beliefs**

Müller-Pinzler, L., Czekalla, N., Mayer, A. V., Schröder, A., Stolz, D. S., Paulus, F. M., & Krach, S. (2022). Neurocomputational mechanisms of affected beliefs. *Communications Biology*, *5*, 1241. https://doi.org/10.1038/s42003-022-04165-3

2022 · peer-reviewed journal · [DOI: 10.1038/s42003-022-04165-3](https://doi.org/10.1038/s42003-022-04165-3) · [code/repository](https://github.com/gamlj/gamljin)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Beliefs about one's own competence were updated more from unfavorable than favorable feedback, while beliefs about another person were not, and the size of that asymmetry tracked reported embarrassment and pride and the recruitment of insula, amygdala and midbrain circuitry. Self-belief formation in a social setting is shaped by the emotions evaluation provokes rather than by the evidence alone.

**Research question (LLM generated):** Whether the emotions provoked by performance feedback bias how people build beliefs about their own ability.

**Study focus (LLM generated):** Self-efficacy belief formation; how affect (embarrassment, pride) biases valence-specific learning during the formation of self-efficacy beliefs via prediction errors.

**Task description:** Participants completed the Learning Of Own Performance (LOOP) task, estimating properties (e.g., heights of buildings, weights of animals) and receiving manipulated performance feedback as percentile ranks, forming beliefs about their own and a confederate's cognitive estimation abilities across high and low ability conditions. After approximately every 20 trials, participants rated their current emotional state (embarrassment, pride, happiness, stress).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; manipulated performance feedback (percentile ranks) generating prediction errors |
| Target (learns about) | Self (own cognitive estimation ability / self-efficacy belief) and other (confederate's estimation ability) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_Self/PE+, α_Self/PE-, α_Other/PE+, α_Other/PE-, w, EXP_1 Self-High, EXP_1 Self-Low, EXP_1 Other-High, EXP_1 Other-Low |
| θ, social parameter | alpha_Self/PE+ |
| Y, fit to | choice behavior (performance expectation ratings) |

## Computational level

**Players:** Single agent (participant), single target (confederate presented as another participant)

**Agent constellation:** Dyadic-observation (Participant alternates between performing the estimation task themselves (Self condition) and observing a confederate (presented as another participant performing the task simultaneously in an adjacent room) receive feedback (Other condition); the confederate does not respond live to the participant.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Mentalizing and social inference; Self-efficacy and ability beliefs; Evaluative feedback from an agent; Competence and reliability as attributes

**Agent goal:**

- Prediction: Rating the expected performance (percentile rank) of oneself or of the confederate on the upcoming estimation trial.
- Inference: Inferring one's own and the confederate's underlying cognitive estimation ability (high versus low ability condition) from the sequence of percentile-rank feedback.
- Evaluation: Valence-weighted evaluation of the feedback itself, i.e. how the affective value (pride, embarrassment) of positive versus negative prediction errors biases how much each is used to update the belief.

**Partner type:** artificial (A confederate was introduced as a second participant working in an adjacent room, but performance feedback for both agents was experimentally manipulated and predetermined.)

**Setting:** lab

**Stimuli:** Estimation questions (properties of objects), manipulated percentile performance feedback, emotion rating scales

### Main results and effect sizes

- Main Results:
- Negativity bias in self-efficacy belief formation: higher learning rates for negative than positive PEs for Self (d = -0.425; mean alpha_Self/PE+ = 0.25, mean alpha_Self/PE- = 0.35)
- Agent x PE Sign interaction on learning rates (F(1,67) = 21.47, partial eta-squared = 0.243)
- Valence Learning Bias predicted by embarrassment (beta = -0.22) and pride (beta = 0.56) jointly (R-squared = 0.41, f-squared = 0.64)
- Valence Learning Bias correlated with self-esteem (rho = 0.33)
- Pupil dilation scaled with PE surprise (beta = 0.067) and PE valence (beta = -0.113)
- Embarrassment modulated pupil-PE valence association (beta = -0.0004)
- Neural PE valence tracking in dAI, vAI, amygdala, mPFC, VTA/SN modulated by Valence Learning Bias (all FWE-corrected within ROIs)
- Self-related PE valence associated with NAcc/VS, mPFC, bilateral angular gyrus activation
- Self > Other PE valence: NAcc/VS (right: t(38) = 5.23; left: t(38) = 5.77)
- Functional connectivity of right dAI with bilateral amygdala, mPFC, VTA/SN scaled with negative PE valence for Self > Other (FWE-corrected within ROIs)
- Independent effects of pride and embarrassment on neural PE valence tracking in amygdala (R-squared = 0.33), dAI (R-squared = 0.36), mPFC (R-squared = 0.36), VTA/SN (R-squared = 0.36)

**Effect sizes:**

- Main Results:
- Negativity bias in self-efficacy belief formation: higher learning rates for negative than positive PEs for Self (d = -0.425; mean alpha_Self/PE+ = 0.25, mean alpha_Self/PE- = 0.35)
- Agent x PE Sign interaction on learning rates (F(1,67) = 21.47, partial eta-squared = 0.243)
- Valence Learning Bias predicted by embarrassment (beta = -0.22) and pride (beta = 0.56) jointly (R-squared = 0.41, f-squared = 0.64)
- Valence Learning Bias correlated with self-esteem (rho = 0.33)
- Pupil dilation scaled with PE surprise (beta = 0.067) and PE valence (beta = -0.113)
- Embarrassment modulated pupil-PE valence association (beta = -0.0004)
- Neural PE valence tracking in dAI, vAI, amygdala, mPFC, VTA/SN modulated by Valence Learning Bias (all FWE-corrected within ROIs)
- Self-related PE valence associated with NAcc/VS, mPFC, bilateral angular gyrus activation
- Self > Other PE valence: NAcc/VS (right: t(38) = 5.23; left: t(38) = 5.77)
- Functional connectivity of right dAI with bilateral amygdala, mPFC, VTA/SN scaled with negative PE valence for Self > Other (FWE-corrected within ROIs)
- Independent effects of pride and embarrassment on neural PE valence tracking in amygdala (R-squared = 0.33), dAI (R-squared = 0.36), mPFC (R-squared = 0.36), VTA/SN (R-squared = 0.36)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own performance feedback) / (social): other (confederate's performance feedback) [non-social] |
| Source content | outcome (performance feedback percentile) [non-social] |
| Target type | self (own ability belief) / (social): other (confederate's ability) [non-social] |
| Target content | state (self-efficacy belief / ability belief) [non-social] |

## Algorithmic level

**Winning model:** Extended Valence Model (Model 8): RW with separate learning rates for positive and negative PEs for Self vs. Other, plus normal-distribution decay weighting factor w (alpha_Self/PE+, alpha_Self/PE-, alpha_Other/PE+, alpha_Other/PE-, w, 4 initial beliefs = 9 parameters)Update equation: EXP(t+1) = EXP(t) + alpha * PE(t) * (1 - w * ND), where ND = relative probability density of normal distribution for the feedback value, PE(t) = FB(t) - EXP(t)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_Self/PE+ [S]: learning rate for positive PEs for self (mean = 0.25, SD = 0.13)
- alpha_Self/PE- [S]: learning rate for negative PEs for self (mean = 0.35, SD = 0.20)
- alpha_Other/PE+: learning rate for positive PEs for other (mean = 0.27, SD = 0.16)
- alpha_Other/PE-: learning rate for negative PEs for other (mean = 0.24, SD = 0.15)
- w: weighting factor for normal-distribution decay of learning rates toward extreme feedback values
- 4 x EXP_1 (initial beliefs): separate starting values for Self-High, Self-Low, Other-High, Other-Low
- Derived: Valence Learning Bias = (alpha_Self/PE+ - alpha_Self/PE-) / (alpha_Self/PE+ + alpha_Self/PE-); mean = -0.12

**Update rule (LLM generated):**

```text
EXP_{t+1} = EXP_t + α PE_t (1 − w ND), for the normal decrease (Eq. 3); with PE_t = FB_t − EXP_t (Eq. 1) (Methods, 'Computational modeling', Communications Biology 5:1241, p. 11-12)
```

**Social term (LLM generated):**

```text
No separate social equation: Eq. 1-3 are applied with separate learning rates for Self vs Other and for positive vs negative PEs (α_Self/PE+, α_Self/PE−, α_Other/PE+, α_Other/PE−, Model 8 'ext. Valence Model normal'); the Valence Learning Bias = (α_PE+ − α_PE−)/(α_PE+ + α_PE−) is computed from the Self learning rates (Methods, Computational modeling, p. 12)
```

**Social parameter(s):** Valence Learning Bias [S] = normalized difference between self-related learning rates for positive vs. negative PEs, reflecting the degree to which self-efficacy belief updating is biased toward negative information. Separate alpha_Self vs. alpha_Other learning rates capture agent-specific learning.

**Social parameter, fitted value:** alpha_Self/PE+ = 0.25 (SD = 0.13)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Mean Model (M0) | descriptive | 4 | PSIS-LOO = -2644.4 |
| Unity Model Self=Other (M1) | Rescorla-Wagner | 5 | PSIS-LOO = -1801.3 |
| Context Model Self=Other (M2) | Rescorla-Wagner | 6 | PSIS-LOO = -1681.2 |
| Valence Model Self=Other (M3) | Rescorla-Wagner | 6 | PSIS-LOO = -1679.3 |
| Unity Model Self!=Other (M4) | Rescorla-Wagner | 6 | PSIS-LOO = -1621.2 |
| Context Model Self!=Other (M5) | Rescorla-Wagner | 8 | PSIS-LOO = -1599.9 |
| Valence Model Self!=Other (M6) | Rescorla-Wagner | 8 | PSIS-LOO = -1346.4 |
| ext. Valence Model linear (M7) | Rescorla-Wagner | 9 | PSIS-LOO = -1251.4 |
| ext. Valence Model normal (M8) [WINNER] | Rescorla-Wagner | 9 | PSIS-LOO = -1208.3 |

**Comparison metric:** PSIS-LOO (approximate leave-one-out cross-validation using Pareto smoothed importance sampling) + BMS (Bayesian model selection with protected exceedance probability pxp > .999, BOR < .001)

**Fitting method:** individual-level-fit (Bayesian MCMC sampling via RStan; 3 chains, 2400 post-burn-in samples per chain after 1000 burn-in, thinned by factor of 3)

**Fitted data:** choice behavior (performance expectation ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: signed PE values as PE valence, unsigned PE values as PE surprise) + PPI (psychophysiological interaction for dAI functional connectivity)

**Analysis type:** both (whole-brain FWE for main contrasts; ROI analyses with FWE correction within predefined ROIs for covariate analyses)

**Contrasts:**

- PE surprise for Self: mPFC, L insula/temporal pole (FWE whole-brain)
- PE surprise for Other: bilateral temporal pole, R angular gyrus, mPFC (FWE whole-brain)
- PE valence for Self: NAcc/VS, mPFC, bilateral angular gyrus/SPL, precentral gyrus (FWE whole-brain)
- Self > Other PE valence: bilateral NAcc/VS (FWE whole-brain)
- Agent x PE Sign interaction: angular gyrus, bilateral NAcc/VS, PCC/precuneus, precentral gyrus (cluster-FWE)
- Self > Other feedback: bilateral insula, ACC, thalamus (FWE whole-brain)
- PPI right dAI (Self > Other, negative PE valence): bilateral amygdala, VTA/SN, mPFC (FWE within ROIs)
- PPI left dAI (Self > Other, negative PE valence): L amygdala, VTA/SN (FWE within ROIs)
- PE valence x Valence Learning Bias: bilateral dAI, vAI, amygdala, mPFC, VTA/SN (FWE within ROIs)
- PE valence x embarrassment: R dAI, bilateral amygdala, VTA/SN (FWE within ROIs)

**Key regions:** NAcc, mPFC, ACC, TP, insula, AI, amygdala, VTA

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, dmPFC, STS, striatum, PCC/precuneus, amygdala

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Paracingulate gyrus / superior frontal gyrus | -6 | 50 | 20 |
| Temporal Pole/Frontal Orbital Cortex (L) | -39 | 17 | -22 |
| Superior Frontal Gyrus (R) | 12 | 20 | 62 |
| Temporal Pole/Frontal Orbital Cortex (L) | -30 | 11 | -28 |
| Temporal Pole/Frontal Orbital Cortex (L) | -33 | 17 | -28 |
| Temporal Pole/Frontal Orbital Cortex (R) | 39 | 20 | -28 |
| Angular Gyrus/Posterior Supramarginal Gyrus (R) | 48 | -46 | 26 |
| Superior Frontal Gyrus/Frontal Pole (R/L) | 6 | 53 | 26 |
| Frontal Pole/Superior Frontal Gyrus (R) | 9 | 47 | 47 |
| Posterior Supramarginal Gyrus/Angular Gyrus (L) | -51 | -49 | 17 |
| Temporal Pole (R) | 48 | 17 | -31 |
| Superior/Middle Frontal Gyrus (L) | -15 | 29 | 53 |
| Superior Parietal Lobule/Superior Lateral Occipital Cortex (L) | -36 | -58 | 56 |
| Angular Gyrus/Posterior Supramarginal Gyrus (L) | -45 | -55 | 35 |
| Caudate/Accumbens (L) | -9 | 20 | -1 |
| Caudate/Accumbens (R) | 12 | 17 | -1 |
| Superior Lateral Occipital Gyrus/Angular Gyrus (R) | 48 | -61 | 41 |
| Postcentral Gyrus/Superior Parietal Lobule (L) | -45 | -34 | 56 |
| Accumbens (L) | -9 | 26 | -1 |
| Caudate/Accumbens (R) | 12 | 17 | -4 |
| Angular Gyrus/Superior Lateral Occipital Cortex (R) | 48 | -58 | 41 |
| Angular Gyrus/Superior Parietal Lobule (L) | -42 | -55 | 44 |
| Putamen/Pallidum (R) | 18 | 5 | -10 |
| Caudate/Accumbens (R) | 12 | 20 | -1 |
| Caudate/Accumbens (L) | -9 | 20 | -1 |
| Precentral Gyrus (L) | -18 | -19 | 53 |
| Posterior Cingulate Gyrus/Precuneus (R/L) | -15 | -43 | 32 |
| Amygdala (R) | 33 | -1 | -31 |
| Amygdala (L) | -27 | -4 | -25 |
| VTA/SN (R/L) | -18 | -16 | -13 |
| mPFC (R/L) | -9 | 35 | 53 |
| Amygdala (L) | -30 | -4 | -22 |
| VTA/SN (R/L) | -9 | -13 | -13 |

## Study methodology, limitations and future directions

**Study design:** experiment (manipulated performance feedback in the LOOP task (High vs Low Ability; Self vs Other agent))

**Field of study:** Neuroscience

**Method:** fMRI + pupillometry + behavioral

**Population:** healthy adults (18–28)

**Sample size:** N = 69 total (39 fMRI [26 females, ages 18-28, M = 22.3, SD = 2.65] + 30 behavioral [24 females, ages 18-32, M = 23.3, SD = 3.97]); pupil data: n = 36 (3 excluded from fMRI sample for insufficient data quality). 48 initially recruited for fMRI, 9 excluded (6 did not believe cover story, 3 inattentive).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The self-related valence learning bias (alpha+ vs alpha-) correlated with reported embarrassment (negative) and pride (positive) and with self-esteem, and mapped onto valence-specific prediction-error responses in anterior insula, amygdala, VTA/SN and mPFC.)

**Code / repository:** [https://github.com/gamlj/gamljin](https://github.com/gamlj/gamljin)

**Limitations (from the paper):**

- the directionality of the effects remains to be determined"
- "some of the key findings of the present study emerged at the level of individual differences" (correlational)
- the negativity bias was not universal -- "just under a third of the participants still showed a positive learning bias"
- context-dependence of biases noted (may differ across tasks and stressful vs. non-stressful contexts)
- acknowledged that "it is not always straightforward to determine under which conditions a strategy is adaptive or whether the affective experience can ameliorate the individual's well-being"

**Future directions (from the paper):**

- While the directionality of the effects remains to be determined, the dynamics in the functional connectivity of the dAI suggest a modulatory role in this process.
- It is not always straightforward to determine under which conditions a strategy is adaptive or whether the affective experience can ameliorate the individual's well-being.
- The results have broader implications concerning any context that provides personal evaluations based on behavioral performance, which may in turn have a relevant impact on developmental processes and future behavior.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- learning_mode social classification: MEDIUM -- the primary learning (self-efficacy from performance feedback) could be classified as non-social; the social element comes from the confederate context and self-conscious emotions. Classified as having social components but this is debatable.
- w parameter mean fitted value: not reported in text (LOW)
- Initial belief parameter mean fitted values: not reported individually (MEDIUM)

---

Study ID `aa9af9e1a3bf50f6f_s1` · [Open this study on the review website](../index.html#paper/mullerpinzler2022a)
