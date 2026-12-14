# Ihssen et al. (2016), Study 2 of 2

**Observing others stay or switch - How social prediction errors are integrated into reward reversal learning**

Ihssen, N., Mussweiler, T., & Linden, D. E. J. (2016). Observing others stay or switch - How social prediction errors are integrated into reward reversal learning. Cognition, 153, 19-32. https://doi.org/10.1016/j.cognition.2016.04.012

2016 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2016.04.012](https://doi.org/10.1016/j.cognition.2016.04.012)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](ihssen2016a.md) · Study 2

Tags: fMRI · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the social influence of observed conservative versus impulsive choices on reversal learning replicates in a larger independent sample, and whether the relative weighting of observed impulsive choices increases with higher reversal volatility.

**Study focus (LLM generated):** Replication and extension of the social influence effect in a larger independent sample under higher reversal volatility: whether observed conservative choices still bias reversal learning when reversal episodes are shorter, and whether the weighting of observed impulsive (switch) choices increases with volatility. No similarity manipulation was included.

**Task description:** Ninety-three participants performed the same two-color reversal learning task inside an MRI scanner as part of a larger multimodal genetic imaging project, with shorter reversal episodes (7-11 trials, mean 9) and one or two probabilistic errors per episode. The task comprised one private block and two social blocks in which a scripted other player's choice was shown before each of the participant's own choices, with six conservative and six impulsive reversal episodes per social block; stimulus durations were fixed rather than self-paced, so misses were possible.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (fictitious player); observed stay/switch choices, plus own monetary reward/punishment outcomes |
| Target (learns about) | world; which of two colors is currently rewarded (reversing stimulus-reward contingency, higher volatility) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_r (reward learning rate), alpha_s (single social learning rate), β (softmax temperature) |
| Y, fit to | choice behavior (trial-by-trial binary color choices in the two social blocks) |

## Computational level

**Players:** Single agent (participant), dyadic and observational (one fictitious 'other player' whose scripted choices are displayed before each of the participant's own choices; no interaction). No similarity manipulation in this study.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Uncertainty and change; Observational learning; Individual versus social learning trade-off; Social cue integration; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which color is currently rewarded under more frequent reversals (7-11 trials per episode), with Q-values updated by one's own reward prediction error and by a social prediction error derived from the other player's observed choice relative to one's dominant recent choice.
- Action / policy: Choosing blue or green on each timed trial after seeing the other player's stay or switch choice, deciding whether to stay or switch after punishments and reversals.

**Partner type:** artificial (A fictitious other player with scripted conservative or impulsive choices displayed before each of the participant's own choices, presented as a previous participant who had received the same learning sequence.)

**Setting:** lab

**Stimuli:** Two colored squares (blue, green) on a black background; white frame as response cue and as the marker of the other player's choice; smiley/frowny feedback and cumulative earnings display. Stimulus durations randomized from 0.75 s upward rather than self-paced.

### Main results and effect sizes

- Conservative-condition accuracy benefit after probabilistic errors replicated: first probabilistic error trial +1 (d = 0.57) and +2 (d = 0.33); second probabilistic error trial +1 (d = 0.45) and +2 (d = 0.45), all relative to the private condition
- No accuracy cost from the impulsive player after probabilistic errors (all |t(92)| <= 2.02; no effect sizes reported)
- After reversals, the conservative (perseverating) player again reduced accuracy in trial +1 (d = 0.30)
- New relative to Study 1: the impulsive player improved accuracy after reversals in trial +1 (d = 0.41)
- All four integrative models fitted better than the imitative models (all t(92) > 9.11, all d > 0.95)
- Both instantaneous integration models beat standard Q-learning (AIC = 86.28): same alpha_s AIC = 84.56 (d = 0.37) and different alpha_s AIC = 85.05 (d = 0.27); the delayed integration models did not differ from standard Q-learning (same alpha_s AIC = 85.92, t(92) = 1.43; different alpha_s AIC = 86.55, t(92) = -1.01)
- Contrary to Study 1, ANOVA over the four integrative models favored the same alpha_s for conservative and impulsive social prediction errors (F(1,92) = 29.76) and favored instantaneous over delayed integration (F(1,92) = 10.07); no effect sizes reported for these ANOVAs
- The authors interpret the shift as a consequence of higher reversal volatility increasing the weight given to observed impulsive choices

**Effect sizes:**

- Cohen's d for accuracy comparisons: first probabilistic error +1 d = 0.57, +2 d = 0.33; second probabilistic error +1 d = 0.45, +2 d = 0.45; post-reversal conservative +1 d = 0.30; post-reversal impulsive +1 d = 0.41. Model-fit comparisons: integrative versus imitative all d > 0.95; instantaneous same alpha_s versus standard Q-learning d = 0.37; instantaneous different alpha_s versus standard Q-learning d = 0.27. ANOVA reported as F values without eta-squared (F(1,92) = 29.76; F(1,92) = 10.07). No effect sizes for null results.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an anonymous, fictitious previous participant whose scripted choices are displayed before the participant responds) [social] |
| Source content | action/policy (the other player's observed choice, coded as a stay [conservative] or a switch [impulsive] after punishment) [social] |
| Target type | world (the current stimulus-reward contingency of the two colors) [non-social] |
| Target content | stimulus (which color is currently rewarded) [non-social] |

## Algorithmic level

**Winning model:** Instantaneous integrative social Q-learning with a single social learning rate (alpha_r, alpha_s, beta; 3 free parameters), AIC = 84.56 versus 86.28 for standard Q-learning (d = 0.37). Q is updated by alpha_s * delta_s as soon as the other player's choice is seen, before the participant's own choice, and then by alpha_r * delta_r after the outcome; delta_s = observed choice(t) - Q(t) with the sign set by the participant's most frequent choice over the previous three trials (a change from Study 1, where it was set by the higher current Q-value); missed trials were assigned an action probability of 0.5. Fitted mean parameter values for Study 3 are NOT reported in the paper.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner-form delta-rule value updating) with softmax action selection, extended with an additional social delta term

**Class:** prediction error learning (integration of a reward prediction error and a signed social/action prediction error into a common action value)

**MB / MF / Bayesian:** MF (model-free Q-learning; the social term is an additional model-free delta rule, not a model of the other agent)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_r = reward learning rate; alpha_s [S] = social learning rate weighting the social prediction error (single rate in the winning model); beta = softmax inverse temperature. Free parameters were again searched over 0 to 1 in 0.05 increments. NO fitted parameter values are reported for Study 3 anywhere in the paper - only AICs. Flagged in cannot_find.

**Update rule (LLM generated):**

```text
δ^r = reward(t) − Q(t); Q(t + 1) = Q(t) + α^r * δ^r(t) (Section 3.1.4.2, p. 22); Q_green = 1 − Q_blue; softmax with temperature β (p. 23); Study 3 uses the same models with the sign of δ^s set by the participant's most frequent choice over the previous three trials (Section 5)
```

**Social term (LLM generated):**

```text
δ^s = observed choice(t) − Q(t), weighted by the social learning rate α^s (Section 3.1.4.2, p. 23); in the instantaneous integrative model Q-values were updated by δ^s 'after the other player's response had been observed and before one's own choice was made; in a second step the resulting Q-values were then updated by δ^r after the outcome had been received' (p. 23)
```

**Social parameter(s):** alpha_s [S], the social learning rate weighting delta_s = observed choice(t) - Q(t). In contrast to Study 1, the winning Study 3 model applies a single alpha_s to conservative and impulsive social prediction errors, which the authors read as evidence that higher reversal volatility equalizes the weighting of observed stays and switches. Fitted values are not reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard Q-learning ('Social Ignorer') | Q-learning | 2 | AIC = 86.28 |
| Imitative ('Blind Follower') - same alpha_s | Q-learning driven only by social prediction error | 2 | worse than all integrative models (t(92) > 9.11, d > 0.95); AIC value not reported for Study 3 |
| Imitative ('Blind Follower') - different alpha_s | Q-learning driven only by social prediction error | 3 | worse than all integrative models (t(92) > 9.11, d > 0.95); AIC value not reported for Study 3 |
| Instantaneous integration - same alpha_s (WINNER) | Q-learning with social + reward prediction errors | 3 | AIC = 84.56; better than standard Q-learning, t(92) = 3.57, d = 0.37 |
| Instantaneous integration - different alpha_s | Q-learning with social + reward prediction errors | 4 | AIC = 85.05; better than standard Q-learning, t(92) = 2.63, d = 0.27 |
| Delayed integration - same alpha_s | Q-learning with social + reward prediction errors | 3 | AIC = 85.92; not different from standard Q-learning, t(92) = 1.43 |
| Delayed integration - different alpha_s | Q-learning with social + reward prediction errors | 4 | AIC = 86.55; not different from standard Q-learning, t(92) = -1.01 |

**Comparison metric:** AIC computed from log likelihood estimates (AIC = -2*LLE + 2*k), compared across models with paired t-tests and a repeated-measures ANOVA over the four integrative models

**Fitting method:** individual-level-fit (per-participant grid search maximizing the log likelihood of the observed choices; free parameters iterated between 0 and 1 in 0.05 increments; missed trials assigned P = 0.5)

**Fitted data:** choice behavior (trial-by-trial binary color choices in the two social blocks)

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
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging analysis is reported. The behavioral data were acquired while participants were scanned as part of a separate multimodal genetic imaging project, but this paper reports no fMRI model, contrast or result.

**Key regions:** N/A - no neuroimaging results reported in this paper

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology, Neuroscience

**Method:** behavioural (task performed during fMRI acquisition as part of a multimodal genetic imaging project, but no imaging data, analyses or results are reported in this paper)

**Population:** healthy adults (Cardiff University volunteers recruited into a multimodal genetic imaging project) (mean 24.39 years (SD 4.54); exact range not reported)

**Sample size:** N = 93 analyzed (100 volunteers scanned in the parent project; reversal learning data from 7 were incomplete due to technical problems); 59 female, 34 male; mean age 24.39 years (SD 4.54); Cardiff University

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Our tasks were not designed to allow a quantification of the utility of following social information in general as we deliberately presented sub-optimal choice behavior"
- "in our simulations the observed agent did not 'learn' from the reward outcomes in a technical sense
- instead choice behavior (and thus accuracy) was predetermined ... General inferences about the adaptivity of social learning thus cannot be drawn"
- "In our study, we did not vary outcomes for real and observed players independently, making the 'observational outcome prediction error' ... temporally overlap with the (experiential) reward prediction error"
- "We used comparatively simple Q-learning algorithms to model our data. While more sophisticated approaches like Hidden Markov models may alter overall goodness-of-fit results (Hampton, Bossaerts, & O'Doherty, 2006), we do not expect that they would change the pattern of results as observed here"
- "A promising perspective for future studies would also be to use dynamic rather than fixed weighting factors to model socially mediated decision-making"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3 (MEDIUM): simulations of the model space were run (10,000 sequences) but reported after fitting as an adaptivity analysis, not as a pre-fitting step; scored Partial. wc_rule9 (MEDIUM): scored Partial because the winning model is discussed and its AICs are entered into an ANOVA, but no fitted parameter values are reported for Study 3 and no latent variable or parameter analysis is carried out on the winning model in this sample. method (HIGH but note): behavioural is correct for what this paper reports, even though the data were acquired during fMRI; no imaging analysis appears anywhere in the article. model_mb_mf (MEDIUM): inferred, not stated by the authors. winning_model (HIGH for identity, LOW for parameter values, which are absent).

---

Study ID `557487d6ef0acd578_s3` · [Open this study on the review website](../index.html#paper/ihssen2016b)
