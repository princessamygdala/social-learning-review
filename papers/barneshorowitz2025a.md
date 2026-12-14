# Barnes-Horowitz et al. (2025)

**Changes in feared outcome expectancy and relief during exposure for public speaking anxiety**

Barnes-Horowitz, N. M., Zbozinek, T. D., & Craske, M. G. (2025). Changes in feared outcome expectancy and relief during exposure for public speaking anxiety. Behaviour Research and Therapy, 193, 104817. https://doi.org/10.1016/j.brat.2025.104817

2025 · peer-reviewed journal · [DOI: 10.1016/j.brat.2025.104817](https://doi.org/10.1016/j.brat.2025.104817)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Whether learning by updating expectancies for a feared social outcome (social rejection or negative evaluation by a live audience) is a mechanism of exposure therapy for public speaking anxiety, and whether the positive emotion of relief at the omission of that feared social outcome tracks or drives the same learning process. The authors also test whether a post-exposure rehearsal exercise designed to enhance reward processing and savoring of the exposure (positive rehearsal) changes expectancy-based learning, relief, or symptom outcome relative to a neutral, third-person, factual rehearsal.

**Task description:** Undergraduates with high self-reported public speaking anxiety gave sixteen 1-minute impromptu speeches (eight per visit, one week apart) on assigned topics to an audience of two unfamiliar confederates over Zoom, rating fear and expectancy of their personally identified feared social outcome (e.g. being rejected or judged) before each speech and rating fear, expectancy, whether the feared outcome had occurred, and relief afterwards. After every two speeches participants completed a 5-minute rehearsal exercise, randomized between positive (first-person, present-tense savoring of the most positive moments including the realization that the feared outcome did not occur) and neutral (third-person, past-tense, objective description), with public speaking anxiety assessed at baseline, post-assessment, and one-week follow-up.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (a live two-person audience); the binary occurrence versus omission of the participant's personally defined feared social outcome (rejection / negative evaluation) after each speech, as judged by the participant against pre-agreed behavioral indicators. |
| Target (learns about) | Own expectancy that the audience will produce the feared social outcome (social rejection / negative evaluation of the self) on the next speech; and, in a parallel model, own relief at the omission of that outcome. |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | alpha, V0 |
| Y, fit to | Self-report ratings: trial-by-trial 0-100 expectancy ratings for the feared social outcome (rescaled to the 0-1 range implied by the reported parameter values) and trial-by-trial 0-100 relief ratings, with the binary self-reported US occurrence as the model's teaching signal. No choice data, no response times, no neural data. |

## Computational level

**Players:** Single agent (participant), with a fixed two-person audience of unfamiliar research confederates present over Zoom for every exposure. The audience is a live social stimulus but not a strategic co-player: it makes no programmed responses and its behavior is not manipulated; whether the feared outcome occurred was judged by the participant.

**Agent constellation:** Group

**Topic (LLM generated):** Affective, moral and prosocial learning; Self in the social world; Modulators and contexts of learning; Social threat and fear; Social approval and self-esteem; Own affective state; Stress and threat inductions; Social presence and audience [medium confidence]

**Agent goal:**

- Prediction: Predicting, before each of 16 one-minute speeches, how likely it is (0-100) that the participant's own feared social outcome (for example being rejected, laughed at or frowned at by the audience) will occur on that speech; a Rescorla-Wagner style prediction-error formula was fitted to these ratings to give a per-person learning rate and a per-visit intercept.
- Evaluation: Judging after each speech whether the feared outcome actually occurred (binary US occurrence) and, when it did not, how much relief that omission produced (0-100), which was modeled with the same prediction-error formula to yield a relief rate and intercept.

**Partner type:** human (A fixed audience of two unfamiliar research confederates attended every speech over Zoom; they were real people but did not make strategic choices or deliver programmed feedback.)

**Setting:** online

**Stimuli:** Sixteen assigned impromptu speech topics (e.g. homeschooling, global warming, death penalty, gambling, same-sex marriage); two live unfamiliar human confederates as a Zoom audience; participant-specific verbal descriptions of the feared outcome (e.g. 'the audience will reject me', 'the audience will think I'm stupid') and of concrete behavioral indicators of rejection (e.g. eye-rolling, frowning, laughing, going to sleep, being on their phone); 0-100 visual-analogue-style rating scales for fear, expectancy, and relief; a binary yes/no item for feared-outcome (US) occurrence; scripted positive versus neutral rehearsal prompts read by trained research assistants.

### Main results and effect sizes

- Public speaking anxiety (PRPSA) decreased from baseline (M = 137.43, SD = 14.51) to follow-up (M = 121.03, SD = 18.79); effect of Time chi-square(2) = 93.32, z = -8.86 for baseline to follow-up. No Time x Group interaction (chi-square(2) = 2.49).
- Observed expectancy ratings decreased across the 16 exposures in both groups, with a Trial x Group interaction (chi-square(1) = 10.62): the decrease was significantly faster in the neutral rehearsal group (z = -17.60) than in the positive rehearsal group (z = -12.66); difference of slopes z = -3.26.
- No group difference in the computationally derived learning rate (chi-square(1) = 2.29) or in the Visit 1 learning-rate intercept (chi-square(1) = 0.46).
- Observed relief ratings showed a Trial x Group interaction (chi-square(1) = 8.85): relief decreased across trials in the positive rehearsal group (z = -5.52) but not in the neutral group (z = -1.38); difference of slopes z = 2.98.
- No group difference in the computationally derived relief rate (chi-square(1) = 1.56) or Visit 1 relief-rate intercept (chi-square(1) < 0.00).
- Predicting follow-up PRPSA (controlling baseline PRPSA and group): faster expectancy-based learning rate b = -33.63, SE = 10.62, t(55) = -3.17, 95% CI [-54.91, -12.35]; higher Visit 1 expectancy-based intercept b = -17.72, SE = 8.57, t(55) = -2.07, 95% CI [-34.89, -0.55]; higher Visit 1 relief intercept b = -25.77, SE = 9.89, t(55) = -2.60, 95% CI [-45.59, -5.94]; relief rate not predictive, b = 14.02, SE = 22.60, t(55) = 0.62, 95% CI [-31.27, 59.31].
- Post-hoc models adding covariates: learning rate remained predictive with state affect added (b = -33.0, 95% CI [-53.1, -12.8]), with baseline reward processing (PVSS) added (b = -32.1, 95% CI [-53.3, -10.9]), and with change in self-reported fear added (b = -24.0, 95% CI [-47.6, -0.3]); the Visit 1 learning-rate intercept lost significance in the state-affect and fear models. Higher baseline state positive affect predicted lower follow-up PRPSA (b = -2.8, 95% CI [-4.9, -0.8]).
- Simulation-based calibration of the model: correlations between simulated and recovered parameters of .99 (learning rate), .95 (Visit 1 intercept), .95 (Visit 2 intercept); parameter Z-scores -.01 to .02; median shrinkage .97 to .99.

**Effect sizes:**

- The paper reports unstandardized regression coefficients with standard errors and 95% confidence intervals, chi-square and z statistics, and correlation coefficients; it reports NO standardized effect sizes (no Cohen's d, no eta-squared, no R-squared, no Bayes factors). Key coefficients: learning rate predicting follow-up PRPSA b = -33.63, SE = 10.62, 95% CI [-54.91, -12.35]; Visit 1 learning-rate intercept b = -17.72, SE = 8.57, 95% CI [-34.89, -0.55]; Visit 1 relief intercept b = -25.77, SE = 9.89, 95% CI [-45.59, -5.94]; relief rate b = 14.02, SE = 22.60, 95% CI [-31.27, 59.31]; baseline state positive affect b = -2.8, 95% CI [-4.9, -0.8]. Parameter-recovery correlations r = .99/.95/.95. Correlations among model estimates: learning rate with Visit 1 learning intercept r(82) = .008; Visit 1 relief intercept with Visit 1 learning intercept r(68) = .028; learning rate with Visit 1 relief intercept r(68) = .084.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the two-person live audience of unfamiliar confederates who watched each 1-minute speech over Zoom). Note that the signal that actually enters the model is the participant's own binary report of whether the feared outcome occurred, using behavioral indicators of rejection (e.g. eye-rolling, frowning, laughing at the speaker, being on their phone) agreed with the experimenter before exposures began; the audience does not deliver programmed feedback. [social] |
| Source content | outcome (occurrence versus omission of the feared social outcome on the just-completed speech, coded binary US = 1 if it occurred, US = 0 if it did not; on about 93% of exposures participants reported it did not occur). [social] |
| Target type | other (the audience, whose evaluative response is what is feared) and self (the participant as the object of that evaluation). The construct the ratings index is the participant's expectancy that this audience will reject or negatively evaluate them personally, so target and self are bound together. [**joint**, social] |
| Target content | outcome (expectancy, 0-100, that the feared social outcome would occur if the same exposure were repeated). A second, parallel model treats the participant's own affective response, relief (0-100) at the omission of the feared social outcome, as the quantity being updated; that second target content is an internal affective state (non-social in itself) generated by a social outcome. [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner delta rule on trial-by-trial ratings, with two free intercepts and one free rate: V_n = V_(n-1) + alpha*(US - V_(n-1)); V_n = V0 at exposure 1 (Visit 1 intercept) and V_n = V1 at exposure 9 (Visit 2 intercept). US = 1 if the participant reported the feared outcome occurred and 0 if not; trials on which the US was reported to occur were removed before estimating the learning rate, so all retained US values were 0. The identical form was fitted separately to relief ratings, giving a relief rate and two relief intercepts. Fitted means (total sample): learning rate alpha = 0.21 (SD 0.19); Visit 1 learning intercept 0.62 (SD 0.21); Visit 2 learning intercept 0.38 (SD 0.24); relief rate 0.01 (SD 0.09); Visit 1 relief intercept 0.70 (SD 0.19); Visit 2 relief intercept 0.64 (SD 0.23).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule error-correcting model (estimated in a Bayesian framework with priors and posterior distributions; the sampler and software are never named)

**Class:** Prediction error learning (extinction / expectancy updating); the fitted rate and intercepts are then used as individual-difference predictors of clinical outcome

**MB / MF / Bayesian:** MF (model-free error-correcting update of a single expectancy value; no state transition model, no choice rule, no value-based action selection)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - learning rate governing the update of expectancy toward the observed US value; fitted mean 0.21 (SD 0.19) overall, 0.17 (SD 0.19) positive rehearsal group, 0.24 (SD 0.19) neutral rehearsal group. V0 - Visit 1 intercept (expectancy at exposure 1); fitted mean 0.62 (SD 0.21) overall, 0.60 (SD 0.20) positive, 0.63 (SD 0.22) neutral. V1 - Visit 2 intercept (expectancy at exposure 9, allowing for spontaneous recovery between visits); fitted mean 0.38 (SD 0.24) overall, 0.40 (SD 0.23) positive, 0.36 (SD 0.25) neutral. For the relief model: relief rate, fitted mean 0.01 (SD 0.09) overall, 0.02 (SD 0.11) positive, -0.001 (SD 0.06) neutral; Visit 1 relief intercept 0.70 (SD 0.19); Visit 2 relief intercept 0.64 (SD 0.23). US is a fixed observed binary input, not a free parameter. No parameter in the model is a dedicated social parameter [S]: the social content of the paradigm enters only through what the US and V refer to (a feared social outcome), not through a separately parameterized social term. Prior distributions are referred to ('randomly generated according to the prior distribution') but never specified; no credible intervals for group-level parameters are reported.

**Social parameter(s):** None as such. The model contains no parameter that is specifically social; the learning rate alpha and the two intercepts are generic delta-rule quantities. Their social character is carried entirely by the content of the modeled variable: V is the expectancy that a live audience will socially reject or negatively evaluate the participant, and US is the participant's binary report of whether that social outcome occurred. The closest thing to a social individual difference is the Visit 1 intercept, which indexes initial expectancy of social rejection before any exposure.

**Social parameter, fitted value:** alpha, V0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner delta-rule model of feared-outcome expectancy, with a separate intercept per visit (V0, V1) and a single learning rate alpha (the only expectancy model reported) | Rescorla-Wagner | 3 | No model comparison was performed. The model was evaluated by simulation-based calibration (parameter recovery correlations .99/.95/.95, Z-scores -.01 to .02, median shrinkage .97-.99) and by per-participant posterior predictive checks (real vs model-predicted expectancy plotted with 95% intervals). No BIC, AIC, WAIC, LOOIC, Bayes factor or exceedance probability is reported anywhere. |
| The same Rescorla-Wagner delta-rule form fitted to relief ratings, with a separate relief intercept per visit and a single relief rate (the only relief model reported) | Rescorla-Wagner | 3 | No model comparison. Posterior predictive checks plotted per participant; the simulation-based calibration performed for the expectancy model is stated to apply to relief because the modeling approach was identical. No formal fit index is reported. The authors note in the Discussion that 'it is possible that our prediction-error-based model for relief change was not the best fitting model', without testing alternatives. |

**Comparison metric:** None. Only one model form was fitted (separately to expectancy and to relief) and no alternative model was estimated, so no comparison metric (BIC, AIC, WAIC, LOOIC, exceedance probability, cross-validation, LRT) is reported in the main text or the supplement. Model adequacy was instead assessed by simulation-based calibration and posterior predictive checks.

**Fitting method:** individual-level-fit within a Bayesian estimation framework: a learning rate and two intercepts were estimated for each participant from their trial-by-trial ratings, with priors and posterior distributions referred to in the supplement (shrinkage of posterior relative to prior SD is reported). The model was run on 82 participants and 1094 exposures. The sampling algorithm, software, number of chains, iterations, and convergence diagnostics are not reported.

**Fitted data:** Self-report ratings: trial-by-trial 0-100 expectancy ratings for the feared social outcome (rescaled to the 0-1 range implied by the reported parameter values) and trial-by-trial 0-100 relief ratings, with the binary self-reported US occurrence as the model's teaching signal. No choice data, no response times, no neural data.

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The design contrasts of interest are behavioral: positive rehearsal versus neutral rehearsal group, exposure trial 1-16 (linear trial effect), and study timepoint (baseline, post-assessment, one-week follow-up).

**Key regions:** N/A (no neuroimaging). The paper discusses dopaminergic and opioidergic contributions to extinction prediction error only by citation of prior animal and human work; no brain data were collected here.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral, remote/online (two study visits conducted over Zoom, a HIPAA-compliant video platform, one week apart, plus a one-week follow-up questionnaire). Randomized two-group design (positive vs neutral rehearsal). Analyses used linear regression and multilevel models with random intercepts, restricted maximum likelihood estimation, and Kenward-Roger degrees of freedom in Stata 16; the learning and relief indices came from Bayesian estimation of a Rescorla-Wagner delta-rule model. No neuroimaging, no psychophysiology.

**Population:** Healthy undergraduate analogue sample: UCLA psychology subject-pool students screened for high self-reported public speaking anxiety (>= 6 of 8 on anxiety about giving a formal speech and >= 5 of 8 on likelihood of avoiding a class requiring an oral presentation), fluent in English, aged 18 or older. Not a diagnosed clinical sample, though baseline scores indicated mild depression (PHQ-8 = 9.0), marked social anxiety (LSAS = 72.9) and high public speaking anxiety (PRPSA = 137.4). 88.1% female sex assigned at birth; compensated with course credit. (Mean 20.2 years (SD 3.3); positive group 20.5 (4.0), neutral group 20.0 (2.5). Minimum eligibility age 18; the maximum and the exact range are not reported.)

**Sample size:** N = 84 analyzed (42 positive rehearsal, 42 neutral rehearsal). 88 enrolled; 3 did not complete the first visit and 1 did not follow instructions. The computational model was run on 82 participants and 1094 exposures; regression models predicting follow-up anxiety had t(55), and relief-related correlations had df = 68, so the effective N for the modeling analyses is well below 84. Mean age 20.2 years (SD 3.3); 88.1% female sex assigned at birth; 28.6% Hispanic; 56.0% White, 35.7% Asian, 8.3% Native American or Alaska Native, 4.8% Black. Baseline means: PHQ-8 = 9.0 (5.5), LSAS = 72.9 (22.5), PRPSA = 137.4 (14.5). An a priori power analysis indicated 74 participants were needed.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported. No preregistration, registry number, or trial registration is mentioned anywhere in the main text or the supplement, although an a priori power analysis in G*Power is described.

**Code / repository:** not reported

**Limitations (from the paper):**

- we lacked a control group without rehearsal exercises and therefore cannot draw definitive conclusions about the effectiveness of rehearsal exercises on exposure outcomes
- Participants did not rate relief if they reported US occurrence (about 7 % of exposures)
- thus the relief rating sample is reduced compared to expectancy ratings, which may have diminished our ability to assess relief change across exposures and to detect whether relief change predicted outcomes
- Generalizability of this study is limited due to our use of a university student sample
- Replication of this study with a larger sample size could allow for additional, more complex statistical analyses to further elucidate relationships among rehearsal exercises, learning measures, relief measures, and anxiety symptoms
- the absence of a control group with no rehearsal exercise prohibits conclusions regarding the benefits of such rehearsal relative to no rehearsal at all, replication with a control comparison is needed
- It is possible that our prediction-error-based model for relief change was not the best fitting model, particularly as the changes in relief were small
- US omission in exposure (e.g., absence of social rejection) is more ambiguous and subject to greater interpretation biases than US omission in laboratory-based extinction, and audience cues intended to have been neutral in the current experiment may have been interpreted as rejecting
- Replication in clinical samples is therefore needed
- additional exposure trials may be needed for relief to sufficiently decrease

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_mb_mf (MEDIUM): labeled MF because the model is a pure error-correcting update of a single expectancy value with no transition model and no choice rule; the paper itself never uses model-based/model-free terminology, so this is my classification, not theirs.
- model_params priors and estimation details (LOW): the supplement refers to a prior distribution and to posterior shrinkage but never states the distributions, sampler, or software; I have recorded only what is stated.
- wc_rule3 and wc_rule5 (HIGH for the fact, MEDIUM for the mapping): the supplement reports simulation-based calibration with 100 simulated experiments, recovery correlations, Z-scores and shrinkage. I scored this as satisfying both 'simulate before fitting' and 'parameter recovery' because simulation-based calibration is a recovery procedure conducted on simulated data; a stricter reader might score rule 3 as Partial since the simulations are presented as a validity check rather than as a design-stage exercise.
- wc_rule10 (MEDIUM): scored Partial because the paper states 'Data will be made available on request' rather than depositing data or code. If the project convention is that on-request availability counts as no sharing, this should be No.
- Sample size for the modeling analyses (MEDIUM): the supplement says the model ran on 82 participants and 1094 exposures, but the regression predicting follow-up anxiety has t(55) and relief correlations have df = 68, implying further attrition that is never itemized.
- social_param (HIGH that there is none, MEDIUM in interpretation): I record no [S] parameter because no model term is specifically social; a reviewer who treats the Visit 1 intercept (initial expectancy of social rejection) as a social parameter would record it differently.
- learning_mode_description target type (MEDIUM): coded as joint other-and-self because the feared outcome is the audience's evaluation of the participant; the paper does not decompose it this way.
- effect_size (HIGH): the absence of standardized effect sizes is a property of the paper, not of the extraction.

---

Study ID `ffda7ff00ea16f279_s1` · [Open this study on the review website](../index.html#paper/barneshorowitz2025a)
