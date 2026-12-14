# Dunne et al. (2016)

**The involvement of model-based but not model-free learning signals during observational reward learning in the absence of choice**

Dunne, S., D'Souza, A., & O'Doherty, J. P. (2016). The involvement of model-based but not model-free learning signals during observational reward learning in the absence of choice. Journal of Neurophysiology, 115(6), 3195-3203. https://doi.org/10.1152/jn.00046.2016

2016 · peer-reviewed journal · [DOI: 10.1152/jn.00046.2016](https://doi.org/10.1152/jn.00046.2016)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the model-based and model-free reinforcement-learning computations used during experiential learning also support observational learning of stimulus value when the observee has no choice, so that the observer can only learn from observed outcomes.

**Study focus (LLM generated):** Observational reward learning: whether the model-based and model-free reinforcement-learning computations documented for experiential learning also support learning the value of options by watching another person receive outcomes, in a setting where the observee makes no choices. A single fMRI experiment contrasts an observational and an experiential learning condition within subjects.

**Task description:** Participants played a six-armed bandit task in the scanner in which three colored slot machines belonged to an experiential condition and three to an observational condition, each machine paying EUR 0.20 or nothing with a reward probability that drifted independently as a noisy sine wave. On forced-choice trials the participant either played a machine and kept its payoff (experiential) or watched a video of a confederate observee play a machine and receive its payoff (observational); interleaved free-choice trials between pairs of machines from the current condition measured what had been learned, with the payoff added to earnings but hidden so that learning was confined to the forced-choice trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (observee) in the observational condition and self in the experiential condition; in both cases the informative content is the same, the slot machine's monetary payoff on a forced-choice trial. The observee's actions carry no information because the observee has no choice. |
| Target (learns about) | world; the reward value of each colored slot machine (its drifting probability of paying out), formalized either as a cached value (model-free) or as the transition probability from machine to reward outcome state (model-based). Nothing is learned about the observee. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate; single value shared by the model-free and model-based updates and across observational and experiential conditions), θ (softmax temperature) |
| Y, fit to | choice behavior (free-choice trials in the multi-armed bandit task). The fitted model's trial-by-trial prediction errors were then used as parametric regressors on the BOLD data, but the BOLD data were not themselves fitted by the model. |

## Computational level

**Players:** Single agent (participant), dyadic observation (one observee/confederate). The observee is passive with respect to choice: only one machine was available on each observational forced-choice trial, so the observee never selected between options. Participants were introduced to the observee in person and all believed the in-task video was a live feed, but the video was pre-recorded before the experiment. There is no interaction, communication, or outcome interdependence between participant and observee.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Uncertainty and change; Observational learning; Strategy arbitration and selection; Uncertainty and change

**Agent goal:**

- Prediction: Predicting each colored slot machine's probability of paying out from watched (observational) or earned (experiential) outcomes, tracked as a model-free cached value updated by reward prediction errors and as a model-based transition probability updated by state prediction errors.
- Action / policy: Choosing between the two rewarding slot machines of the current condition on interleaved free-choice trials to maximize hidden earnings (softmax over learned values).

**Partner type:** human (A confederate observee, introduced in person before scanning, whom participants watched in a video they believed to be live; the video was pre-recorded and the observee played only forced single-machine trials, so no observee choices were available to copy.)

**Setting:** lab

**Stimuli:** Six colored slot machines (three per condition, one of which in each condition was a 'neutral' machine paying EUR 0.00 with certainty and was not used in the analysis); spinning reels; payoff images (a coin for EUR 0.20 won, a scrambled or crossed-out coin for nothing); video of the observee seated with their back to the camera in front of a monitor showing the task.

### Main results and effect sizes

- Behavior: every participant chose the higher-probability slot machine above chance (one-tailed binomial test against P = 0.5); no effect size reported.
- Performance (proportion of free choices for the higher-probability machine) was higher in the experiential (mean 0.77) than the observational condition (mean 0.71), t(16) = 2.26, two-tailed; no standardized effect size reported.
- Experiential performance was higher in the first half (mean 0.84, SD 0.11) than the second half (mean 0.72, SD 0.15) of the task, t(16) = 2.54. (The sentence in the paper is garbled: it reads 'performance in the first half ... was significantly better in the second half'; the means show the first half was higher.) Observational performance did not differ between the first (mean 0.73, SD 0.18) and second half (mean 0.69, SD 0.15).
- Task difficulty (the difference in reward probability between the two machines offered) predicted trial-by-trial performance in 9/17 participants experientially and 8/17 observationally (probit regressions).
- Free-choice reaction times were slower in the observational (mean 827 ms, SD 115) than the experiential condition (mean 776 ms, SD 123), t(16) = -2.59.
- Model comparison on choices: a single-learning-rate model (BIC = 1,428.6) beat a model with separate learning rates for observed vs experienced payoffs (BIC = 1,434.7) and a model with separate softmax temperatures for observational vs experiential free-choice trials (BIC = 1,463.9). Fitted values: learning rate = 0.14, softmax temperature theta = 6.18.
- Model-free RPE during experiential learning (RPE_EXP) correlated with BOLD in right ventral striatum (SVC; Z = 3.07), posterior cingulate (WBC; Z = 4.27) and dorsomedial prefrontal cortex (WBC; Z = 3.63).
- No positive or negative effect of the observational RPE (RPE_OBS) was detected anywhere: not in the ventral striatum ROI after small-volume correction and not at the whole-brain threshold. This null was robust to using learning rates of 0.05 and 0.25 instead of the fitted 0.14.
- Direct contrast RPE_EXP > RPE_OBS was significant in left ventral striatum (SVC; Z = 3.19) and survived adding a covariate for the between-condition performance difference. The reverse contrast RPE_OBS > RPE_EXP was significant only in right middle occipital gyrus (Z = 3.59), a region not related to either RPE on its own, and it did not survive the performance covariate.
- Model-based SPE was encoded during BOTH conditions: SPE_EXP in left intraparietal sulcus (Z = 3.67) and right dorsomedial prefrontal cortex (Z = 3.76); SPE_OBS in left intraparietal sulcus/inferior parietal lobule (Z = 3.84) and left precuneus (Z = 3.35).
- No region responding to either SPE showed a significant SPE_EXP vs SPE_OBS difference. Right middle temporal gyrus showed a more positive effect of SPE_OBS than SPE_EXP (Z = 5.50) but did not respond to SPE_OBS in its own right, so the authors set it aside.
- Unlike the RPE effects, the SPE effects were highly sensitive to the learning-rate value: none survived at both alternative learning rates (0.05 and 0.25).
- Merging SPE_EXP and SPE_OBS into a single regressor for greater power revealed no additional regions (left precuneus Z = 3.76; left intraparietal sulcus Z = 3.62).
- No effects of task performance on BOLD were found for cue, outcome, or prediction-error regressors in either condition.

**Effect sizes:**

- No standardized effect sizes are reported anywhere in the paper. Behavioral results are given as t statistics only: experiential vs observational performance t(16) = 2.26; experiential first vs second half t(16) = 2.54; free-choice RT t(16) = -2.59; Levene's test F = 0.004. No Cohen's d, r, eta-squared, R-squared, Bayes factor or odds ratio is given. Neuroimaging effects are reported as peak Z scores (range 3.07-5.50, Table 1) and cluster extents, not as effect sizes. Model comparison is reported as raw BIC values (1,428.6 vs 1,434.7 vs 1,463.9), with no BIC weights, exceedance probabilities or pseudo-R-squared.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the observee, an ostensible live confederate seen on video) in the observational condition; Source type (non-social): self in the experiential condition [social] |
| Source content | outcome (the slot machine's monetary payoff, EUR 0.20 or nothing). The payoff is generated by the machine and is only delivered to/through the observee, so the content itself is not socially generated; the observational condition is social in its channel (who receives the outcome), not in the information carried. [non-social] |
| Target type | world (the three colored slot machines and their drifting reward probabilities) [non-social] |
| Target content | stimulus value / outcome (reward probability of each machine, and in the model-based algorithm the transition probability from each machine to the reward vs no-reward outcome state) [non-social] |

## Algorithmic level

**Winning model:** The only model selection performed was over parameterizations, not over model-free vs model-based. Selected: a single-learning-rate, single-temperature parameterization (BIC = 1,428.6; learning rate = 0.14, theta = 6.18) fitted to the pooled participants' choices, with the SAME parameter estimates then used to generate both the model-free and the model-based prediction-error time courses. Model-free rule: V_i^(t+1) = V_i^t + alpha * delta_i, RPE^t, with delta_i^t = O_i^t - V_i^t (values initialized at 0; unchanged on trials with no payoff displayed). Model-based rule: T(i, s)^(t+1) = T(i, s)^t + eta * delta_i, SPE^t, with delta_i, SPE^t = 1 - T(i, s)^t for the outcome state arrived in, and T(i, s')^(t+1) = T(i, s')^t * (1 - eta) for the state not arrived in so that transition probabilities sum to 1; reward function r(s) = 1 for the reward outcome state and 0 otherwise; expected value V_i^t = sum_s T(i, s)^t * r(s). Both algorithms feed a softmax choice rule with temperature theta.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Delta-rule (Rescorla-Wagner / SARSA-style temporal-difference) value updating for the model-free algorithm, and delta-rule updating of state-transition probabilities plus an expected-value integration over a reward function for the model-based algorithm; softmax choice rule for both.

**Class:** Prediction-error learning. Two prediction errors are contrasted: a signed reward prediction error that updates cached values (model-free) and an unsigned state prediction error that updates the probabilistic contingencies linking machines to outcome states, which are then integrated with a reward function to compute value (model-based, i.e. forward-model-based value computation).

**MB / MF / Bayesian:** Both MB and MF were fitted in parallel, and they are NOT arbitrated into a hybrid. The authors state explicitly that 'because of the simple structure of the bandit task, the model-free and model-based algorithms make identical behavioral predictions and the state prediction errors of the model-based algorithm were equivalent to the absolute value of the reward prediction errors from the model-free algorithm', and that 'the same parameter estimates were used for the model-free and model-based learning algorithms'. The MB/MF distinction is therefore behaviorally non-identifiable here and is adjudicated ONLY by fMRI: the model-based state prediction error is encoded during both observational and experiential learning (left intraparietal sulcus/precuneus, right dmPFC), whereas the model-free reward prediction error is encoded in ventral striatum during experiential learning only and is undetectable during observational learning. So: observational learning = MB signals present, MF signals absent; experiential learning = both present. No single 'winning' MB-vs-MF model was selected by fit.

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based (fitted jointly, no mixture weight))

**Parameters** ([S] marks a social parameter):

- alpha -- model-free learning rate on the reward prediction error, fitted value 0.14 (single group-level value, pooled across participants and across the observational and experiential conditions). eta -- model-based learning rate on the state prediction error; the paper states the same parameter estimates were used for both algorithms, so eta = 0.14 as well (this identification is my reading, not an explicit statement; flagged MEDIUM). theta -- softmax temperature, fitted value 6.18 (single group-level value, shared across conditions). No social parameter. Values were initialized at 0 for all machines. The prediction-error regressors were also regenerated with learning rates of 0.05 and 0.25 as a sensitivity check on the neural results. No individual-participant parameter estimates are reported anywhere, because the fit was to the pooled choice data.

**Update rule (LLM generated):**

```text
Model-free: V_i^{t+1} = V_i^t + α δ_{i, RPE}^t; δ_i^t = O_i^t − V_i^t, where α, δ_RPE, and O refer to the learning rate, reward prediction error, and payoff value. Model-based: T(i, s)^{t+1} = T(i, s)^t + η δ_{i, SPE}^t; δ_{i, SPE}^t = 1 − T(i, s)^t; T(i, s')^{t+1} = T(i, s')^t (1 − η) to ensure Σ_s T(i, s')^{t+1} = 1; r(s) = 1 if s is the reward outcome state, otherwise r(s) = 0; V_i^t = Σ_s T(i, s)^t r(s); softmax with temperature θ (Methods, 'Computational Modeling', pp. 3197-3198, read from rendered PDF page)
```

**Social term (LLM generated):**

```text
No separate social term: 'The values of slot machines played by the participant and those played by the observee were updated in the same manner' (p. 3197); a separate learning rate for observed vs experienced payoffs was tested and rejected by BIC (1,434.7 vs 1,428.6; p. 3198)
```

**Social parameter(s):** None. The model contains no social-specific parameter. The candidate social parameter -- a separate learning rate for observed versus experienced payoffs, which would have quantified how differently participants weight socially delivered outcomes -- WAS tested and was rejected by BIC (1,434.7 vs 1,428.6 for the single-learning-rate model), so the selected model treats observed and experienced payoffs with one identical learning rate. The observational/experiential distinction enters the analysis only through separate sets of fMRI onset and parametric regressors, not through the behavioral model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Single learning rate, single softmax temperature (SELECTED) | delta-rule value updating (model-free SARSA variant) and delta-rule transition-probability updating (model-based), both with softmax | 2 | BIC = 1,428.6 |
| Separate learning rates for observed vs experienced payoffs | same, with condition-specific learning rate | 3 | BIC = 1,434.7 |
| Separate softmax temperatures for observational vs experiential free-choice trials | same, with condition-specific temperature | 3 | BIC = 1,463.9 |

**Comparison metric:** BIC (Bayesian information criterion), reported as raw values for three parameterizations. No BIC weights, exceedance probabilities, cross-validation or likelihood-ratio tests. No metric compares the model-free against the model-based algorithm, because they make identical behavioral predictions in this task.

**Fitting method:** group-level-fit: a single learning rate and a single softmax temperature were fitted to the POOLED participants' choices by maximum likelihood (maximizing the product of model-predicted choice probabilities), using fminsearch in MATLAB. There is no individual-level fitting, no hierarchical/random-effects estimation, and no per-participant parameter estimate.

**Fitted data:** choice behavior (free-choice trials in the multi-armed bandit task). The fitted model's trial-by-trial prediction errors were then used as parametric regressors on the BOLD data, but the BOLD data were not themselves fitted by the model.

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) within a univariate GLM: SPM8, participant-specific design matrices, trial-by-trial RPE or SPE from the fitted behavioral model entered as a parametric modulator of the payout-onset regressor, with separate onset and parametric regressor sets for the observational and experiential conditions; second-level between-subjects random effects. No PPI, DCM, MVPA or RSA.

**Analysis type:** both. Whole-brain analysis (height threshold P_unc < 0.005 with cluster-extent correction computed by AFNI 3dFWHMx/AlphaSim) plus small-volume correction on an a priori bilateral ventral striatum ROI built from two 5 mm spheres centered on coordinates taken from an independent functional connectivity study (Di Martino et al. 2008).

**Contrasts:**

- RPE_EXP (parametric effect of model-free reward prediction error on experiential forced-choice payout onsets): right ventral striatum (SVC, Z = 3.07), posterior cingulate (WBC, Z = 4.27), dmPFC (WBC, Z = 3.63)
- RPE_OBS (parametric effect of model-free RPE on observational forced-choice payout onsets): no positive or negative effect anywhere, in the ventral striatum ROI after SVC or at the whole-brain threshold
- RPE_EXP > RPE_OBS: left ventral striatum (SVC, Z = 3.19)
- survives a covariate for the between-condition performance difference
- RPE_OBS > RPE_EXP: right middle occipital gyrus (WBC, Z = 3.59)
- does not survive the performance covariate and is not related to either RPE alone
- SPE_EXP (parametric effect of model-based state prediction error, experiential): left intraparietal sulcus (Z = 3.67), right dmPFC (Z = 3.76)
- SPE_OBS (parametric effect of state prediction error, observational): left intraparietal sulcus/inferior parietal lobule (Z = 3.84), left precuneus (Z = 3.35)
- SPE_EXP vs SPE_OBS: no significant difference in any region responding to either
- right middle temporal gyrus more positive for SPE_OBS (Z = 5.50) but not responsive to SPE_OBS alone
- SPE_Merged (SPE_EXP and SPE_OBS combined for power): left precuneus (Z = 3.76), left intraparietal sulcus (Z = 3.62)
- no additional regions
- Effects of task performance on cue, outcome and prediction-error regressors: none
- No effect sizes are reported for any contrast
- values above are peak Z scores from Table 1.

**Key regions:** Model-based state prediction error in left intraparietal sulcus/inferior parietal lobule and left precuneus during observational learning, and in left intraparietal sulcus and right dorsomedial prefrontal cortex during experiential learning, with no significant difference between the two. Model-free reward prediction error in ventral striatum, posterior cingulate and dorsomedial prefrontal cortex during experiential learning only; ventral striatal RPE was absent during observational learning and significantly greater for experiential than observational learning.

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, dmPFC, striatum, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| RPE_EXP -- posterior cingulate | 0 | -38 | 32 |
| RPE_EXP -- dorsomedial prefrontal cortex | -4 | 62 | 6 |
| RPE_EXP -- right ventral striatum | 10 | 10 | -6 |
| RPE_OBS > RPE_EXP -- right middle occipital gyrus | 22 | -84 | 10 |
| RPE_EXP > RPE_OBS -- left ventral striatum | -6 | 10 | -4 |
| SPE_OBS -- left precuneus | -4 | -64 | 40 |
| SPE_OBS -- left intraparietal sulcus/inferior parietal lobule | -44 | -62 | 42 |
| SPE_EXP -- left intraparietal sulcus | -48 | -66 | 28 |
| SPE_EXP -- right dorsomedial prefrontal cortex | 4 | 34 | 42 |
| SPE_OBS > SPE_EXP -- right middle temporal gyrus | 40 | -72 | 12 |
| SPE_Merged -- left precuneus | -4 | -64 | 42 |
| SPE_Merged -- left intraparietal sulcus | -38 | -58 | 42 |
| the body text gives SPE_EXP left intraparietal sulcus as -48, -68, 28 (Table 1 | -48 | -66 | 28 |
| ) and SPE_OBS left precuneus as 4, -62, 40 (Table 1 | -4 | -64 | 40 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy young adults (general/community sample; no clinical group, no age or patient stratification). (Mean 23.3 years, SD 3.62. The minimum and maximum ages are not reported.)

**Sample size:** N=17 healthy young adults (mean age 23.3 years, SD 3.62; 8 male). All completed both the observational and the experiential condition (fully within-subject); no separate behavioral-only subgroup. Exact age range, handedness and exclusion/attrition numbers are not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Our experiential and observational learning conditions necessarily differ in multiple respects that may have influenced what type of learning mechanism is engaged, most prominently, the presence of the observee and the receipt of reinforcement by the participant"
- "An important goal for future research should be to identify what elements of observational learning give rise to this absence of RPE signaling in ventral striatum"
- "we found no positive or negative effect on BOLD of the RPE associated with the observed outcomes in the observational condition ... in our ventral striatum ROI after SVC or elsewhere at our whole brain threshold" and "with no evidence of an analogous observational RPE signal in ventral striatum at our testing threshold" (the null is explicitly qualified as threshold-dependent)
- "Alternatively, we cannot exclude the possibility that ventral striatum may only engage in this form of updating in particularly evocative social contexts that have not yet been explored experimentally"
- "in contrast to the model-free RPE activations, these model-based SPE effects were highly sensitive to deviations in the value of the learning rate parameter from the fitted value, with none remaining significant at both alternative values"
- "we do not include regressors representing the times of decision in each condition because a VIF analysis indicated that these would introduce a high degree of multicollinearity into the design matrix"
- "a single region of right middle temporal gyrus showed a significantly more positive effect of SPE_OBS than of SPE_EXP ..., but because this area did not respond significantly to SPE_OBS in its own right, we do not consider it further"
- "Although the observational condition differs from the experiential condition in that the observational choice trials are more valuable than the observational learning trials, our effects of interest occur only on the learning trials in both conditions."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | general; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_mb_mf -- MEDIUM: the answer is not a single label. Both a model-free and a model-based algorithm were fitted, with the SAME parameters, and the paper states they make identical behavioral predictions; the dissociation is neural, not behavioral. My summary (MB signals present in both conditions, MF signals only in experiential) restates the authors' explicit conclusion, but the label 'winning model' does not apply to the MB/MF axis in this paper. | model_params (eta) -- MEDIUM: the model-based learning rate eta is given a value only by inference. The paper reports 'a single learning rate = 0.14' for the selected model and states 'the same parameter estimates were used for the model-free and model-based learning algorithms', which I read as eta = alpha = 0.14; it is never written out as eta = 0.14. | all_models_tested n_params -- MEDIUM: parameter counts are my reading of the described parameterizations; the paper never states them. | winning_model -- HIGH for the equations and fitted values, MEDIUM for calling it a 'winning model', since selection was over parameterizations only. | citation issue number -- MEDIUM: the article header gives only 'J Neurophysiol 115: 3195-3203, 2016' with no issue number; (6) is inferred from the volume/page range and month of publication. | coordinates_peak -- HIGH for the Table 1 values (verified against a rendered PDF page image), but note the two main-text/table discrepancies recorded in the field. | wc_rule2 -- MEDIUM: scored Partial rather than Yes, see other_notes. | effect_size -- HIGH that no standardized effect sizes exist; I searched the full text. | supplement -- HIGH that none exists: the article contains no reference to supplementary material and no supplement file is present in papers/.

---

Study ID `6f14e93698ce7c3ee_s1` · [Open this study on the review website](../index.html#paper/dunne2016a)
