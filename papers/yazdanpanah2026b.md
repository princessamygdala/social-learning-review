# Yazdanpanah et al. (2026), Study 2 of 3

**Social information creates self-fulfilling prophecies in judgments of pain, vicarious pain, and cognitive effort**

Yazdanpanah, A., Jung, H., Soltani, A., & Wager, T. D. (2026). Social information creates self-fulfilling prophecies in judgments of pain, vicarious pain, and cognitive effort. Proceedings of the National Academy of Sciences of the United States of America, 123(7), e2513856123. https://doi.org/10.1073/pnas.2513856123

2026 · peer-reviewed journal · [DOI: 10.1073/pnas.2513856123](https://doi.org/10.1073/pnas.2513856123)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](yazdanpanah2026a.md) · Study 2 · [Study 3](yazdanpanah2026c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether unreinforced, unconditioned social cues bias expectations and judgments of another person's pain, and whether cue-congruent prediction errors are weighted more strongly than incongruent ones so that the cue effect persists.

**Study focus (LLM generated):** Social influence on expectation learning and confirmation bias in judgments of another person's pain (empathy / vicarious pain): how ostensible peer ratings bias expectations and perception of others' pain and how cue-congruent prediction errors are weighted more than incongruent ones, yielding persistent, extinction-resistant cue effects

**Task description:** On each trial the participant views a cue said to show 10 previous participants' ratings of the upcoming video (in fact randomized to a high or low mean), rates how much pain they expect the person to be in, watches a video of a shoulder-pain patient at one of three prenormed pain-expression intensities, and rates how much pain the person was in. Up to 72 trials over three days let expectations for high and low cues update from the perceived pain of the observed person.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | own perception of another person's pain (vicarious pain rating as teaching signal, from a video of a patient); the social cue (fictitious group of 10 prior participants) sets which cue-specific expectation is updated and whether the prediction error counts as congruent |
| Target (learns about) | the predictive value of the high vs low social cue for another person's pain, i.e., cue-specific expected pain of the observed other |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_c, alpha_i, ω, beta_O, sigma2_E, sigma2_O |
| Y, fit to | self-report ratings: trial-wise expectation ratings and perceptual (outcome) ratings on a 0-180 gLMS, joint Gaussian likelihood (Eq. S9); no choice data |

## Computational level

**Players:** Single agent (participant), no interaction; observed target is a filmed patient in pain (no interaction); nominal informants are a fictitious group of 10 previous participants whose ratings form the cue

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Norms, conformity and collective influence; Affective, moral and prosocial learning; Mentalizing and social inference; Social cue integration; Conformity and majority influence; Empathy and vicarious experience; Emotion inference

**Agent goal:**

- Prediction: Predicting how much pain the person in the upcoming video will be in given a high or low social cue (cue-specific expectation updated with congruent and incongruent learning rates plus carryover)
- Inference: Inferring the observed patient's pain intensity from their facial expression and movement in each video
- Evaluation: Evaluating the perceived pain of the person in each video on the gLMS, modeled as a weighted combination of video intensity and the cue-based expectation (omega)

**Partner type:** mixed (The informants were a fictitious group of 10 previous participants (randomly generated dot cues); the observed targets were real patients with shoulder pain in prerecorded archive videos, with no interaction)

**Setting:** lab

**Stimuli:** 10-dot cue images on a semicircular scale (ostensible peer ratings), videos of patients with shoulder pain (UNBC-McMaster archive) at three intensity levels, 0-180 gLMS for expectation and vicarious pain ratings

### Main results and effect sizes

- Higher pain-expression intensity in videos increased vicarious pain ratings (Wilcoxon z = 8.63; d reported only as a range across tasks, 0.78 to 0.86)
- High vs low social cue increased expectation ratings (z = 8.62; d range across tasks 0.82 to 0.86)
- High vs low social cue increased vicarious pain ratings controlling for intensity (z = 8.19; d range across tasks 0.73 to 0.81); Table S2 means: high intensity 48.14 (high cue) vs 35.96 (low cue), medium 27.04 vs 20.28, low 18.61 vs 13.62
- Cue x Intensity interaction: cue effect grew with intensity (z = 4.09, d = 0.40)
- Cue effect on perception declined modestly over trials (Cue x Time z = -2.59; d range across tasks -0.29 to -0.25); no Cue x Time effect on expectation ratings (z = -0.11, d = -0.01); cue effects persisted after three days
- Odd-even reliability: stimulus effect r = 0.74; cue effect on perception r = 0.32 to 0.50 across tasks; cue effect on expectation r = 0.88 to 0.93 across tasks
- Mediation 1 (cue -> expectation -> perception): a1 = 16.81 (SE 0.79), b1 = 0.16 (0.03), c1 = 3.43 (0.31), ab1 = 1.93 (0.32), c'1 = 1.14 (0.31, significant): partial mediation
- Mediation 2 (intensity -> perception -> next-trial expectation): a2 = 12.09 (0.59), b2 = 0.15 (0.02), c2 = 2.32 (0.37), ab2 = 1.31 (0.16), c'2 = 0.72 (0.35, significant): partial mediation, intensity also affects next expectation directly
- Model-agnostic learning rate higher on cue-congruent than incongruent trials (z = 7.81); low-cue bias z = 6.41, high-cue bias z = 7.43; no asymmetry (z = 0.49); mixed model PE x congruency t(88.66) = 10.70
- HBI model comparison: Model 3c had the highest pxp and frequency; individual differences with some participants best explained by the no-learning Model 1 (responses anchored to the cue)
- Model-derived alpha_c > alpha_i (z = 8.14); omega mean = 0.16, 95% CI [0.14, 0.18]
- Cross-task correlations (Spearman): cue effect on perception vicarious-cognitive rs = 0.43, vicarious-pain rs = 0.54; cue effect on expectation vicarious-cognitive rs = 0.82, vicarious-pain rs = 0.62; stimulus effect vicarious-cognitive rs = 0.07 (n.s.), vicarious-pain rs = 0.25; model-agnostic confirmation bias vicarious-cognitive rs = 0.29, vicarious-pain rs = 0.15 (n.s.); model-derived confirmation bias vicarious-cognitive rs = 0.18 (n.s.), vicarious-pain rs = -0.0003 (n.s.); omega vicarious-cognitive rs = 0.38, vicarious-pain rs = 0.43; carryover vicarious-cognitive rs = 0.30, vicarious-pain rs = 0.26

**Effect sizes:**

- Cohen's d (z / sqrt(111)): stimulus effect 0.78 to 0.86 (range across tasks, vicarious value not isolated); cue on expectation 0.82 to 0.86 (range); cue on perception 0.73 to 0.81 (range); Cue x Intensity d = 0.40; Cue x Time on perception -0.29 to -0.25 (range); Cue x Time on expectation d = -0.01. Reliability r = 0.74 (stimulus). Spearman rs and mediation betas (SE) as listed in main_result; Wilcoxon z and mixed-model t otherwise. omega mean 0.16 [0.14, 0.18]. No d for learning-rate comparisons.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the person in pain in the video, whose facial expression of pain is the stimulus); plus Source type (social): group (10 fictitious previous participants whose 'ratings' form the cue that selects which expectation is updated and gates the learning rate); the rating itself is produced by self [social] |
| Source content | outcome / state (own vicarious pain rating O(t) of the other person's pain expression, itself biased by the expectation); Source content (social): state (the group's ostensible rating) [social] |
| Target type | other (the person in the video) via the group cue category (high vs low peer rating) [social] |
| Target content | state (expected pain of the other person, E_cue) [social] |

## Algorithmic level

**Winning model:** Model 3c: dual learning rate RL with biased perception and perceptual carryover. O(t) = (1 - omega) * S(t) + omega * E_cue(t) [Eq. S1]; PE(t) = O(t) - E_cue(t) [Eq. S3]; E_cue(t+1) = (1 - beta_O) * (E_cue(t) + alpha * PE(t)) + beta_O * O(t) [Eq. S4 form with perceptual carryover: the current trial's perceptual rating, regardless of cue type, is carried into the next trial's expectation]; alpha = alpha_c if (PE > 0 and cue high) or (PE < 0 and cue low), alpha = alpha_i if (PE < 0 and cue high) or (PE > 0 and cue low) [Eq. S8]. Separate E for high and low cues. Gaussian likelihood on expectation and perceptual ratings with variances sigma2_E, sigma2_O (Eqs. S9-S10). Six free parameters: alpha_c, alpha_i, omega, beta_O, sigma2_E, sigma2_O.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule learning of cue-specific expectations, with an expectation-weighted perception equation (O = (1 - omega) S + omega E) and an additive carryover term; fitted by hierarchical Bayesian inference (HBI/CBM)

**Class:** prediction error learning with expectation-biased teaching signal (self-reinforcing expectancy / confirmation-bias learning: congruence-gated asymmetric learning rates plus perceptual hysteresis)

**MB / MF / Bayesian:** MF (delta-rule value learning with asymmetric learning rates; not Bayesian, not model-based)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Model 3c (fitted by HBI; group means for alpha_c, alpha_i, beta_O are shown only in Fig. 6B/E and Fig. S16, not given numerically): alpha_c [S] = learning rate on cue-congruent trials (high cue with PE > 0 or low cue with PE < 0), bounded [0,1]; alpha_i [S] = learning rate on cue-incongruent trials, bounded [0,1]; alpha_c > alpha_i (z = 8.14); omega = weight of the cue-dependent expectation relative to stimulus in perception, bounded [0,1], mean 0.16 (95% CI 0.14-0.18); beta_O = carryover weight of the previous trial's perceptual rating (regardless of cue) on the next expectation, [0,1], mean not given; sigma2_E, sigma2_O = variances of the Gaussian likelihoods for expectation and perceptual ratings (positive, exponential transform). Model-agnostic: trial-wise alpha = (E_t+1 - E_t) / PE by condition.

**Update rule (LLM generated):**

$$
"O(t) = (1 - \omega ) \times  S(t) + \omega  \times  E_{cue}(t)
$$

**Social term (LLM generated):**

```text
The social cue (ostensible ratings by previous participants) enters in three places, none of them labeled 'social' by the authors: (i) expectations are learned separately for the high and the low social cue, so E_cue in Eqs. 1-4 is cue-specific; (ii) ω in "O(t) = (1 − ω) × S(t) + ω × E_cue(t) (Eq. 1)" is "the relative weights of the cue-dependent expectation to the stimulus intensity", i.e. the weight of the socially induced expectation against the participant's own stimulus evidence (vicarious pain task group mean ω = 0.16 (95% CI 0.14-0.18)); (iii) the learning rate is gated by whether the prediction error confirms the social cue: "α = { α_c if 'PE>0 and cue is high' OR 'PE < 0 and cue is low'; α_i if 'PE<0 and cue is high' OR 'PE > 0 and cue is low' (Eq. 8)", with α_c > α_i in this task (z = 8.14). SI Appendix, 'Computational models'.
```

**Social parameter(s):** No parameter is labeled 'social' by the authors. The social cue (ostensible peer ratings) enters through (i) the cue-specific expectation E_cue that is learned separately for high and low cues, (ii) the congruence gating that assigns alpha_c versus alpha_i according to whether the PE sign matches the cue direction (confirmation bias with respect to the social suggestion), and (iii) omega, the weight of the cue-based expectation in perception. In Models 1 and 2d/3d the cue maps directly to expectation via free cue_low/cue_high offsets.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: base model, no learning (expectation fixed by cue type; static anchor) | static weighted combination of stimulus and cue-anchored expectation (no learning) | 5 (omega; sigma2_E; sigma2_O; mean expectation for high cue; mean expectation for low cue) - stated as omega plus 'four free parameters' | HBI protected exceedance probability and model frequency (Piray et al., 2019) |
| Model 2a: single learning rate RL, no carryover (Jepma et al., 2018 model) | Rescorla-Wagner delta rule on cue-specific expectation, teaching signal = perceptual rating | 4 inferred (alpha; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 2b: single learning rate RL + expectation carryover (cue-independent, beta_E) | Rescorla-Wagner delta rule with additive carryover of previous expectation rating | 5 inferred (alpha; beta_E; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 2c: single learning rate RL + perceptual carryover (cue-independent, beta_O) | Rescorla-Wagner delta rule with additive carryover of previous perceptual rating | 5 inferred (alpha; beta_O; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 2d: single learning rate, general cue-independent expectancy tracker plus cue offset | Rescorla-Wagner delta rule on one general expectation, cue-specific expectation = E_general + cue_low or cue_high | 6 inferred (alpha; cue_low; cue_high; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 3a: dual learning rate RL (alpha_c congruent, alpha_i incongruent), no carryover | Rescorla-Wagner delta rule with cue-congruence-gated learning rates | 5 inferred (alpha_c; alpha_i; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 3b: dual learning rate RL + expectation carryover (beta_E) | Rescorla-Wagner delta rule with cue-congruence-gated learning rates and expectation carryover | 6 inferred (alpha_c; alpha_i; beta_E; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |
| Model 3c (WINNING): dual learning rate RL + perceptual carryover (beta_O) | Rescorla-Wagner delta rule with cue-congruence-gated learning rates and perceptual carryover | 6 (alpha_c; alpha_i; omega; beta_O; sigma2_E; sigma2_O) - stated in Fig. 5A and Fig. S19 | HBI pxp and model frequency (highest pxp and frequency in all three tasks; numerical values shown only in Fig. 5B-D) |
| Model 3d: dual learning rate, general cue-independent expectancy tracker plus cue offset | Rescorla-Wagner delta rule on one general expectation with cue-congruence-gated learning rates and cue offsets | 7 inferred (alpha_c; alpha_i; cue_low; cue_high; omega; sigma2_E; sigma2_O) - exact count not stated | HBI pxp and model frequency |

**Comparison metric:** Hierarchical Bayesian inference (HBI; Piray et al., 2019, CBM toolbox): protected exceedance probability (pxp; null/alternative mixture, 20 iterations) and model frequency (mean responsibility). Numerical pxp and frequency values are shown only graphically in Fig. 5B-D, not in text.

**Fitting method:** individual-level-fit within a hierarchical random-effects framework (HBI: initial per-subject Laplace fits, then responsibility-weighted group priors and refined subject posteriors; Gaussian priors mean 0 variance 6.25 on unconstrained scale; sigmoid transform for [0,1] parameters, exponential for positive parameters). Model-agnostic trial-wise learning rates alpha = (E_t+1 - E_t) / PE also computed (slope of expectation update on PE within condition).

**Fitted data:** self-report ratings: trial-wise expectation ratings and perceptual (outcome) ratings on a 0-180 gLMS, joint Gaussian likelihood (Eq. S9); no choice data

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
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

**Field of study:** Psychology

**Method:** behavioural (laboratory; three sessions on separate days; no neuroimaging or physiology reported)

**Population:** healthy adults (no psychiatric or neurological disorder in past 6 months, no chronic pain) (mean 24.7 years (SD 5.5); range not reported)

**Sample size:** N = 111 recruited across the study (110 per task; 68 female, 41 male, 2 other; mean age 24.7, SD 5.5); vicarious pain task analyzed N = 99 (at least 24 trials); 88 completed all three tasks

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our framework does not incorporate changes in the weights across time
- the standard Bayesian framework of predictive coding is not capable of capturing the differential learning rates for congruent and incongruent evidence [contrast with their non-Bayesian model]
- this could indicate that the behavioral parameters are not reliable within individuals, or could indicate that although the underlying mechanism of confirmation bias could be similar across tasks, the manifestation of confirmation bias can differ among individuals based on the specific context
- significant noise in the estimation of the learning rates could lead to nonsignificant correlation
- parameters like condition-specific learning rates are particularly vulnerable to measurement noise and may not provide stable trait measures
- the reliability of the stimulus effect in the cognitive effort task was low, possibly because the complexity of the task might have not been related to the rotation angle anymore after continuous training
- social desirability could also influence reports
- participants were not incentivized for accuracy
- although we are not measuring cognitive fatigue in a clinical setting ... these ideas should be tested clinically
- due to the task design, distinguishing between these two mechanisms [PE on perceived vs objective stimulus] was challenging because the stimulus intensity values were ultimately derived from the mean of subjective ratings (SI)
- cue effects on perception showed low to moderate reliability (r = 0.32 to 0.50)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_from/learning_about coding of source as other (video person) versus self (own rating) (the teaching signal is the participant's own rating of the other's pain; MEDIUM); learning_mode_description (the paper does not use source/target language; coding of the ostensible peer-rating cue as a social group source that sets the expectation being learned, and of the teaching signal as the participant's own perceptual rating, is my inference; MEDIUM); row split (three tasks on one sample are given three rows because each has its own model comparison, parameter estimates and learning target; the paper calls them three tasks within one 'set of experiments', not numbered studies; MEDIUM); n_params for Models 2a-d, 3a, 3b, 3d (inferred from the equations; only Model 1 and Model 3c counts are stated; MEDIUM); model_params fitted means for alpha_c, alpha_i, beta_O (not given numerically; LOW for any value, so none is reported); effect_size per-task Cohen's d for stimulus, cue-on-expectation, cue-on-perception and cue-by-time effects (only ranges across the three tasks are given; MEDIUM which task has which value); wc_rule3 Partial (simulations were run to generate synthetic data for model and parameter recovery, but no simulation showing that the models reproduce the qualitative behavior before fitting is reported; MEDIUM); wc_rule8 No (no posterior predictive check; the convergence between model-agnostic and model-derived learning-rate asymmetry is a consistency check, not a validation of the fitted model's predictions; MEDIUM); population_age_range (only mean and SD; LOW); method (behavioral laboratory sessions; the SI mentions an MR-compatible trackball but no imaging is reported; HIGH that no neural data are reported, MEDIUM on setting); eligibility (social criterion met through fictitious peer ratings; the social agent is a computer-generated cue; MEDIUM)

---

Study ID `f21c3b8178203a262_s2` · [Open this study on the review website](../index.html#paper/yazdanpanah2026b)
