# Zbozinek et al. (2026)

**Expectancy updating predicts anxiety symptom reduction from exposure therapy: Predictive analyses from a randomized clinical trial**

Zbozinek, T. D., Rosenberg, B. M., Treanor, M., & Craske, M. G. (2026). Expectancy updating predicts anxiety symptom reduction from exposure therapy: Predictive analyses from a randomized clinical trial. Behaviour Research and Therapy, 202, 105040. https://doi.org/10.1016/j.brat.2026.105040

2026 · peer-reviewed journal · [DOI: 10.1016/j.brat.2026.105040](https://doi.org/10.1016/j.brat.2026.105040)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Expectancy updating versus fear habituation as predictors of exposure therapy outcome: whether the rate at which patients learn that a feared outcome (for socially anxious patients, social rejection; for panic patients, a feared bodily event) does not occur predicts anxiety symptom reduction at post-treatment and three-month follow-up

**Task description:** Treatment-seeking adults with social anxiety disorder or panic disorder were randomized to nine weekly one-on-one sessions of exposure therapy designed either to maximize and disconfirm expectancies for a specified feared outcome (inhibitory retrieval condition) or to reduce fear within and between exposures (habituation condition). Before and after each exposure, participants rated how likely their feared outcome was to occur (inhibitory retrieval condition only) and their current fear (both conditions), and anxiety symptoms were measured at pre-treatment, post-treatment and three-month follow-up.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | outcome occurrence or non-occurrence of the personally specified feared outcome after each exposure; for social anxiety cases this is another person's observable rejecting or non-rejecting behavior, for panic cases a bodily event |
| Target (learns about) | the likelihood that the feared situation produces the feared outcome (rejection, or a feared physical consequence of panic) |
| f, model | Rescorla-Wagner or delta rule |
| Y, fit to | self-report ratings (trial-by-trial 0-100 expectancy ratings taken immediately before and after each exposure, together with the binary reported occurrence of the feared outcome) |

## Computational level

**Players:** Single agent (patient) with a therapist; for social anxiety exposures the learning target is the behavior of other people (conversation partners, audiences), for panic exposures it is the patient's own bodily state. No experimentally controlled confederate or partner is described.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Social approval and self-esteem; Social threat and fear [medium confidence]

**Agent goal:**

- Prediction: Rating, before and after each exposure, how certain the patient is on a 0-100 scale that the specified feared outcome (for social anxiety, observable social rejection) will occur; a Rescorla-Wagner-style prediction-error model fitted to these ratings yields one learning rate alpha per participant, and the degree of expectancy change is the predictor of interest.

**Partner type:** mixed (For social anxiety exposures the counterpart was real people (conversation partners, audiences during speeches) plus the treating therapist; for panic disorder exposures there was no social counterpart at all, the feared outcome being a bodily event such as fainting. The paper reports no breakdown of how many participants fell into each diagnosis.)

**Setting:** lab

**Stimuli:** Individualized in vivo exposure situations built from a personalized feared-outcome operationalization (for social anxiety, observable signs of social rejection; for panic disorder, a feared during- or post-panic event such as fainting); 0-100 expectancy and fear/anxiety rating scales; the Liebowitz Social Anxiety Scale-Self Report and the Panic Disorder Severity Scale-Self Report as outcome measures

### Main results and effect sizes

- Inhibitory retrieval condition, expectancy change as predictor: expectancy change directly predicted post-treatment anxiety (Z = 1.99, standardized beta = .478, SE = .240, 95% CI [.007, .950]) and 3-month follow-up anxiety (Z = 2.37, beta = .402, SE = .169, 95% CI [.070, .734]), with stronger expectancy reduction predicting lower anxiety; the indirect path to follow-up through post-treatment anxiety was marginal (Z = 1.93, beta = .382, SE = .198, 95% CI [-.006, .771])
- Inhibitory retrieval condition, computationally derived learning rate as predictor: marginal direct prediction of post-treatment anxiety (Z = -1.82, beta = -.318, SE = .174, 95% CI [-.659, .024]) and significant direct prediction of 3-month follow-up anxiety (Z = -2.37, beta = -.328, SE = .138, 95% CI [-.598, -.057]), with faster learning predicting lower anxiety; marginal indirect path (Z = -1.77, beta = -.251, SE = .142, 95% CI [-.529, .027])
- Fear change did not predict anxiety in the inhibitory retrieval condition (post-treatment Z = .75, beta = .189, SE = .252, 95% CI [-.305, .683]; follow-up Z = 1.13, beta = .212, SE = .188, 95% CI [-.156, .580]; indirect Z = .75, beta = .164, SE = .220, 95% CI [-.267, .596])
- Fear change did not predict anxiety in the habituation condition either (post-treatment Z = 1.40, beta = .418, SE = .298, 95% CI [-.166, 1.003]; follow-up Z = 1.16, beta = .376, SE = .323, 95% CI [-.258, 1.010]; indirect Z = 1.36, beta = .494, SE = .362, 95% CI [-.216, 1.204])
- Specificity model with expectancy change and fear change entered together: expectancy change still predicted post-treatment anxiety (Z = 2.00, beta = .630, SE = .315, 95% CI [.013, 1.248]) and follow-up anxiety (Z = 2.11, beta = .461, SE = .218, 95% CI [.034, .888]); fear change did not (post-treatment Z = -.72, beta = -.227, SE = .316; follow-up Z = -.39, beta = .087, SE = .221)
- Specificity model with learning rate and fear change entered together: learning rate marginally predicted post-treatment anxiety (Z = -1.68, beta = -.332, SE = .198, 95% CI [-.721, .056]) and significantly predicted follow-up anxiety (Z = -2.06, beta = -.317, SE = .154, 95% CI [-.678, -.015]); fear change did not (post-treatment Z = -.16, beta = -.045, SE = .277; follow-up Z = .18, beta = .034, SE = .191)
- Computational model validation: simulation-based calibration over 100 simulated experiments gave median z-scores of -.019 (learning rate) and .003 (intercept) and median shrinkage of .987 (learning rate) and .890 (intercept)
- Parameter recovery: correlation between ground-truth and model-estimated parameters r = .978 for learning rate and r = .900 for the intercept
- Convergent validity: the model-derived learning rate correlated with the simple averaged expectancy change score at r = -.864, in the expected direction

**Effect sizes:**

- Standardized SEM path coefficients with standard errors and 95% confidence intervals (reported in main_result). Key values: expectancy change on post-treatment anxiety beta = .478 (SE .240) and on follow-up anxiety beta = .402 (SE .169); learning rate on post-treatment anxiety beta = -.318 (SE .174) and on follow-up anxiety beta = -.328 (SE .138); fear change betas ranged from -.227 to .494 with all confidence intervals spanning zero. Model validation correlations: r = .978 (learning rate recovery), r = .900 (intercept recovery), r = -.864 (learning rate vs averaged expectancy change). The trial's a priori power analysis assumed f = .165 (equivalent to d = .33) from Wechsler et al. (2019), but that was for the main outcomes paper, not for these secondary analyses. No Cohen's d, eta-squared, R-squared or model-fit indices for the SEMs are reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | for participants treated for social anxiety disorder, other or group (the social partners in a conversation or audience, whose behavior determines whether rejection is judged to have occurred, operationalized as scowling, premature termination, dismissive statements, insults, negative facial expression or tone of voice); for participants treated for panic disorder, self/world (one's own body and the non-occurrence of a feared physical event such as fainting) [**mixed across the sample, not separable in the reported analyses**] |
| Source content | outcome (binary occurrence or non-occurrence of the feared outcome, coded US = 1 or US = 0 in the model); social for the social anxiety cases (another person's rejecting or non-rejecting behavior), non-social for the panic cases |
| Target type | for social anxiety cases, world/self in a social situation (the likelihood that this kind of social situation produces rejection of oneself); for panic cases, self/world (the likelihood that anxiety produces a feared bodily outcome) |
| Target content | state (world state; the probability that the conditional stimulus leads to the unconditional stimulus), expressed as the expectancy rating 'How likely is it that my greatest worry will come true?' |

## Algorithmic level

**Winning model:** A single Rescorla-Wagner style prediction error model of expectancy across exposures: V^n = V^(n-1) + alpha * (US - V^(n-1)), where V^(n-1) is the pre-exposure expectancy (set to the free exposure-specific intercept V0), V^n is the post-exposure expectancy, US = 1 if the participant reported the feared outcome occurred and 0 if it did not, and alpha is a single learning rate per participant across all exposures. Estimated in a Bayesian framework by MCMC with priors alpha ~ (Beta(1,1) * 2) - 1 (so alpha ranges -1 to +1, with positive values producing a reduction in expectancy), V0 ~ Beta(1,1), sigma ~ Normal(0, 0.2), and likelihood US expectancy ~ Normal(V, sigma). Each exposure has its own V0 because exposures were assumed independent. No alternative model was fitted, so 'winning' means 'the only model'.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning, estimated as a Bayesian hierarchical generative model by MCMC

**Class:** prediction error learning about threat probability; extinction/expectancy violation learning

**MB / MF / Bayesian:** MF (model-free delta-rule updating of an expectancy; Bayesian only in the estimation procedure, not in the learning rule)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - exposure learning rate, one per participant across all exposures, with a prior of (Beta(1,1) * 2) - 1 giving a range of -1 to +1; positive alpha produces a reduction in feared-outcome expectancy across exposures and negative alpha an increase; higher alpha was treated as 'better' in the outcome analyses. V0 - pre-exposure intercept, one free parameter per exposure, prior Beta(1,1). sigma - error term on the likelihood, prior Normal(0, 0.2). No fitted mean, SD or range is reported for alpha, V0 or sigma anywhere in the main text or supplement; the learning rate appears only as a standardized predictor in the SEM and in the scatterplots of Figures 2 and SM4.

**Social parameter(s):** None. No parameter in the model is specific to a social source or target. The only parameter of interest, alpha, is a domain-general Rescorla-Wagner learning rate applied identically to socially defined feared outcomes (rejection) and non-socially defined ones (fainting or other panic consequences), with no term distinguishing them and no diagnosis breakdown reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Prediction-error model of expectancy (Rescorla-Wagner form) | Rescorla-Wagner, Bayesian MCMC estimation | 2 parameter types: one learning rate alpha per participant plus one intercept V0 per exposure, with a shared error term sigma; the total count per participant therefore depends on how many exposures they completed and is not stated | No model comparison was performed. Validation was by prior predictive checks, simulation-based calibration (100 simulated experiments; median z-scores -.019 and .003, median shrinkage .987 and .890), parameter recovery (r = .978 and r = .900) and a posterior predictive check (Figure SM3) |

**Comparison metric:** None. No model comparison was conducted; only one computational model was specified and fitted. Model quality was assessed by prior predictive checks, simulation-based calibration, parameter recovery and a posterior predictive check rather than by comparison against alternatives. Separately, the SEMs used Z tests of individual paths, not model-fit comparison.

**Fitting method:** individual-level-fit within a Bayesian framework (MCMC sampling from the posterior, following the principled Bayesian workflow of Schad, Betancourt and Vasishth); one learning rate per participant estimated across all their exposures with complete pre- and post-exposure expectancy data, plus a separate intercept per exposure

**Fitted data:** self-report ratings (trial-by-trial 0-100 expectancy ratings taken immediately before and after each exposure, together with the binary reported occurrence of the feared outcome)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- the comparisons are SEM path tests of expectancy change, learning rate and fear change as predictors of post-treatment and 3-month follow-up anxiety, run separately by treatment arm)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (randomized controlled clinical trial, assessor-blinded, 1:1 simple randomization, two arms; computational modeling of clinical rating data; structural equation modeling)

**Population:** Clinical: treatment-seeking adults with a DSM-5 diagnosis of social anxiety disorder or panic disorder (clinical severity rating 4 or higher on the SCID-5), either medication-free or stabilized on psychotropic medication (18-65 years (inclusion criterion); the sample's actual mean and range are not reported here and are referred to Treanor et al. (2025))

**Sample size:** N=84 randomized treatment-seeking adults with social anxiety disorder or panic disorder, aged 18-65, in the greater Los Angeles area: 44 to the inhibitory retrieval condition and 40 to the habituation condition. Only participants with in-session or between-session exposure data were included in these analyses, and the resulting analytic N is never stated in the main text or supplement. The computational model was fitted only to the inhibitory retrieval arm, because expectancy was measured only in that arm. The a priori power analysis for the parent trial indicated a total N of 62 completers with an expected 30% attrition and an enrollment target of 89; the authors state that the sample size was not determined for the present secondary analyses. Demographics and clinical characteristics are not given here and are referred to the main outcomes article (Treanor et al., 2025).

**Publication type:** peer-reviewed journal

**Preregistered:** Partial. The parent clinical trial was preregistered at ClinicalTrials.gov (NCT04048824) and the authors state that, aside from COVID-19 restrictions, no changes occurred after trial commencement. The present report is described as secondary analyses whose sample size was not determined in advance, and no separate preregistration of these predictive analyses or of the computational model is mentioned.

**Code / repository:** not reported

**Limitations (from the paper):**

- Strictly speaking, our data in this report lacks the temporal precedence required to firmly conclude whether expectancy updating or fear habituation are indeed 'mechanisms' of treatment outcome
- while expectancy change and expectancy-based learning rate were predictive of long-term anxiety reduction, we cannot definitively conclude expectancy change is a mechanism of treatment outcome because we cannot determine temporal precedence
- it is conceivable that expectancy change and learning rate were associated with symptom reduction in the habituation condition, but we did not measure expectancy change in the habituation condition for internal validity reasons
- in the present study, we only assessed likelihood expectancy (perceived likelihood that the feared outcome will occur) and did not assess severity expectancy
- whether the feared outcome occurred or not during an exposure was assessed binarily
- this clinical trial did not manipulate expectancy levels experimentally independent of treatment condition. Statistically, this means that expectancy levels were truncated (towards higher levels of expectancy), so we cannot assess from this clinical trial how low pre-exposure expectancy levels relate to treatment outcome
- other purported mechanisms (e.g., tolerance-based emotional learning processes, like coping self-efficacy) were not measured or assessed in this clinical trial
- we operationalized fear change as post-exposure minus pre-exposure fear. It is possible that other operationalizations could yield different results
- the disorders treated in this clinical trial were social anxiety disorder and panic disorder ... Exposure therapy from the inhibitory model is most applicable to Pavlovian feared outcomes, so its methods might not be applicable to exposures that do not have an identifiable feared outcome
- because the present manuscript is comprised of secondary analyses, the sample size was not determined for the analysis specific to the present manuscript

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag - MEDIUM on the judgment: the facts (a pooled social anxiety and panic disorder sample, no diagnosis breakdown) are HIGH confidence, but whether this counts as a social learning study for the review is a call a human should make. learning_mode_description source and target types - MEDIUM for the same reason: they differ between the two diagnoses within one pooled analysis. all_models_tested n_params - MEDIUM: the model has one alpha per participant plus one V0 per exposure, so the count varies by participant and is not stated. model_params values - LOW: no fitted mean, SD or range is reported for any parameter. wc_rule2 and wc_rule7 - HIGH as verdicts, enforced by the hard rule for a single fitted model. wc_rule10 - HIGH: 'Data will be made available on request' with no code repository. sample_size analytic N - LOW: the number of participants entering each analysis is never given. model_mb_mf - MEDIUM: the authors never label the model MB or MF; the Bayesian element is in the estimation, not the learning rule. effect_size - HIGH for the reported path coefficients, but the paper reports no conventional effect size and no SEM fit indices. preregistered - MEDIUM: the trial is registered but these specific analyses are described as secondary.

---

Study ID `5dc50bda404210039_s1` · [Open this study on the review website](../index.html#paper/zbozinek2026a)
