# Dong et al. (2026), Study 2 of 2

**The neurocomputational mechanisms underlying the impact of social comparison on effort investment**

Dong, J., Rong, Y., Ma, S., Xu, Y., & Wei, P. (2026). The neurocomputational mechanisms underlying the impact of social comparison on effort investment. Communications Biology. Advance online publication. https://doi.org/10.1038/s42003-026-10229-5

2026 · peer-reviewed journal (unedited accepted manuscript, Article in Press) · [DOI: 10.1038/s42003-026-10229-5](https://doi.org/10.1038/s42003-026-10229-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](dong2026a.md) · Study 2

Tags: EEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the electrophysiological response to downward versus upward social comparison feedback, and preparatory activity for the next round, track the updating of self-efficacy and the effort subsequently invested.

**Study focus (LLM generated):** Self-efficacy updating from performance-based social comparison feedback (downward vs. upward comparison with a purported competitor) and its consequences for subsequent effort investment; self-belief learning / social comparison

**Task description:** Experiment 2 (EEG). Participants perform a self-paced continuous color-word Stroop task, completing as many trials as they choose within a randomly chosen time window on each of 144 rounds, believing they compete in real time against another person; after each round an arrow indicates whether their correct responses per second were better (downward comparison), worse (upward comparison) or equal to the competitor's, with no monetary consequence (fixed payment). Every 3-5 rounds they rate the probability (0-100) of winning the next round, which indexes self-efficacy; the feedback sequence is pseudo-randomized (66 better, 66 worse, 12 equal) except that worse feedback is forced when performance is very poor. Time windows were shortened to 6, 7 or 8 s to reduce fatigue, and 64-channel EEG was recorded during the cue and feedback phases.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/joint; social comparison feedback (own performance better/worse/equal than a purported competitor's), non-monetary |
| Target (learns about) | self; own efficacy (perceived probability of beating the competitor in the next round) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos, alpha_neg, E_1 |
| Y, fit to | self-report ratings (0-100 probability-of-winning ratings every 3-5 rounds, min-max normalized within participant to [0, 1]; 36 ratings per participant); HDDM secondary models fit to trial-level Stroop response times and accuracy |

## Computational level

**Players:** Single agent (participant), dyadic (one purported competitor; fictitious, feedback pseudo-randomized)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Self in the social world; Modulators and contexts of learning; Self-efficacy and ability beliefs; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting the probability of beating the competitor in the next round (efficacy estimate E_t, rated 0-100 every 3-5 rounds and modeled trial by trial)
- Evaluation: Evaluating one's own competence relative to the competitor from downward versus upward comparison feedback (self-efficacy updating via prediction errors; feedback evaluation indexed by RewP, fb-P3 and LPP)
- Action / policy: Deciding how much cognitive effort to invest in the upcoming round (correct Stroop responses per second; preparatory CNV and cue-beta power), as a function of feedback and updated efficacy

**Partner type:** artificial (Participants were told they competed in real time with a genuine competitor, but the better/worse feedback sequence was predefined and pseudo-randomized per participant; no real competitor existed)

**Setting:** lab

**Stimuli:** Chinese color-word Stroop targets (four colors, 3:1 incongruent:congruent), triangle preparation cue, arrow feedback symbols (upward = better, bidirectional = equal, downward = worse than competitor), 0-100 winning-probability rating scale; no monetary outcomes

### Main results and effect sizes

- Winning-probability ratings were higher after downward than upward feedback (63.89 vs. 58.54; standardized b = 0.140, 95% CI [0.075, 0.204]); model-based efficacy predicted ratings (b = 0.469 [0.395, 0.543]); feedback predicted model-based efficacy (0.58 vs. 0.47; b = 0.248 [0.168, 0.327])
- The 2LR model again had the lowest LOOIC (-307.09 vs. 1LR 40.58 vs. intercept 316.18; deltaLOOIC 347.67 and 623.27)
- Direct effects on effort were not significant: feedback -> CRPS (1.083 vs. 1.078; b = 0.013 [-0.013, 0.038]), efficacy -> CRPS (b = 0.045 [-0.019, 0.106]), feedback -> RT (597 vs. 600 ms; b = -0.017), efficacy -> RT (b = -0.056)
- HDDM: higher model-based efficacy was associated with faster drift rate (b = 0.23 [0.02, 0.44], P(b>0) = 0.96) but not threshold (b = 0.05 [-0.11, 0.23]); feedback did not credibly affect drift (b = 0.01 [-0.03, 0.06]) or threshold (b = -0.00 [-0.02, 0.01])
- Multilevel mediation: model-based efficacy mediated the feedback effect on both CRPS (ab = 0.039 [0.020, 0.058]) and mean RTs (ab = -0.054 [-0.071, -0.037])
- Feedback-locked ERPs were more positive after downward than upward feedback: RewP (13.52 vs. 12.51 microvolts; b = 0.035 [0.004, 0.065]), fb-P3 (14.35 vs. 12.92; b = 0.052 [0.006, 0.098]), LPP (3.24 vs. 2.23; b = 0.044 [0.014, 0.074])
- Next-round preparation: CNV was more negative after downward feedback (-0.826 vs. 0.195 microvolts; b = -0.039 [-0.070, -0.007]) and with higher model-based efficacy (b = -0.064 [-0.107, -0.020]); cue-beta power was stronger after downward feedback (-0.41 vs. -0.15 dB; b = -0.034 [-0.065, -0.003]) but unrelated to efficacy (b = -0.003 [-0.044, 0.038])
- No direct correlation between the neural preparation markers and behavioral performance was found (Discussion)
- Group posterior learning rates: alpha_pos = 0.142 [0.093, 0.194], alpha_neg = 0.123 [0.077, 0.180], initial efficacy 0.430 [0.311, 0.547]; bias HDI overlapped zero (P(bias>0) = 0.713, [-0.052, 0.087])

**Effect sizes:**

- Standardized LMM coefficients: feedback -> rating b = 0.140 [0.075, 0.204]; efficacy -> rating b = 0.469 [0.395, 0.543]; feedback -> efficacy b = 0.248 [0.168, 0.327]; feedback -> CRPS b = 0.013 [-0.013, 0.038]; efficacy -> CRPS b = 0.045 [-0.019, 0.106]; feedback -> RT b = -0.017 [-0.040, 0.006]; efficacy -> RT b = -0.056 [-0.129, 0.018]; feedback -> RewP b = 0.035 [0.004, 0.065]; -> fb-P3 b = 0.052 [0.006, 0.098]; -> LPP b = 0.044 [0.014, 0.074]; feedback -> CNV b = -0.039 [-0.070, -0.007]; efficacy -> CNV b = -0.064 [-0.107, -0.020]; feedback -> cue-beta b = -0.034 [-0.065, -0.003]; efficacy -> cue-beta b = -0.003 [-0.044, 0.038]. HDDM: efficacy -> drift b = 0.23 [0.02, 0.44]; feedback -> drift b = 0.01 [-0.03, 0.06]. Mediation indirect effects: CRPS ab = 0.039 [0.020, 0.058]; RT ab = -0.054 [-0.071, -0.037]. deltaLOOIC: 1LR 347.67, intercept 623.27 relative to 2LR. No d, r or eta-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (purported competitor); the feedback is a joint outcome (own performance relative to the competitor's), so mark as joint [social] |
| Source content | outcome (win/tie/lose relative-performance feedback; non-monetary) [social] |
| Target type | self (own standing relative to the competitor) [social] |
| Target content | state (mental state; self-efficacy = belief in own probability of outperforming the competitor) [social] |

## Algorithmic level

**Winning model:** 2LR efficacy-update model (Rescorla-Wagner-type; alpha_pos, alpha_neg, E_1): delta_t = f_t - E_t; E_t+1 = E_t + alpha_pos*delta_t if delta_t > 0, E_t + alpha_neg*delta_t if delta_t < 0; f_t = 1 (downward/better), 0 (upward/worse), 0.5 (lateral/equal)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule with valence-asymmetric learning rates)

**Class:** prediction error learning (self-efficacy belief updating from social comparison feedback)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_pos [S]: group posterior mean 0.142, 95% HDI [0.093, 0.194]; alpha_neg [S]: 0.123 [0.077, 0.180]; E_1 (initial efficacy): 0.430 [0.311, 0.547]. Recovered: alpha_pos 0.145 [0.101, 0.194], alpha_neg 0.123 [0.087, 0.184], E_1 0.425 [0.320, 0.535]. Observation-noise parameter not stated. HDDM: drift rate v and threshold a regressed on feedback / efficacy and Stroop congruency (coefficients in main_result)

**Update rule (LLM generated):**

$$
\delta _t = f_t - E_t; E_{t+1} = E_t + \alpha _{pos} * \delta _t if \delta _t > 0, E_t + \alpha _{neg} * \delta _t if \delta _t < 0
$$

**Social term (LLM generated):**

```text
The social variable is the comparison feedback f_t inside the prediction error: 'δ_t = f_t − E_t' with 'The actual feedback (f_t) was numerically coded as 1 for downward comparison, 0 for upward comparison, and 0.5 for lateral comparison' (Methods, 'Reinforcement Learning Model'); E is the participant's self-efficacy expectation (rated likelihood of winning the next round), so the whole update is driven by social comparison. α_pos and α_neg are the valence-specific social-comparison learning rates.
```

**Social parameter(s):** alpha_pos [S] and alpha_neg [S]: learning rates scaling how much a positive (better-than-competitor) vs. negative (worse-than-competitor) social comparison prediction error updates self-efficacy; the whole update is driven by social comparison feedback

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Intercept-only (null) | constant estimate, no update (E_t+1 = E_t) | 1 (E_1); any observation-noise parameter not stated | LOOIC |
| 1LR (single learning rate) | Rescorla-Wagner delta rule | 2 (alpha, E_1); any observation-noise parameter not stated | LOOIC |
| 2LR (dual learning rate) [winning] | Rescorla-Wagner delta rule, asymmetric learning rates | 3 (alpha_pos, alpha_neg, E_1); any observation-noise parameter not stated | LOOIC |
| Secondary model space (not learning models): HDDM Model 1 vs Model 2 (drift rate v and threshold a regressed on social comparison feedback at round t, Model 2 adds Stroop congruency) and HDDM Model 3 vs Model 4 (v and a regressed on model-based efficacy E_t+1, Model 4 adds congruency); Models 2 and 4 selected | hierarchical drift-diffusion model (regression on v and a) | not stated | DIC |

**Comparison metric:** LOOIC (leave-one-out information criterion, loo package); HDDM secondary models compared by DIC; sampler diagnostics (Rhat, ESS, divergences, BFMI) reported

**Fitting method:** individual-level-fit within a hierarchical Bayesian model (Stan/rstan, 4 chains x 6,000 iterations, 3,000 warm-up, adapt_delta = 0.95); individual posterior means then used to generate round-by-round latent efficacy estimates

**Fitted data:** self-report ratings (0-100 probability-of-winning ratings every 3-5 rounds, min-max normalized within participant to [0, 1]; 36 ratings per participant); HDDM secondary models fit to trial-level Stroop response times and accuracy

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (EEG: feedback-locked ERPs RewP/fb-P3/LPP, cue-locked CNV and cue-beta ERSP analyzed with linear mixed models; model-based efficacy estimates entered as trial-level regressors of CNV and cue-beta, i.e., model-based EEG)

**Analysis type:** both (electrode-level: predefined electrode ROIs and time windows for RewP, fb-P3, LPP and cue-beta; whole-scalp mass-univariate cluster-based permutation across all electrodes and time points to define the CNV cluster)

**Contrasts:**

- Downward (better) > upward (worse) comparison feedback, feedback-locked: RewP (300-350 ms, C1/Cz/C2
- b = 0.035), fb-P3 (350-450 ms, CP1/CPz/CP2
- b = 0.052), LPP (600-1000 ms, CP1/CPz/CP2
- b = 0.044)
- Downward > upward feedback at round t on next-round cue-locked CNV (500-800 ms, FC1/FCz/FC2
- b = -0.039, more negative) and cue-beta power (15-21 Hz, 150-600 ms, F3/F1/Fz
- b = -0.034)
- Parametric effect of model-based efficacy E_t+1 on CNV (b = -0.064, more negative with higher efficacy)
- no effect on cue-beta (b = -0.003)
- Mass-univariate cluster-based permutation over all electrodes 0-1400 ms post-cue: significant cluster 492-786 ms (cluster p = 0.037) used to define the CNV window

**Key regions:** Scalp EEG only, no source localization: fronto-central RewP (C1/Cz/C2) and centro-parietal fb-P3 and LPP (CP1/CPz/CP2) larger for downward comparison; fronto-central CNV (FC1/FCz/FC2) more negative after downward feedback and with higher model-based efficacy; left-frontal cue-beta (F3/F1/Fz) modulated by feedback

### Peak coordinates (MNI)

N/A (no neuroimaging; scalp EEG electrode clusters only, no source localization or coordinates)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** EEG

**Population:** healthy adults (university students with non-psychology backgrounds, China) (mean 22.12 +/- 1.91 years; range not reported)

**Sample size:** N = 34 analyzed (9 male; mean age 22.12 +/- 1.91 years) of 42 recruited (2 program crash, 4 incomplete, 2 insufficient artifact-free rounds); post hoc power 0.88 for a paired t-test

**Publication type:** peer-reviewed journal (unedited accepted manuscript, Article in Press)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- we observed a stronger motivational effect of downward versus upward social comparison in moderate competitive contexts (50% downward/50% upward comparisons), but this relationship may vary with the ratio of downward to upward feedback
- certain behavioral and computational effects varied between experiments (estimated efficacy had a significant effect on CRPS but not drift rate in Experiment 1, whereas it had a significant effect on drift rate but not CRPS in Experiment 2)
- participants in Experiment 2 had to adhere to EEG environment constraints which may have imposed greater cognitive demand than in Experiment 1
- we shortened the task time window from 8-12 to 6-8 seconds in Experiment 2, which may have curtailed the time available for participants to translate motivational vigor into observable behavioral output, potentially narrowing the effect sizes
- it remains possible that a similar (effort-)discounting mechanism applies to social outcomes
- future studies should explicitly manipulate effort requirements
- we observed no direct correlation between these neural signatures and behavioral performance
- the impact of social comparison feedback may be modulated by individual characteristics (e.g., social-comparison orientation, attributional style) and the broader comparison environment
- future studies should investigate how social comparison influences other types of effort investment, such as physical effort

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- learning_mode_description (MEDIUM): source coded as other/joint because the feedback is a self-vs-competitor comparison outcome; target content coded as mental state (self-efficacy); all_models_tested n_params (MEDIUM): counted from the stated update equations (E_1, alpha, alpha_pos, alpha_neg); any observation-noise or hierarchical hyperparameters are not stated; model_class (MEDIUM): functional label inferred from the model's role (efficacy belief updating via prediction errors); eligibility_flag (MEDIUM): the automated-agent caveat is a judgment call, since the fictitious competitor is a standard deception design; population_age_range (MEDIUM): only mean and SD reported, no range; publication_type (HIGH): peer-reviewed article, but the text read is the unedited accepted manuscript; wc_rule5 (MEDIUM): recovery shown only as group-level means and HDIs (Supp Table 10); analysis_type (MEDIUM): fMRI category applied to EEG electrode-level analyses; fmri_model_type (MEDIUM): 'none' because no fMRI, with the EEG approach described in the field

---

Study ID `35b16d7967c41082f_s2` · [Open this study on the review website](../index.html#paper/dong2026b)
