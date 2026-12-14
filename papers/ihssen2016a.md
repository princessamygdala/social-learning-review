# Ihssen et al. (2016), Study 1 of 2

**Observing others stay or switch - How social prediction errors are integrated into reward reversal learning**

Ihssen, N., Mussweiler, T., & Linden, D. E. J. (2016). Observing others stay or switch - How social prediction errors are integrated into reward reversal learning. Cognition, 153, 19-32. https://doi.org/10.1016/j.cognition.2016.04.012

2016 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2016.04.012](https://doi.org/10.1016/j.cognition.2016.04.012)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](ihssen2016b.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how humans use another player's observed choices to overcome uncertainty during probabilistic reward reversal learning, and how this social influence depends on the type of observed choice (conservative stay vs impulsive switch) and on the similarity of the observed agent.

**Study focus (LLM generated):** Social influence on probabilistic reward reversal learning: whether and how observers integrate another agent's observed choices (staying versus switching after an unexpected punishment) into their own reversal learning, formalized as a signed 'social prediction error' (delta_s) added to a standard reward prediction error (delta_r), and whether the weighting of that social signal is biased toward expectation-conforming ('conservative') choices and boosted by incidental interpersonal similarity (shared birthday).

**Task description:** Participants completed a two-alternative probabilistic reversal learning task in which they chose between a blue and a green square for +1p or -1p, with contingencies reversing after 7-15 trials and 1-3 probabilistic errors (punished correct choices) interspersed between reversals. In a separate social block they first saw, on every trial, the choice supposedly made by an anonymous previous participant (marked by a white frame) who behaved conservatively (stayed after punishment) in some reversal episodes and impulsively (switched) in others, and who was described as sharing (similar-other group) or not sharing (dissimilar-other group) the participant's day and month of birth.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (fictitious player); observed stay/switch choices, plus own monetary reward/punishment outcomes |
| Target (learns about) | world; which of two colors is currently rewarded (reversing stimulus-reward contingency) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_r (reward learning rate), alpha_s-conservative (social learning rate for expectation-conforming observed choices), alpha_s-impulsive (social learning rate for expectation-violating observed choices), β (softmax temperature) |
| Y, fit to | choice behavior (trial-by-trial binary color choices in the social block) |

## Computational level

**Players:** Single agent (participant), dyadic and observational (one fictitious 'other player' whose pre-recorded choices are displayed before each of the participant's own choices; no interaction, no communication, no reciprocal influence). The other player's behavior was fully scripted by the experimenters.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Uncertainty and change; Observational learning; Copy strategies; Individual versus social learning trade-off; Social cue integration; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of two colors is currently rewarded (Q-values for blue and green) from one's own reward and punishment feedback and from the other player's observed stay or switch choice, integrated as a social prediction error with separate learning rates for conservative and impulsive observed choices.
- Action / policy: Choosing blue or green on each trial after seeing the other player's choice, in particular deciding whether to stay or switch after an unexpected punishment.

**Partner type:** artificial (A fictitious previous participant whose stay/switch choices were fully scripted (conservative in some reversal episodes, impulsive in others); participants were told the choices were recorded from a real person exposed to the same learning sequence, with gender-matched demographic details and a birthday manipulated to match or not match their own.)

**Setting:** lab

**Stimuli:** Two colored squares (blue, green) on a black background; white frame(s) as response cue and as the marker of the other player's choice; white 'smiley' (correct) / red 'frowny' (incorrect) feedback plus a running cumulative earnings total in pounds; a pre-block information screen giving the other player's gender (always matched), date of data collection and date of birth (birthday matched or not matched to the participant's).

### Main results and effect sizes

- Accuracy in the first trial after the first probabilistic error was higher in the conservative than the private condition (d = 0.35); trend-level in trial +2 (d = 0.28)
- For later (2nd/3rd) probabilistic errors, accuracy was higher in the conservative than the private condition in trial +2 (d = 0.42) but not trial +1 (test statistic t(31) = 0.62 only)
- After reversals, observing the conservative (perseverating) player reduced accuracy relative to private in trial +1 (d = 0.34) and trial +2 (d = 0.40)
- The impulsive player had no detectable effect on accuracy after probabilistic errors or after reversals (all t < 1.0; no effect sizes reported)
- All four integrative models (reward + social prediction error) fitted better than standard Q-learning ('social ignorer') and than the imitative ('blind follower') models (all t > 2.96; no effect sizes reported)
- Best fit was the delayed integration model with different social learning rates (AIC = 203.84, SD 56.38) versus standard Q-learning (AIC = 211.96, SD 54.89); ANOVA over the four integrative models gave a main effect of social learning rate (F(1,31) = 4.53) and a time-of-integration x social-learning-rate interaction (F(1,31) = 5.60); no effect sizes reported for these
- In the winning model, the social learning rate was higher for conservative than for impulsive social prediction errors (alpha_s conservative M = 0.22, 95% CI [0.17, 0.27]; alpha_s impulsive M = 0.05, 95% CI [0.02, 0.07]; d = 1.22)
- Participants observing a similar (shared-birthday) other had a higher conservative alpha_s than those observing a dissimilar other (d = 0.72); no similarity effect on impulsive alpha_s (t(31) = 0.12), on alpha_r (similar M = 0.47, SD 0.07; dissimilar M = 0.47, SD 0.06) or on beta (both M = 0.19); group x type-of-alpha_s interaction was marginal (F(1,30) = 4.04) with a main effect of type of alpha_s (F(1,30) = 54.16)

**Effect sizes:**

- Cohen's d for paired/independent comparisons: post-ProbErr conservative vs private +1 d = 0.35, +2 d = 0.28 (trend); later ProbErr +2 d = 0.42; post-reversal conservative vs private +1 d = 0.34, +2 d = 0.40; conservative vs impulsive alpha_s d = 1.22; similar vs dissimilar conservative alpha_s d = 0.72. ANOVA F values reported without eta-squared (F(1,31) = 4.53; F(1,31) = 5.60; F(1,30) = 54.16; F(1,30) = 4.04). Model-fit comparisons report only t values and AIC differences, no effect sizes. No effect sizes reported for the null impulsive-condition effects.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an anonymous, fictitious previous participant whose choices are displayed before the participant responds) [social] |
| Source content | action/policy (the other player's observed choice, coded as a stay [conservative] or a switch [impulsive] after punishment) [social] |
| Target type | world (the current stimulus-reward contingency of the two colors) [non-social] |
| Target content | stimulus (which color is currently rewarded, represented as Q-values for blue and green) [non-social] |

## Algorithmic level

**Winning model:** Delayed integrative social Q-learning with separate social learning rates (alpha_r, alpha_s-conservative, alpha_s-impulsive, beta; 4 free parameters). Q(t+1) = Q(t) + alpha_r * delta_r(t) then + alpha_s * delta_s(t), where delta_r = reward(t) - Q(t) and delta_s = observed choice(t) - Q(t), with the sign of delta_s set by the participant's currently dominant Q-value; Q_green = 1 - Q_blue; softmax with temperature beta converts Q to choice probability. In the delayed variant delta_s is applied only after the outcome has updated Q, so it does not influence the current trial's action probability. Fitted means: alpha_r = 0.47 (SD 0.06), alpha_s conservative = 0.22 (SD 0.14), alpha_s impulsive = 0.05 (SD 0.06), AIC = 203.84 (SD 56.38); beta mean approximately 0.19-0.20 (reported for the similarity subgroups and used as the fixed simulation value, not tabulated for the full sample).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner-form delta-rule value updating) with softmax action selection, extended with an additional social delta term

**Class:** prediction error learning (integration of a reward prediction error and a signed social/action prediction error into a common action value)

**MB / MF / Bayesian:** MF (model-free Q-learning; the social term is an additional model-free delta rule, not a model of the other agent)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_r = reward learning rate, M = 0.47 (SD 0.06); alpha_s-conservative [S] = social learning rate for positive (expectation-conforming) social prediction errors, M = 0.22 (SD 0.14), 95% CI [0.17, 0.27]; alpha_s-impulsive [S] = social learning rate for negative (expectation-violating) social prediction errors, M = 0.05 (SD 0.06), 95% CI [0.02, 0.07]; beta = softmax inverse temperature, M = 0.19 in both similarity subgroups (SD 0.08 similar, SD 0.06 dissimilar); grand-mean beta for the winning model not tabulated. Free parameters were searched over 0 to 1 in increments of 0.05.

**Update rule (LLM generated):**

```text
δ^r = reward(t) − Q(t); Q(t + 1) = Q(t) + α^r * δ^r(t) (Section 3.1.4.2, p. 22); Q_green = 1 − Q_blue; softmax with temperature β (p. 23)
```

**Social term (LLM generated):**

```text
δ^s = observed choice(t) − Q(t): if Q_blue was higher at the start of trial t, observing the other choosing blue resulted in δ^s(t) = 1 − Q_blue(t), whereas a green choice by the other was modeled as δ^s(t) = 0 − Q_blue(t); vice versa when Q_green(t) was higher than Q_blue(t). 'Social prediction errors were additionally weighted by the social learning rate α^s' (Section 3.1.4.2, p. 23, read from rendered PDF page); the Q(t+1) = Q(t) + α^s * δ^s line itself is written only in Fig. 2 (schematic)
```

**Social parameter(s):** alpha_s [S], the social learning rate weighting the social prediction error delta_s = observed choice(t) - Q(t), split into alpha_s-conservative (weighting observed choices that conform to the participant's dominant choice propensity) and alpha_s-impulsive (weighting observed choices that contradict it). The conservative/impulsive asymmetry in alpha_s is the paper's operationalization of a social confirmation bias, and alpha_s-conservative is the parameter modulated by incidental similarity.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard Q-learning ('Social Ignorer') | Q-learning | 2 | AIC = 211.96 (SD 54.89); alpha_r = 0.45 (SD 0.08) |
| Imitative ('Blind Follower') - same alpha_s | Q-learning driven only by social prediction error | 2 | AIC = 373.19 (SD 39.30); alpha_s = 0.8 (SD 0.11) |
| Imitative ('Blind Follower') - different alpha_s | Q-learning driven only by social prediction error | 3 | AIC = 370.60 (SD 40.22); alpha_s cons = 0.93 (SD 0.25), alpha_s imp = 0.66 (SD 0.18) |
| Instantaneous integration - same alpha_s | Q-learning with social + reward prediction errors | 3 | AIC = 205.40 (SD 54.55); alpha_r = 0.46 (SD 0.08), alpha_s = 0.06 (SD 0.07) |
| Instantaneous integration - different alpha_s | Q-learning with social + reward prediction errors | 4 | AIC = 205.54 (SD 54.53); alpha_r = 0.46 (SD 0.07), alpha_s cons = 0.09 (SD 0.12), alpha_s imp = 0.06 (SD 0.07) |
| Delayed integration - same alpha_s | Q-learning with social + reward prediction errors | 3 | AIC = 205.87 (SD 55.43); alpha_r = 0.53 (SD 0.12), alpha_s = 0.11 (SD 0.10) |
| Delayed integration - different alpha_s (WINNER) | Q-learning with social + reward prediction errors | 4 | AIC = 203.84 (SD 56.38); alpha_r = 0.47 (SD 0.06), alpha_s cons = 0.22 (SD 0.14), alpha_s imp = 0.05 (SD 0.06) |

**Comparison metric:** AIC computed from log likelihood estimates (AIC = -2*LLE + 2*k), compared across models with paired t-tests and a repeated-measures ANOVA over the four integrative models

**Fitting method:** individual-level-fit (per-participant grid search maximizing the log likelihood of the observed choices; free parameters iterated between 0 and 1 in 0.05 increments; the highest LLE per participant and model was retained)

**Fitted data:** choice behavior (trial-by-trial binary color choices in the social block)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this study)

**Key regions:** N/A (no neuroimaging in this study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural

**Population:** healthy adults (university students and staff, Cardiff University) (mean 20.82 years (SD 4.67); exact range not reported)

**Sample size:** N = 32 analyzed (34 recruited, 2 excluded for wrong response keys or non-compliance); 27 female, 5 male; mean age 20.82 years (SD 4.67); 15 assigned to the similar-other group and 17 to the dissimilar-other group; Cardiff University members

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Our tasks were not designed to allow a quantification of the utility of following social information in general as we deliberately presented sub-optimal choice behavior"
- "in our simulations the observed agent did not 'learn' from the reward outcomes in a technical sense
- instead choice behavior (and thus accuracy) was predetermined ... General inferences about the adaptivity of social learning thus cannot be drawn"
- "It is possible, though, that following conservative choices evoked a subjective reduction of uncertainty (not measured in the present studies)"
- "In our study, we did not vary outcomes for real and observed players independently, making the 'observational outcome prediction error' ... temporally overlap with the (experiential) reward prediction error"
- "We used comparatively simple Q-learning algorithms to model our data. While more sophisticated approaches like Hidden Markov models may alter overall goodness-of-fit results ... we do not expect that they would change the pattern of results"
- "A promising perspective for future studies would also be to use dynamic rather than fixed weighting factors to model socially mediated decision-making"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3 (MEDIUM): the paper does run extensive model simulations (10,000 random sequences, Section 6), but they are reported after the empirical studies as an adaptivity analysis rather than as a pre-fitting sanity check, so scored Partial rather than Yes. model_mb_mf (MEDIUM): the paper never labels the models model-based or model-free; MF is inferred from the pure delta-rule Q-learning form with no transition or agent model. model_params beta (MEDIUM): the grand-mean beta for the winning model is not tabulated; the value of about 0.19-0.20 is taken from the similarity-subgroup means and from the statement that beta was fixed at 0.2 in simulations 'corresponding to its average estimated value in data of Study 1'. learning_mode_description target coding (MEDIUM): the target is coded non-social because what is learned is a stimulus-reward contingency, not any property of the other player; a coder who treats the social source as making the whole episode social would disagree. wc_rule9 (HIGH): the winning model's parameters are analyzed directly (conservative vs impulsive alpha_s, similarity group comparison).

---

Study ID `557487d6ef0acd578_s1` · [Open this study on the review website](../index.html#paper/ihssen2016a)
