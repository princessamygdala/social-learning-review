# Trudel et al. (2023)

**Neural activity tracking identity and confidence in social information**

Trudel, N., Lockwood, P. L., Rushworth, M. F. S., & Wittmann, M. K. (2023). Neural activity tracking identity and confidence in social information. eLife, 12, e71315. https://doi.org/10.7554/eLife.71315

2023 · peer-reviewed journal · [DOI: 10.7554/eLife.71315](https://doi.org/10.7554/eLife.71315)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 12

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how behavioral and neural computations differ when learning about the reliability of social information sources (advisors) compared with statistically matched non-social sources, using trial-wise confidence judgements as the window into learning.

**Study focus (LLM generated):** Learning about the reliability (predictive accuracy) of social information sources, and the confidence held in those sources, compared with a statistically identical non-social condition. The paper asks at which of Marr's levels social and non-social learning diverge: whether the same algorithm is used, and whether it is recruited differently, when the information source is framed as another person (an advisor) rather than an inanimate object (a fruit tree).

**Task description:** On each trial participants chose between two predictors and then set the width of a symmetrical confidence interval around that predictor's estimate of a hidden target's position on the circumference of a circle, earning more points for a narrower interval that still contained the target and nothing if the target fell outside it; they then saw the angular error between the prediction and the true target. In the social version the predictors were faces framed as previous players giving advice, and in the statistically identical non-social version they were fruit trees whose fruit fell nearer or further away, with each participant completing both versions on separate days in counterbalanced order.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social condition: other — the advisor's target prediction and the resulting angular error observed at outcome. Non-social condition: world — the tree's target prediction and the resulting angular error. The two are matched exactly in their statistics. |
| Target (learns about) | Social condition: other — the advisor's latent predictive accuracy/reliability (the sigma of their error distribution), and the participant's own uncertainty in that estimate. Non-social condition: world — the equivalent reliability of the non-social predictor. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none free (fixed: uniform prior p(σ-hat) = U(1,140); likelihood N(x \| 0, σ-hat); derived trial-wise accuracy and uncertainty) |
| Y, fit to | Model-derived latent variables were used to predict (a) trial-wise confidence reports, i.e. the continuous confidence interval size participants set on each trial (the paper's principal behavioral measure), and (b) neural activity, i.e. BOLD signal via parametric regressors in ROI and whole-brain GLMs and via RSA. Binary predictor choices were the focus of the earlier paper on the same dataset (Trudel et al., 2021), not of this one. |

## Computational level

**Players:** Single agent (participant), multi-target (24 predictors per session: 4 new predictors per block across 6 blocks, two better and two worse in each block). No live co-players; social advisors were static face images framed as previous participants, and their predictions were computer-generated.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Source credibility and expertise; Advice taking; Confidence and information weighting

**Agent goal:**

- Prediction: Predicting how far the target will fall from the selected predictor's estimate, expressed by setting the width of a symmetrical confidence interval around that estimate on every trial.
- Inference: Inferring each advisor's or non-social predictor's latent accuracy (the sigma of its angular error) and the uncertainty of that belief from observed angular errors, via Bayesian belief updating.
- Evaluation: Evaluating confidence in the selected predictor's performance on each trial (interval setting), with fewer changes of mind across and within trials for social advisors.
- Action / policy: Choosing between two predictors in the decision phase of each trial (advisor selection), reported previously in Trudel et al. 2021.

**Partner type:** artificial (Advisors were static face images framed as previous players who had learned the target distribution; their predictions were generated by the experiment with matched angular-error statistics to the non-social fruit-tree predictors.)

**Setting:** lab

**Stimuli:** Face photographs drawn from a database (social advisors) versus fruit/tree images (non-social predictors), randomized across participants; a black dot on a circle's circumference for the predicted target location and a yellow dot for the true target (a flower in the social framing, a fruit in the non-social framing); an adjustable symmetrical confidence interval changed in 20 steps per side by button presses; points converted to a monetary bonus.

### Main results and effect sizes

- Interval settings tracked the predictor's true angular error more closely for social advisors than for non-social predictors (paired t-test social vs non-social, t(23) = -2.57, 95% CI = [-0.36, -0.4] as printed in the paper; note the CI as printed appears to contain a typographical error since the bounds are not ordered).
- No difference between conditions in mean reward obtained, so the interval-setting difference is not a general performance difference (paired t-test, t(23) = 0.8, 95% CI = [-0.007, 0.016]).
- Confidence judgments changed less across trials for social advisors (paired t-test, t(23) = -2.7, 95% CI = [-0.3, -0.04]) and there were fewer within-trial changes of mind before committing (paired t-test, t(23) = -2.4, 95% CI = [-6.3, -0.45]).
- Model-derived belief in a predictor's accuracy increased confidence (narrowed the interval) in both conditions (one-sample t-tests: non-social t(23) = 3.2, 95% CI = [0.09, 0.41]; social t(23) = 4, 95% CI = [0.15, 0.46]; social vs non-social t(23) = 0.6, 95% CI = [-0.13, 0.24]).
- Model-derived subjective uncertainty widened intervals for non-social predictors only (one-sample t-tests: non-social t(23) = -3.9, 95% CI = [-0.35, -0.1]; social t(23) = 0.6, 95% CI = [-0.1, 0.19]; social vs non-social t(23) = 3.5, 95% CI = [0.11, 0.42]); replicated with a mixed-effects model (Figure 2-figure supplement 1, not inspected).
- A trial-wise learning index (change in interval divided by unsigned prediction error) declined more steeply for social predictors after the first update (repeated-measures ANOVA condition x time point interaction, F(1,23) = 5.8; paired t-test for remaining updates, t(23) = 2.7, 95% CI = [-0.95, -0.13]).
- Exploratory Bayesian simulations: adding a delta-weighted uniform distribution to each belief update produced an increasingly negative 'predictor uncertainty' effect on simulated interval setting, greater across-trial changes in confidence and a higher learning index, i.e. increasing update noise reproduced the non-social behavioral signature in both conditions (no test statistic reported for the noise sweep).
- ROI fMRI: activity covaried with the combined current-plus-past confidence judgment more strongly for social than non-social advisors in dmPFC (paired t-test, t(23) = -2.5, 95% CI = [3, 31]) and in pTPJ (t(23) = -2.3, 95% CI = [1, 22.5]).
- In the social condition both regions scaled more strongly with the past than the current judgment (one-sample t-tests: dmPFC t(23) = 3.04, 95% CI = [7.6, 39.8]; pTPJ t(23) = 2.25, 95% CI = [1.1, 26.6]); no such difference in the non-social condition.
- RSA: multivariate patterns in dmPFC and pTPJ encoded the identity of social cues more strongly than non-social cues (2 condition x 2 area repeated-measures ANOVA, main effect of condition F(1,21) = 5); an exploratory whole-brain searchlight found no other cluster-corrected effects.
- Mean confidence level did not differ between conditions (paired t-test, t(23) = -1.7, 95% CI = [-0.66, 0.07]), so the ROI effects are not attributable to a mean confidence difference.

**Effect sizes:**

- No standardized effect sizes are reported anywhere in the main text of this article. The paper reports only test statistics (t values with df = 23, F values) and 95% confidence intervals in raw units; no Cohen's d, r, eta-squared, standardized beta, R-squared, Bayes factor or odds ratio is given for any result. The 95% CIs are listed inline in main_result. Note: the CI printed for the first behavioral result (t(23) = -2.57, 95% CI = [-0.36 -0.4]) has unordered bounds and appears to contain a typographical error in the published article.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an advisor, depicted by a face, framed as a previous player of the task). Matched non-social condition: Source type (non-social): world (a fruit tree). [social, in the social condition] |
| Source content | outcome — the angular error, i.e. the observed distance between the advisor's predicted target location (black dot) and the true target location (yellow dot). The advisor's prediction itself is also observed, so the content is outcome plus action/policy, with outcome carrying the learning signal. Matched non-social condition: Source content (non-social): outcome (angular error between tree position and where the fruit fell). [social] |
| Target type | other (the same advisor). Matched non-social condition: Target type (non-social): world (the same tree). [social] |
| Target content | state — a latent, stable trait-like property of the advisor, namely the standard deviation (sigma) of that advisor's error distribution, i.e. how competent/accurate a predictor they are. Participants report a point-estimate of this belief ('accuracy') and their uncertainty in it via the width of a confidence interval. Matched non-social condition: Target content (non-social): state (world state; the tree's dispersal sigma). [social] |

## Algorithmic level

**Winning model:** Bayesian belief updating over a predictor's reliability: discretized inference over sigma-hat with a uniform prior p(sigma-hat) = U(1,140), a zero-mean normal likelihood p(x | sigma-hat) = N(x | mu = 0, sigma-hat) on the observed angular error x, and a normalized posterior carried forward as the prior at the next encounter of the same predictor. Two trial-wise quantities are read off the posterior: accuracy = -max[p(sigma-hat)] (the sign-reversed mode) and uncertainty = sigma-hat_97.5% - sigma-hat_2.5% (the 95% range). The model has no free parameters fitted to behavior; these quantities were entered as regressors into behavioral and fMRI GLMs. An exploratory 'noisy' variant adds a weighted uniform distribution to each posterior, p'(sigma-hat | x) = p(sigma-hat | x) + (U(1,140) * delta), with delta swept across [0,1] rather than estimated (delta = 0 recovers the original model). The same model was applied identically to the social and non-social conditions.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (discretized/grid Bayesian inference over the standard deviation of a normal error distribution, with sequential prior-to-posterior carryover); exploratory extension adds a uniform-distribution mixture to each posterior to control update speed.

**Class:** Belief updating about a latent reliability parameter, with explicit representation of estimate uncertainty; used as an ideal-observer front end whose latent variables predict trial-wise confidence reports and BOLD signal. A separate model-free trial-wise learning index (analogous to a reinforcement-learning learning rate) was computed descriptively from the behavioral data.

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- The model has no free parameters fitted to participants' behavior, so no mean fitted values are reported anywhere in the article. Fixed model components: prior p(sigma-hat) = U(1,140), uniform over the discretized sigma space; likelihood p(x | sigma-hat) = N(x | mu = 0, sigma-hat) on the observed angular error. Derived trial-wise latent variables: 'accuracy' = -max[p(sigma-hat)], the sign-reversed mode of the posterior; 'uncertainty' = sigma-hat_high - sigma-hat_low, the difference between the 97.5% and 2.5% cumulative points of the prior distribution. Exploratory extension parameter: delta [S-relevant only by comparison, not a social parameter], the weight on the added uniform distribution, swept over [0,1] and not estimated from data. Task-side generative parameters (not participant parameters): predictor estimates were drawn from Gaussians centered on the true target with standard deviation 50 (better predictors) or 70 (worse predictors); interval precision was 20 steps per side; payoff = 1 - interval size if the target was included, otherwise 0. Behavioral GLM regressors predicting interval setting: predictor accuracy, predictor uncertainty, payoff at t-1 for the same predictor, confidence judgments at t-1, t-2 and t-3 for the same predictor, and the initial starting position of the confidence interval (confound). No fitted regression coefficients are given numerically in the main text.

**Update rule (LLM generated):**

$$
p(\sigma ) = U(1,140)
$$

**Social parameter(s):** None. There is no social parameter in the model: the identical Bayesian model with identical fixed components was applied to the social and the non-social condition, and the paper states explicitly that 'the same algorithm was able to explain social and non-social learning (a qualitatively similar computational model could explain both)' and that what differed was 'the extent to which the algorithm was recruited.' The social/non-social difference is therefore captured not by a parameter but by (a) the between-condition difference in the behavioral GLM weight of the model-derived 'predictor uncertainty' regressor on interval setting, which was significant for non-social but not social predictors, and (b) the exploratory finding that increasing the update-noise weight delta reproduces the non-social behavioral signature. This is a substantive point for the review: this study is a case where a social effect is located at the level of algorithmic recruitment rather than in a dedicated social parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian belief updating model (original; noise weight delta = 0) | Bayesian belief updating (grid inference over sigma-hat; uniform prior, normal likelihood) | 0 | No formal model comparison. Used to generate trial-wise 'accuracy' and 'uncertainty' regressors, whose behavioral GLM weights were compared between conditions by t-test. |
| Noisy Bayesian model (uniform distribution added to each posterior; delta in (0,1]) | Bayesian belief updating with an additive uniform-distribution mixture | 1 | No formal model comparison. delta was swept across a continuum rather than fitted; validated qualitatively by simulate-and-compare against observed behavioral signatures (Figure 3d, Figure 3-figure supplement 1). |
| Trial-wise learning index (model-free descriptive measure): \|CI(t) - CI(t+1)\| / \|CI(t) - AE(t)\| | Descriptive index analogous to a reinforcement-learning learning rate; not a fitted model | 0 | None; compared between conditions by repeated-measures ANOVA and t-test. |

**Comparison metric:** None reported. No BIC, AIC, LOOIC, Bayesian model selection exceedance probability, cross-validation accuracy or likelihood ratio test appears anywhere in the article. The original and noisy Bayesian models were contrasted only qualitatively: interval settings were simulated across a continuum of noise weights and checked for whether they reproduced the behavioral patterns observed in the non-social condition (Figure 3d, Figure 3-figure supplement 1). Flagged in cannot_find.

**Fitting method:** params-calculated-independently. The Bayesian model has no free parameters fitted to behavior: trial-wise belief estimates were computed directly from the sequence of angular errors each participant actually observed for each predictor, then submitted as regressors to a behavioral GLM and to the fMRI GLM. The noise weight delta of the exploratory extension was swept across [0,1] rather than estimated. Simulate-and-compare was used for the noisy variant.

**Fitted data:** Model-derived latent variables were used to predict (a) trial-wise confidence reports, i.e. the continuous confidence interval size participants set on each trial (the paper's principal behavioral measure), and (b) neural activity, i.e. BOLD signal via parametric regressors in ROI and whole-brain GLMs and via RSA. Binary predictor choices were the focus of the earlier paper on the same dataset (Trudel et al., 2021), not of this one.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) plus RSA. A single univariate GLM modeled all three trial phases (decision, confidence, feedback) as constants with normalized stick-function parametric regressors: chosen-minus-unchosen uncertainty and chosen-minus-unchosen accuracy at the decision phase; current confidence judgment, past confidence judgment and number of button responses (confound) at the confidence phase; payoff at feedback; plus a regressor time-locked to all button responses. Second-level analyses used FLAME1, FWE cluster corrected at p < 0.05 with a cluster-defining threshold of z > 2.3. A separate first-level model with three-trial bundles per predictor supported a representational similarity analysis (Euclidean distance between z-maps, Exemplar Discriminability Index) in the same ROIs, and an exploratory whole-brain searchlight.

**Analysis type:** both

**Contrasts:**

- Confidence phase, current + past confidence judgment (interval setting sign-reversed so higher = more confident), social vs non-social, a priori ROIs: dmPFC (t(23) = -2.5, 95% CI = [3, 31])
- pTPJ (t(23) = -2.3, 95% CI = [1, 22.5]).
- Confidence phase, past vs current confidence judgment within the social condition: dmPFC (t(23) = 3.04, 95% CI = [7.6, 39.8])
- pTPJ (t(23) = 2.25, 95% CI = [1.1, 26.6]). No equivalent difference in the non-social condition (Figure 4-figure supplement 2).
- Exploratory whole-brain, social condition, past judgment (negative polarity, FWE cluster corrected z > 2.3, p < 0.05): dmPFC, right pTPJ, left inferior parietal gyrus, precuneus, DLPFC, left STS.
- Exploratory whole-brain, social condition, current judgment (positive polarity): right striatum, ACC gyrus, right insula.
- Exploratory whole-brain, non-social condition, current judgment (positive polarity): ACC sulcus, right insula, bilateral OFC.
- RSA, Exemplar Discriminability Index, social vs non-social identity encoding across dmPFC and pTPJ: 2 (condition) x 2 (area) repeated-measures ANOVA, main effect of condition F(1,21) = 5. Whole-brain searchlight: no other cluster-corrected effects.
- Control analyses reported to rule out low-level visual stimulus differences (Figure 4-figure supplement 4
- not inspected).

**Key regions:** Dorsomedial prefrontal cortex and posterior temporoparietal junction track trial-wise confidence in social advisors more strongly than in matched non-social predictors, weight past over current judgments in the social condition only, and encode advisor identity in their multivariate activity patterns. Whole-brain clusters for the social past-judgment effect also include precuneus/posterior cingulate, left inferior parietal gyrus, DLPFC, left STS and medial frontal pole; current-judgment effects in both conditions involve ACC, right insula, right striatum and OFC, and are not social-specific.

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, TPJ, PCC/precuneus, vmPFC, striatum, ACC, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC | 2 | 46 | 34 |
| right pTPJ | 48 | -64 | 42 |
| left inferior parietal gyrus | -46 | -58 | 48 |
| precuneus | -2 | -64 | 38 |
| dorsolateral prefrontal cortex | -46 | 34 | -12 |
| left STS | -64 | -26 | -6 |
| right striatum | 6 | 18 | 0 |
| ACC gyrus | 4 | 40 | 14 |
| right insula | 4 | 12 | 0 |
| ACC sulcus | 6 | 42 | 18 |
| right insula | 42 | 22 | 0 |
| OFC (bilateral; left peak listed) | -38 | 18 | -12 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Prisma, multiband EPI, 2.4 mm isotropic, TE = 20 ms; FSL; model-based univariate GLM with parametric regressors plus representational similarity analysis and a whole-brain searchlight) combined with behavioral analysis; two scanning sessions per participant on separate days.

**Population:** Healthy adults, general/community sample (no clinical group, no patient or developmental sample; recruited at the University of Oxford). (19-35 years (range as reported; mean and SD not given))

**Sample size:** N = 24 analyzed (14 female; age range 19-35). 30 took part; 6 excluded (2 fell asleep during the scan, 1 excessive head motion, 3 prematurely terminated the sessions). Each participant completed two sessions on separate days, a social and a non-social version, counterbalanced in order; each session comprised 180 trials in 6 blocks (two blocks each of 15, 30 and 45 trials) with 4 new predictors per block, plus about 30 minutes of instruction and practice outside the scanner and 1 hour of scanning. The RSA excluded 2 further participants as outliers (median absolute deviation criterion), giving N = 22 for that analysis, consistent with the reported F(1,21). The authors state that no statistical method was used to pre-determine the sample size.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The article has no dedicated limitations section, and the following are the closest author statements, reproduced from the Methods and Discussion: 'No statistical method was used to pre- determine the sample size'
- 'In further exploratory analyses, we used Bayesian simulation analyses to investigate whether a common mechanism might underlie these behavioural differences'
- 'During a series of exploratory analyses, we used Bayesian simulations to investigate how uncertainty about beliefs changed from trial to trial'
- 'An alternative explanation might be that participants experience a steeper decline of subjective uncertainty in their beliefs about the accuracy of social advice, resulting in a narrower prior distribution, during the next encounter with the same advisor'
- 'One potential explanation for the assumption of stable performance for social but not non- social predictors might be that participants attribute intentions and motivations to social agents', an interpretation the authors offer without adjudicating it against the alternatives
- 'It has been proven difficult to dissociate social as opposed to non- social cognitive functions. One reason is the lack of controlled within- subject experimental designs that have rarely been implemented in previous social neuroscience studies', framed as a limitation of the prior literature that motivates their design
- 'We used data previously reported by Trudel et al., 2021 but now with a fundamentally different aim.'

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size (HIGH confidence that none are reported; the paper gives only t/F statistics and 95% CIs, verified by reading the full Results and Methods).
- model_params and social_param (HIGH confidence: the article states the model has no fitted free parameters and applies the same model to both conditions; the absence of a social parameter is a substantive feature, not a gap in my reading).
- model_comparison_metric (HIGH confidence that no formal metric is reported; MEDIUM confidence that none appears in the uninspected figure supplements, since Figure 3-figure supplement 1 is titled 'Comparison between original and noisy Bayesian model' and could conceivably contain a quantitative comparison. Flagged for the verifier.)
- wc_rule4 (MEDIUM: scored No because no subject-level free parameter is estimated from behavior. An alternative reading is NA, since the model is a parameter-free ideal observer and there is nothing to fit. Scored No rather than NA because a model does exist. See other_notes.)
- wc_rule2 (MEDIUM: two model variants, original and noisy Bayesian, do represent competing hypotheses, but they were never formally compared, so Partial rather than Yes.)
- wc_rule8 (MEDIUM: simulate-and-compare against observed behavioral signatures is a posterior-predictive-like validation but is qualitative and was applied to the noisy variant rather than to a formally selected winning model.)
- wc_rule3 (MEDIUM: simulations are clearly reported, but they came after rather than before the main analyses and are labeled exploratory by the authors; scored Yes because the rule asks whether the model was simulated and it was.)
- coordinates_peak (HIGH confidence in the transcription, which comes from the actual eLife Supplementary file 1; MEDIUM confidence in the supplement's own 'Insular (right) 4 12 0' label, which is implausible at x = +4.)
- contrast labeling (MEDIUM: the main text says Figure 4c, d show the current-plus-past contrast for the social condition and are of negative polarity, while Supplementary file 1 tabulates the peaks under 'Social condition: past judgment'. I have reported the supplement's own labels.)
- limitations_reported (MEDIUM: no limitations section exists, so I have assembled the nearest author statements rather than a curated list; the wording is verbatim.)
- ecological_validity (MEDIUM: my characterization; the authors do not describe their design as low in ecological validity.)
- eligibility_flag, automated-agent note (HIGH confidence in the fact that predictor estimates were Gaussian-generated, stated in the Experimental design section).

---

Study ID `3b6baa568b6daee44_s1` · [Open this study on the review website](../index.html#paper/trudel2023a)
