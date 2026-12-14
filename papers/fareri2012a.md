# Fareri et al. (2012), Study 1 of 2

**Effects of direct social experience on trust decisions and neural reward circuitry**

Fareri, D. S., Chang, L. J., & Delgado, M. R. (2012). Effects of direct social experience on trust decisions and neural reward circuitry. Frontiers in Neuroscience, 6, 148. https://doi.org/10.3389/fnins.2012.00148

2012 · peer-reviewed journal · [DOI: 10.3389/fnins.2012.00148](https://doi.org/10.3389/fnins.2012.00148)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](fareri2012b.md)

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether social impressions formed through direct social experience in a different domain (a ball-tossing game) bias subsequent trust decisions, reinforcement learning from partner reciprocation, and striatal outcome processing in an iterated trust game.

**Study focus (LLM generated):** Trust learning / reputation learning -- whether social impressions formed through direct social experience in one domain (a ball-tossing game) generalize to bias trust decisions, belief updating about partner reciprocation, and reward-related BOLD responses in a subsequent iterated trust game (Day 1, fMRI session, experienced-impression manipulation)

**Task description:** Participants first played three short versions of a computerized ball-tossing game (Cyberball) with three fictional partners whose throwing behavior was manipulated so that they would be perceived as good (always threw to the participant), bad (never threw to the participant), or neutral (threw equally to the participant and a control character). They then played 96 trials of an iterated trust game as the investor with these same partners (plus a non-social lottery condition) while undergoing fMRI, choosing on each trial to keep \$1.00 or share it (tripled to \$3.00), with the partner then either sharing back \$1.50 or keeping the money; unbeknownst to participants all partners reciprocated at an approximately fixed 50% rate independent of their Cyberball behavior.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; partner's reciprocation vs defection outcomes in an iterated trust game (plus non-social lottery outcomes as control) |
| Target (learns about) | other; the partner's probability of reciprocating trust, i.e., their trustworthiness/reputation |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_gain, α_loss, β |
| Y, fit to | choice behavior (trial-by-trial share vs keep decisions, and play vs not-play in the lottery condition) |

## Computational level

**Players:** Single agent (participant, investor role), dyadic (one of three fictional partners/trustees per trial: good, bad, neutral), plus a non-social lottery control condition

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Trait and impression learning; Reputation; Reciprocity

**Agent goal:**

- Prediction: Predicting on each trial the probability that a given partner (good, bad, neutral) will reciprocate a \$1 investment, updated from share/keep outcomes via separate gain and loss learning rates.
- Inference: Inferring each partner's trustworthiness (rated pre and post trust game) from Cyberball inclusion/exclusion behaviour and from trust-game outcomes.
- Evaluation: Evaluating the expected value of sharing versus keeping with each partner (EV = p(reciprocate) x \$1.50 against a certain \$1) and choosing accordingly.

**Partner type:** artificial (Three fictional partners (NimStim faces) whose Cyberball throwing behaviour and trust-game reciprocation (approximately 48% reciprocation, independent of Cyberball behaviour) were pre-programmed; participants were told they were playing with partners and debriefed afterwards.)

**Setting:** lab

**Stimuli:** Face photographs of three fictional partners (NimStim database, counterbalanced across participants) with names; Cyberball ball-tossing animations; a lottery-ball photograph for the non-social condition; monetary outcomes (\$1.00 keep, \$1.50 reciprocated share, \$0.00 defection) presented as text feedback; seven-point Likert trustworthiness and likeability ratings

### Main results and effect sizes

- Trustworthiness ratings: main effect of condition, F(1.458, 24.78) = 15.72; bad rated less trustworthy than good (t(17) = 4.35) and than neutral (t(17) = 4.05); good rated marginally more trustworthy than neutral (t(17) = 2.08)
- Significant time (pre/post trust game) x condition interaction on trustworthiness ratings, F(2,34) = 6.61; driven by the good partner being rated less trustworthy after the trust game than before (t(17) = 2.44) and no longer differing from neutral (t(17) = 0.44)
- Perceived reciprocation rate: main effect of condition, F(2,34) = 7.23; bad believed to reciprocate less than neutral (t(17) = 3.69) and marginally less than good (t(17) = 1.94)
- Trust game behavior: main effect of condition on proportion of share decisions, F(3,51) = 7.06; participants shared less with the bad partner than with the good (t(17) = 3.21) and neutral (t(17) = 3.56) partners; only the bad condition differed from the lottery (t(17) = 3.87); good and neutral did not differ (t(17) = 0.42)
- Model comparison (AIC, paired t-tests): the LG (loss-gain Rescorla-Wagner) model fit better than the no-learning NL model (t(17) = -4.64), better than the no-learning initialization model NL-Init (t(17) = 3.25), and better than the combined LG-Init model (t(17) = 2.11). Mean AIC: LG 63.60 (SD 3.63), NL 69.74 (3.07), NL-Init 66.18 (5.14), LG-Init 65.65 (5.81)
- Partner-specific learning rates (mixed-effects regression, one-tailed): higher alpha_gain for the good partner than the neutral (beta = -0.18, SE = 0.10, t(17) = -1.77) and than the bad partner (beta = -0.21, SE = 0.11, t(17) = -1.95); higher alpha_loss for the bad partner than the neutral (beta = -0.10, SE = 0.06, t(17) = -1.74), with non-significant trends for bad vs good (beta = -0.08, SE = 0.06, t(17) = -1.36) and bad vs lottery (beta = -0.10, SE = 0.07, t(17) = -1.47). No differences in the beta (temperature) parameters
- fMRI, outcome phase: main effect of outcome (positive > negative) in right ventral caudate extending into subgenual ACC (t(17) = 5.42) and right putamen; main effect of condition in midbrain (neutral > good, t(17) = 6.02; neutral > bad, t(17) = 3.26; bad > good, t(17) = 2.28) and in right middle frontal gyrus (bad > good, t(17) = 3.23; bad > neutral, t(17) = 2.67; good vs neutral, t(17) = 0.30). No outcome x condition interaction
- Model-based fMRI: trial-by-trial prediction error values from the LG model correlated with BOLD in right ventral striatum/sgACC, left ventral putamen and ventral ACC (BA32); an analysis restricted to the three social conditions reproduced striatal PE effects (caudate, putamen). No effect of condition on extracted PE parameter estimates in these clusters
- Whole-brain moderation of PE-related BOLD by individual learning rates: alpha_loss correlated positively with PE-related BOLD in left inferior frontal gyrus BA47 (r = 0.84), left IFG/precentral BA44 (r = 0.79), left insula (r = 0.83), left superior temporal gyrus BA22/42 (r = 0.77), right cingulate BA24 (r = 0.76), left inferior temporal gyrus (r = 0.83) and brainstem/midbrain (r = 0.76); alpha_gain correlated with BOLD in superior/medial frontal gyrus (BA10). Robust regression preserved the alpha_loss correlations but reduced the alpha_gain correlation to a trend

**Effect sizes:**

- Whole-brain correlations between PE-related BOLD and the alpha_loss learning rate: r = 0.76 to 0.84 (inferior frontal gyrus BA47 r = 0.84, insula r = 0.83, inferior temporal gyrus r = 0.83, IFG/precentral BA44 r = 0.79, superior temporal gyrus r = 0.77, cingulate BA24 r = 0.76, brainstem/midbrain r = 0.76). Standardized regression coefficients from the mixed-effects analysis of partner-specific learning rates: alpha_gain good vs neutral beta = -0.18 (SE 0.10), good vs bad beta = -0.21 (SE 0.11); alpha_loss bad vs neutral beta = -0.10 (SE 0.06), bad vs good beta = -0.08 (SE 0.06), bad vs lottery beta = -0.10 (SE 0.07). Mean AIC values are reported per model (see main_result). All other behavioral and imaging results are reported only as F and t statistics; no Cohen's d, eta-squared, R-squared, or Bayes factors are given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the fictional partner/trustee) [social] |
| Source content | outcome (partner shares back vs keeps the money; monetary outcome contingent on the partner's choice). Note: outcomes are **joint** in the sense that they follow the participant's own investment decision, but the informative content is the partner's reciprocation choice. A non-social lottery condition provides a matched non-social comparison (Source type (non-social): world; Source content (non-social): outcome). [social] |
| Target type | other (the fictional partner/trustee) [social] |
| Target content | action/policy (the probability that the partner will reciprocate), which the paper interprets as the partner's trustworthiness/reputation, i.e., also a social state (mental state/trait) [social] |

## Algorithmic level

**Winning model:** LG (loss-gain) Rescorla-Wagner model with valence-specific learning rates: p_i(t) = p_i(t-1) + alpha_gain * max(gamma - p_i(t-1), 0) + alpha_loss * min(gamma - p_i(t-1), 0), where gamma = 1 when the partner shares and 0 when the partner keeps, and p_i(0) = 0.5; expected value EV_i(t) = p_i(t) * v_i(t) with v = \$1.50; choice by softmax Pr_i(t) = exp(EV_i(t)/beta) / (exp(EV_i(t)/beta) + exp(1/beta)), with EV of keeping fixed at \$1. Three free parameters. Mean fitted values: alpha_gain = 0.60 (SD 0.29), alpha_loss = 0.06 (SD 0.06), beta = 0.45 (SD 0.26); mean AIC = 63.60 (SD 3.63).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (valence-asymmetric, dual learning rate) with softmax choice rule

**Class:** prediction error learning about reciprocation probability, combined with expected-value based action selection

**MB / MF / Bayesian:** MF (model-free prediction error learning over a partner-specific reciprocation probability, with a fixed expected-value/softmax decision rule)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_gain [S] -- learning rate applied when the partner's outcome is better than expected (partner shares); mean 0.60 (SD 0.29). alpha_loss [S] -- learning rate applied when the outcome is worse than expected (partner keeps); mean 0.06 (SD 0.06). beta -- softmax temperature; mean 0.45 (SD 0.26). p_i(0) fixed at 0.5 (not free). In the partner-specific variant all three are estimated per partner [S]: good alpha_gain 0.68 (0.37), alpha_loss 0.08 (0.09), beta 0.44 (0.31); neutral 0.51 (0.33), 0.06 (0.11), 0.38 (0.30); bad 0.48 (0.36), 0.16 (0.26), 0.39 (0.33); lottery 0.62 (0.35), 0.07 (0.06), 0.48 (0.35). The NL-Init and LG-Init variants add four free initial-belief parameters (one per partner/condition) [S].

**Update rule (LLM generated):**

$$
p_i(t) = p_i(t-1) + \alpha _{gain}  max(\gamma  - p_i(t-1), 0) + \alpha _{loss}  min(\gamma  - p_i(t-1), 0)
$$

**Social term (LLM generated):**

```text
No separate social term: p_i(t) in Eq. 1 is 'the perceived probability p of partner i reciprocating at time t' and γ = 1 when partner shares, 0 when partner keeps (Eq. 2); partner-specific learning rates α_gain_i, α_loss_i in Eq. 7 (pp. 4-5)
```

**Social parameter(s):** alpha_gain and alpha_loss estimated separately for each partner i [S]: valence-specific rates at which the participant updates their belief about that specific partner's probability of reciprocating. Their partner-wise pattern is the paper's index of impression-consistent (confirmation-bias-like) social learning -- higher alpha_gain for the partner experienced as good, higher alpha_loss for the partner experienced as bad. The four free initial-belief parameters in the NL-Init and LG-Init models [S] index the prior impression carried over from Cyberball.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| NL (No Learning) | Fixed-probability expected value with softmax (no updating; p fixed at 0.5) | 1 | mean AIC = 69.74 (SD 3.07); worse than LG, t(17) = -4.64 |
| NL-Init (No Learning Initialization) | Fixed per-partner belief (theta_i) expected value with softmax; no trial-by-trial updating | 5 | mean AIC = 66.18 (SD 5.14); worse than LG, t(17) = 3.25. Fitted initial beliefs: good/positive 0.80 (0.23), neutral 0.80 (0.25), bad/negative 0.61 (0.22), lottery/computer 0.86 (0.13) |
| LG (Loss-Gain Rescorla-Wagner) -- WINNER | Rescorla-Wagner with separate gain and loss learning rates, softmax | 3 | mean AIC = 63.60 (SD 3.63); best-fitting model |
| LG-Init (Loss-Gain with free initial beliefs) | Rescorla-Wagner with separate gain and loss learning rates plus four free initialization parameters, softmax | 7 | mean AIC = 65.65 (SD 5.81); worse than LG, t(17) = 2.11. Fitted initial beliefs: good/positive 0.70 (0.20), neutral 0.76 (0.13), bad/negative 0.65 (0.13), lottery/computer 0.70 (0.20) |
| LG partner-specific (Eqs. 7-8) | Rescorla-Wagner with alpha_gain, alpha_loss and beta estimated separately for each partner/condition | 12 | Fitted for parameter analysis rather than entered into the primary AIC comparison; per-condition mean AIC: good 18.90 (3.08), neutral 18.59 (2.85), bad 19.33 (2.21), lottery 19.13 (2.77) |

**Comparison metric:** Akaike Information Criterion (AIC), compared across models with paired t-tests over per-subject AIC values

**Fitting method:** individual-level-fit (maximum log-likelihood estimation per participant in MATLAB using fmincon, with 100 randomly selected start locations via RMsearch to reduce local minima)

**Fitted data:** choice behavior (trial-by-trial share vs keep decisions, and play vs not-play in the lottery condition)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** univariate GLM (random-effects, 2 x 4 whole-brain repeated-measures ANOVAs on decision and outcome regressors) plus model-based fMRI with trial-by-trial prediction error parametric regressors derived from the LG model, and a whole-brain multilevel moderation analysis using subject-specific learning rates as second-level regressors

**Analysis type:** whole-brain (all ANOVAs, parametric prediction error analyses and learning-rate correlations were whole-brain; mean parameter estimates were subsequently extracted from clusters that survived whole-brain correction for post hoc characterization)

**Contrasts:**

- Positive > negative outcome (main effect of outcome, 2 outcome x 4 condition whole-brain ANOVA): right ventral caudate/sgACC, right putamen (t(17) = 5.42 in the caudate cluster)
- Main effect of condition at outcome: midbrain (neutral > good, neutral > bad, bad > good) and right middle frontal gyrus (bad > good, bad > neutral)
- Parametric prediction error regressor (all conditions, collapsed): ventral striatum, left ventral putamen, ventral ACC (BA32)
- Parametric prediction error regressor (three social conditions only, lottery excluded): right caudate, left putamen, basal forebrain, insula, posterior cingulate/cuneus
- Whole-brain correlation between PE-related BOLD and subject-specific alpha_loss: left IFG (BA47, BA44), left insula, left superior temporal gyrus, right cingulate BA24 (r = 0.76-0.84)
- Whole-brain correlation between PE-related BOLD and subject-specific alpha_gain: superior/medial frontal gyrus (BA10)
- reduced to a trend under robust regression
- Main effects of decision type and condition at the decision phase are tabulated (Table 3) but not interpreted by the authors

**Key regions:** Ventral striatum (right ventral caudate extending into subgenual ACC, and left ventral putamen) tracked both positive versus negative trust game outcomes and model-derived prediction errors; ventral anterior cingulate (BA32) also tracked prediction error. Midbrain and right middle frontal gyrus showed condition (partner impression) effects at outcome. Individual differences in the loss learning rate moderated prediction error responses in left inferior frontal gyrus, insula, superior temporal gyrus and dorsal cingulate (BA24), and the gain learning rate in medial/superior frontal gyrus (BA10).

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, vmPFC, insula, PCC/precuneus, dlPFC, ACC, striatum, hippocampus, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Inferior temporal gyrus BA20 R | 53 | -17 | -30 |
| Inferior frontal gyrus BA47 L | -25 | 28 | -21 |
| Inferior temporal gyrus BA20 R | 50 | -35 | -15 |
| Fusiform gyrus BA37 L | -46 | -59 | -15 |
| Middle temporal gyrus BA21 L | -52 | -38 | -12 |
| Putamen L | -16 | 1 | -6 |
| Putamen R | 23 | 4 | -6 |
| Lingual gyrus/cuneus BA18/17 L | -19 | -71 | 3 |
| Caudate nucleus R | 8 | 19 | 3 |
| Insula L | -34 | 7 | 3 |
| Cuneus BA18 R | 11 | -98 | 6 |
| Cuneus BA17/18 R | 5 | -83 | 12 |
| Superior temporal gyrus BA22 L | -46 | -38 | 12 |
| Inferior parietal lobule BA7 L | -28 | -59 | 33 |
| Precentral gyrus BA6 L | -52 | -2 | 30 |
| Posterior cingulate/precuneus BA31 L | -4 | -41 | 36 |
| Precuneus BA7 L | -13 | -65 | 36 |
| Inferior parietal lobule BA40 R | 41 | -59 | 45 |
| Middle frontal/precentral gyrus BA6/4 R | 23 | 10 | 54 |
| Middle frontal gyrus BA47/10 R | 47 | 46 | -3 |
| Midbrain L | -7 | -11 | -12 |
| Cingulum L | -13 | 34 | 15 |
| Occipital cortex BA18 R | 20 | -74 | -6 |
| Cerebellum/fusiform gyrus BA37 R | 26 | -44 | -12 |
| Postcentral gyrus BA1/2 R | -40 | -26 | 57 |
| Uncus BA28/36 | 32 | -2 | -30 |
| Cerebellum | 26 | -47 | -30 |
| Brainstem R | 8 | -38 | -30 |
| Midbrain R | 5 | -14 | -24 |
| Cerebellum R | -19 | -29 | -21 |
| Fusiform gyrus BA37 R | -28 | -41 | -12 |
| Optic radiation L | -31 | -20 | -3 |
| Inferior temporal gyrus BA37 L | -58 | -53 | -3 |
| Middle temporal gyrus BA21 L | -61 | -11 | -3 |
| Thalamus L | -7 | -2 | 3 |
| Medial occipital gyrus BA19 L | -52 | -77 | 6 |
| Inferior frontal gyrus BA44/45 L | -52 | 22 | 15 |
| Occipital-frontal fasciculus L | 20 | 1 | 24 |
| Paracentral lobule BA7 L | 8 | -35 | 54 |
| Inferior temporal gyrus BA37 R | 56 | -56 | -15 |
| Anterior cingulate cortex BA32 R | 8 | 31 | -9 |
| Putamen L | -16 | 1 | -6 |
| Ventral striatum R | 5 | 13 | -3 |
| Cuneus/lingual gyrus BA17/18 L | -10 | -77 | 15 |
| Cuneus BA18 R/L | 2 | -86 | 12 |
| Cerebellum L | -22 | -65 | -18 |
| Inferior temporal gyrus BA20 R | 53 | -35 | -15 |
| Fusiform gyrus BA18 R | 26 | -89 | -15 |
| Basal forebrain R | 8 | 1 | -12 |
| Putamen L | -16 | 1 | -6 |
| Insula L | -37 | -11 | 0 |
| Caudate nucleus R | 5 | 16 | 0 |
| Putamen/white matter L | -22 | 19 | 3 |
| Middle occipital gyrus BA19 L | -46 | -80 | 12 |
| Middle temporal gyrus BA39 R | 47 | -68 | 15 |
| Posterior cingulate/cuneus BA31 R | 5 | -65 | 15 |
| Posterior cingulate/cuneus BA31 L | -7 | -68 | 15 |
| Superior occipital gyrus BA19 L | -37 | -83 | 30 |
| Inferior parietal lobule BA40 L | -58 | -41 | 42 |
| Middle frontal gyrus BA6/8 L | -28 | 4 | 48 |
| Inferior temporal gyrus BA20 L | -52 | -32 | -15 |
| Brainstem/midbrain L | -1 | -17 | -3 |
| Inferior frontal gyrus BA47 L | -37 | 34 | 0 |
| Inferior frontal gyrus/precentral gyrus BA44 L | -49 | 19 | 9 |
| Superior temporal gyrus BA22/42 L | -46 | -26 | 9 |
| Insula L | -40 | -2 | 12 |
| Cingulate gyrus BA24 R | 8 | -8 | 42 |
| Superior/medial frontal gyrus BA10 | 11 | 67 | 6 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Allegra); behavioral ratings

**Population:** Healthy adults (Rutgers University-Newark students and surrounding community); screened for psychiatric illness and head trauma (Analyzed sample mean age 23.06 years (SD 6.41); recruited sample mean age 22.32 years (SD 5.58). Exact minimum and maximum ages are not reported.)

**Sample size:** N=18 analyzed (9 female; mean age 23.06 years, SD 6.41) of 25 recruited (12 female, mean age 22.32, SD 5.58); 7 excluded for excessive head motion (2), scanner equipment malfunction (1), failure to comply/falling asleep with excessive missed trials (2), and insufficient behavioral variability to permit model estimation (2). The same 18 completed the Day 2 behavioral follow-up.

**Publication type:** peer-reviewed journal

**Preregistered:** No (not reported; 2012 study with no preregistration statement)

**Code / repository:** not reported

**Limitations (from the paper):**

- "While we were unable to specifically examine learning rates in the context of positive and negative PEs for each condition due to an insufficient number of trials, the combination of our modeling and imaging results suggest a possibility that initial negative impressions may predispose the brain's monitoring system to be more sensitive to outcomes consistent with these impressions. This phenomenon may be more fruitfully explored in future work."
- "We do note that previous work reports activation in more rostral and anterior areas of cingulate and insular cortices than what is reported in the present study. Within this context, however, our experimental manipulation may have biased participants to be more vigilant when updating from negative outcomes, which may have been perceived as more salient."
- "[Our social PE signals in ventral striatum] diverge from other work demonstrating social PE to be processed in the STS/TPJ... However, all of these studies have employed different tasks, which may account for these discrepancies."
- "It should be noted that these types of analyses must overcome noise compounded from two estimation procedures (i.e., the parameter estimated from the computational model and also the statistical model), thus the hypothesis tests are necessarily weaker with this increased variability."
- "[Whole brain correlations with model-derived learning rates were] thresholded at an uncorrected threshold of p<0.005 due to their more exploratory nature."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_mb_mf (MEDIUM -- the paper does not use model-based/model-free terminology; classification as MF follows from the Rescorla-Wagner update over a scalar reciprocation probability with no transition/state model, but the belief being updated is a probability of a partner's action, which some coders treat as a rudimentary model of the partner); model_class (MEDIUM -- functional label assigned by the coder, not the paper's own wording); learning_mode_description target content (MEDIUM -- the model literally learns the probability of the partner's reciprocation action, i.e., action/policy, while the paper frames this as learning trustworthiness/reputation, i.e., a social trait/state; both are recorded); analysis_type (MEDIUM -- coded whole-brain because all reported maps are whole-brain, but mean parameter estimates were then extracted from those clusters for post hoc t-tests, which is a non-independent ROI-like step); coordinates_peak for the alpha_gain cluster 'BA10: 11, 67, 6' (LOW -- reported in the main text only, with no accompanying table, and the y-coordinate is anatomically implausible in Talairach space; reproduced exactly as printed); n_params for the partner-specific LG model (MEDIUM -- inferred as 12 from the statement that separate learning rate and temperature parameters were fit for each partner across four conditions; the paper does not state the count); Table 1 parameter values for the NL and NL-Init rows (MEDIUM -- the printed table is misaligned in the extracted text; NL 0.97 (0.14) and NL-Init 0.44 (0.20) are read as beta values, with 69.74 (3.07) and 66.18 (5.14) as the corresponding mean AICs, consistent with the stated free-parameter counts); effect_size (HIGH for the reported r and beta values, but note the paper reports no standardized effect sizes for its main behavioral or ANOVA results); preregistered (HIGH -- absence of any statement); ecological_validity (MEDIUM -- coder judgment).

---

Study ID `0c51f4d7579d435f0_s1` · [Open this study on the review website](../index.html#paper/fareri2012a)
