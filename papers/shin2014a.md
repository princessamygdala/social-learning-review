# Shin et al. (2014)

**Neural correlates of social perception on response bias**

Shin, Y. S., Kim, H.-y., & Han, S. (2014). Neural correlates of social perception on response bias. Brain and Cognition, 88, 55-64. https://doi.org/10.1016/j.bandc.2014.04.012

2014 · peer-reviewed journal · [DOI: 10.1016/j.bandc.2014.04.012](https://doi.org/10.1016/j.bandc.2014.04.012)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do perceivers come to realize others' response biases (yea-saying versus naysaying) through repeated prediction feedback, and which brain regions track the accumulated probabilistic person knowledge and its updating after incorrect feedback?

**Study focus (LLM generated):** Trait inference / person-knowledge learning with model-based fMRI: identifying the neural correlates of (a) updating person knowledge about a target's response bias following incorrect performance feedback and (b) the accumulated amount of probabilistic person knowledge, estimated trial-by-trial with a State-Space Model, plus how the perceiver's own social desirability bias modulates the processing of a target's negative answers.

**Task description:** The same response prediction task as Experiment 1 was scanned in eight runs of 30 trials: participants saw a target's face and name with a suggested activity, predicted whether that target would agree, and then received feedback showing the target's actual 'yes'/'no' answer color-coded for prediction correctness. The number of activities was increased to 80 and each of the three targets (yea-sayer 80% 'yes', naysayer 80% 'no', neutral 50%) was encountered 80 times, with self-paced probe trials after each run asking for the target's general agreement tendency.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; target's observed yes/no answers plus correct/incorrect feedback on own prediction |
| Target (learns about) | other; the target's internal response criterion (yea-saying vs naysaying response bias) |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | not enumerated (State-Space Model of Smith et al., 2004: random-walk state variance and initial state estimated by EM; the paper names no parameters) |
| Y, fit to | choice behavior (the binary sequence of correct/incorrect prediction outcomes across trials) |

## Computational level

**Players:** Single agent (participant), multi-target (3 pre-scripted female target responders: yea-sayer, naysayer, neutral)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Trait and impression learning; Preference learning

**Agent goal:**

- Prediction: Predicting on each trial whether the target responder will say yes or no to a suggested everyday activity.
- Inference: Inferring each target's internal response criterion (yea-saying versus naysaying bias) as a generalized disposition from her observed answers, reported in probe trials as the target's general agreement tendency.
- Evaluation: Accumulating probabilistic person knowledge trial by trial, quantified as the State-Space Model's hidden learning-state estimate of the probability of a correct prediction, and updating it especially after incorrect performance feedback.

**Partner type:** artificial (Three pre-scripted female target responders (neutral face photographs with names) whose yes/no answers followed fixed probabilities (80% yes, 80% no, 50/50); no real person responded and there was no interaction.)

**Setting:** lab

**Stimuli:** Neutral-expression female face photographs (Korea University Facial Expression Collection, 180x200 px, gray background) with names, 80 everyday activity descriptions, and color-coded verbal feedback ('yes'/'no' in green for correct, red for incorrect predictions)

### Main results and effect sizes

- Prediction accuracy exceeded chance for the yea-sayer (mean probability correct = .71; t(15) = 5.35) and the naysayer (mean probability correct = .66; t(15) = 2.80) but not the neutral target (mean probability correct = .51; t(15) = 1.18, n.s.), replicating Experiment 1.
- The yea-sayer advantage was present at 50 accumulated trials (mean difference = .08; t(15) = 2.27) but had disappeared by 80 trials (mean difference = .06; t(15) = .175), indicating the asymmetry is transient.
- State-Space Model certainty (area under the learning curve) was greater for the yea-sayer (mean AUC = 63.65) than for the naysayer (mean AUC = 51.98); t(15) = 2.44.
- Incorrect > correct performance feedback activated caudate nucleus, bilateral DLPFC, right TPJ, dmPFC, hippocampus/parahippocampal gyrus, insula, PCC and inferior temporal gyrus (z-scores 3.18-4.72; Monte Carlo corrected to p < .05). No voxels showed correct > incorrect feedback even at a liberal threshold.
- Parametric modulation by the State-Space Model knowledge estimate (yea-sayer > naysayer) tracked IPL, DLPFC, caudate nucleus, hippocampus/parahippocampal gyrus and vmPFC (z-scores 2.63-4.33; p < .005 uncorrected, 5-voxel extent).
- Conjunction of the two maps identified caudate nucleus (MNI 16, 2, 20) and DLPFC (MNI -45, 14, 37) as common to feedback-driven updating and accumulated-knowledge tracking.
- Marlowe-Crowne Social Desirability score predicted greater MTL ROI activity for negative versus positive response perception (p < .001, 18-voxel extent, Monte Carlo corrected).
- No standardized effect sizes (d, r, eta-squared, R-squared, BF) are reported; only means, mean differences, t-statistics and peak z-scores.

**Effect sizes:**

- No standardized effect sizes reported. Behavioral: yea-sayer mean probability correct = .71, t(15) = 5.35; naysayer = .66, t(15) = 2.80; neutral = .51, t(15) = 1.18 n.s.; yea vs nay at 50 trials mean difference = .08, t(15) = 2.27; at 80 trials mean difference = .06, t(15) = .175. Model-derived: AUC yea-sayer = 63.65 vs naysayer = 51.98, t(15) = 2.44. Neuroimaging reported as peak z-scores only (range 2.63-4.72; see coordinates_peak). The MTL x social-desirability regression is reported without a beta or r value.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three pre-scripted female target responders) [social] |
| Source content | **joint** - outcome/action (the target's observed 'yes'/'no' answer) together with non-social outcome (correct/incorrect feedback on the perceiver's own prediction) [social] |
| Target type | other (the target responder) [social] |
| Target content | state (mental state; the target's internal decision criterion / response bias, treated by the authors as a stable personality-linked trait) [social] |

## Algorithmic level

**Winning model:** State-Space Model (SSM; Smith et al., 2004): Bernoulli observation equation Pr(n_k | p_k, x_k) = p_k^{n_k} (1 - p_k)^{1 - n_k} with hidden learning state following a Gaussian random walk x_k = x_{k-1} + epsilon_k, epsilon_k ~ N(0, sigma^2_epsilon); estimated by expectation-maximization to yield a per-trial learning curve p_k. No fitted parameter values (sigma^2_epsilon, x_0) are reported anywhere in the paper; only the derived certainty summary (AUC = 63.65 yea-sayer vs 51.98 naysayer) is given. The link function relating x_k to p_k is not written out in the paper.

**Family:** regression or descriptive (no learning rule)

**Family, as the paper names it (from the paper):** State-space model with Bernoulli observation process and Gaussian random-walk latent state (Smith et al., 2004 dynamic learning-curve model); fitted by expectation-maximization

**Class:** Latent learning-state estimation / ideal-observer smoothing of accumulated probabilistic knowledge (the authors contrast it with prediction-error learning: the smoother conditions on the whole response sequence rather than only trials up to the current observation)

**MB / MF / Bayesian:** N/A (not an RL model; a latent-state/ideal-observer statistical learning model)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Hidden learning state x_k (per-trial, per-participant, per-target-condition) [S - it indexes accumulated knowledge about a social target]; probability of a correct prediction p_k derived from x_k [S]; Gaussian random-walk state variance sigma^2_epsilon. No mean fitted values for any parameter are reported. The only model-derived quantity reported numerically is the ideal-observer certainty summarized as area under the learning curve: yea-sayer 63.65, naysayer 51.98. Flag: fitted parameter values are not available in the paper and there is no supplement.

**Update rule (LLM generated):**

$$
Pr(n_k | p_k, x_k) = p_k^{n_k} (1 - p_k)^{1 - n_k}; x_k = x_{k-1} + \epsilon _k
$$

**Social parameter(s):** There is no parameter that is social by construction. The latent learning state x_k (and the derived p_k) is social only by content: it indexes how much person knowledge the perceiver has accumulated about a specific target's response bias, and it is this trial-wise estimate, contrasted yea-sayer > naysayer, that is entered as the parametric fMRI regressor. The model itself is condition-general and contains no term for the target's identity, intentions or mental state.

### Model comparison

[{"name": "State-Space Model (Smith et al., 2004)", "family": "Bernoulli observation + Gaussian random-walk state, EM-fitted", "n_params": "not reported (state variance sigma^2_epsilon and initial state are implied but never enumerated or given values)", "metric": "none - no model comparison was performed"}] Only one model was fitted. Reinforcement learning models are discussed and dismissed by citation (Smith et al., 2004) but were never fitted to these data.

**Comparison metric:** None. Only one model was fitted; no BIC, AIC, LOOIC, exceedance probability, cross-validation or likelihood-ratio test is reported. The claimed superiority of the SSM over reinforcement learning models rests entirely on a citation to Smith et al. (2004), not on any comparison in these data.

**Fitting method:** individual-level-fit (expectation-maximization, maximum likelihood, applied to each participant's binary correct/incorrect response sequence using the learning curve analysis package at www.neurostat.mit.edu). Three non-learners whose accuracy did not exceed chance in either bias condition were excluded before extracting the state-space parameters.

**Fitted data:** choice behavior (the binary sequence of correct/incorrect prediction outcomes across trials)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** both univariate GLM (incorrect vs correct performance feedback, with condition regressors 'yea-sayer_correct', 'yea-sayer_incorrect', 'naysayer_correct', 'naysayer_incorrect', incongruent trials and cue period as nuisance) and model-based fMRI (parametric regressors: the trial-wise State-Space Model knowledge estimate, entered as a parametric modulator for cue and feedback periods); plus a conjunction analysis of the two maps and an MTL ROI regression against social desirability score

**Analysis type:** both

**Contrasts:**

- Incorrect > correct performance feedback, collapsed over bias direction (caudate, bilateral DLPFC, rTPJ, dmPFC, hippocampus, insula, PCC, ITG
- z = 3.18-4.72
- Monte Carlo corrected p < .05). No suprathreshold voxels for correct > incorrect even at p < .01, 5-voxel extent.
- State-Space Model knowledge parametric modulation, yea-sayer > naysayer (IPL, DLPFC, caudate, hippocampus/parahippocampal gyrus, vmPFC
- z = 2.63-4.33
- p < .005 uncorrected, 5-voxel extent).
- Conjunction of the above two maps (caudate MNI 16, 2, 20
- DLPFC MNI -45, 14, 37).
- Negative > positive response perception modulated by Marlowe-Crowne Social Desirability score, MTL ROI (p < .001, 18-voxel extent, Monte Carlo corrected). No effect size reported for this regression.

**Key regions:** Feedback-driven updating of person knowledge in caudate nucleus, bilateral DLPFC, right TPJ and dmPFC; accumulated probabilistic person knowledge (State-Space Model estimate) in IPL, DLPFC, caudate, hippocampus and vmPFC; caudate and DLPFC common to both processes in conjunction; perceiver's own social desirability bias modulating MTL response to targets' negative answers.

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, ACC, dlPFC, vmPFC, insula, PCC/precuneus, hippocampus, TPJ, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC (L) | -6 | 26 | 46 |
| dmPFC (R) | 6 | 20 | 49 |
| dmPFC (R) | 9 | 23 | 40 |
| DLPFC (L) | -36 | 41 | 34 |
| DLPFC (L, conjunction cluster) | -39 | 17 | 34 |
| DLPFC (L) | -42 | 32 | 31 |
| DLPFC (R) | 42 | 14 | 37 |
| DLPFC (R) | 36 | 26 | 25 |
| DLPFC (R) | 39 | 26 | 34 |
| TPJ (R) | 42 | 14 | 37 |
| TPJ (R) | 36 | 26 | 25 |
| TPJ (R) | 39 | 26 | 34 |
| Insula (R) | 45 | 11 | 1 |
| Inferior temporal gyrus (L) | -51 | 5 | -38 |
| Posterior cingulate cortex (L) | -3 | -43 | 31 |
| Caudate nucleus (R, conjunction cluster) | 12 | -1 | 22 |
| Hippocampus/parahippocampal gyrus (L) | -15 | -31 | -11 |
| Hippocampus/parahippocampal gyrus (L) | -18 | -22 | -11 |
| Hippocampus/parahippocampal gyrus (R) | 3 | -10 | -14 |
| Inferior parietal lobule (L) | -36 | -46 | 43 |
| Inferior parietal lobule (R) | 24 | -55 | 64 |
| Inferior parietal lobule (R) | 15 | -64 | 52 |
| DLPFC (L) | -36 | 17 | 49 |
| DLPFC (L, conjunction cluster) | -45 | 14 | 40 |
| TPJ (R) | 54 | -28 | 43 |
| Caudate nucleus (L) | -21 | -19 | 28 |
| Caudate nucleus (L) | -12 | 2 | 25 |
| Caudate nucleus (R, conjunction cluster) | 18 | 5 | 19 |
| vmPFC (L) | -9 | 23 | -17 |
| Hippocampus/parahippocampal gyrus (L) | -21 | -28 | -11 |
| Hippocampus/parahippocampal gyrus (L) | -3 | -10 | -23 |
| Caudate nucleus | 16 | 2 | 20 |
| DLPFC | -45 | 14 | 37 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (university students / community, Yonsei University, South Korea) (19-27 years (mean 22.68))

**Sample size:** N=16 scanned (10 women; mean age 22.68 years, range 19-27); 1 participant's imaging data excluded for severe signal artifacts, leaving N=15 for the reported analyses (all behavioral and imaging statistics are reported with df = 15, i.e. t(15)). A further 3 non-learners, whose accuracy did not exceed chance (.5) in either bias condition, were excluded when extracting State-Space Model parameters, so the parametric modulation analysis rests on approximately N=12; the paper never states this final N explicitly.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Although our experimental design did not allow us to directly examine explicit memory for each item, the neuroimaging data provides preliminary evidence that, depending on a perceiver's personality, the 'no' remarks of other people can have a more specific representation than their 'yes' remarks"
- "There are two possibilities for explaining this: either a perceiver's own response bias led them to treat the negative response as being more unique, or a perceiver who tries to behave in a socially desirable way will regard a 'no' response as being socially undesirable, resulting in more sensitive representation. It is necessary to further disambiguate explicit memory for each item and the personality's role in forming global and specific representations"
- "If participants choose to suggest that a target perform certain activities instead of merely observing answers, they may more readily recognize naysayers because 'no' is more emotionally charged and negatively valenced in this case. This is a possible independent research topic on its own"
- "it is important to note that saying 'no' is not necessarily a negative characteristic of the responder. Moreover, observing a negative answer is not necessarily a negatively valenced event to a perceiver"
- "Although the current study's gradual learning paradigm was different from the feedback-based rule learning paradigm in those studies, the DLPFC's involvement was still found in the current study"
- the authors also note the general linear model concatenated all eight runs "in order to analyze runs with an insufficient number of trials in conditions of interest."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: LOW/HIGH split - HIGH confidence that no fitted parameter values are reported (verified across the whole text; no supplement exists), but LOW confidence in the parameter list itself, since the number of free parameters is never stated and the link function between the latent state x_k and p_k is never written out. | all_models_tested n_params: LOW - not reported. | social_param: MEDIUM - the judgment that the model contains no intrinsically social parameter is an inference from the equations given, not an author statement. | sample_size: MEDIUM for the parametric-modulation analysis - the paper says 3 non-learners were excluded but never states the resulting N, and continues to report t(15). | coordinates_peak: MEDIUM - coordinates are transcribed from Tables 1 and 2 with confidence, but the text-reported conjunction peaks conflict with the table footnotes and the right DLPFC and right TPJ rows in Table 1 are identical, so the region labels are unreliable even though the numbers are accurate. | key_regions and contrast: HIGH. | model_class: MEDIUM - 'latent learning-state estimation / ideal-observer smoothing' is our characterization; the authors describe it only as a state-space model that assumes an ideal observer knowing the whole trial sequence. | effect_size: HIGH that no standardized effect sizes exist. | eligibility_flag: MEDIUM on the automated-agent point - the paper never states whether participants were told the targets' answers were real, so we cannot confirm what participants believed. | outcome_modality: HIGH.

---

Study ID `7e98564779e6ab4db_s2` · [Open this study on the review website](../index.html#paper/shin2014a)
