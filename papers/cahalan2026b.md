# Cahalan et al. (2026), Study 2 of 2

**Modeling how autistic and non-autistic groups learn about their own and each other's preferences**

Cahalan, S., Perla, R., Block, S., Loughlin, M., Korn, C. W., & Rosenblau, G. (2026). Modeling how autistic and non-autistic groups learn about their own and each other's preferences. Nature Mental Health, 4(6), 978-993. https://doi.org/10.1038/s44220-026-00650-4

2026 · peer-reviewed journal · [DOI: 10.1038/s44220-026-00650-4](https://doi.org/10.1038/s44220-026-00650-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](cahalan2026a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Adolescents, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Preference learning about same-diagnosis versus different-diagnosis peers in autistic adolescents, and the scaling of learning parameters with autistic traits and behavioral rigidity. Autistic adolescents inferred the food and activity preferences of adolescent profiles drawn either from autistic or from non-autistic adolescents (status undisclosed), testing the Double Empathy Problem prediction of an in-group advantage.

**Task description:** Autistic adolescents were introduced by vignette to two adolescents (one male, one female) and, on each of 120 trials, rated how much they thought that adolescent liked a pictured food or activity item on a six-point emoji scale, then immediately saw the adolescent's actual rating. Each participant learned either about two autistic profiles or about two non-autistic profiles (between-subjects, diagnostic status never disclosed), and afterwards rated their own liking for the same items and completed the SCQ, RBS-R Insistence on Sameness subscale, BAP-Q and GAD-7.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adolescent learning profile); the profile's actual six-point liking rating for each item, given as trial-by-trial feedback. |
| Target (learns about) | Other (the adolescent profile, and by extension their diagnostic reference group); the profile's preferences for 120 food and activity items. |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | alpha, V0 |
| Y, fit to | choice behavior (trial-by-trial six-point ordinal ratings of the target adolescent's preference for each item) |

## Computational level

**Players:** Single agent (autistic adolescent participant), dyadic and sequential with two targets per participant (one male and one female adolescent profile); the profiles are static vignettes whose 'responses' are the archived ratings of real adolescents, so there is no live interaction and no reciprocity.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Affective, moral and prosocial learning; Preference learning; Group attributes and stereotypes; Intergroup impression formation; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on a six-point emoji scale, how much each adolescent peer profile likes each of 120 pictured food and activity items before the peer's actual rating is revealed.
- Inference: Inferring the peer's preference structure from feedback, including whether to anchor on own self-preferences or on aggregated autistic or non-autistic adolescent preferences, and how finely to generalize feedback across similar items.

**Partner type:** human (The two targets were vignette peer profiles (one male, one female adolescent) whose feedback was the archived ratings of real autistic or real non-autistic adolescents; no live interaction, diagnostic status never disclosed.)

**Setting:** online

**Stimuli:** Vignettes of an adolescent boy and girl (picture, name, age, school grade); photographs of 120 food and activity items on a white background; six-point emoji Likert scale for both ratings and feedback.

### Main results and effect sizes

- Autistic adolescents reduced prediction errors across trials when learning about non-autistic profiles (Model 3.1: beta = -0.004, SE = 0.001, z = -3.463, OR = 0.996 [0.994, 0.998]).
- Contrary to the Double Empathy prediction, autistic adolescents made SMALLER prediction errors for non-autistic than for autistic profiles (Model 3.2: beta = 0.438, SE = 0.039, z = 11.345, OR = 1.550 [1.437, 1.672]); overall trial effect beta = -0.004, SE = 0.001, OR = 0.996 [0.995, 0.997]; profile x trial interaction only marginal (beta = -0.001, SE = 0.001, z = -1.783, OR = 0.999 [0.997, 1.000]).
- Self-preferences strongly predicted their ratings (Model 3.3: beta_linear = 1.212, SE = 0.037, z = 32.897, OR = 3.359 [3.125, 3.610]; non-linear beta = 0.130, SE = 0.031, OR = 1.139 [1.071, 1.211]) and more so for autistic profiles (interaction beta = 0.386, SE = 0.033, OR = 1.472 [1.378, 1.571]; non-linear interaction beta = 0.094, SE = 0.031, OR = 1.099 [1.034, 1.168]).
- Mean autistic adolescent preferences predicted ratings (Model 3.5: beta = 0.864, SE = 0.045, z = 19.277, OR = 2.373 [2.173, 2.591]) and did so more strongly for autistic profiles (beta = 0.227, SE = 0.019, OR = 1.255 [1.208, 1.303]).
- Gender (Model 3.6) and SCQ composite autistic traits (Model 3.7) did not predict prediction errors. Behavioral rigidity (RBS-R Insistence on Sameness), over and above composite autistic traits, had a marginal effect on prediction errors (beta = 0.095, SE = 0.050, z = 1.902, OR = 1.100 [0.997, 1.214]); no Sameness x trial interaction (Model 3.8).
- Model comparison: fine granularity won in both conditions. Relative to it, coarse granularity dELPD = -326 (SE 27) for non-autistic profiles and -417 (SE 32) for autistic profiles; no-learning variants dELPD between -410 and -506 (SEs <= 37) and between -554 and -694 (SEs <= 44) respectively; grand-mean baseline dELPD = -701 (SE 34) and -944 (SE 40). All |dELPD| > 2 SE.
- Learning rates did not differ credibly by profile: mu_alpha = 0.07, 95% BCI [0.02, 0.14] for non-autistic profiles versus 0.06, 95% BCI [0.02, 0.14] for autistic profiles (difference 0.01, 95% BCI [-0.09, 0.10]). Starting expectations also did not differ (difference -0.22, 95% BCI [-1.32, 0.89]).
- Higher SCQ scores predicted lower learning rates on the probit scale (b = -0.26, 95% BCI [-0.51, -0.01]). Sameness, BAP-Q and gender were not credibly associated with either parameter, and no individual-difference measure was credibly associated with starting expectations.
- Item-level starting expectations correlated most with the autistic reference point (r = 0.85, 95% BCI [0.83, 0.87]), then the non-autistic adolescent reference point (r = 0.63, 95% BCI [0.61, 0.66]), then the adult reference point (r = 0.52, 95% BCI [0.49, 0.55]); all differences credibly above zero.

**Effect sizes:**

- Odds ratios with 95% CIs from cumulative link mixed models (OR = 0.996 [0.994, 0.998]; OR = 1.550 [1.437, 1.672]; OR = 0.999 [0.997, 1.000]; OR = 3.359 [3.125, 3.610]; OR = 1.139 [1.071, 1.211]; OR = 1.472 [1.378, 1.571]; OR = 1.099 [1.034, 1.168]; OR = 2.373 [2.173, 2.591]; OR = 1.255 [1.208, 1.303]; OR = 1.100 [0.997, 1.214]); AIC values 78786 and 78606; cross-validated dELPD with SEs (-326 +/- 27; -417 +/- 32; -410 to -506; -554 to -694; -701 +/- 34; -944 +/- 40); posterior means with 95% BCIs for alpha (0.07 [0.02, 0.14]; 0.06 [0.02, 0.14]; difference 0.01 [-0.09, 0.10]) and for the V0 difference (-0.22 [-1.32, 0.89]); regression weight of SCQ on latent learning rate b = -0.26 [-0.51, -0.01]; correlations r = 0.85 [0.83, 0.87], 0.63 [0.61, 0.66], 0.52 [0.49, 0.55]. No Cohen's d or eta-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an adolescent 'learning profile' presented as a vignette; the ratings are the real preference ratings of an autistic or a non-autistic adolescent from Experiment 1). [social] |
| Source content | state (mental state; the profile's own six-point liking rating for the item just judged, delivered as feedback). The rated object is a non-social stimulus (a food or activity item). [social] |
| Target type | other (the adolescent profile; and, via the group reference point, the diagnostic group that profile represents). [social] |
| Target content | state (mental state; the profile's likes and dislikes, held as an item-wise expectation vector V). [social] |

## Algorithmic level

**Winning model:** Fine-granularity similarity-weighted Rescorla-Wagner model with an ordered-logistic observation model. Prediction: eta_t = V_{t, i}; prediction error delta_t = x_t - V_{t, i}; update V_{t+1} = V_t + alpha * delta_t * omega_i, where omega_i is column i of the generalization matrix W with entries W_ji = Sigma_ji / Sigma_ii and Sigma is the empirical item-preference covariance matrix from Experiment 1. Response model: P(y_t = k) = sigma(kappa_k - eta_t) - sigma(kappa_{k-1} - eta_t) with 5 shared ordered cutpoints. Learning rate alpha is hierarchical on a latent probit scale: alpha_s = Phi(mu_alpha + sigma_alpha * z_s).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning with covariance-based generalization, embedded in a hierarchical Bayesian ordered-logistic (cumulative link) observation model

**Class:** prediction error learning with similarity-based generalization; the learned quantity is a belief about another person's item preferences, so the model is simultaneously a structured social-knowledge representation and an error-driven updating account

**MB / MF / Bayesian:** MF at the level of the update rule (a delta rule with no model of the partner's decision process), but with a fixed, externally supplied structural prior (the empirical item covariance matrix and the group mean reference points), so the authors describe it as knowledge-structured RL. Estimation is Bayesian (hierarchical, Stan/NUTS). Best summarized as: MF update rule + structured prior; Bayesian estimation.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - participant-level learning rate, bounded 0-1 via a probit transform of a hierarchical latent score. Group means: 0.07, 95% BCI [0.02, 0.14] when learning about non-autistic profiles; 0.06, 95% BCI [0.02, 0.14] when learning about autistic profiles. Both are roughly half the adult values in Experiment 2, though the paper does not test that comparison. V0 [S] - item-level initial expectations, hierarchically estimated, interpreted as the imported social reference point; the profile difference was not credible (-0.22, 95% BCI [-1.32, 0.89]). Covariate regression weights on the latent learning rate [S] - SCQ b = -0.26, 95% BCI [-0.51, -0.01]; Sameness, BAP-Q and gender all with 95% BCIs overlapping zero (numeric values not reported for the null coefficients). Covariate weights on V0 - all 95% BCIs overlapped zero; numeric values not reported. Cauchy(0, small scale) regularizing priors on all coefficients; the exact prior scale is not given in the supplement text. kappa - 5 ordered cutpoints shared across participants; fitted values not reported. sigma_alpha, sigma_V0 - population SDs on the latent scale; values not reported. omega_i / W [S] - generalization weights, fixed to the Experiment 1 item covariance (W_ji = Sigma_ji / Sigma_ii), not free. Total free-parameter count never stated.

**Social parameter(s):** alpha, the learning rate, is the parameter the authors treat as the social-updating index and the one that carries the clinical result: it is regressed on SCQ autistic traits within the generative model, and higher autistic trait load predicts slower updating (b = -0.26, 95% BCI [-0.51, -0.01]). V0, the item-level starting expectation, identifies which group's aggregate preferences the autistic learner brings to the task; here it aligned most strongly with aggregated autistic adolescent preferences (r = 0.85), which is the paper's evidence that autistic adolescents hold and deploy in-group social knowledge. The covariance-derived generalization weights omega encode the social knowledge structure but are fixed rather than fitted.

**Social parameter, fitted value:** alpha, V0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| No-learning model, self-preference reference point | linear (ordered-logistic) mapping of a fixed reference vector: eta_t = beta0 + beta1 * x_t | 2 participant-level (beta0, beta1) plus 5 shared ordinal cutpoints | cross-validated ELPD; among the no-learning variants, dELPD between -446 and -560 relative to the fine-granularity model (all SEs <= 40) in Experiment 2; exact per-model ELPD values are not tabulated anywhere in the main text or supplement |
| No-learning model, mean adult (own reference group) preference reference point | linear (ordered-logistic) mapping of a fixed reference vector | 2 participant-level plus 5 shared cutpoints | cross-validated ELPD; falls in the -446 to -560 band (Exp 2) / -410 to -506 and -554 to -694 bands (Exp 3); individual values not reported |
| No-learning model, mean adolescent (target reference group) preference reference point | linear (ordered-logistic) mapping of a fixed reference vector | 2 participant-level plus 5 shared cutpoints | cross-validated ELPD; individual values not reported |
| Coarse-granularity learning model | Rescorla-Wagner delta rule over 8 semantic sub-categories: V_{t+1, c(t)} = V_{t, c(t)} + alpha (x_t - V_{t, c(t)}), unobserved categories unchanged; ordered-logistic link | participant-level alpha (probit-transformed, hierarchical) plus category-level initial expectations V0 plus 5 shared cutpoints; exact parameter count not stated | dELPD = -354 (SE 29) for non-autistic profiles and -353 (SE 28) for autistic profiles in Exp 2; -326 (SE 27) and -417 (SE 32) in Exp 3, relative to fine granularity |
| Fine-granularity learning model (WINNING MODEL) | Rescorla-Wagner delta rule over all 120 items with similarity-weighted generalization: V_{t+1} = V_t + alpha * delta_t * omega_i, where delta_t = x_t - V_{t, i} and omega_i is column i of the generalization matrix W_ji = Sigma_ji / Sigma_ii built from the Experiment 1 item-preference covariance; ordered-logistic link | participant-level alpha (probit-transformed, hierarchical) plus item-level initial expectations V0 (J = 120) plus 5 shared cutpoints; exact parameter count not stated | highest cross-validated ELPD in every condition of both experiments; all competitors worse by more than 2 SE |
| Grand-mean baseline (naive out-of-sample mean prediction) | non-learning descriptive baseline | 0 | dELPD = -786 (SE 36) and -767 (SE 35) in Exp 2; -701 (SE 34) and -944 (SE 40) in Exp 3 |

**Comparison metric:** Bayesian group-K-fold cross-validation (K = 15 held-out participant folds) yielding expected log posterior predictive density (ELPD) for out-of-sample participants; a model is deemed superior when its ELPD advantage exceeds 2 SE of the difference. The authors also computed a per-trial minimum detectable improvement from this rule, which came to roughly half a percentage point of predictive probability mass per trial.

**Fitting method:** individual-level-fit within a hierarchical Bayesian framework: participant-level learning rates and item-level initial expectations are estimated jointly with population-level means and SDs in Stan (cmdstanr), NUTS, 10 MCMC chains with 1000 post-warmup iterations each

**Fitted data:** choice behavior (trial-by-trial six-point ordinal ratings of the target adolescent's preference for each item)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The design contrast is between-subjects: autistic adolescents learning about autistic versus non-autistic adolescent profiles.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online (RedCap questionnaires plus a psiTurk task on the lab's AWS instance); cumulative link mixed-effects regression and hierarchical Bayesian computational modeling in Stan with clinical covariates entered into the generative model. No neuroimaging.

**Population:** autistic adolescents with a professional ASD diagnosis, recruited via the SPARK Research Match registry (US); clinical/neurodevelopmental population, no non-autistic adolescent comparison arm in this experiment (12-17 years; non-autistic-profile arm M = 14.574 (SD 1.286), autistic-profile arm M = 14.442 (SD 1.328))

**Sample size:** N = 202 autistic adolescents in the final Experiment 3 analysis: 83 learned about non-autistic profiles (12-17 y, M age = 14.574, SD = 1.286; 24 female, 59 male) and 119 matched participants learned about autistic profiles (M age = 14.442, SD = 1.328; 31 female, 87 male, 1 other). Matched on age, gender, BAP-Q (4.013 vs 3.991) and GAD-7 (8.390 vs 9.076). All had a professional ASD diagnosis and were recruited via SPARK Research Match (US). 13 recruited autistic participants could not complete the task because of its complexity. Only 55 autistic girls in total across arms.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported - neither the main text nor the supplement mentions preregistration, an OSF or AsPredicted link, or a pre-specified analysis plan.

**Code / repository:** not reported

**Limitations (from the paper):**

- the two samples were not age-matched, and thus age and diagnostic group effects cannot be separated
- several recruited autistic participants (N = 13) were unable to complete the task due to its complexity, underscoring the need for even simpler experimental paradigms to capture a wider span of the autism spectrum
- our sample of autistic girls was relatively small (N = 55) ... the sex/gender imbalance precluded us from detecting reliable sex/gender effects
- this study did not reveal the diagnostic status of the learning profiles to participants ... future studies should examine how disclosing neurotype may alter autistic and non-autistic groups' learning strategy
- the restricted range of the rating scale constrained the PE range ... future studies should implement continuous rating scales with wider ranges to avoid potential ceiling and floor effects in PEs

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- main_result / effect_size (MEDIUM for the Model 3.4 versus 3.5 AIC comparison only - the paper's text and its numbers disagree about which model fits better; I have reproduced the numbers as printed and flagged the contradiction in concerns); model_params (MEDIUM - free-parameter count, prior scales, population SDs, cutpoints and the null covariate coefficients are not reported numerically); all_models_tested (MEDIUM - three versus two no-learning variants is internally inconsistent between Methods and Results; per-model absolute ELPD values are not tabulated); model_mb_mf (MEDIUM - the paper never applies a model-based/model-free label); wc_rule3 and wc_rule6 (MEDIUM - see other_notes).

---

Study ID `1baecaf934233538e_s3` · [Open this study on the review website](../index.html#paper/cahalan2026b)
