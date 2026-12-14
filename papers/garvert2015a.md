# Garvert et al. (2015)

**Learning-induced plasticity in medial prefrontal cortex predicts preference malleability**

Garvert, M. M., Moutoussis, M., Kurth-Nelson, Z., Behrens, T. E. J., & Dolan, R. J. (2015). Learning-induced plasticity in medial prefrontal cortex predicts preference malleability. Neuron, 85(2), 418-428. https://doi.org/10.1016/j.neuron.2014.12.033

2015 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2014.12.033](https://doi.org/10.1016/j.neuron.2014.12.033)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning another individual's inter-temporal preferences induces plasticity in the mPFC value representation for oneself (increased self-other representational similarity measured with fMRI repetition suppression), whether this plasticity predicts the shift of one's own discount rate toward the partner's, and whether a striatal prediction-error (surprise) signal drives it.

**Study focus (LLM generated):** Neural mechanism of preference contagion: fMRI repetition-suppression test of whether learning a novel other's inter-temporal preferences makes mPFC value representations for self and other more similar, and whether that plasticity, driven by a striatal surprise signal, predicts the shift in the participant's own discount rate. Study 2 of 2 (fMRI experiment).

**Task description:** In the scanner, participants alternated between choice trials, in which they chose between a smaller-sooner and a larger-later monetary reward for themselves, for a familiar partner learned before the scan, or for a novel partner learned during the scan (with feedback on partner trials), and probe trials, in which they rated on a 1-4 scale how happy a given agent would be with a single presented option. Because probe trials were presented in sequence, repetition suppression between consecutive trials indexed the similarity of the neural value representations of the two agents involved.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; a novel partner's inter-temporal choices (correct/incorrect feedback on the participant's prediction), plus a familiar partner learned before the scan |
| Target (learns about) | other; the novel partner's delay-discounting preference (discount rate) -- with downstream changes in the participant's own discount rate and in their estimate of the familiar partner's rate |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | k (hyperbolic discount rate), β (inverse temperature); estimated separately per agent (self, familiar other, novel other) and per block, and also trial-by-trial via Bayesian updating |
| Y, fit to | choice behavior (binary inter-temporal choices for self and on behalf of two partners); the fitted model's trial-wise outputs (subjective value, surprise) were then regressed against neural activity, and self-report happiness ratings on probe trials provided the probe-trial response |

## Computational level

**Players:** Single agent (participant), multi-target: three agents were evaluated (self, a familiar other learned pre-scan, a novel other learned during scanning). Both partners' choices were computer-simulated, with discount rates placed equally far apart on opposite, counterbalanced sides of the participant's own baseline discount rate.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Norms, conformity and collective influence; Preference learning; Self-other distinction; Conformity and majority influence

**Agent goal:**

- Prediction: Predicting on each partner trial which option the novel or familiar other would choose.
- Inference: Inferring the novel other's delay-discount rate during scanning (and the familiar other's before scanning) from correct/incorrect feedback, modeled as trial-by-trial Bayesian updating of a belief over k and beta.
- Evaluation: Computing subjective value of options for each agent from hyperbolic discounting with the current discount-rate estimate, and a Bayes-optimal surprise signal when the partner's choice diverges from the participant's own preference (striatum, pMFC).
- Action / policy: Choosing between smaller-sooner and larger-later rewards for self and on behalf of each partner across three scanning blocks.
- Simulation / planning: Simulating each agent's valuation of a presented option on probe trials (rating how happy self, the familiar other or the novel other would be) and on choice trials.

**Partner type:** artificial (Two simulated partners, a familiar other learned before scanning and a novel other learned during scanning, whose choices were generated by hyperbolic discounters with discount rates placed equally far on opposite, counterbalanced sides of the participant's own; participants believed the partners were human participants in a neighboring room.)

**Setting:** lab

**Stimuli:** Monetary amounts (GBP 1-20) paired with delays (tomorrow, 1, 2, 4, 6 weeks, 2 or 3 months) presented as text; agent identity signaled by screen color and by name on probe trials; four-point happiness rating scale; correct/incorrect feedback text.

### Main results and effect sizes

- Own discount rate shifted toward the familiar partner's during pre-scan training (t23 = 3.17).
- During scanning, both the participant's own discount rate (t23 = 3.05) and their estimate of the familiar partner's discount rate (t24 = 2.87) shifted toward the newly learned discount rate of the novel partner; the relative shift was stronger for the participant's own rate (t22 = 2.18) though absolute shifts were comparable (t22 = 0.72).
- Repetition suppression (agent preceded by a different agent > by the same agent) was present in visual cortex (peak t26 = 16.93), mPFC (peak t26 = 5.76) and left STS (peak t26 = 4.95), confirming the measure indexes similarity in a valuation/mentalizing network.
- The only region surviving whole-brain correction for the increase from block 1 to block 3 in self-novel suppression, controlled by the change in self-familiar suppression, was mPFC (peak t26 = 3.82, [-12, 53, 1]); left and right STS clusters were sub-threshold (peak t26 = 3.77, p = 0.27; peak t26 = 3.38, p = 0.48). No significant effects for the opposite interaction.
- Jack-knifed mPFC ROI estimates: significant change in novel-to-self / self-to-novel suppression from block 1 to block 3 (t26 = 2.86), no change in self-to-familiar / familiar-to-self suppression (t26 = 0.64), and a same-direction but non-significant change in novel-to-familiar / familiar-to-novel suppression (t26 = 1.54) that was smaller than the self-novel change (t26 = 1.65).
- Decomposing the contrast, the suppression change was significant only when self trials were the priming and not the test trials (ANOVA: left F2,78 = 3.39; right F2,78 = 1.55).
- mPFC plasticity ([SN - SF]1-3) predicted the shift of the participant's own discount rate toward the novel other (partial r = 0.54) but not the shift in their estimate of the familiar other's rate (partial r = 0.15); the direct comparison in multiple regression did not reach significance (t23 = 0.71).
- Conversely, [FN - SN]1-3 plasticity predicted the shift in the estimate of the familiar other's rate (partial r = 0.40) but not the participant's own shift (partial r = -0.01); the authors call these data merely suggestive.
- Surprise (Bayes-optimal discrepancy between the partner's choice and the participant's own preference) correlated with activity in posterior medial frontal cortex (peak t26 = 4.09, [-9, 29, 58]) and, without surviving stringent correction, bilateral insula and dorsal striatum. An alternative surprise measure (predicted vs. actual partner choice) yielded no significant activity anywhere.
- The striatal surprise correlate for the novel other predicted both the behavioral shift in own discount rate (r = 0.50) and mPFC plasticity (r = 0.41); pMFC and insula did not predict mPFC plasticity (r = 0.04 and r = 0.14).
- Single-level mediation: mPFC plasticity mediated the effect of striatal surprise on the discount-rate shift (path a = 0.15, SE = 0.07; path b = 0.30, SE = 0.12; path ab = 0.05, SE = 0.03), with a non-significant direct path (c' = 0.08, SE = 0.09).
- Control analyses against a familiarity account: mPFC activity did not differ between familiar and novel other (post-hoc P = 1.0), response times did not differ between them (P = 0.29), visual ROIs showed no condition-specific change in suppression over blocks (F2,78 = 0.32), and response-time facilitation showed only a trend-level negative correlation with mPFC plasticity (r = -0.35) and none with the behavioral shift (r = -0.15).

**Effect sizes:**

- Correlation coefficients are reported for the brain-behavior relationships: mPFC plasticity vs. own discount-rate shift partial r = 0.54; vs. familiar-other shift partial r = 0.15; [FN - SN]1-3 vs. familiar-other shift partial r = 0.40, vs. own shift partial r = -0.01; striatal surprise vs. own shift r = 0.50; striatal surprise vs. mPFC plasticity r = 0.41; pMFC vs. mPFC plasticity r = 0.04; insula vs. mPFC plasticity r = 0.14; response-time facilitation vs. mPFC plasticity r = -0.35, vs. behavioral shift r = -0.15. Mediation path coefficients (unstandardized, SE in parentheses): a = 0.15 (0.07), b = 0.30 (0.12), ab = 0.05 (0.03), c' = 0.08 (0.09). All other results are reported as t or F statistics only; no Cohen's d, eta-squared, R-squared or Bayes factors are given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a novel partner learned during scanning, and a familiar partner learned before scanning; both partners' choices were computer-simulated) [social] |
| Source content | action/policy (the partners' inter-temporal choices, delivered as correct/incorrect feedback on the participant's prediction) [social] |
| Target type | other (the novel partner) -- with secondary targets: self (the participant's own preference) and other (the familiar partner, whose estimated preference also shifted) [social] |
| Target content | state (mental state; the partner's discount rate / preference) -- and, downstream, state (the participant's own discount rate) [social] |

## Algorithmic level

**Winning model:** Hyperbolic discounting with softmax choice: V = M / (1 + kD); P(LL) = 1 / (1 + exp(-beta * (V_LL - V_SS))). Block-wise k and beta fitted per participant per agent by maximum likelihood (constraints -4 < log10 k < 0, -1 < log beta < 1). A Bayesian scheme starting from a uniform prior and updated by Bayes' rule after every choice supplied trial-by-trial posteriors over k and beta for self and for each partner; these generated (i) the trial-wise subjective value used as a parametric modulator on probe trials and (ii) the surprise regressor on choice trials, defined as 1 - P(the participant would have made the same choice as the partner), where P comes from the softmax applied to V_chosen_by_partner - V_unchosen_by_partner using the participant's own trial-wise k and beta. A second, independent GLM used an alternative surprise measure based on the participant's belief about the partner's discount rate (predicted vs. observed partner choice). Only one model family was fitted; no model comparison was performed.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Hyperbolic discounting value function with softmax choice rule; Bayesian posterior updating over the discount-rate and inverse-temperature parameters

**Class:** Utility/value maximization; parameter belief updating (about own and each partner's preference parameter) with a derived surprise/unsigned prediction-error signal used as a neural regressor

**MB / MF / Bayesian:** Bayesian / descriptive -- a hyperbolic discounting utility model with Bayesian trial-by-trial parameter estimation. Not a model-free or model-based reinforcement-learning model; the surprise regressor is an unsigned model-derived prediction-error-like quantity, not the learning rule of a fitted RL agent.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- k -- discount rate, estimated separately for self, familiar other and novel other, block-wise and trial-by-trial (analyses in log10 space, constrained -4 < log10 k < 0) [S] for k_familiar and k_novel; beta -- inverse temperature, subject-specific, block-wise and trial-by-trial (constrained -1 < log beta < 1). Derived quantities used as fMRI regressors: trial-wise subjective value V from the respective agent's perspective (parametric modulator on probe trials); surprise = 1 - P(same choice as partner) (parametric modulator on choice-trial feedback). Simulated partners: log k_novel and log k_familiar were placed equally far apart on opposite, counterbalanced sides of the participant's own baseline log k, generated with softmax temperature beta = 1. No mean fitted values of k or beta are reported in the main text or the supplement.

**Update rule (LLM generated):**

$$
V = M / (1 + kD)
$$

**Social term (LLM generated):**

```text
'According to the same procedure, we extracted trial-by-trial estimates of the novel and familiar others' discount rate from choices for their partners and computed the subjective value on partner trials based on these estimations (Eq. 1)' (Supplement p. 12); surprise: 'differences in subjective value for the choices subjects observed their partner make (V_chosen_by_partner − V_unchosen_by_partner) ... transformed to a probability using a softmax function applied to a trial-to-trial estimation of subject's inverse temperature parameter β ... We subtracted this likelihood from 1 to translate this to a surprise measure' (Experimental Procedures, 'Surprise Measure', p. 1570)
```

**Social parameter(s):** k_novel and k_familiar (log k_other) -- the participant's trial-by-trial estimated discount rate for each partner, i.e. the inferred preference parameter of another agent, derived by Bayesian updating from the choices the participant made on that partner's behalf and the resulting feedback. These parameters generate the other-perspective subjective value regressor, and their divergence from the participant's own k generates the surprise regressor that drives the mPFC plasticity effect.

### Model comparison

[{"name": "Hyperbolic discounting + softmax (V = M/(1+kD)), block-wise MLE plus Bayesian trial-by-trial posterior over log k and log beta", "family": "hyperbolic temporal discounting value function with Bayesian parameter updating", "n_params": 2, "metric": "none -- no model comparison performed"}]. Two alternative SURPRISE REGRESSORS (not alternative behavioral models) were tested in separate GLMs: (a) surprise relative to the participant's own preferences, which produced significant pMFC activity, and (b) surprise relative to the participant's belief about the partner's discount rate, which produced no significant activity anywhere and only sub-threshold clusters at a lenient p = 0.05 cluster-defining threshold (e.g. pMFC, p = 1.0, peak t26 = 2.72, [6, 35, 40]).

**Comparison metric:** None -- no formal model comparison was performed on behavior (only one behavioral model was fitted). No BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT is reported. Two competing surprise regressors were compared informally at the neural level by whether they produced FWE-corrected clusters, not by any formal model-comparison statistic. Noted in cannot_find and concerns.

**Fitting method:** individual-level-fit (maximum likelihood estimation of k and beta per participant, per agent, per block) plus per-participant Bayesian trial-by-trial posterior updating from a uniform prior; the resulting trial-wise quantities were then entered as parametric regressors in a first-level GLM, with contrast images taken to a second-level random-effects analysis

**Fitted data:** choice behavior (binary inter-temporal choices for self and on behalf of two partners); the fitted model's trial-wise outputs (subjective value, surprise) were then regressed against neural activity, and self-report happiness ratings on probe trials provided the probe-trial response

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) within an event-related univariate GLM, applied to an fMRI repetition-suppression (adaptation) design. Probe trials were sorted into nine conditions by the agent on the current and preceding trial (SS, SN, SF, NS, NN, NF, FS, FN, FF; 20 trials per condition per block), each with a parametric modulator coding trial-wise subjective value from that agent's perspective; choice-trial regressors (one per agent per block) carried a parametric surprise modulator. Blocks were modeled separately. Button presses, six motion regressors, ten cardiac-phase, six respiratory-phase and one respiratory-volume regressor were nuisance covariates. A separate single-level mediation analysis (Mediation and Moderation Toolbox) linked striatal surprise, mPFC plasticity and behavioral shift. No MVPA, PPI, DCM or RSA was performed; the authors explicitly note the absence of an MVPA measure.

**Analysis type:** both

**Contrasts:**

- Repetition suppression main effect: ([agent preceded by different agent] - [agent preceded by same agent]), i.e. ([SN+SF+NS+NF+FS+FN] - 2[SS+FF+NN]) -- visual cortex, mPFC, left STS.
- Learning-induced plasticity (primary, Figure 2B): ([SN+NS]block3 - [SN+NS]block1) - ([SF+FS]block3 - [SF+FS]block1) -- mPFC only region surviving whole-brain correction.
- Learning-induced plasticity (control, Figure 2C): ([SN+NS]block3 - [SN+NS]block1) - ([NF+FN]block3 - [NF+FN]block1) -- overlapping mPFC region (no peak coordinates reported for this contrast).
- Surprise at feedback on novel and familiar partners' choices (parametric) -- pMFC (corrected)
- bilateral insula and dorsal striatum (uncorrected).
- Alternative surprise regressor (predicted vs. actual partner choice) -- no significant activity at the standard threshold.
- Self > other (Figure S3B) -- left lateral parietal cortex (peak t26 = 6.26), mPFC (peak t26 = 6.08)
- other > self -- visual cortex only (peak t26 = 8.83).
- Subjective value on probe trials (parametric, Figure S3C) -- left primary motor cortex (peak t26 = 9.54), right parietal cortex (peak t26 = 5.04), BA10 (peak t26 = 4.37), mPFC (peak t26 = 4.26, p = 0.055).
- Main effect of any visual event (used to define the visual control ROI, thresholded p < 0.0001 uncorrected).

**Key regions:** Increased self-to-novel-other repetition suppression across learning in medial prefrontal cortex, overlapping regions that code self > other and subjective value on probe trials; sub-threshold effects in bilateral superior temporal sulcus. Surprise about the partners' choices in posterior medial frontal cortex, with uncorrected bilateral insula and dorsal striatum; the striatal surprise correlate predicted both mPFC plasticity and the behavioral preference shift and was formally mediated by mPFC plasticity.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| visual cortex | 30 | -61 | -8 |
| mPFC | 3 | 53 | -11 |
| left superior temporal sulcus | -51 | -13 | -8 |
| mPFC | -12 | 53 | 1 |
| posterior medial frontal cortex | -9 | 29 | 58 |
| right insula | 30 | 26 | -8 |
| left insula | -33 | 26 | -5 |
| left striatum | 3 | -25 | -8 |
| ior medial frontal cortex (alternative surprise regressor, lenient p = 0.05 cluster-defining threshold, not significant) | 6 | 35 | 40 |
| left lateral parietal cortex | -39 | -79 | 34 |
| mPFC | 9 | 41 | -5 |
| visual cortex | 0 | -94 | 7 |
| left primary motor cortex | -36 | -25 | 55 |
| right parietal cortex | 54 | -16 | 22 |
| Brodmann area 10 | -18 | 62 | 7 |
| mPFC | 9 | 44 | 10 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adults (neurologically and psychiatrically healthy volunteers; general/community sample) (Mean age 25.6 +/- 5.6 SD years (14 female of 29 scanned). Exact minimum and maximum ages are not reported.)

**Sample size:** N=29 healthy adults scanned (mean age 25.6 +/- 5.6 SD years, 14 female); 2 excluded from fMRI analyses (one had previously participated in the behavioral experiment, one for technical difficulties during the scan), leaving N=27 analyzed (fMRI statistics carry df = 26). Behavioral shift analyses excluded further participants under the |denominator| <= 0.3 criterion: 2 for shift_self/familiar, scan, 3 for shift_self/novel, scan, and 2 for shift_familiar/novel, scan (t-tests carry df = 22-24). Exact age range is not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "While the biophysical mechanisms underlying fMRI repetition suppression remain ambiguous (Sobotka and Ringo, 1994), in a careful experimental design this approach allows inferences about population coding with respect to precise features of stimuli or computations"
- "Without an explicit measure of MVPA in this study, we are therefore cautious in predicting a comparable increase in similarity between representations for self and a novel other in mPFC when using MVPA"
- "it is thought the two techniques show a difference in sensitivity to precise features of the neuronal code"
- "Note that subjects grow increasingly familiar with the novel other's preferences as the task progresses, whereas familiarity remains constant for the familiar other ... this raises the question whether an increase in familiarity might drive the plasticity effect"
- "although a direct comparison of these effects in a multiple regression analysis did not reach significance"
- "although these did not survive a stringent multiple comparisons correction" (insula and striatal surprise clusters)
- "note that insula and striatal activity did not survive cluster-based FEW thresholding"
- "However, note that these data are merely suggestive, as removal of the rightmost data point in Figure S5B affects the significance of the result"
- "In actual fact, and in part motivated by a need for good experimental control, we delivered feedback of a simulated player with preferences very different from the subjects' own".

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_mb_mf -- MEDIUM: my classification, not the authors'; no RL update rule is fitted to the participant's own behavior. | wc_rule3 -- MEDIUM: Partial because the model was simulated to generate partner feedback and to optimize choice pairs against hypothetical hyperbolic discounters, and the adaptive Bayesian estimator was validated against the non-adaptive one, but there is no simulate-and-recover exercise on the fitted model. | wc_rule2 and wc_rule7 -- MEDIUM: scored No for the behavioral model, though two alternative surprise REGRESSORS were compared at the neural level; that is a regressor comparison, not a model comparison on choice data. | wc_rule9 -- HIGH: latent quantities (trial-wise value, surprise, log k shifts) are analyzed extensively. | coordinates_peak -- HIGH for the listed peaks, but MEDIUM for coordinate space (MNI inferred from 'spatially normalized to a standard EPI template' in SPM8; never stated explicitly) and LOW for the 'left striatum: 3, -25, -8' entry, whose x sign contradicts its label. | Figure 2C peak coordinates and the two sub-threshold STS peaks in Figure 2B -- reported as unavailable after checking the supplement. | model_params -- HIGH for identity and constraints, LOW for values (none reported). | analysis_type -- HIGH: whole-brain FWE cluster-corrected contrasts plus ROI parameter extraction. | sample_size -- HIGH for N, LOW for age range (means and SDs only). | study row split -- MEDIUM: see other_notes.

---

Study ID `ff296977109b67983_s2` · [Open this study on the review website](../index.html#paper/garvert2015a)
