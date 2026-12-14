# Doppelhofer et al. (2026)

**Estimating and learning personality traits of and from women with borderline personality disorder**

Doppelhofer, L. M., Perla, R., Frolichs, K. M. M., Rosenblau, G., Herpertz, S. C., & Korn, C. W. (2026). Estimating and learning personality traits of and from women with borderline personality disorder. Borderline Personality Disorder and Emotion Dysregulation, 13, 5. https://doi.org/10.1186/s40479-025-00320-4

2026 · peer-reviewed journal · [DOI: 10.1186/s40479-025-00320-4](https://doi.org/10.1186/s40479-025-00320-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether women with borderline personality disorder show negativity biases when evaluating their own and others' personality traits, and whether those biases change how they learn about others' traits from trial-by-trial feedback.

**Study focus (LLM generated):** trait inference / learning others' personality traits from their self-rating feedback in women with borderline personality disorder versus matched controls; role of reference points (self vs population) and granularity of generalization (coarse Big Five vs fine trait-level)

**Task description:** Participants (30 women with BPD, 31 matched control women) each learned about six personality profiles (three drawn from BPD self-ratings, three from control self-ratings, clinical status undisclosed), one at a time: on each of 40 trials per profile they predicted the person's self-rating on a trait adjective (1-8 scale, 4 s) and then saw the person's actual self-rating as feedback (2 s), 240 trials in total. Afterwards participants rated themselves on the same 40 traits; no monetary or performance-contingent outcome is described for the learning task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the profile's veridical self-rating on each trait (trial-wise feedback) |
| Target (learns about) | other; the profile's personality trait values (expected self-ratings on remaining traits) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_j (learning rate, probit-transformed), sigma_j (residual SD) per participant; plus 40 item-level initial expectations V0_t and group-level hyperparameters (mu_eta, sigma_eta, mu_V0, sigma_V0) |
| Y, fit to | self-report ratings (continuous trial-wise 1-8 predictions of the other person's trait self-ratings) |

## Computational level

**Players:** Single agent (participant), multi-target (6 non-interactive profiles of real individuals: 3 BPD-derived, 3 control-derived)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Trait and impression learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on each trial, how a given profile person rated themselves (1-8) on a trait adjective before seeing the veridical self-rating
- Inference: Inferring each profile person's personality (trait values across the Big Five) from the accumulated self-rating feedback, generalizing across correlated traits
- Evaluation: Evaluating others' (and one's own) personality traits favorably or unfavorably; group differences in negativity bias of self- and other-ratings

**Partner type:** human (Six non-interactive profiles built from the real self-ratings of women with BPD (3) and controls (3) from a previous study, presented with fictitious common German female names and ages; participants were told the profiles were real people but not their clinical status)

**Setting:** lab

**Stimuli:** German trait adjectives (40 items, 20 positive / 20 negative, 7-9 per Big Five factor), profile name and age, numeric self-rating feedback (1-8)

### Main results and effect sizes

- BPD group rated themselves less favorably than controls on the 40 trait adjectives (LME effect of Group, b = 0.77, 95% CI [0.56, 0.99]); less positive on positive traits (b = -0.49) and more negative on negative traits (b = 1.05) [H1 supported]
- BPD group scored higher on NEO-FFI Neuroticism (d = 3.20) and lower on Extraversion (d = -0.62), Agreeableness (d = -1.25) and Conscientiousness (d = -1.26); no group difference on Openness (d = 0.34); higher on all five PID-5-BF domains (d = 1.04 to 2.41)
- No overall group difference in how favorably others were rated (Group x Valence contrasts b = 0.14 and b = -0.09, n.s.) [H2 not supported]; however controls rated control profiles more favorably than the BPD group did (b = -0.24) but not BPD profiles (b = 0.01)
- Controls were more accurate (lower absolute PEs) than the BPD group for control profiles (b = 0.16) but not BPD profiles (b = -0.003) [H3.1 supported]; both groups were more accurate for control than BPD profiles (BPD group b = 0.09; control group b = 0.26) [H3.2 not supported]
- Absolute PEs decreased slightly over trials across all participants (b = -0.003 per trial, 95% CI [-0.005, -0.001]); PE slopes were credibly negative for control profiles in both groups but not for BPD profiles; no group differences in slopes
- Model comparison (leave-one-participant-out CV): the fine-granularity models with self reference points and with no reference points outperformed all other models (all delta MSE > 2 SE) in every group x profile-type condition but did not differ from each other (delta MSE < 2 SE) [H4 of group-specific winning models not supported]
- Using the Fine (No RP) model: no credible group differences in population-level learning rate (alpha_mu posterior mean differences 0.04, -0.02, 0.02, -0.03, all 95% SPI spanning zero) [H5 not supported]; initial trait expectation V0_mu was credibly higher for controls than for the BPD group when learning control profiles (delta = 0.42, 95% SPI [0.19, 0.65])
- H6 (separate learning rates for positive vs negative PEs) was not tested because of task-design limitations

**Effect sizes:**

- LME unstandardized b coefficients with 95% CI/SE as listed in main_result; Cohen's d for questionnaire group differences (NEO-FFI: N 3.20, E -0.62, O 0.34, A -1.25, C -1.26; PID-5-BF: Negative Affect 2.41, Detachment 1.49, Antagonism 1.04, Disinhibition 1.97, Psychoticism 2.07); Pillai's trace V = 0.77 (NEO-FFI MANOVA) and V = 0.68 (PID-5-BF MANOVA); posterior mean difference in V0_mu = 0.42, 95% SPI [0.19, 0.65]. No standardized effect sizes reported for the learning-task LME effects or for model comparison beyond delta MSE relative to 2 SE.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (six female profiles presented as real individuals from a prior study); Source content (social): state (the profile's self-rating on each trait, delivered as trial-wise feedback). Learning about: Target type (social): other (the same profile); Target content (social): state (mental state; the profile's personality traits and their expected self-ratings on not-yet-seen traits). [social] |
| Source content | state (the profile's self-rating on each trait, delivered as trial-wise feedback). Learning about: Target type (social): other (the same profile); Target content (social): state (mental state; the profile's personality traits and their expected self-ratings on not-yet-seen traits). [social] |
| Target type | other (the same profile); Target content (social): state (mental state; the profile's personality traits and their expected self-ratings on not-yet-seen traits). [social] |
| Target content | state (mental state; the profile's personality traits and their expected self-ratings on not-yet-seen traits). [social] |

## Algorithmic level

**Winning model:** Fine-granularity RW model with trait-similarity generalization, no reference point ('Fine (No RP)'); tied with Fine (self RP). V_{i+1, j} = V_{i, j} + alpha_j (r_{i, t, j} - V_{i, t, j}) R_{:, t}; y_{i, j, t} = V_{i, j, t} + epsilon, epsilon ~ N(0, sigma_j^2); V_{0, t} ~ N(mu_V0, sigma_V0^2); alpha_j = Phi(eta_j), eta_j ~ N(mu_eta, sigma_eta^2). For RP variants: y_{i, j, t} = gamma_j V_{i, j, t} + (1 - gamma_j) x_t + epsilon.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (hierarchical Bayesian implementation) with fixed trait-similarity matrix generalization

**Class:** prediction error learning with structured generalization across traits (social knowledge structure)

**MB / MF / Bayesian:** MF (Rescorla-Wagner prediction-error update; generalization uses a fixed, pre-specified trait-similarity matrix rather than a learned transition structure)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_j: participant-specific learning rate, probit-transformed (alpha_j = Phi(eta_j)), eta_j ~ N(mu_eta, sigma_eta^2) [S: rate of updating beliefs about another person's traits]; V0_t: initial expectation for each trait, item-level parameter drawn from N(mu_V0, sigma_V0^2) [S: prior belief about average trait expression of others]; gamma_j: participant-specific weight on learned expectation versus reference point (RP models only) [S: reliance on self vs population reference point when predicting another person]; sigma_j: participant-specific residual variance; b0_j, b1_j: intercept and slope of linear transform of reference point (no-learning models only). R: fixed 40 x 40 trait-similarity matrix from pairwise correlations in previous datasets (not fitted). Mean fitted values: NOT reported; only posterior mean differences between conditions are given (Table S30: alpha_mu differences 0.04, -0.02, 0.02, -0.03; V0_mu differences 0.22, -0.18, 0.42*, 0.02).

**Update rule (LLM generated):**

```text
Fine-granularity update: V_{i+1, j} = V_{i, j} + α_j (r_{i, t, j} − V_{i, t, j}) R_{:, t} (Supplementary Material, 'Computational models', 'Fine granularity models'; R is the fixed trait-similarity matrix). Observation model without a reference point: y_{i, j, d} = V_{i, j, d} + ε_{i, j, d}, ε_{i, j, d} ~ N(0, σ_j^2). Learning rate: α_j = Φ(η_j) (probit / normal-CDF transform), with item-level initial expectations V_{0, t} and participant-level parameters drawn from group-level normal hyper-distributions. The coarse-granularity comparison models use V_{i+1, j, d} = V_{i, j, d} + α_j (r_{i, j, d} − V_{i, j, d}) at the Big Five dimension level.
```

**Social term (LLM generated):**

```text
Reference-point weighting in the tied-winning 'Fine (self RP)' variant: y_{i, j, t} = γ_j V_{i, j, t} + (1 − γ_j) x_t + ε_{i, j, t}, ε_{i, j, t} ~ N(0, σ_j^2) (Supplementary Material, 'Fine granularity models'), 'where γ_j is a participant-specific weighting parameter that modulates the influence of expectations versus reference points on the predictions'; x_t is either the participant's own trait value (self reference point) or the population average (population reference point). The learning rate α_j and the item-level initial expectation V_{0, t} are the other social parameters (rate of, and prior for, updating beliefs about another person's traits).
```

**Social parameter(s):** gamma_j: weight given to the self (or population) reference point versus learned expectations when predicting another person's traits; V0_mu: population-level initial expectation about others' trait values (the only parameter that credibly differed, controls > BPD when learning control profiles, delta = 0.42); alpha_j: learning rate for updating trait expectations about another person from their self-rating feedback.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| No learning, population reference point | linear transform of reference point (no update) | 3 per participant (b0_j, b1_j, sigma_j) plus group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| No learning, self reference point | linear transform of reference point (no update) | 3 per participant (b0_j, b1_j, sigma_j) plus group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Coarse granularity, no reference point | Rescorla-Wagner at Big Five dimension level | alpha_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Coarse granularity, population reference point | Rescorla-Wagner at Big Five dimension level with weighted reference point | alpha_j, gamma_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Coarse granularity, self reference point | Rescorla-Wagner at Big Five dimension level with weighted reference point | alpha_j, gamma_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Fine granularity, no reference point (Fine (No RP)) [winning, tied] | Rescorla-Wagner at trait level with similarity-matrix generalization | alpha_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Fine granularity, population reference point | Rescorla-Wagner at trait level with similarity-matrix generalization and weighted reference point | alpha_j, gamma_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |
| Fine granularity, self reference point [winning, tied] | Rescorla-Wagner at trait level with similarity-matrix generalization and weighted reference point | alpha_j, gamma_j, sigma_j per participant; item-level V0_t; group-level hyperparameters | leave-one-participant-out CV (elpd / MSE) |

**Comparison metric:** Leave-one-participant-out cross-validation (LOGO-CV with K = number of participants); out-of-sample predictive accuracy reported as mean squared error in the main text (differences judged against 2 SE of the difference), described as expected log predictive density (elpd) in the supplement

**Fitting method:** group-level-fit (hierarchical Bayesian; participant-level parameters drawn from population distributions; Stan/rstan NUTS with 8 chains x 2000 iterations for parameter estimates; Stan variational inference for the cross-validation model comparison)

**Fitted data:** self-report ratings (continuous trial-wise 1-8 predictions of the other person's trait self-ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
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

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural

**Population:** clinical (borderline personality disorder) and healthy controls; adult women (18-40 (recruitment range); M = 26.07 (SD 5.72) BPD, M = 26.00 (SD 5.14) CON)

**Sample size:** N = 61 analyzed (30 women with BPD, 31 control women), from 100 collected (44 BPD, 56 CON; 25 excluded for a task programming error, 10 BPD and 4 CON for clinical/eligibility reasons); all female, recruited aged 18-40; mean age BPD 26.07 (SD 5.72), CON 26.00 (SD 5.14); groups matched on age and mini-q reasoning

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF, https://osf.io/jwky9, registered 30 May 2022 prior to data analysis; deviations reported)

**Code / repository:** not reported

**Limitations (from the paper):**

- the task employed in this study may have been overly difficult for participants
- the current design lacked realism and direct social interactions, which limits its ecological validity
- these design limitations may help explain why the learning effects observed in this study were small and why the exploratory power was limited
- the overall weak learning effect might have limited our ability to detect significant group differences in the learning mechanisms
- the sample consisted exclusively of female participants learning about female profiles, which limits the generalizability of the findings
- our sample size may limit statistical power and the detection of smaller effects

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule1 (MEDIUM): task engages trait learning but authors state it was likely too difficult and the learning effect was weak; all_models_tested n_params (MEDIUM): counts reconstructed from the supplement equations, the paper never states parameter counts; model_mb_mf (MEDIUM): RW update is model-free but the fixed similarity matrix is a structured prior, classification is a judgment; model_comparison_metric (MEDIUM): MSE (main text) vs elpd (supplement) discrepancy; model_params fitted values (HIGH that they are absent); social_param (MEDIUM): which parameter counts as 'social' is an interpretation, all parameters concern learning about another person; task_description outcome (HIGH): no task-contingent payoff is described, only a flat base rate for the larger project; Table S30 contrast labels (LOW): apparent label typos; publication year (HIGH): volume 13, 2026 issue, article published online 2025

---

Study ID `dcd1740e79fabf3ae_s1` · [Open this study on the review website](../index.html#paper/doppelhofer2026a)
