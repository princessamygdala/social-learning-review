# Aktas et al. (2026)

**Social Prediction Error Signals During the Trust Game in Patients with Schizophrenia: An fMRI Study**

Aktas, E. O., Keskin, K., Candemir, C., Uyar, A., Sungur, I., Oguz, K., Erdogan, Y., Kitis, O., & Gonul, A. S. (2026). Social prediction error signals during the trust game in patients with schizophrenia: An fMRI study. Biological Psychiatry: Cognitive Neuroscience and Neuroimaging. Advance online publication. https://doi.org/10.1016/j.bpsc.2026.08.003

2026 · peer-reviewed journal (journal pre-proof; uncorrected version, not yet the version of record) · [DOI: 10.1016/j.bpsc.2026.08.003](https://doi.org/10.1016/j.bpsc.2026.08.003)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Clinical or lesion, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Trust learning in schizophrenia: how patients with chronic schizophrenia and healthy controls update expectations about a partner's trustworthiness from trial-by-trial reciprocation feedback in an iterative trust game, and how the learning rate, the precision of choice, the magnitude of prediction errors across a volatile block, and the neural encoding of prediction errors differ between groups and relate to positive symptom severity.

**Task description:** Participants played 60 trials of an iterative trust game in the scanner as the investor, having briefly met the trustee beforehand, and on each trial chose to keep 40 Turkish Lira (an even 20/20 split) or to invest it, which tripled the endowment to 120 TL and let the trustee either share it equally or keep all of it. The trustee's responses were preprogrammed to reciprocate on 80% of trials in block 1, 50% in block 2 and 80% in block 3 (20 trials each, outcome order randomized per participant), with each 24 s trial comprising a 6 s decision phase showing the trustee's photograph, a 3 s response window, a 3 s anticipation phase and an outcome phase, separated by a jittered 3-6 s inter-trial interval.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (the trustee); whether they reciprocated or kept the tripled investment on each trial. |
| Target (learns about) | Other (the trustee); their trustworthiness, held as the expected value of investing. |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (trial-by-trial keep versus invest decisions). The resulting trial-by-trial prediction errors were then used as parametric modulators in the fMRI GLM and as the dependent variable in the mixed-effects analysis of \|PE\|. |

## Computational level

**Players:** Single agent (participant as investor), dyadic with one trustee for the whole session; the trustee was a real person the participant met before scanning but their in-task responses were preprogrammed.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Uncertainty and change; Trust and trustworthiness; Reciprocity; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether the trustee will reciprocate on the coming trial, held as the expected value of investing and updated by the trial-by-trial prediction error that also served as the parametric fMRI regressor.
- Inference: Inferring how trustworthy this particular trustee is, and whether a run of non-reciprocation means the trustee has changed, across a block structure that moves from 80 percent to 50 percent and back to 80 percent reciprocation.
- Evaluation: Evaluating the expected value of investing against the safe 20 Turkish Lira split, with the learning rate (alpha) setting how fast that value moves and the inverse temperature (beta) how precisely it governs choice.
- Action / policy: Choosing on each of 60 trials whether to keep the 40 Turkish Lira or invest it with the trustee.

**Partner type:** artificial (Participants briefly met the trustee in person before scanning to raise ecological validity, but the trustee's reciprocal and deceptive responses were preprogrammed at fixed reciprocation rates per block, so the counterpart's behavior in the task was scripted.)

**Setting:** lab

**Stimuli:** The trustee's photograph during the decision phase, monetary amounts in Turkish Lira (40 TL endowment, 20/20 split for keeping, 120 TL tripled pot), and outcome screens showing the trustee's share-or-keep choice.

### Main results and effect sizes

- Model-free: patients showed lower win-stay probability than controls (SZ M = 0.53 +/- 0.39 versus HC M = 0.74 +/- 0.20; permutation test, 10,000 resamples), while loss-shift did not differ (SZ M = 0.47 +/- 0.32 versus HC M = 0.42 +/- 0.25), i.e. an asymmetric failure to use positive social feedback.
- Model comparison at the group level: the simple Rescorla-Wagner model won on summed BIC (6121.70), beating the null model (delta BIC = 698.87), the dual-alpha model (delta BIC = 100.81) and the adaptive-learning-rate model (delta BIC = 289.53).
- Individual best fits (Supplementary Table S1) split by group: 31 of 54 controls were best fit by simple RL, while 19 of 31 patients were best fit by the ZERO-PARAMETER NULL MODEL. Across the whole sample, 40 simple RL, 34 null, 8 dual alpha, 3 adaptive.
- Parameters: patients had lower learning rates (median alpha = 0.051) than controls (median alpha = 0.197), surviving Bonferroni correction; inverse temperature differed only at trend level (median beta HC = 3.577 versus SZ = 3.499); model fit was lower in patients (median pseudo-R-squared = 0.047 versus 0.178), surviving Bonferroni correction at alpha_corrected = 0.0166.
- Clinical correlates within the SZ group (N = 27): the regression predicting learning rate was not significant (F(2, 24) = 1.82), but the regression predicting log-transformed inverse temperature was (F(2, 24) = 4.02, R-squared = 0.25), with higher PANSS positive scores predicting LOWER beta, i.e. more stochastic choice (t = -2.51). Duration of illness, negative symptoms and SCoRS were unrelated to either parameter.
- Trial-wise absolute prediction errors (linear mixed model with random subject intercept, covarying age and sex): controls increased |PE| in the volatile 50% block relative to block 1 (coefficient = 0.032, z = 2.74), and a group x block interaction showed patients failed to do so (coefficient = -0.039, z = -2.07). No group difference at baseline or in the final block. Age and sex did not predict |PE|.
- fMRI in controls, PE as a parametric modulator: left visual/occipital cortex (k = 1833, Z = 5.82, peak pFWE = 0.005), caudate/nucleus accumbens (k = 223, Z = 4.73, peak pFWE = 0.016) and right ventral striatum (k = 27, Z = 4.54, peak pFWE = 0.036).
- fMRI group contrast HC > SZ: attenuated PE-related response in patients in a left lateral occipital / middle occipital cluster extending into fusiform gyrus (k = 177, Z = 4.83, peak pFWE = 0.001). No region showed greater PE-related activation in patients.

**Effect sizes:**

- The paper reports almost no standardized effect sizes. What is available: R-squared = 0.25 for the regression of log inverse temperature on clinical predictors; McFadden's pseudo-R-squared as a model-fit index (median 0.047 in patients versus 0.178 in controls); BIC differences for model comparison (delta BIC = 698.87, 289.53 and 100.81 relative to simple RL); linear mixed-model coefficients on z-scored |PE| (0.032 with z = 2.74; -0.039 with z = -2.07); group medians for alpha (0.051 versus 0.197) and beta (3.499 versus 3.577); group means and SDs for win-stay (0.53 +/- 0.39 versus 0.74 +/- 0.20) and loss-shift (0.47 +/- 0.32 versus 0.42 +/- 0.25); and peak Z values with cluster sizes for the imaging results (Z = 5.82, 4.73, 4.54, 4.83; k = 1833, 223, 27, 177). No Cohen's d, no eta-squared, no correlation coefficients for the group comparisons; the behavioral group differences are reported as permutation p-values on median differences, which is a test statistic rather than an effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a single 'trustee' whom participants briefly met in person before scanning and who was represented on screen by their photograph, but whose responses were preprogrammed). [social] |
| Source content | outcome (whether the trustee shared the tripled endowment or kept it). The outcome is jointly produced: it exists only when the participant chooses to invest, so on 'keep' trials no social information is delivered at all; mark as **joint** in the sense that the participant's own action gates the feedback. [social] |
| Target type | other (the trustee). [social] |
| Target content | state (mental state; the trustee's trustworthiness / willingness to reciprocate, held in the model as a single expected value V for the invest option). [social] |

## Algorithmic level

**Winning model:** Simple Rescorla-Wagner model with softmax action selection, 2 free parameters. Prediction error delta_t = R_t - V_t; value update V_{t+1} = V_t + alpha * delta_t; choice rule P(invest_t) = 1 / (1 + exp(-beta (V_t - V_keep))) where V_keep is the fixed value of the safe option. Fitted per participant by maximum a posteriori estimation (L-BFGS-B with multi-start) using a Beta(1.1, 1.1) prior on alpha and a Gamma(k = 2.5, theta = 2.5) prior on beta. Group medians: alpha = 0.197 (HC) versus 0.051 (SZ); beta = 3.577 (HC) versus 3.499 (SZ). Important caveat stated by the authors: although simple RW won at the aggregate level, the zero-parameter null model (P(invest) = 0.5) was the best individual fit for 19 of 31 patients, so the patients' fitted alpha and beta are, in the authors' own words, 'may be noisy'.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning with a softmax (logistic) choice rule

**Class:** prediction error learning; the learned quantity is a belief about a partner's trustworthiness, so it also functions as trait inference about a social partner

**MB / MF / Bayesian:** MF. A model-free delta rule over a single expected value with no representation of the trustee's decision process, no state transition model and no explicit volatility estimate. Estimation was MAP with weakly informative priors, which is Bayesian estimation of a model-free model, not a Bayesian cognitive model.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - learning rate, bounded 0-1, governing how strongly reciprocation or betrayal feedback revises the expected value of investing in this partner. Prior Beta(1.1, 1.1). Group medians: HC 0.197, SZ 0.051. beta - inverse temperature / decision precision, unbounded above, prior Gamma(k = 2.5, theta = 2.5). Group medians: HC 3.577, SZ 3.499 (trend-level difference). Log-transformed for the clinical regression because of positive skew. V_keep - the fixed value of the safe 'keep' option; its numeric value is never stated. V_0 - the initial expected value of investing; never stated. Parameters of the losing models: alpha_plus and alpha_minus (dual alpha, plus beta); alpha_0, epsilon in [0, 0.5] with a uniform prior, and beta (adaptive). Fitted values for the losing models' parameters are not reported. No means, SDs or ranges are given for alpha and beta, only group medians.

**Social parameter(s):** alpha, the learning rate, is treated as the index of social belief updating: how fast an investor revises their estimate of a partner's trustworthiness from that partner's reciprocation. It is the parameter that separates the groups (0.197 versus 0.051). beta, the inverse temperature, is formally a generic choice-precision parameter, but the authors give it a social-clinical interpretation as precision-weighting of social feedback and it is the parameter that tracks positive symptom severity (t = -2.51, model R-squared = 0.25). Neither parameter is social in its mathematical form; what makes them social here is the content of the outcome (a partner's choice to reciprocate) rather than anything in the equations. There is no partner-specific, mentalizing or other-regarding term in the model.

**Social parameter, fitted value:** alpha

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Simple RL (Rescorla-Wagner; winning model) | delta-rule RL with single learning rate plus softmax | 2 | summed BIC = 6121.70 (lowest); best individual fit for 40 of 85 participants in Table S1 (31 of 54 HC, 9 of 31 SZ) |
| Null (random choice) | zero-parameter chance baseline, P(invest) = 0.5 | 0 | summed BIC = 6820.57, delta BIC = 698.87; nevertheless the best individual fit for 34 of 85 participants and for the MAJORITY of patients (19 of 31) |
| Dual alpha (asymmetric learning) | delta-rule RL with separate learning rates for positive and negative prediction errors plus softmax | 3 | summed BIC = 6222.51, delta BIC = 100.81; best individual fit for 8 participants (5 HC, 3 SZ) |
| Adaptive learning rate | delta-rule RL whose learning rate moves by a fixed step epsilon (bounded 0.001-1.0) up after reciprocation and down after betrayal, plus softmax | 3 | summed BIC = 6411.23, delta BIC = 289.53; best individual fit for 3 participants (3 HC, 0 SZ) |

**Comparison metric:** Bayesian Information Criterion, summed across participants at the group level (the architecture with the lowest cumulative BIC was selected), with delta BIC reported relative to the winner; plus McFadden's pseudo-R-squared computed relative to the null model as an absolute fit index, and per-participant best-fit counts by BIC. No exceedance probabilities and no random-effects Bayesian model selection.

**Fitting method:** individual-level-fit: subject-level maximum a posteriori estimation minimizing the negative log posterior of the observed choices, using L-BFGS-B within a multi-start procedure with varied initial conditions, with weakly informative priors (Beta(1.1, 1.1) on learning rates, Gamma(2.5, 2.5) on inverse temperature, uniform on epsilon). Model SELECTION, however, was done at the group level on summed BIC so that one regressor framework could be applied to all participants in the fMRI analysis.

**Fitted data:** choice behavior (trial-by-trial keep versus invest decisions). The resulting trial-by-trial prediction errors were then used as parametric modulators in the fMRI GLM and as the dependent variable in the mixed-effects analysis of |PE|.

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors): a first-level GLM with Decision, Anticipation and Response phases modeled as delta functions convolved with the canonical HRF, and trial-by-trial prediction error entered as an orthogonalized parametric modulator; six rigid-body motion parameters as nuisance regressors; 128 s high-pass filter; second-level two-sample t-tests and multiple regression. No PPI, DCM, MVPA or RSA.

**Analysis type:** whole-brain (height threshold p < 0.001 uncorrected, cluster-extent FWE-corrected p < 0.05); no ROI analyses were reported

**Contrasts:**

- PE parametric modulation within healthy controls (whole brain, height p < 0.001 uncorrected, cluster FWE p < 0.05): left visual/occipital cortex (k = 1833, Z = 5.82, peak pFWE = 0.005)
- caudate/nucleus accumbens (k = 223, Z = 4.73, peak pFWE = 0.016)
- right ventral striatum (k = 27, Z = 4.54, peak pFWE = 0.036).
- HC > SZ on PE-modulated activity: left lateral occipital cortex / middle occipital gyrus extending into fusiform gyrus (k = 177, Z = 4.83, peak pFWE = 0.001).
- SZ > HC on PE-modulated activity: no significant clusters.
- The PE-modulated results within the SZ group alone are not reported.

**Key regions:** In controls, social prediction error tracked in left lateral occipital/visual cortex, in caudate/nucleus accumbens and in right ventral striatum. Patients showed attenuated prediction error encoding in left lateral occipital cortex extending into fusiform gyrus, which the authors read as degraded precision of the sensory representation of a partner's feedback rather than a striatal reward deficit.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| left visual/occipital cortex (HC, PE parametric modulation) | -42 | -67 | -7 |
| caudate/nucleus accumbens (HC, PE parametric modulation) | 12 | 20 | -1 |
| right ventral striatum (HC, PE parametric modulation) | 15 | -7 | -13 |
| left lateral occipital cortex / middle occipital gyrus extending into fusiform gyrus (HC > SZ) | -27 | -70 | -1 |

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI (3T Siemens Magnetom Verio, 12-channel coil; TR 3000 ms, TE 30 ms, FA 90 degrees, 3 x 3 x 3 mm voxels, 24 min 54 s task run) with model-based parametric-modulator GLM; behavioral modeling with Rescorla-Wagner reinforcement learning fitted by maximum a posteriori estimation; permutation tests, linear mixed-effects modeling of trial-wise prediction errors, and OLS regression against PANSS and SCoRS scores.

**Population:** clinical: chronic, clinically stable, medicated outpatients with DSM-5 schizophrenia (SCID-5 confirmed, no first-episode patients, stable medication for at least six months, current depressive episode / substance use disorder / cerebrovascular-risk comorbidity excluded) compared with healthy controls with no psychiatric history and no family history of schizophrenia; recruited at Ege University, Izmir, Turkey (adults; SZ mean age 39.86 years (SD 11.03), HC mean age 37.74 years (SD 11.94); the exact range is not reported)

**Sample size:** Reported inconsistently across the paper. Main text Methods and Table 1: 33 patients with schizophrenia and 49 healthy controls recruited; 4 SZ and 3 HC excluded for excessive head motion (>0.3 mm in more than 20% of TRs), leaving N = 29 SZ (mean age 39.86, SD 11.03; 17 male, 58.6%; 13.00 years education, SD 3.22; mean illness duration 13.72 years, SD 10.23; age of onset 26.45, SD 7.11; chlorpromazine equivalent 502.25, SD 353.34; PANSS total 43.58, SD 10.26, positive 7.85, SD 2.17, negative 12.08, SD 4.93, general 22.84, SD 5.85; SCoRS-GA 3.74, SD 2.00; FROGS 70.80, SD 8.07) and N = 46 HC (mean age 37.74, SD 11.94; 16 male, 34.8%; 13.22 years education, SD 3.78). The abstract instead says N = 45 controls. The clinical regressions used N = 27 patients. Supplementary Table S1 reports model comparison over N = 85 (54 HC, 31 SZ), which matches no other number in the paper. Patients were clinically stable chronic outpatients on stable medication for at least six months, recruited at Ege University, Izmir, Turkey; controls recruited by advertisement, no psychiatric history and no family history of schizophrenia.

**Publication type:** peer-reviewed journal (journal pre-proof; uncorrected version, not yet the version of record)

**Preregistered:** Not reported - neither the main text nor the supplement mentions preregistration, an OSF or ClinicalTrials entry, or a pre-specified analysis plan.

**Code / repository:** not reported

**Limitations (from the paper):**

- First, the small fMRI clinical sample (N = 29) limits statistical power for detecting subtle clinico-computational correlations, necessitating cautious interpretation
- Second, because a zero-parameter Null model best explained most patients' choices, their extracted learning rates (alpha) and decision noise (beta) parameters may be noisy
- Third, lacking a non-social control task (e.g., a probabilistic slot-machine), it remains unclear whether these deficits are specific to social feedback or reflect domain-general learning impairments
- it could be argued that these attenuated BOLD responses in the SZ group could be attributed to generalized visual attention confounds (addressed by the authors via the parametric-modulation logic)
- future research with larger longitudinal cohorts must map these computational abnormalities onto underlying striatal and prefrontal network dysfunctions

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- sample_size (LOW confidence in any single number - the paper gives 29/46, 29/45, 27, and 31/54 in different places; I have recorded all four and identified their sources rather than choosing one); all_models_tested best-fit counts (MEDIUM - they come from Supplementary Table S1, which is based on N = 85 and therefore on a different sample from the main analyses); fmri_model_type and contrast (MEDIUM - the main text and supplement disagree about whether the PE parametric modulator was placed on feedback onset or on response onset); model_params (MEDIUM - no means, SDs or ranges are reported for alpha and beta, only group medians; V_keep, the initial value V_0 and the fitted parameters of the losing models are never given); effect_size (MEDIUM - the paper reports almost no standardized effect sizes, so this field mostly records test statistics and descriptive medians, as the contract requires me to state); main_result learning-rate and pseudo-R-squared lines (MEDIUM - Results section 3.2 is duplicated and garbled in this pre-proof; I have reported the medians as printed); wc_rule3 (MEDIUM - extensive simulation is reported but in the service of parameter recovery and predictive checks, not as pre-fitting model simulation); publication_type (HIGH - this is an uncorrected journal pre-proof, so numbers may change in the version of record).

---

Study ID `0bcb37c82ed190c62_s1` · [Open this study on the review website](../index.html#paper/aktas2026a)
