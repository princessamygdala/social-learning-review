# Davidson et al. (2026)

**Social Media Reward Sensitivity and Depressive Symptoms Over Time**

Davidson, B. C., Turner, G., Gunschera, L. J., & Orben, A. (2026). Social media reward sensitivity and depressive symptoms over time. PsyArXiv. https://doi.org/10.31234/osf.io/8e3ar_v1

2026 · preprint (PsyArXiv) · [DOI: 10.31234/osf.io/8e3ar_v1](https://doi.org/10.31234/osf.io/8e3ar_v1)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, preprint, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether individual differences in computational markers of reward sensitivity to social media 'likes' (learning rate, reward learning weight, vigour cost) are associated with mental health symptoms cross-sectionally and predict depressive symptoms one year later.

**Study focus (LLM generated):** social approval learning / reward sensitivity to social media 'likes' as a computational marker of mental health vulnerability: whether individual differences in a hybrid reward-learning-habit model of Twitter posting (learning rate, reward learning weight, vigour cost) are associated with a latent mental health factor cross-sectionally and predict depressive symptoms one year later in a birth cohort

**Task description:** No experimental task: participants' real Twitter posting histories (linked to the ALSPAC cohort with consent) were analysed in three one-year windows (plus or minus 6 months around each of three annual questionnaire sweeps, 2013-2016), with at least 80 posts required per window. Each post received a number of 'likes' from other Twitter users, and the latency between successive posts was modelled as a function of the 'likes' received and of past posting; mental health (MFQ, GAD-7, SF-36 emotional wellbeing) was measured by questionnaire at the sweeps.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group (other Twitter users / followers); number of 'likes' received on own posts (social reward); plus self, own past posting latencies (habit controller) |
| Target (learns about) | self; own posting policy (latency until the next post), including an expected-'likes' estimate for the social environment |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_R (reward learning rate on 'likes'), alpha_a (action learning rate of the habit controller), C (vigour cost constant), omega_H (habit weight; omega_RL = 1 - omega_H) |
| Y, fit to | response times / behaviour (posting latencies between successive tweets, given per-post 'like' counts); the fitted parameters were then related to self-report questionnaires (MFQ, GAD-7, SF-36) in regression, CFA and RI-CLPM analyses |

## Computational level

**Players:** Single agent (participant posting on Twitter), multi-target (unspecified audience of other Twitter users / followers who provide 'likes'); no designated partner and no interaction structure beyond receiving 'likes'

**Agent constellation:** Group

**Topic (LLM generated):** Affective, moral and prosocial learning; Social approval as reinforcement

**Agent goal:**

- Prediction: Predicting the expected number of 'likes' the next post will receive, updated by reward prediction errors on each post.
- Action / policy: Setting the latency until the next post as a weighted mixture of a reward-driven policy (expected likes against vigour cost) and a habitual policy based on past posting.

**Partner type:** human (Real Twitter users who liked the participant's posts; no designated partner, an undefined audience of other platform users.)

**Setting:** digital platform

**Stimuli:** naturalistic digital trace data: participants' own tweets (retweets removed; posts within 300 s collated), 'like' counts per post (reward), posting latencies (behaviour); self-report questionnaires (MFQ at sweeps 1-3; GAD-7 and SF-36 emotional wellbeing at sweep 1)

### Main results and effect sizes

- Model comparison: the hybrid reward-learning-habit model with a single learning rate (RLH1) had the highest mean AIC weight among seven candidate models (fixed policy, changing policy, habit only, RL with 1 or 2 learning rates, hybrid RL-habit with 1 or 2 learning rates), replicating Turner et al. and Davidson et al.; the two-learning-rate hybrid (RLH2) fit worse (mean AICw values shown only in Figure S5).
- Cross-sectional (sweep 1, latent mental health factor from CFA of MFQ, GAD-7, SF-36; controlling for sex): lower vigour cost was associated with worse mental health (standardized beta = -0.147, 95% CI [-0.210, -0.084]); higher learning rate was associated with worse mental health (standardized beta = 0.254, 95% CI [0.019, 0.488]); no association for reward learning weight.
- Longitudinal (random-intercept cross-lagged panel model of MFQ across three annual sweeps): higher reward learning weight (more reward-driven than habitual posting) predicted small within-person increases in depressive symptoms one year later (standardized beta = 0.234, 95% CI [0.103, 0.365]); the reverse path from depressive symptoms to reward learning weight was not supported (standardized beta = 0.147, 95% CI [-0.169, 0.490]); RI-CLPM fit was good (chi-square(13) = 15.689, CFI = 0.988, TLI = 0.981, RMSEA = 0.026).
- No significant cross-lagged paths for learning rate or vigour cost (Supplement 3; learning-rate RI-CLPM chi-square(16) = 28.311, CFI = 0.947, TLI = 0.931, RMSEA = 0.051; vigour-cost RI-CLPM chi-square(13) = 10.693, CFI = 1.000, TLI = 1.015, RMSEA = 0.000).
- Robustness: the reward learning weight to MFQ path held at every minimum-post threshold tested (1, 20, 40, 60, 200 posts; standardized path 0.152-0.220; Table S2).
- Exploratory item-level analyses (Supplement 2, uncorrected) not interpreted in isolation by the authors.
- Descriptive fitted parameters (Table S1): reward learning weight M = 0.15 (SD 0.27) at sweep 1, 0.15 (0.24) at sweep 2, 0.22 (0.29) at sweep 3; learning rate 0.23 (0.33), 0.25 (0.33), 0.22 (0.33); vigour cost 0.76 (1.74), 1.25 (2.68), 1.85 (4.41).

**Effect sizes:**

- standardized regression coefficients with 95% CI: vigour cost to mental health beta = -0.147 [-0.210, -0.084]; learning rate to mental health beta = 0.254 [0.019, 0.488]; reward learning weight to next-year MFQ beta = 0.234 [0.103, 0.365]; MFQ to next-year reward learning weight beta = 0.147 [-0.169, 0.490]; robustness paths for reward learning weight to MFQ = 0.152-0.220 across post thresholds. Model fit indices for RI-CLPMs: CFI 0.947-1.000, TLI 0.931-1.015, RMSEA 0.000-0.051. No d, r, R-squared or Bayes factors reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (the participant's Twitter audience / followers, who provide 'likes') [social] |
| Source content | outcome (number of 'likes' each post received; reward for the RL controller) [social] |
| Target type | self [non-social] |
| Target content | action/policy (own posting policy, i.e. the expected latency until the next post). The RL controller also carries an expected-reward estimate R-hat of future 'likes', which is a state estimate of the social environment; the policy output is what is fitted. [non-social] |

## Algorithmic level

**Winning model:** RLH1: hybrid model-free RL + habit model with a single reward learning rate. Latency tau_post, t ~ Exp(1/Policy_t) (Eq. 1). RL controller: delta_R, t = R_t - R-hat_t; R-hat_{t+1} = R-hat_t + alpha_R * delta_R, t; Policy^R_{t+1} = C / R-hat_{t+1} (Eqs. 6-8). Habit controller: delta_H, t = tau_post, t - H_t; H_{t+1} = H_t + alpha_a * delta_H, t; Policy^H_{t+1} = H_{t+1} (Eqs. 3-5). Combined: Policy_t = omega_H * Policy^H_t + (1 - omega_H) * Policy^R_t (Eq. 10). Reward learning weight omega_RL = 1 - omega_H (Eq. 11) used in the analyses. Four free parameters: alpha_R (reward learning rate), alpha_a (action learning rate), C (vigour cost constant), omega_H (habit weight). Mean fitted values at sweep 1: omega_RL = 0.15, alpha_R = 0.23, C = 0.76 (alpha_a not reported).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule (hybrid of a model-free reward-learning controller and a value-free habit controller, with an exponential latency likelihood)

**Class:** prediction error learning (reward prediction errors for expected 'likes' plus action prediction errors for habitual posting; arbitration by a fixed mixing weight)

**MB / MF / Bayesian:** MF (hybrid of a model-free reward-learning controller and a value-free habit controller; no model-based component)

**Learning algorithm class (LLM generated):** hybrid RL

**Parameters** ([S] marks a social parameter):

- alpha_R [S]: reward learning rate, rate at which changes in 'likes' update the expected reward (mean 0.23 at sweep 1, 0.25 at sweep 2, 0.22 at sweep 3; range 0-1); omega_H / omega_RL = 1 - omega_H [S]: habit weight, reported as reward learning weight, the balance between reward-driven and habitual posting policies (omega_RL mean 0.15, 0.15, 0.22 across sweeps; range 0-1); C [S]: vigour cost constant, subjective cost of posting scaling the latency for a given expected number of 'likes' (mean 0.76, 1.25, 1.85 across sweeps; unbounded, max 39.46); alpha_a: action learning rate of the habit controller (free parameter per the supplement; fitted values not reported anywhere). Initial values of R-hat and H and parameter bounds are not stated.

**Update rule (LLM generated):**

```text
τPost t ~ Exp(Policyt) (1). Habit controller: δH t = τPost t − Ht (3); Ht+1 ⟵ Ht + αa ∗ δH t (4); Policyt+1 = Ht+1 (5). Reward controller: δRt = Rt − R̂t (6); R̂t+1 ⟵ R̂t + αR ∗ δRt (7); Policyt+1 = C / R̂t+1 (8). Hybrid: Policyt = (ωH ∗ Policyt^H) + ((1 − ωH) ∗ Policyt^R) (10); ωRL = 1 − ωH (11). (Supplement, 'Model Free Reinforcement Learning Models', 'Habit Model' and 'Hybrid Model Free Reinforcement Learning and Habit Models'; equation numbers as printed.)
```

**Social term (LLM generated):**

```text
The reward Rt is social: it is the number of 'likes' received on post t, so δRt = Rt − R̂t (equation (6)) is a prediction error on social approval and αR (mean 0.23, 0.25, 0.22 across the three sweeps) is the learning rate on it, R̂t+1 ⟵ R̂t + αR ∗ δRt (equation (7)). The parameter carrying the longitudinal result is the reward learning weight ωRL = 1 − ωH (equation (11)), the relative reliance on the 'likes'-driven policy over the habitual policy in Policyt = (ωH ∗ Policyt^H) + ((1 − ωH) ∗ Policyt^R) (equation (10)).
```

**Social parameter(s):** Reward learning weight omega_RL = 1 - omega_H: the relative reliance on the 'likes'-driven RL policy versus the habitual policy; the parameter that predicted increases in depressive symptoms one year later. Also alpha_R (learning rate for social reward, 'likes') and C (subjective cost of posting for social reward), both of which showed cross-sectional associations with mental health.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fixed Policy (FP) | constant policy baseline (no learning) | 1 | mean AIC weight (individual fits by MLE) |
| Changing Policy (CP) | descriptive exponential time trend, Policy_t = a - b * exp(-c * t) (no learning) | 3 | mean AIC weight |
| Habitual Policy (HP) | value-free habit controller (action prediction error learning of latency, alpha_a) | 1 | mean AIC weight |
| RL1 (single learning rate RL) | delta-rule model-free RL on 'likes' with vigour cost (alpha_R, C) | 2 | mean AIC weight |
| RL2 (double learning rate RL) | delta-rule model-free RL with separate learning rates for positive and negative prediction errors (alpha_R+, alpha_R-, C) | 3 | mean AIC weight |
| RLH1 (hybrid RL-habit, single learning rate) - WINNING | weighted mixture of RL1 and HP policies (alpha_R, alpha_a, C, omega_H) | 4 | mean AIC weight (highest) |
| RLH2 (hybrid RL-habit, double learning rate) | weighted mixture of RL2 and HP policies (alpha_R+, alpha_R-, alpha_a, C, omega_H) | 5 | mean AIC weight (worse than RLH1) |

**Comparison metric:** mean Akaike Information Criterion weights (AICw) across participant-windows (individual MLE fits with R optim); the model with the highest mean AICw was preregistered as the winning model. Secondary model comparisons of RI-CLPM specifications used raw AIC differences (threshold of 2).

**Fitting method:** individual-level-fit (maximum likelihood, negative log-likelihood minimised with R optim, fitted separately to each participant's posting window; n_unique = 159 participants, n_total = 329 participant-windows with at least 80 posts)

**Fitted data:** response times / behaviour (posting latencies between successive tweets, given per-post 'like' counts); the fitted parameters were then related to self-report questionnaires (MFQ, GAD-7, SF-36) in regression, CFA and RI-CLPM analyses

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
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

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (observational digital trace data from Twitter linked to a longitudinal cohort; no neuroimaging)

**Population:** general population young adults from a UK birth cohort (ALSPAC), non-clinical, with continuous depression, anxiety and wellbeing symptom measures (young adults; mean age at sweep 1 = 21.96 years (SD = 0.52), followed over three annual sweeps (approximately 22-24 years))

**Sample size:** N = 301 ALSPAC participants with Twitter linkage matched to three questionnaire sweeps (mean age at sweep 1 = 21.96 years, SD = 0.52; 66.1% female); computational models fitted to 329 participant-windows from 159 unique participants meeting the 80-post minimum; time windows n = 254 at sweep 1 and n = 124 at sweep 2 were shortened to avoid overlap

**Publication type:** preprint (PsyArXiv)

**Preregistered:** Yes (OSF, https://osf.io/bdvmw, October 2025; two minor deviations reported in Supplement 5)

**Code / repository:** not reported

**Limitations (from the paper):**

- Analyses were constrained by missing data due to minimum post thresholds, limiting generalisability to higher-activity users, although robustness checks using lower post thresholds yielded comparable results
- Findings may not generalise to social media platforms with different designs or user populations
- Mental health measures were self-reported, and clinician assessments would help establish clinical relevance
- The longitudinal relationship could represent a causal relationship only if the absence of time-varying unobserved confounding, minimal measurement error, linear effects, and an appropriate one-year interval hold

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation year (MEDIUM: 2026 taken from the manifest; the text gives no posting date, only an October 2025 preregistration); all_models_tested n_params (MEDIUM: parameter counts inferred from the equations in Supplement 8, not tabulated by the authors; RLH1 = 4 assumes alpha_a is free as stated for the HP model); model_params mean values (HIGH for omega_RL, alpha_R, C from Table S1; alpha_a LOW, not reported); sample_size (MEDIUM: 301 vs 159 unique modelled participants not reconciled in the text); learning_mode_description target content (MEDIUM: coded as own action/policy to match the Turner et al. and Lindstrom et al. rows; the RL controller's R-hat could alternatively be coded as a social world-state estimate); wc_rule3 (MEDIUM: simulation of synthetic datasets was performed before fitting but only to assess parameter recovery for a threshold decision, not to display model behaviour); wc_rule5 (MEDIUM: recovery correlations shown in Figure S4 only; numbers not in text and it is not stated which parameters were recovered beyond 'e.g., habit weight'); wc_rule1 (MEDIUM: no designed task; observational data); model_family (MEDIUM: the sister Turner et al. row in the dataset was coded 'EWA', which does not match the equations; coded here as delta-rule hybrid).

---

Study ID `3627c8c593aebb64b_s1` · [Open this study on the review website](../index.html#paper/davidson2026b)
