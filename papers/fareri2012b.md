# Fareri et al. (2012), Study 2 of 2

**Effects of direct social experience on trust decisions and neural reward circuitry**

Fareri, D. S., Chang, L. J., & Delgado, M. R. (2012). Effects of direct social experience on trust decisions and neural reward circuitry. Frontiers in Neuroscience, 6, 148. https://doi.org/10.3389/fnins.2012.00148

2012 · peer-reviewed journal · [DOI: 10.3389/fnins.2012.00148](https://doi.org/10.3389/fnins.2012.00148)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](fareri2012a.md) · Study 2

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether impressions formed through instructed learning (biographical vignettes about moral character) bias trust decisions and reinforcement learning from partner reciprocation in the same iterated trust game, allowing a within-subject comparison with impressions formed from direct experience.

**Study focus (LLM generated):** Trust learning / reputation learning -- whether social impressions formed through instructed learning (biographical vignettes describing moral character) bias trust decisions and belief updating about partner reciprocation in an iterated trust game (Day 2, behavioral follow-up session serving as a comparison for the Day 1 experienced-impression manipulation)

**Task description:** Up to one week after the imaging session, the same participants returned and formed impressions of three new fictional partners (good, bad, neutral moral character) by reading short biographical vignettes, then rated each partner's trustworthiness. They then played the same iterated trust game as investor with these partners plus the non-social lottery condition, again with predetermined reciprocation, outside the scanner.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; partner's reciprocation vs defection outcomes in an iterated trust game, following instructed biographical information about the partner's moral character (plus non-social lottery outcomes as control) |
| Target (learns about) | other; the partner's probability of reciprocating trust, i.e., their trustworthiness/reputation |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_gain, α_loss, β |
| Y, fit to | choice behavior (trial-by-trial share vs keep decisions, and play vs not-play in the lottery condition) |

## Computational level

**Players:** Single agent (participant, investor role), dyadic (one of three new fictional partners/trustees per trial: good, bad, neutral), plus a non-social lottery control condition

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Advice, instruction and communicated information; Affective, moral and prosocial learning; Trust and trustworthiness; Trait and impression learning; Reciprocity; Instruction and teaching; Moral learning

**Agent goal:**

- Prediction: Predicting the probability that each vignette-described partner will reciprocate an investment, updated trial by trial from share/keep outcomes via gain and loss learning rates.
- Inference: Inferring each partner's trustworthiness and moral character from the biographical vignette and then from trust-game outcomes (ratings before and after the game).
- Evaluation: Evaluating whether to keep \$1 or invest it with a given partner based on the expected value of reciprocation.

**Partner type:** artificial (Three new fictional partners described in biographical vignettes; their trust-game reciprocation was predetermined (approximately 50%), as on Day 1.)

**Setting:** lab

**Stimuli:** Short fictional biographical vignettes depicting praiseworthy, negative or neutral moral character; face photographs and names of three new fictional partners; a lottery-ball photograph for the non-social condition; monetary outcomes presented as text feedback; seven-point Likert trustworthiness ratings

### Main results and effect sizes

- Trustworthiness ratings: main effect of condition, F(2,34) = 65.04; the bad partner rated less trustworthy than the good (t(17) = 8.04) and the neutral (t(17) = 6.28) partners
- Significant time x condition interaction on ratings, F(1.33, 22.60) = 8.82; ratings of the good (t(17) = 3.06) and bad (t(17) = 2.70) partners changed significantly from pre- to post-trust game, indicating explicit awareness that partner behavior did not match the instructed impression, replicating Delgado et al. (2005)
- No overall effect of condition on subjective estimates of partner reciprocation rates, F(2,34) = 1.69
- Trust game behavior: main effect of condition, F(3,51) = 9.34; participants shared less with the bad partner than the good (t(17) = 4.22) and neutral (t(17) = 3.97) partners; good and neutral did not differ (t(17) = 1.39); only the bad condition differed from the lottery (t(17) = 3.67)
- Model comparison (AIC, paired t-tests): the LG model fit better than the NL model (t(17) = -4.46), the NL-Init model (t(17) = -3.15) and the LG-Init model (t(17) = 2.22). Mean AIC: LG 63.04 (SD 6.00), NL 70.96 (1.79), NL-Init 65.70 (6.05), LG-Init 65.52 (6.00)
- Partner-specific learning rates (mixed-effects regression, one-tailed): higher alpha_gain for the good partner than the bad (beta = -0.39, SE = 0.09, t(17) = -4.36) and than the lottery (beta = -0.19, SE = 0.10, t(17) = -1.87); higher alpha_loss for the bad partner than the good (beta = -0.11, SE = 0.06, t(17) = -1.79) and the neutral (beta = -0.12, SE = 0.06, t(17) = -2.14)
- Softmax temperature: participants were more exploratory with the neutral partner than with the good (beta = -2.68, SE = 1.53, t(17) = -1.75), the bad (beta = -3.70, SE = 1.76, t(17) = -2.10) and the lottery (beta = -2.60, SE = 1.45, t(17) = -1.79); this pattern was absent in the Day 1 experienced-impression session
- Cross-session comparison: the LG model did not fit the experienced and instructed sessions differently (t(17) = 0.12), and overall learning rates did not differ between sessions (alpha_gain t(17) = -0.62; alpha_loss t(17) = 1.12), despite numerically stronger partner-specific rates under instruction (good alpha_gain 0.83 vs 0.68; bad alpha_loss 0.19 vs 0.16)

**Effect sizes:**

- Standardized regression coefficients from the mixed-effects analysis of partner-specific parameters: alpha_gain good vs bad beta = -0.39 (SE 0.09), good vs lottery beta = -0.19 (SE 0.10); alpha_loss bad vs good beta = -0.11 (SE 0.06), bad vs neutral beta = -0.12 (SE 0.06); softmax temperature neutral vs good beta = -2.68 (SE 1.53), neutral vs bad beta = -3.70 (SE 1.76), neutral vs lottery beta = -2.60 (SE 1.45). Mean AIC values are reported per model (see main_result). All other results are reported only as F and t statistics; no Cohen's d, eta-squared, R-squared, or Bayes factors are given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the fictional partner/trustee) [social] |
| Source content | outcome (partner shares back vs keeps the money). Note: outcomes are **joint** in that they follow the participant's own investment decision, but the informative content is the partner's reciprocation choice. Prior to learning, an additional instructed source is present (Source type (social): other -- third-party biographical description; Source content (social): state (moral character)). A non-social lottery condition provides a matched non-social comparison (Source type (non-social): world; Source content (non-social): outcome). [social] |
| Target type | other (the fictional partner/trustee) [social] |
| Target content | action/policy (the probability that the partner will reciprocate), which the paper interprets as the partner's trustworthiness/reputation, i.e., also a social state (mental state/trait) [social] |

## Algorithmic level

**Winning model:** LG (loss-gain) Rescorla-Wagner model with valence-specific learning rates: p_i(t) = p_i(t-1) + alpha_gain * max(gamma - p_i(t-1), 0) + alpha_loss * min(gamma - p_i(t-1), 0), where gamma = 1 when the partner shares and 0 when the partner keeps, and p_i(0) = 0.5; EV_i(t) = p_i(t) * \$1.50; choice by softmax Pr_i(t) = exp(EV_i(t)/beta) / (exp(EV_i(t)/beta) + exp(1/beta)). Three free parameters. Mean fitted values (Day 2): alpha_gain = 0.50 (SD 0.30), alpha_loss = 0.08 (SD 0.11), beta = 0.43 (SD 0.22); mean AIC = 63.04 (SD 6.00).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (valence-asymmetric, dual learning rate) with softmax choice rule

**Class:** prediction error learning about reciprocation probability, combined with expected-value based action selection

**MB / MF / Bayesian:** MF (model-free prediction error learning over a partner-specific reciprocation probability, with a fixed expected-value/softmax decision rule)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_gain [S] -- learning rate for better-than-expected outcomes (partner shares); mean 0.50 (SD 0.30). alpha_loss [S] -- learning rate for worse-than-expected outcomes (partner keeps); mean 0.08 (SD 0.11). beta -- softmax temperature; mean 0.43 (SD 0.22). p_i(0) fixed at 0.5. Partner-specific variant [S]: good alpha_gain 0.83 (0.23), alpha_loss 0.08 (0.11), beta 0.39 (0.26); neutral 0.71 (0.35), 0.07 (0.10), 0.54 (0.29); bad 0.44 (0.35), 0.19 (0.23), 0.28 (0.20); lottery 0.64 (0.34), 0.10 (0.19), 0.39 (0.26). NL-Init and LG-Init add four free initial-belief parameters [S].

**Update rule (LLM generated):**

$$
p_i(t) = p_i(t-1) + \alpha _{gain}  max(\gamma  - p_i(t-1), 0) + \alpha _{loss}  min(\gamma  - p_i(t-1), 0)
$$

**Social term (LLM generated):**

```text
No separate social term: p_i(t) in Eq. 1 is 'the perceived probability p of partner i reciprocating at time t' and γ = 1 when partner shares, 0 when partner keeps (Eq. 2); partner-specific learning rates α_gain_i, α_loss_i in Eq. 7 (pp. 4-5)
```

**Social parameter(s):** alpha_gain and alpha_loss estimated separately for each partner i [S]: valence-specific rates of updating beliefs about a specific partner's reciprocation probability. Under instructed impressions the same impression-consistent pattern emerges as under experienced impressions (highest alpha_gain for the good partner, highest alpha_loss for the bad partner). The four free initial-belief parameters in the NL-Init and LG-Init models [S] index the prior impression conveyed by the biographical vignettes.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| NL (No Learning) | Fixed-probability expected value with softmax (p fixed at 0.5) | 1 | mean AIC = 70.96 (SD 1.79); worse than LG, t(17) = -4.46 |
| NL-Init (No Learning Initialization) | Fixed per-partner belief (theta_i) expected value with softmax; no updating | 5 | mean AIC = 65.70 (SD 6.05); worse than LG, t(17) = -3.15. Fitted initial beliefs: good/positive 0.88 (0.13), neutral 0.82 (0.16), bad/negative 0.58 (0.23), lottery/computer 0.84 (0.24) |
| LG (Loss-Gain Rescorla-Wagner) -- WINNER | Rescorla-Wagner with separate gain and loss learning rates, softmax | 3 | mean AIC = 63.04 (SD 6.00); best-fitting model |
| LG-Init (Loss-Gain with free initial beliefs) | Rescorla-Wagner with separate gain and loss learning rates plus four free initialization parameters, softmax | 7 | mean AIC = 65.52 (SD 6.00); worse than LG, t(17) = 2.22. Fitted initial beliefs: good/positive 0.77 (0.13), neutral 0.64 (0.17), bad/negative 0.65 (0.19), lottery/computer 0.77 (0.12) |
| LG partner-specific (Eqs. 7-8) | Rescorla-Wagner with alpha_gain, alpha_loss and beta estimated separately for each partner/condition | 12 | Fitted for parameter analysis rather than entered into the primary AIC comparison; per-condition mean AIC: good 18.79 (2.66), neutral 20.14 (2.16), bad 18.29 (2.70), lottery 18.84 (2.88) |

**Comparison metric:** Akaike Information Criterion (AIC), compared across models with paired t-tests over per-subject AIC values

**Fitting method:** individual-level-fit (maximum log-likelihood estimation per participant in MATLAB using fmincon with 100 random start locations); the paper states that identical modeling analyses were conducted on Day 2 trust game behavior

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A -- no neuroimaging in this session

**Key regions:** N/A -- no neuroimaging in this session

### Peak coordinates (MNI)

N/A -- no neuroimaging in this session

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** behavioral (no neuroimaging in this session)

**Population:** Healthy adults (Rutgers University-Newark students and surrounding community); same participants as the Day 1 fMRI session (Mean age 23.06 years (SD 6.41). Exact minimum and maximum ages are not reported.)

**Sample size:** N=18 (the same 18 participants analyzed on Day 1: 9 female, mean age 23.06 years, SD 6.41). The follow-up behavioral session took place no more than one week after the imaging session.

**Publication type:** peer-reviewed journal

**Preregistered:** No (not reported)

**Code / repository:** not reported

**Limitations (from the paper):**

- "We do note an important point when comparing the two sessions in the present study. The follow-up instructed learning session took place up to 1 week after the imaging session. The trust game paradigms were identical, save for the partners, names, and method of acquiring impressions. It is possible that due to prior experience with the trust game, practice, and order effects may have influenced the follow-up results. Participants may have relied in some way on this prior experience with the paradigm to guide behavior here rather than, or in conjunction with, the initial impressions formed from instructed learning."
- "While the learning rate comparisons do seem to be in the same direction as previous findings showing enhanced performance when learning via instructed means (Li et al., 2011a), it is difficult to make this claim without a significant comparison in our task. Future work investigating differences in updating partner reputation after initial experience or instructed means could better control for these potential confounds by conducting both tasks within the same imaging session and controlling for order."
- "It should be noted that these types of analyses must overcome noise compounded from two estimation procedures (i.e., the parameter estimated from the computational model and also the statistical model), thus the hypothesis tests are necessarily weaker with this increased variability."
- "[It is possible that] the neutral Cyberball partner may have been perceived as more fair
- participants may have thus formed a more positive impression of this partner after Cyberball compared to the more uncertain information associated with the neutral biographical vignette in the instructed condition."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- Row existence (MEDIUM -- the paper labels this section 'RESULTS: DAY 2' rather than 'Study 2'; the split follows the settled rule that one sample completing two structurally different tasks with separate model fits gets one row per task, but a coder applying a stricter 'numbered study' reading could merge this with the Day 1 row); model_mb_mf (MEDIUM -- classification assigned by the coder, not the paper); model_class (MEDIUM -- coder's functional label); learning_mode_description target content (MEDIUM -- the model learns the probability of the partner's reciprocation action, while the paper frames this as trustworthiness/reputation; both recorded); Day 2 mean fitted parameter values from Table 7 (MEDIUM -- the printed table alignment is degraded in the extracted text; LG row read as alpha_gain 0.50 (0.30), alpha_loss 0.08 (0.11), beta 0.43 (0.22), AIC 63.04 (6.00), consistent with the stated free-parameter count); how_model_fit and wc_rule4 (MEDIUM -- inferred from the statement 'Identical modeling analyses were conducted on trust game behavior from the Day 2 behavioral session' plus 'The parameters for the computational models were again estimated using maximum log-likelihood'; the Day 2 fitting procedure is not separately described in detail); n_params for the partner-specific LG model (MEDIUM -- inferred, not stated).

---

Study ID `0c51f4d7579d435f0_s2` · [Open this study on the review website](../index.html#paper/fareri2012b)
