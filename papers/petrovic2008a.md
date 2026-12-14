# Petrovic et al. (2008)

**Learning affective values for faces is expressed in amygdala and fusiform gyrus**

Petrovic, P., Kalisch, R., Pessiglione, M., Singer, T., & Dolan, R. J. (2008). Learning affective values for faces is expressed in amygdala and fusiform gyrus. Social Cognitive and Affective Neuroscience, 3(2), 109-118. https://doi.org/10.1093/scan/nsn002

2008 · peer-reviewed journal · [DOI: 10.1093/scan/nsn002](https://doi.org/10.1093/scan/nsn002)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 12

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the acquisition of affective (likeability) value for faces through aversive Pavlovian conditioning is implemented by a reinforcement learning algorithm whose output is expressed in conjoint amygdala and fusiform gyrus activity.

**Study focus (LLM generated):** Acquisition of affective/evaluative value for individual faces through Pavlovian aversive conditioning: whether explicit likeability ('sympathy') ratings for specific face identities that were or were not paired with electric shock are tracked by a reinforcement-learning value signal in amygdala and fusiform gyrus, and whether this differs for direct versus averted gaze faces

**Task description:** During fMRI, 27 men viewed four unfamiliar faces (two with direct gaze, two with averted gaze); one direct-gaze and one averted-gaze face (CS+) were paired with a painful electric shock on 50% of presentations, while the other two faces (CS-) were never shocked, and participants performed an unrelated speeded left/centre/right position-discrimination keypress on every face to maintain attention. Before and after conditioning, participants rated on a 0-100 visual analogue scale how sympathetic they found each face, providing the pre/post index of acquired affective value; skin conductance was recorded throughout.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world (own aversive outcome; electric shock or its omission following a face) |
| Target (learns about) | other (affective value/likeability of a specific face identity) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | R_shock (outcome value for shock, group-level estimate -26), R_noshock (outcome value for no shock, group-level estimate +10); α fixed at 0.1 |
| Y, fit to | self-report ratings (group-average pre- and post-conditioning 0-100 sympathy VAS ratings for each of the four faces were the target of the parameter tuning). The resulting trial-wise Q-values were then used as parametric regressors against neural activity (BOLD) and related to skin conductance. No choice behavior was fit (the only motor response was an unrelated spatial position judgement). |

## Computational level

**Players:** Single agent (participant), no interaction partner; four face stimuli serve as targets of evaluation but never act and are not real interactants

**Agent constellation:** Individual

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Trait and impression learning; Social threat and fear [medium confidence]

**Agent goal:**

- Prediction: Predicting whether a given face will be followed by a painful shock, modeled as Q-values updated by a prediction error between expected and delivered outcome (R = -26 shock, +10 no shock, learning rate 0.1).
- Evaluation: Evaluating the affective value (how sympathetic/likeable) of each face identity, measured as the pre-to-post change in 0-100 sympathy ratings that the Q-learning trajectory was fitted to.

**Partner type:** none (Four unfamiliar face photographs (two direct gaze, two averted gaze, from George et al. 2001) served as conditioned stimuli; they never acted and there was no counterpart.)

**Setting:** lab

**Stimuli:** Four unfamiliar grayscale face photographs (two direct gaze, two averted gaze; from George et al., 2001), painful electric shocks to the right hand (individually titrated to 80% on a 0-100 pain VAS), 0-100 VAS 'sympathy' ratings, skin conductance responses

### Main results and effect sizes

- Conditioning changed explicit face evaluations: sympathy ratings decreased for CS+ faces (mean change = -7.98, SD = 13.80) and increased for CS- faces (mean change = +9.50, SD = 15.58) from pre- to post-conditioning (Wilcoxon signed ranks Z = -3.486). The same effect held in the subgroup (n = 20) who could NOT correctly identify which faces had been shocked (Z = -2.539).
- Post hoc, the rating change did not differ between direct- and averted-gaze faces (Wilcoxon signed ranks Z = -1.177).
- SCR showed a time x conditioning interaction (F = 4.681): the CS+ vs CS- SCR difference grew from the first to the second block. No main effect of gaze.
- The conditioning-induced change in SCR correlated with the conditioning-induced change in face value ratings across subjects (Spearman rho = 0.464 in the Results text; the Figure 1D legend gives rho = 0.446 for the same correlation).
- Q-learning value regressors correlated with BOLD in left amygdala (peaks -24, 4, -16 and -22, -4, -24; set-level SVC p < 0.05) and right fusiform gyrus (50, -52, -20; Z = 3.75, SVC p < 0.05); activity increased as modeled value for CS+ decreased relative to CS-.
- Between-subject regression: subjects with the largest change in explicit face evaluation showed the largest Q-learning effect in right FG (36, -56, -22; Z = 3.52, SVC p < 0.05).
- Gaze x Q-learning interaction in bilateral amygdala (right 20, -6, -28, Z = 3.51; left -18, 4, -24 set-level, SVC p < 0.05), driven by averted-gaze faces (left amygdala -20, -8, -22, Z = 3.25); no simple effect for direct gaze and no gaze effect in FG.
- Conditioning-related bilateral amygdala activity [(CS+ - CS-)second vs (CS+ - CS-)first] correlated across subjects with the equivalent SCR learning index (right 20, 4, -12, Z = 3.86; left -16, 6, -12, Z = 3.42, p < 0.001 uncorrected).

**Effect sizes:**

- Only two standardized effect sizes are reported, both Spearman correlations: rho = 0.464 (Results text) / rho = 0.446 (Figure 1D legend) for SCR learning vs. rating change. Everything else is reported as test statistics or peak Z-values only: Wilcoxon Z = -3.486 (rating change CS+ vs CS-), Z = -2.539 (low-aware subgroup), Z = -1.177 (gaze comparison), F = 4.681 (SCR time x conditioning interaction); imaging peaks reported as Z-values (2.55-5.05). Descriptive means with SD are given for rating change (CS+ -7.98, SD 13.80; CS- +9.50, SD 15.58) and for block-wise SCR by condition. No d, eta-squared, R-squared, BF or odds ratios anywhere; no p-values reproduced here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (the experimental apparatus delivering the shock; the shock is not delivered or caused by any agent in the task, and the faces never act) [non-social] |
| Source content | outcome (painful electric shock vs. its omission) [non-social] |
| Target type | other (a specific face identity, one of four unfamiliar male/female face photographs, half with direct and half with averted gaze) [social] |
| Target content | state (the affective value of that individual, measured as an explicit 'how sympathetic is this person' rating on a 0-100 VAS before and after conditioning) [social] |

## Algorithmic level

**Winning model:** Q-learning implementing the Rescorla-Wagner rule: Q(t+1) = Q(t) + alpha * delta(t), with delta(t) = R(t) - Q(t); Q initialized at 0; alpha fixed at 0.1 (taken from prior literature, not estimated); R = -26 for shock and +10 for no-shock (hand-optimized at the group level to minimize the distance between the change in Q-values and the observed change in mean sympathy ratings). One single parameter set applied to all subjects; the four face conditions modeled separately.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta rule), implemented as Q-learning

**Class:** prediction error learning (value acquisition from aversive outcomes)

**MB / MF / Bayesian:** MF (model-free Pavlovian value learning; the delta rule updates cached stimulus values with no state-transition model)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) = 0.1, FIXED a priori to a value 'suggested as a plausible learning rate in previous conditioning tasks' (O'Doherty et al., 2003, 2006), not estimated from these data. R (outcome magnitude) = -26 for shock and +10 for no-shock, adjusted at the group level so that the pre-to-post change in Q-values matched the group-average pre-to-post change in sympathy ratings (observed mean rating changes: -0.9 for CSdg+, -15.1 for CSag+, +7.7 for CSdg-, +11.3 for CSag-). Q initialized at 0 for all four faces. No inverse temperature / softmax parameter exists because there is no instrumental choice in this task. No per-subject parameter estimates; a single parameter set was used for every subject, with only the individual reinforcement history (which CS+ trials were actually shocked) differing across subjects. No standard errors, confidence intervals or between-subject distributions are reported for any parameter. [S] none: there is no social parameter in this model.

**Update rule (LLM generated):**

```text
Q(t+1) = Q(t) + α·δ(t); δ(t) = R(t) − Q(t), with R(t) as outcome (shock or no-shock) (Methods, 'Q-learning', p. 112)
```

**Social parameter(s):** None. The model contains no social parameter; alpha and R are generic Pavlovian learning-rate and outcome-magnitude terms. The only social manipulation (direct vs. averted gaze) is handled by fitting/applying the model separately to each face condition and testing the [1 -1 1 -1] contrast on the resulting value regressors, not by any parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning / Rescorla-Wagner delta rule on face value (alpha fixed = 0.1; R_shock = -26, R_noshock = +10) | Rescorla-Wagner (Q-learning) | 3 | no formal model comparison performed - this is the only model tested; parameters chosen to minimize the distance between modeled change in Q-value and the observed group-average change in sympathy ratings, with no fit index (no BIC/AIC/likelihood) reported |

**Comparison metric:** None. No formal model comparison was performed (BIC, AIC, LOOIC, exceedance probability, cross-validation and LRT are all absent) because only one model was implemented. Model adequacy is instead argued from the correlation of the model's value output with SCR, explicit ratings and BOLD.

**Fitting method:** group-level-fit with hand-tuned/fixed parameters: alpha was set a priori to 0.1 from the prior literature, and a single R value pair was chosen to minimize the discrepancy between modeled value change and the group-average pre/post rating change. This is not maximum-likelihood or Bayesian estimation and there is no individual-level fitting; per-subject variation in the value regressors comes only from each subject's realized shock schedule.

**Fitted data:** self-report ratings (group-average pre- and post-conditioning 0-100 sympathy VAS ratings for each of the four faces were the target of the parameter tuning). The resulting trial-wise Q-values were then used as parametric regressors against neural activity (BOLD) and related to skin conductance. No choice behavior was fit (the only motor response was an unrelated spatial position judgement).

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric Q-value regressors from the reinforcement-learning model entered in an event-related SPM5 GLM), with second-level random-effects contrasts and between-subject regression on individual rating change and SCR learning indices; small-volume correction within a priori amygdala and fusiform ROIs

**Analysis type:** both (whole-brain analyses reported at p < 0.001 uncorrected for pain/UCS regions and face-vs-baseline; all amygdala and fusiform inferences use small-volume correction within a priori spherical ROIs: amygdala r = 8 mm centred at +/-22, -2, -21; fusiform r = 10 mm centred at +/-44, -53, -19, taken from Vuilleumier et al., 2001, 2004)

**Contrasts:**

- Q-value learning regressor across all four faces: [QR_(CSdg+, CSag+, CSdg-, CSag-)] = [-1 -1 -1 -1] -> right FG, left amygdala (SVC p < 0.05)
- Second-level regression of the same contrast on individual change in face evaluation -> right FG (36, -56, -22)
- Simple main effect, averted gaze: [-1 0 -1 0] -> left amygdala (SVC p < 0.05)
- direct gaze [0 -1 0 -1] -> no significant effect
- Gaze interaction: [1 -1 1 -1] / [-1 1 -1 1] -> bilateral amygdala (SVC p < 0.05)
- Categorical conditioning x time [(CS+ - CS-)second vs (CS+ - CS-)first] regressed on the equivalent SCR learning index -> bilateral dorsal amygdala (p < 0.001 uncorrected)
- the categorical interaction alone was not significant in amygdala
- UCS response [(CSdg+UCS + CSag+UCS) - (CSdg+ + CSag+)] -> bilateral amygdala (18, -2, -12, Z = 5.05
- -26, 2, -22, Z = 3.79), thalamus, caudal ACC, anterior and posterior insula, SII, brainstem (p < 0.001 uncorrected)
- All faces (unshocked trials) vs. baseline -> fusiform gyrus extending through extrastriate into primary visual cortex

**Key regions:** Acquired affective value for faces (Q-learning regressor) in left amygdala and right fusiform gyrus; the fusiform effect scales with how much a subject's explicit face evaluations actually changed; the amygdala value effect is stronger for averted- than direct-gaze faces; dorsal amygdala conditioning response tracks skin conductance learning; shock delivery itself activates amygdala and a standard pain network.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, amygdala, hippocampus, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Q-learning value effect, right fusiform gyrus | 50 | -52 | -20 |
| Q-learning value effect, left fusiform gyrus (n.s.) | -44 | -54 | -20 |
| Q-learning value effect, left amygdala | -24 | 4 | -16 |
| Q-learning value effect, left amygdala | -22 | -4 | -24 |
| Q-learning x individual face-rating change, right fusiform gyrus | 36 | -56 | -22 |
| Averted gaze, right fusiform gyrus (n.s.) | 44 | -54 | -30 |
| Averted gaze, left amygdala | -20 | -8 | -22 |
| Direct gaze, left fusiform gyrus (n.s.) | -44 | -54 | -20 |
| Direct gaze, left amygdala (n.s.) | -22 | -2 | -21 |
| Gaze interaction, right amygdala | 20 | -6 | -28 |
| Gaze interaction, left amygdala | -18 | 4 | -24 |
| Gaze interaction, left amygdala | -18 | -8 | -20 |
| UCS (shock) main effect, right amygdala | 18 | -2 | -12 |
| UCS (shock) main effect, left amygdala | -26 | 2 | -22 |
| SCR learning x conditioning, right dorsal amygdala | 20 | 4 | -12 |
| SCR learning x conditioning, left dorsal amygdala | -16 | 6 | -12 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (1.5T, event-related, model-based parametric regressors) with concurrent skin conductance recording and pre/post self-report ratings

**Population:** Healthy adults (right-handed males with no history of mental or psychiatric disorder); no clinical group, no comparison population (18-36 years; all male; mean age and SD not reported)

**Sample size:** N = 27 analyzed (30 right-handed healthy males recruited; 3 excluded, two for drowsiness/eye closure and one for large movement artifacts); ages 18-36 years; all male; no history of mental or psychiatric disorder. A post-hoc awareness split gave a 'high-aware' group who correctly identified both CS+ faces and a 'low-aware' group of n = 20 who did not (group sizes for the aware subgroup are not stated beyond this).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (2008 paper; no preregistration statement, and directional hypotheses are described as prior but not registered)

**Code / repository:** not reported

**Limitations (from the paper):**

- 'with faces it is difficult to have a neutral pre-learning state' and there was 'a large variability in the first block where some subjects responded strongly to the wrong face, which might have precluded' an overall CS+ vs CS- SCR difference
- 'not all subjects learnt the contingencies between shock and predictive stimuli (CS+ faces)'
- 'using two CS+ and two CS- stimuli instead of one of each, the short stimulus presentation, similar face-stimuli, long inter-stimulus interval, low CS-UCS contingencies and sub-optimal presentation environment in the scanner may have influenced the strength of the conditioning procedure'
- the late amygdala activation 'might be explained by the distraction of our use of a speeded spatial discrimination task ... simultaneous with actual conditioning'
- 'These results cannot support a claim that any gaze-stimuli show a stronger evaluative learning effect in general, only that the present Q-learning model is more correlated with activity in amygdala for averted than direct faces'
- the amygdala-to-fusiform direction of influence is stated as what 'is likely' rather than tested ('It is likely that learning affective values is mediated via an amygdala modulation of FG').

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag (HIGH confidence in the reasoning, but the social/non-social call itself is a genuine judgement call): faces are arbitrary CSs randomly assigned to conditions, so a reviewer could legitimately code this as non-social associative learning; retained as borderline-social because the learned quantity is an explicit evaluation of a person and gaze direction modulated it.
- learning_mode_description target coding (MEDIUM): target content coded as social 'state' (affective value of an individual) rather than non-social 'stimulus' value; the paper's own framing supports the social reading but the design does not force it.
- coordinates_peak coordinate space (MEDIUM): the paper never states MNI vs. Talairach; SPM5 normalization to the standard template implies MNI, and the ROI centres cited from Vuilleumier et al. are MNI.
- coordinates_peak, left amygdala gaze-interaction z-value (LOW): the extracted text reads '-18 -8 -206', which is not a plausible z coordinate; read as -20 with an adjoining table footnote marker, but the original PDF table should be checked.
- effect_size (MEDIUM): the same Spearman correlation is given as 0.464 in the text and 0.446 in the Figure 1D legend; both are recorded rather than choosing one.
- model_params / how_model_fit (HIGH on content, flagged because 'fitting' is unusual here): alpha was fixed by citation and R hand-tuned to group-average ratings; there is no likelihood-based estimation, so 'group-level-fit' is used loosely.
- all_models_tested n_params (MEDIUM): counted as 3 (alpha, R_shock, R_noshock); the authors write of 'a single set of parameters (alpha and R)' and never state a parameter count.
- model_mb_mf (MEDIUM): labeled MF by inference from the cached-value delta rule; the authors do not use model-based/model-free terminology.
- sample_size aware/low-aware subgroup sizes (MEDIUM): only n = 20 low-aware is stated; the high-aware n is not given in the main text and the relevant Supplementary Figure 5 was not accessible.
- analysis_type (MEDIUM): coded 'both' because whole-brain uncorrected results are reported for the UCS and face-vs-baseline contrasts while all hypothesis-critical amygdala/FG results are SVC within ROIs.
- wc_rule4 (MEDIUM): scored Partial because parameters were numerically adjusted to data but by hand-minimization of a rating discrepancy rather than MLE or Bayesian estimation, and alpha was fixed a priori.
- wc_rule9 (MEDIUM): scored Yes because the model's latent value output was carried into fMRI and individual-difference analyses, which is analysis of the winning model even though there are no fitted individual parameters to analyze.

---

Study ID `9aab63dcf427aed24_s1` · [Open this study on the review website](../index.html#paper/petrovic2008a)
