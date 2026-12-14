# Gutzeit et al. (2026)

**Social Gaze Elicits Social Learning**

Gutzeit, J., Bischofberger, J. A., Huestegge, L., & Hein, G. (2026). Social gaze elicits social learning. PsyArXiv. https://doi.org/10.31234/osf.io/hnfqy_v2

2026 · preprint · [DOI: 10.31234/osf.io/hnfqy_v2](https://doi.org/10.31234/osf.io/hnfqy_v2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, preprint, online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether people learn social preference and felt closeness from interaction partners' direct versus averted gaze during affiliative interactions, and whether such gaze-contingent learning reflects reinforcement-learning processes in which gaze acts as an individually calibrated reward signal.

**Study focus (LLM generated):** Affiliative learning from social gaze: how repeated direct versus averted gaze responses of interaction partners update social preference (partner choice) and perceived social closeness through reinforcement learning, with individual calibration of the reward value of direct gaze and its links to impression formation and social anxiety

**Task description:** In an online Interaction Choice Task, participants completed 100 trials in which they clicked on one of two female face partners; 900 ms later the selected face shifted its eyes either to direct gaze (eye contact) or to averted gaze, with one partner returning direct gaze on 70% of trials and the other on 30%. After every trial participants rated their social closeness to both partners by placing a self-manikin on a visual analogue scale; impressions, valence, closeness, attractiveness and dominance of both partners were rated before and after the task, and gaze-frequency estimates and the SIAS were collected afterwards.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the chosen partner's gaze response (direct gaze = reward 1, averted gaze = reward 0), individually recalibrated by omega |
| Target (learns about) | other; each partner's latent value (expected probability of direct gaze) and, via prediction errors, felt social closeness to that partner |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Q_direct,0 (initial value of the direct-gaze partner), α (learning rate), τ (softmax temperature), ω (reward calibration) |
| Y, fit to | choice behavior (binary partner choice, 100 trials); trial-wise prediction errors from the fitted model were then used as predictors of self-report closeness changes in a linear mixed model |

## Computational level

**Players:** Single agent (participant), two targets (two computer-controlled face partners with opposite gaze contingencies; direct-gaze-biased vs. averted-gaze-biased)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Social exchange; Social affiliation and relational value; Social stimuli as reinforcers; Trait and impression learning; Partner choice

**Agent goal:**

- Prediction: Predicting whether the chosen partner will return direct or averted gaze (Q value = expected probability of direct gaze; prediction error on each gaze response)
- Evaluation: Evaluating each partner's affiliative value and one's felt social closeness to them, updated by gaze prediction errors and calibrated by the individual reward value of direct gaze (omega)
- Action / policy: Choosing which of the two partners to interact with on each of 100 trials (social preference)

**Partner type:** artificial (Two female Radboud face images whose gaze response (direct 70% vs 30%) was computer controlled; the 900 ms delay was designed to make the response seem contingent on the participant's click. No live partner)

**Setting:** online

**Stimuli:** two female neutral faces from the Radboud Faces Database, each edited into three versions (gaze left, front, right); gaze-shift feedback (direct vs. averted); manikin-based visual analogue closeness scale; 7-point Likert impression items; no monetary outcomes

### Main results and effect sizes

- Partner choice: no initial preference (OR = 1.23, 95% CI [0.81, 1.85]) but a significant effect of trial, with choices increasingly favoring the direct-gaze-biased partner (OR = 1.25, 95% CI [1.06, 1.48]); R2 marginal = .002, R2 conditional = .59; SIAS did not moderate choice (LRT chi2(2) = 0.09)
- Closeness ratings: partner gaze bias x trial interaction (B = 0.010, 95% CI [0.008, 0.012]); closeness to the direct-gaze partner rose (slope = 0.006) and to the averted-gaze partner fell (slope = -0.015) across trials, slope difference = 0.021 (z = 9.45); previous-trial direct gaze raised closeness (B = 0.021), more so for the direct-gaze partner (M diff = 0.062 vs. 0.024); R2 marginal = .04, R2 conditional = .60
- Social anxiety: SIAS did not improve the closeness model overall (LRT chi2(4) = 7.63) but a three-way SIAS x gaze bias x trial interaction (B = 0.012, 95% CI [0.002, 0.022]) indicated stronger partner differentiation with higher SIAS
- Computational modeling: the Q-learning model with a reward calibration parameter omega (Model 3) had the lowest AIC (10,999; pseudo-R2 = 0.42) versus null (14,002), single-alpha Q-learning (11,168; 0.38), asymmetric alpha+/alpha- (11,138; 0.41) and the combined model (11,113; 0.43); simulated choices from Model 3 reproduced the observed choice trajectories (Figure 4)
- Prediction errors from Model 3 predicted trial-wise changes in closeness to the selected partner (B = 0.12, 95% CI [0.05, 0.18]); no PE x gaze-bias interaction (B = 0.00); R2 marginal = .06, R2 conditional = .60
- Reward calibration omega correlated negatively with pre-task attractiveness (r = -.32) and valence (r = -.29) ratings of the direct-gaze partner, and with post-task closeness (r = -.35), attractiveness (r = -.34), valence (r = -.32) and impression (r = -.30) ratings of that partner, and with estimated direct-gaze frequency of the direct-gaze partner (r = -.31); omega was unrelated to SIAS (r = -.05)
- Pre-post: closeness rose for the direct-gaze partner (delta M = 0.115; t(105) = 6.10) and less for the averted-gaze partner (delta M = 0.061; t(105) = 2.88); estimated direct-gaze probability was higher for the direct-gaze partner (M = 0.518 vs. 0.389; d = -0.419), though both estimates regressed toward 0.5

**Effect sizes:**

- OR = 1.25 (trial effect on choice of direct-gaze partner); OR = 1.23 (intercept); R2 marginal = .002 / R2 conditional = .59 (choice model); B = 0.010 (gaze bias x trial on closeness); slopes 0.006 (direct) and -0.015 (averted), difference 0.021; B = 0.021 (previous-trial direct gaze); R2 marginal = .04 / R2 conditional = .60 (closeness model); B = 0.012 (SIAS x gaze bias x trial); B = 0.12 (PE on delta closeness), R2 marginal = .06 / R2 conditional = .60; Nagelkerke pseudo-R2 = 0.42 (winning model); AIC 10,999 (Model 3) vs 11,113 / 11,138 / 11,168 / 14,002; d = -0.419 (contingency estimates); r = -.32, -.29 (omega with pre-task attractiveness, valence); r = -.35, -.34, -.32, -.30 (omega with post-task closeness, attractiveness, valence, impression); r = -.31 (omega with estimated direct-gaze frequency); r = -.05 (omega with SIAS); delta M = 0.115 and 0.061 (pre-post closeness)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two facially represented interaction partners; the chosen partner on each trial) [social] |
| Source content | action (the partner's gaze response, direct vs. averted, coded as a binary reward r = 1 for direct gaze and 0 for averted gaze; not joint, the partner's response is programmed at 70/30 independently of the participant beyond the act of selecting them) [social] |
| Target type | other (each interaction partner) [social] |
| Target content | state (the partner's expected value Q, i.e., the expected probability of direct gaze; downstream, self-reported social closeness to the partner, which prediction errors predict) [social] |

## Algorithmic level

**Winning model:** Model 3: Q-learning (Rescorla-Wagner delta rule) with reward calibration. delta_t = |r_t - omega| - Q_i, t-1; Q_i, t = Q_i, t-1 + alpha * delta_t (chosen partner only); P_i, t = exp(Q_i, t / tau) / sum_j exp(Q_j, t / tau). Free parameters per participant: Q_direct,0 (initial value of the direct-gaze-biased partner; averted partner starts at 1 - Q_direct,0), alpha, tau, omega. Mean fitted values not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning (delta rule with softmax choice)

**Class:** prediction error learning with individual recalibration of social feedback value (reference-point outcome recalibration)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Q_direct,0 (initial value of the direct-gaze-biased partner; the averted-gaze partner starts at 1 - Q_direct,0); alpha (learning rate); tau (softmax temperature); omega [S] (reward calibration parameter in [0,1], subtracted from the gaze reward inside an absolute value, delta = |r - omega| - Q; omega > 0.5 means direct gaze is experienced as less rewarding than averted gaze). Fitted per participant by negative log-likelihood minimization with 20 random starting values. Mean or distribution of fitted values not reported for any parameter (individual omega values are only used in correlations).

**Update rule (LLM generated):**

$$
\delta _t = r_t - Q_i,t-1
$$

**Social term (LLM generated):**

$$
\delta _t = |r_t - \omega | - Q_i,t-1
$$

**Social parameter(s):** omega [S]: reward calibration parameter (0 to 1) that sets an individual reference point against which the partner's gaze outcome is evaluated (delta = |r - omega| - Q); captures how rewarding direct gaze is for the individual and allows the relative reward value of direct vs. averted gaze to reverse across individuals. Fitted omega related to pre-task attractiveness and valence of the direct-gaze partner and to post-task evaluations of that partner. Note that alpha and Q also carry social content because the outcome is the partner's gaze.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 0: null (random choice, P(direct) = P(averted) = 0.5) | null | 0 | AIC = 14,002; pseudo-R2 = 0 |
| Model 1: standard Q-learning (single learning rate) | Rescorla-Wagner / Q-learning | 3 | AIC = 11,168; pseudo-R2 = 0.38 (Table 2; text says 0.39) |
| Model 2: Q-learning with asymmetric learning rates for positive and negative PEs (alpha+, alpha-) | Rescorla-Wagner / Q-learning, dual learning rate | 4 | AIC = 11,138; pseudo-R2 = 0.41 |
| Model 3: Q-learning with reward calibration parameter omega (WINNING) | Rescorla-Wagner / Q-learning with outcome recalibration | 4 | AIC = 10,999; pseudo-R2 = 0.42 |
| Model 4: Q-learning with asymmetric learning rates and reward calibration omega | Rescorla-Wagner / Q-learning, dual learning rate with outcome recalibration | 5 | AIC = 11,113; pseudo-R2 = 0.43 |

**Comparison metric:** AIC (lowest AIC selected; Table 2 reports a single AIC per model, apparently summed over participants, not stated); Nagelkerke pseudo-R2 relative to a random-choice null model

**Fitting method:** individual-level-fit (per-participant maximum likelihood via negative log-likelihood minimization, 20 random starting values)

**Fitted data:** choice behavior (binary partner choice, 100 trials); trial-wise prediction errors from the fitted model were then used as predictors of self-report closeness changes in a linear mixed model

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online (behavioral)

**Population:** healthy adults (general population, online crowdsourcing sample, Germany; subclinical social anxiety measured by SIAS) (22-74 years (M = 42, SD = 11.23))

**Sample size:** N = 106 in the final sample (134 with valid data recruited via clickworker.de; 14 excluded for failing >25% of attention checks, 12 for choosing the same side in >90% of trials); 43.2% female, 53.8% male, 3.0% preferred not to say; M age = 42 years, SD = 11.23, range 22-74. An independent pilot (N = 66) informed the power analysis and is not included in the reported analyses.

**Publication type:** preprint

**Preregistered:** Yes (OSF, https://osf.io/4ntjv/; sample size, variables, hypotheses, data treatment and analyses preregistered before data collection; one stated deviation: prediction errors rather than Q-values used as predictors of closeness)

**Code / repository:** not reported

**Limitations (from the paper):**

- To investigate the effects of dynamic eye gaze while controlling for other variables required a minimalistic paradigm that may not have elicited the full affective and motivational responses typical of real-life interactions
- future research should employ more immersive and ecologically valid approaches, such as virtual reality or live interactions with confederates
- the lack of an explicit social context may have allowed participants to adopt different implicit goals (e.g., affiliation vs. competition)
- future work could directly contrast situational contexts, social group constellations, or cultural backgrounds
- while social anxiety was included as a covariate, the absence of clinical populations limits generalizability
- future studies with clinically diagnosed samples and larger sizes may reveal stronger effects
- the social anxiety effect was modest and did not improve overall model fit, possibly due to the limited social realism of the stimuli or the subclinical nature of the sample

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation year and venue (manifest gives 2026 and PsyArXiv with DOI version _v2; the preprint text carries no date; MEDIUM); learning_mode_description (source/target coding is my inference; the gaze response is treated by the model as a binary reward outcome, so source content could be coded as outcome rather than action; MEDIUM); model_comparison_metric (whether the Table 2 AIC is summed across participants is not stated; MEDIUM); winning_model fitted values (not reported anywhere; HIGH confidence that they are absent); wc_rule8 (scored Yes on the basis of Figure 4, observed vs. simulated choice proportions from the winning model, which the paper does not label a posterior predictive check; MEDIUM); wc_rule3 (the only simulation described before fitting is the mixedpower power simulation for the mixed models, not a simulation of the RL models, so scored No; HIGH); eligibility_flag partner status (paper does not state what participants believed about the partners; MEDIUM); population_category (general online adult sample, no clinical screening reported; HIGH); outcome_modality (gaze feedback only, no monetary outcome in the task; participants received a flat hourly compensation; HIGH)

---

Study ID `7270520f90e7bdb67_s1` · [Open this study on the review website](../index.html#paper/gutzeit2026a)
