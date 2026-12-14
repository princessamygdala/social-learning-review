# Bischofberger et al. (2025)

**Learning from financial rewards and punishments reduces the in-group bias in social approach without changing the in-group bias in impressions**

Bischofberger, J. A., Saulin, A., Zhou, Y., & Hein, G. (2025). Learning from financial rewards and punishments reduces the in-group bias in social approach without changing the in-group bias in impressions. Royal Society Open Science, 12, 250061. https://doi.org/10.1098/rsos.250061

2025 · peer-reviewed journal · [DOI: 10.1098/rsos.250061](https://doi.org/10.1098/rsos.250061)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning from non-social financial rewards and punishments can reduce the in-group bias in intergroup approach behaviour and in intergroup impressions, and whether such changes are predicted by prediction errors and moderated by in-group identification.

**Study focus (LLM generated):** Study 1 (social conflict study): whether learning driven by non-social financial rewards and punishments can reduce the in-group bias in intergroup approach behavior and in intergroup impressions. Participants were financially punished for approaching an in-group symbol (20% reward) and rewarded for approaching an out-group symbol (80% reward), i.e. a reinforcement schedule in conflict with the assumed in-group approach bias.

**Task description:** Participants moved a manikin representing themselves continuously toward or away from an abstract symbol on a horizontal line within 6 s, where one symbol had been introduced as an in-group (German) and the other as an out-group (Chinese) individual. Approaching one symbol was rewarded on 80% of trials and approaching the other on 20% of trials (+/- 0.05 EUR), across 3 blocks of 40 trials (120 trials, 60 per symbol); impressions of both groups were rated before and after the task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world/self; own monetary outcome (financial reward or punishment) following one's own approach-avoidance choice |
| Target (learns about) | other; the value of approaching versus avoiding an ostensible in-group versus out-group individual |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+ (positive PE learning rate), α− (negative PE learning rate), β (response parameter), V1_in-group, V1_out-group (initial distances) |
| Y, fit to | choice behavior (continuous approach-avoidance distance moved on each trial) |

## Computational level

**Players:** Single agent (participant), dyadic-by-proxy (two ostensible other individuals, one in-group and one out-group, each represented by an abstract symbol; neither ever acts or produces feedback)

**Agent constellation:** Individual

**Topic (LLM generated):** Groups, identity and social structure; Prejudice and intergroup bias; Group attributes and stereotypes

**Agent goal:**

- Evaluation: Updating the expected value of approaching versus avoiding the in-group and the out-group symbol from financial reward and punishment, starting from separate initial biases (V1 in-group, V1 out-group) and with separate learning rates for positive and negative prediction errors.
- Action / policy: Choosing on each trial how far to move the manikin toward or away from the symbol (continuous approach-avoidance distance), which the model translates from the hidden expected value with a response weight beta.

**Partner type:** none (The two abstract symbols were introduced as representing an in-group (German) and an out-group (Chinese) individual, but no other agent ever acted or produced feedback; outcomes were financial rewards and punishments set by the reward schedule. A one-shot dictator game with an ostensible group member at the end was not analyzed.)

**Setting:** online

**Stimuli:** Two abstract geometric symbols (diamond, hexagon) assigned to in-group/out-group and counterbalanced; a manikin on a horizontal line; monetary outcome captions (+0.05 EUR / -0.05 EUR) in blue or orange (color-outcome mapping counterbalanced); 7-item impression scale and 15-item in-group identification scale

### Main results and effect sizes

- Initial in-group approach bias: on the first trial, distance toward the out-group symbol was more negative than toward the in-group symbol (standardized beta_out-group = -0.50, s.e. = 0.20, t = -2.51; chi-square(1) = 6.29)
- In-group bias in pre-learning impression ratings across the three studies (main effect of social group: standardized beta_out-group = -0.42, s.e. = 0.17, t = -2.41; chi-square(1) = 5.82), moderated by in-group identification (social group x in-group identification: standardized beta_out-group = -0.84, s.e. = 0.16, t = -5.25; chi-square(1) = 27.56)
- Learning changed approach: significant positive slope for approaching the out-group symbol (standardized beta = 0.09, s.e. = 0.02, 95% CI [0.05, 0.13]) and significant negative slope for the in-group symbol (standardized beta = -0.11, s.e. = 0.018, 95% CI [-0.15, -0.08]); the two slopes differed (standardized beta_in-group - out-group = -0.202, s.e. = 0.026, z = -7.927)
- The out-group approach slope was steeper in Study 1 than in Study 2 (standardized beta = 0.08, s.e. = 0.025, z = 3.232) and than in Study 3 (standardized beta = 0.08, s.e. = 0.026, z = 2.988)
- Learning was moderated by in-group identification: trial x symbol x in-group identification (standardized beta_out-group = 0.17, s.e. = 0.04, t = 4.29; chi-square(1) = 18.43)
- Impressions did not change: social group x time interaction not significant (standardized beta_out-group, post = 0.15, s.e. = 0.21, t = 0.71; chi-square(1) = 0.50), with Bayesian evidence against the interaction (BF10 = 0.2609)
- Model 5 won by BIC (BIC = -27904, K = 5, R-squared = 0.21 +/- 0.18); learning rate for positive prediction errors exceeded that for negative prediction errors (alpha+ = 0.38 +/- 0.39 vs alpha- = 0.01 +/- 0.02; t = 6.40, df = 46.18)
- Fitted initial distance for the in-group was smaller than for the out-group (V1_in-group = 0.70 +/- 0.24 vs V1_out-group = 0.80 +/- 0.21; t = -2.22, df = 90.68); note in-group distance was sign-inverted to align with the reward dimension, so the smaller value corresponds to the stronger initial in-group approach
- Response parameter beta = 0.67 +/- 0.18

**Effect sizes:**

- Standardized (z-scaled) regression betas with standard errors as listed in main_result (e.g. beta_out-group first trial = -0.50, s.e. = 0.20; learning slopes beta_out-group = 0.09 and beta_in-group = -0.11; slope difference beta = -0.202); Bayes factor for the impression social group x time interaction BF10 = 0.2609; model goodness of fit R-squared = 0.21 +/- 0.18 for the winning model; summed BIC = -27904. The paper otherwise reports chi-square, t and z test statistics rather than standardized effect sizes; no Cohen's d is reported for any confirmatory result (d = 0.444 is cited only as the pilot effect size used for the power analysis).

### Source and target

| Role | Coded value |
|---|---|
| Source type | world/self (own action outcome delivered by an experimenter-set reward schedule; no social agent produces the feedback) [non-social] |
| Source content | outcome (financial reward +0.05 EUR or punishment -0.05 EUR contingent on the sign of the chosen distance) [non-social] |
| Target type | other (an ostensible in-group [German] or out-group [Chinese] individual, represented by an abstract diamond/hexagon symbol) [social] |
| Target content | action/policy (the participant's own approach-avoidance distance toward that individual) and the expected monetary value attached to it. The modeled quantity V is the expected value of the participant's own chosen distance for each group symbol. [joint; social target with non-social content] |

## Algorithmic level

**Winning model:** Model 5: Rescorla-Wagner on the chosen distance with valence-specific learning rates, V(t) = [V(t-1) + alpha+/- x delta(t)] x beta, delta(t) = r(t) - V(t-1); 5 free parameters (alpha+ = 0.38 +/- 0.39, alpha- = 0.01 +/- 0.02, beta = 0.67 +/- 0.18, V1_in-group = 0.70 +/- 0.24, V1_out-group = 0.80 +/- 0.21)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning (valence-asymmetric value updating of an approach-avoidance policy)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha+ (learning rate for positive prediction errors) = 0.38 +/- 0.39; alpha- (learning rate for negative prediction errors) = 0.01 +/- 0.02; beta (response parameter weighting the hidden expected value into the observed distance) = 0.67 +/- 0.18; V1_in-group [S] (initial distance/bias for the in-group symbol) = 0.70 +/- 0.24; V1_out-group [S] (initial distance/bias for the out-group symbol) = 0.80 +/- 0.21. All values mean +/- s.d. Non-winning models additionally used alpha_in-group [S], alpha_out-group [S], beta_in-group [S], beta_out-group [S], and alpha+/-, in-group [S] and alpha+/-, out-group [S] (Model 6).

**Update rule (LLM generated):**

$$
V(t) = [V(t - 1) + \alpha + \times  \delta (t)] \times  \beta  if \delta (t) \geq  0
$$

**Social term (LLM generated):**

```text
No social parameter in the update itself; the two free initial values V1_in-group and V1_out-group (starting points of V for the in-group and out-group symbols) carry the group information in all six models (Methods, learning model 1); V is the participant's chosen distance to the in-group or out-group symbol, inverted for in-group trials to match the reward orientation
```

**Social parameter(s):** V1_in-group and V1_out-group [S]: two free initial expected values, one per social group symbol, capturing the pre-learning in-group approach bias. These were the only parameters retained in the winning model that are indexed by social group; the group-indexed learning rates (alpha_in-group, alpha_out-group in Model 4; the four valence x group rates in Model 6) and group-indexed response parameters (Model 3) all lost the model comparison, so the winning account has group-specific starting points but a group-general learning rate.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (baseline: single learning rate, two initial distances) | Rescorla-Wagner | 3 | BIC = -27552; R-squared = 0.11 |
| Model 2 (Model 1 + single response parameter beta) | Rescorla-Wagner | 4 | BIC = -27415; R-squared = 0.12 |
| Model 3 (Model 2 with group-specific response parameters beta_in-group, beta_out-group) | Rescorla-Wagner | 5 | BIC = -27230; R-squared = 0.13 |
| Model 4 (Model 2 with group-specific learning rates alpha_in-group, alpha_out-group) | Rescorla-Wagner | 5 | BIC = -27276; R-squared = 0.13 |
| Model 5 (Model 2 with valence-specific learning rates alpha+, alpha-) [WINNER] | Rescorla-Wagner | 5 | BIC = -27904; R-squared = 0.21 |
| Model 6 (Model 2 with four learning rates: valence x group) | Rescorla-Wagner | 7 | BIC = -27703; R-squared = 0.24 |

**Comparison metric:** BIC, computed as BIC = n x ln(SSE/n) + k x ln(n) and summed across participants; goodness of fit additionally reported as per-participant R-squared over distance

**Fitting method:** individual-level-fit; parameters estimated separately for each participant by minimizing the sum of squared errors between observed and predicted distance, using the bound-constrained Broyden-Fletcher-Goldfarb-Shanno (L-BFGS-B) algorithm with randomly selected start values between 0 and 1 to avoid local minima (implemented in R 4.3.1)

**Fitted data:** choice behavior (continuous approach-avoidance distance moved on each trial)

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

- N/A (no neuroimaging
- behavioural online study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, PsychoPy/Pavlovia via Clickworker)

**Population:** healthy adults, general online population (German nationality) (18-35 years (mean 29.8, s.d. 4.3))

**Sample size:** N=47 analyzed (26 female, 55.32%; mean age 29.8 +/- 4.3 years); 60 recruited, with participants excluded for more than 5% invalid trials in any block per symbol. All German nationality, aged 18-35, recruited online via Clickworker. Total across the three studies N=144.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- Our results were established using nationality (German versus Chinese), which is one of many possible social group manipulations ... Nevertheless, future studies may test if these results generalize to other intergroup settings
- we acknowledge that our experimental set-up is artificial and the results should be replicated in other ecologically valid contexts
- Moreover, participants might be less motivated during online data collection
- Future studies should test the stability of these learning effects without incentives and in different contexts
- We tried to include random slopes for all within-subjects variables in the models. However, most of the models did not converge
- Since each participant performed the dictator game only once, either with an in-group or an out-group individual, the resulting data were unbalanced across participants and, therefore, not analysed
- Note that we pre-registered a fourth study, which is not reported here because there were systematic irregularities in the practice trials that may have affected the outcomes

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_mb_mf: coded MF because the Rescorla-Wagner update has no transition/state model, but the paper never uses the model-based/model-free vocabulary (MEDIUM). wc_rule4: scored Yes although fitting minimized sum of squared error rather than an explicit likelihood; this is equivalent to MLE only under a Gaussian noise assumption the authors never state (MEDIUM). wc_rule8: scored Yes on the basis of figure 6, which overlays trial-wise model predictions on the averaged raw data together with per-participant R-squared; there is no simulation-based posterior predictive check, so a stricter reading would give Partial (MEDIUM). learning_mode_description target content: the modeled quantity V is the expected value of the participant's own chosen distance, so whether the target is best coded as the other's value or as the participant's own policy toward the other is a coding judgment (MEDIUM). eligibility_flag left empty for this study, but see concerns: the learning source is entirely non-social, which some coders would treat as a borderline case (MEDIUM). social_param: V1_in-group and V1_out-group are marked [S] because they are indexed by social group, but they are starting values rather than learning parameters (HIGH that they are the only group-indexed parameters in the winning model; MEDIUM that they should be called the 'social parameter'). Journal issue number not stated in the PDF, so the citation gives volume and article number only (HIGH that volume 12, article 250061 is correct).

---

Study ID `83ee1d52240b7ace8_s1` · [Open this study on the review website](../index.html#paper/bischofberger2025a)
