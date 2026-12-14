# Cahalan et al. (2026), Study 1 of 2

**Modeling how autistic and non-autistic groups learn about their own and each other's preferences**

Cahalan, S., Perla, R., Block, S., Loughlin, M., Korn, C. W., & Rosenblau, G. (2026). Modeling how autistic and non-autistic groups learn about their own and each other's preferences. Nature Mental Health, 4(6), 978-993. https://doi.org/10.1038/s44220-026-00650-4

2026 · peer-reviewed journal · [DOI: 10.1038/s44220-026-00650-4](https://doi.org/10.1038/s44220-026-00650-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](cahalan2026b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Preference learning about in-group versus out-group peers in non-autistic young adults. Non-autistic adults inferred the food and activity preferences of adolescent profiles whose ratings came either from real non-autistic or from real autistic adolescents (diagnostic status undisclosed), testing whether accuracy, learning rate, initial expectations and the reference point used depend on how similar the target group is to the learner.

**Task description:** Non-autistic adults were introduced by vignette to two adolescents (one male, one female) and, on each of 120 trials, rated how much they thought that adolescent liked a pictured food or activity item on a six-point emoji scale, then immediately saw the adolescent's actual rating. Each participant learned either about two non-autistic profiles or about two autistic profiles (between-subjects, diagnostic status never disclosed), and afterwards rated their own liking for the same items.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adolescent learning profile); the profile's actual six-point liking rating for each item, given as trial-by-trial feedback. |
| Target (learns about) | Other (the adolescent profile, and by extension their diagnostic reference group); the profile's preferences for 120 food and activity items. |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | alpha, V0 |
| Y, fit to | choice behavior (trial-by-trial six-point ordinal ratings of the target adolescent's preference for each item) |

## Computational level

**Players:** Single agent (adult participant), dyadic and sequential with two targets per participant (one male and one female adolescent profile); the profiles are static vignettes whose 'responses' are the archived ratings of real adolescents, so there is no live interaction and no reciprocity.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Affective, moral and prosocial learning; Preference learning; Group attributes and stereotypes; Intergroup impression formation; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on a six-point emoji scale, how much the adolescent profile likes each of 120 pictured food and activity items before the profile's actual rating is revealed; absolute prediction error is the primary outcome.
- Inference: Inferring the adolescent's underlying preference structure from feedback, including which reference point to start from (own preferences, mean adult preferences or mean adolescent preferences) and how finely to generalize each item's feedback across similar items, which is what the winning fine-granularity model formalizes.

**Partner type:** human (The two targets were vignette learning profiles (one male, one female adolescent) whose trial-by-trial feedback was the archived preference ratings of real autistic or real non-autistic adolescents; there was no live interaction and the adolescents' diagnostic status was never disclosed.)

**Setting:** online

**Stimuli:** Vignettes of an adolescent boy and girl (picture from Freepik, plus name, age and school grade); photographs of 120 food and activity items on a white background; six-point emoji Likert scale for both ratings and feedback.

### Main results and effect sizes

- Prediction errors decreased across trials (Model 2.1: beta = -0.005, SE = 0.001, z = -5.347, OR = 0.995 [0.993, 0.997]).
- Adults learning about non-autistic profiles made smaller prediction errors than those learning about autistic profiles (Model 2.2: beta = 0.562, SE = 0.035, z = 15.944, OR = 1.754 [1.637, 1.879]); main effect of trial beta = -0.007, SE = 0.001, OR = 0.993 [0.992, 0.995]; profile x trial interaction beta = -0.002, SE = 0.001, OR = 0.998 [0.996, 0.999], i.e. the autistic-profile group started worse and improved more but never caught up.
- Self-preferences predicted adults' ratings (Model 2.3: beta_linear = 0.925, SE = 0.043, OR = 2.522 [2.318, 2.744]) and did so more strongly for autistic profiles (interaction beta = 0.457, SE = 0.040, OR = 1.579 [1.460, 1.709]; cubic interaction beta = 0.099, SE = 0.035, OR = 1.104 [1.031, 1.182]).
- Mean non-autistic adolescent preferences predicted ratings (Model 2.5: beta = 0.893, SE = 0.093, OR = 2.443 [2.037, 2.930]) with a profile interaction (beta = 0.231, SE = 0.026, OR = 1.260 [1.198, 1.324]). Model 2.5 (adolescent reference, AIC = 70402) beat Model 2.4 (own-age-group reference, AIC = 70405) by only 3 AIC points, which the authors themselves call weak.
- Model comparison: the fine-granularity model had the highest cross-validated ELPD in both conditions. Relative to it, coarse granularity dELPD = -354 (SE 29) for non-autistic profiles and -353 (SE 28) for autistic profiles; no-learning variants dELPD between -446 and -560 (SEs <= 40); grand-mean baseline dELPD = -786 (SE 36) and -767 (SE 35). All |dELPD| > 2 SE.
- Learning rates did not differ credibly between conditions: mu_alpha = 0.15, 95% BCI [0.09, 0.21] for non-autistic profiles versus 0.13, 95% BCI [0.06, 0.21] for autistic profiles (d_alpha = 0.02, 95% BCI [-0.08, 0.12]).
- Starting expectations were credibly lower for non-autistic profiles (mu_V0 = 0.61, 95% BCI [0.26, 1.04]) than for autistic profiles (mu_V0 = 1.32, 95% BCI [0.74, 1.88]); dV0 = -0.70, 95% BCI [-1.38, -0.01].
- For non-autistic profiles, starting expectations correlated more with the mean adolescent reference point (r = 0.63, 95% BCI [0.59, 0.67]) than with the mean adult reference point (r = 0.56, 95% BCI [0.52, 0.60]); difference = -0.06, 95% BCI [-0.09, -0.04]. For autistic profiles the two correlations did not differ (r = 0.52 [0.48, 0.56] adult versus r = 0.53 [0.49, 0.57] adolescent; difference -0.01, 95% BCI [-0.04, 0.01]).

**Effect sizes:**

- Odds ratios with 95% CIs from cumulative link mixed models (OR = 0.995 [0.993, 0.997]; OR = 1.754 [1.637, 1.879]; OR = 0.998 [0.996, 0.999]; OR = 2.522 [2.318, 2.744]; OR = 1.579 [1.460, 1.709]; OR = 1.104 [1.031, 1.182]; OR = 2.443 [2.037, 2.930]; OR = 1.260 [1.198, 1.324]); AIC differences (70402 versus 70405); cross-validated dELPD with SEs (-354 +/- 29; -353 +/- 28; -446 to -560; -786 +/- 36; -767 +/- 35); posterior means with 95% Bayesian credible intervals for alpha (0.15 [0.09, 0.21]; 0.13 [0.06, 0.21]; difference 0.02 [-0.08, 0.12]) and V0 (0.61 [0.26, 1.04]; 1.32 [0.74, 1.88]; difference -0.70 [-1.38, -0.01]); correlations r = 0.63, 0.56, 0.52, 0.53 with 95% BCIs. No Cohen's d or eta-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an adolescent 'learning profile', introduced by a vignette with picture, name, age and school grade; the ratings are the real preference ratings of a non-autistic or autistic adolescent from Experiment 1). [social] |
| Source content | state (mental state; the profile's own six-point liking rating for the item just judged, delivered as feedback). The rated object itself is a non-social stimulus (a food or activity item), so the trial couples a non-social stimulus with a social evaluative state. [social] |
| Target type | other (the same adolescent profile; and, through the group reference point, the diagnostic group that profile represents). [social] |
| Target content | state (mental state; the profile's preferences, i.e. likes and dislikes, held as an item-wise expectation vector V). [social] |

## Algorithmic level

**Winning model:** Fine-granularity similarity-weighted Rescorla-Wagner model with an ordered-logistic observation model. Prediction: eta_t = V_{t, i}; prediction error delta_t = x_t - V_{t, i}; update V_{t+1} = V_t + alpha * delta_t * omega_i, where omega_i is column i of the generalization matrix W with entries W_ji = Sigma_ji / Sigma_ii and Sigma is the empirical item-preference covariance matrix from Experiment 1. Response model: P(y_t = k) = sigma(kappa_k - eta_t) - sigma(kappa_{k-1} - eta_t) with 5 shared ordered cutpoints. Learning rate alpha is hierarchical on a latent probit scale: alpha_s = Phi(mu_alpha + sigma_alpha * z_s).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning with covariance-based generalization, embedded in a hierarchical Bayesian ordered-logistic (cumulative link) observation model

**Class:** prediction error learning with similarity-based generalization; the learned quantity is a belief about another person's item preferences, so the model is simultaneously a structured social-knowledge representation and an error-driven updating account

**MB / MF / Bayesian:** MF at the level of the update rule (a delta rule with no model of the partner's decision process), but with a fixed, externally supplied structural prior (the empirical item covariance matrix and the group mean reference points), so the authors describe it as knowledge-structured RL. Estimation is Bayesian (hierarchical, Stan/NUTS). Best summarized as: MF update rule + structured prior; Bayesian estimation.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - participant-level learning rate, bounded 0-1 via a probit transform of a hierarchical latent score (alpha_s = Phi(mu_alpha + sigma_alpha * z_s)). Group means: 0.15, 95% BCI [0.09, 0.21] when learning about non-autistic profiles; 0.13, 95% BCI [0.06, 0.21] when learning about autistic profiles. V0 [S] - item-level initial expectations (one per item, hierarchically estimated), interpreted as the social reference point the learner brings to the task. Population means on the latent scale: 0.61, 95% BCI [0.26, 1.04] (non-autistic profiles) and 1.32, 95% BCI [0.74, 1.88] (autistic profiles). kappa - 5 ordered cutpoints of the ordered-logistic link, shared across participants; fitted values not reported. sigma_alpha, sigma_V0 - population standard deviations on the latent scale; numeric values not reported. omega_i / W [S] - the generalization weight vector, NOT a free parameter: it is fixed to the Experiment 1 item covariance structure (W_ji = Sigma_ji / Sigma_ii). The total free-parameter count of the winning model is never stated in the main text or the supplement.

**Social parameter(s):** alpha, the learning rate, indexes how strongly feedback about another person's preference revises the belief about that person, and is the parameter the authors use to index social updating (and, in Experiment 3, rigidity). V0, the item-level starting expectation, is the more distinctly social parameter here: because it is estimated freely and then correlated against the aggregated self-preference vectors of adults, non-autistic adolescents and autistic adolescents, it identifies WHICH social group's knowledge the learner imports as a prior. The generalization weights omega derived from Sigma carry the social knowledge structure but are fixed, not fitted.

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

- N/A (no neuroimaging). The design contrast is between-subjects: learning about non-autistic versus autistic adolescent profiles.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online (RedCap questionnaires plus a psiTurk task on the lab's AWS instance); cumulative link mixed-effects regression and hierarchical Bayesian computational modeling in Stan. No neuroimaging.

**Population:** non-autistic (typically developing) young adults recruited via Prolific in the US; community sample, screened for absence of autism diagnosis and matched across arms on BAP-Q autistic traits (18-30 years; non-autistic-profile arm M = 21.571 (SD 2.075), autistic-profile arm M = 21.129 (SD 2.102))

**Sample size:** N = 191 non-autistic adults in the final Experiment 2 analysis: 98 learned about non-autistic profiles (M age = 21.571, SD = 2.075; 38 female, 60 male) and 93 matched adults learned about autistic profiles (M age = 21.129, SD = 2.102; 45 female, 47 male, 1 other). Groups matched on age, gender and BAP-Q autistic traits (3.231 vs 3.238). Recruited on Prolific, US residents. Exclusions (Supplementary Table 6): non-autistic-profile arm 30 technical difficulties, 4 insufficient variability, 1 IRV, 20 dropped for matching; autistic-profile arm 1 technical, 2 insufficient variability, 1 missing responses, 23 dropped for matching.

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
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (MEDIUM - the free-parameter count of each model is nowhere stated; sigma_alpha, sigma_V0 and the cutpoints kappa are estimated but their fitted values are not reported); all_models_tested (MEDIUM - the Methods say 'we examine two models within this class' for the no-learning family, while the Results describe 'our fixed set of three reference points' and a total of five models; I have listed three no-learning variants to reconcile the five-model total, but the paper is internally inconsistent here and per-model ELPD values are not tabulated); model_mb_mf (MEDIUM - the paper never labels the model model-based or model-free; the update rule is a delta rule with a fixed structural prior, and estimation is Bayesian, so any single label is a simplification); wc_rule3 (MEDIUM - simulation-based calibration and posterior predictive simulation are both reported, but no a priori behavioral simulation of the model space before fitting is described); wc_rule6 (MEDIUM - see other_notes; the main text calls Supplementary Section H 'model recovery' but the section is an analytic distinguishability proof, not a recovery simulation or confusion matrix).

---

Study ID `1baecaf934233538e_s2` · [Open this study on the review website](../index.html#paper/cahalan2026a)
