# Zhang et al. (2026)

**The social transmission of linguistic alignment: the role of observational reinforcement learning**

Zhang, Y., & Cai, Z. G. (2026). The social transmission of linguistic alignment: The role of observational reinforcement learning. PsyArXiv. https://doi.org/10.31234/osf.io/nwkag_v1

2026 · preprint (PsyArXiv) · [DOI: 10.31234/osf.io/nwkag_v1](https://doi.org/10.31234/osf.io/nwkag_v1)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether a communicative strategy, alignment with an interlocutor's referential perspective, can be socially transmitted to a third party who merely observes it, and if so whether the transmission is driven by observational (action) prediction errors rather than by imitation or by mere priming exposure.

**Study focus (LLM generated):** observational learning / social transmission of a communicative strategy (linguistic perspective alignment with a child interlocutor) through observational action prediction errors, with generalization to a novel interlocutor

**Task description:** Participants played a picture matching-and-naming referential game with a (pre-recorded) 5-year-old child who consistently used either occupation-based or appearance-based references (baseline), then completed an observational learning session in which, on each of 36 quadruplets, they watched a (pre-recorded) adult demonstrator match and name pictures for the child, spoke aloud a prediction of the demonstrator's naming choice before hearing it (the demonstrator aligned with the child's perspective on 77.8% of trials in the high-alignment group and 22.2% in the low-alignment group), and then played a matching and naming round with the child themselves. Finally they played the game with a new child (generalization); no rewards or feedback were given, and alignment was scored as producing the child's referential perspective (appearance- vs occupation-based).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (adult demonstrator); the demonstrator's observed referential choice (aligned vs non-aligned with the child) compared with the participant's own spoken prediction, i.e., observational action prediction errors; no reward feedback |
| Target (learns about) | other (demonstrator's alignment tendency; Stage 1) and self (own communicative strategy: how much to align one's referential perspective with child interlocutors, generalizing to a new child; Stage 2) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | W1_pos, W1_neg, W2_pos, W2_neg |
| Y, fit to | choice behavior (Stage 1: binary spoken predictions of the demonstrator's aligned vs non-aligned naming; Stage 2: binary own aligned vs non-aligned naming choices in the participant-playing phase of the observation session) |

## Computational level

**Players:** Single agent (participant as observer/overhearer), multi-target (one adult demonstrator and one child interlocutor per block, two demonstrator-child pairs across the learning session, plus a new child in the generalization session; all pre-recorded)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Norms, conformity and collective influence; Mentalizing and social inference; Observational learning; Imitation; Language and communication; Social transmission and cascades; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting aloud, before hearing it, whether the demonstrator will align with the child's referential perspective on each naming trial (Stage 1 Rescorla-Wagner model of the demonstrator's alignment probability, learning rate alpha)
- Inference: Exploratory: inferring the demonstrator's perspective-taking ability from their observed alignment (post-observation ratings higher for high- than low-alignment demonstrators)
- Action / policy: Choosing an appearance-based or occupation-based reference when naming pictures for the child, modeled as baseline alignment plus a discounted sum of positive and negative observational prediction errors (TimePosNeg model) versus imitation and priming alternatives
- Rule acquisition: Acquiring an abstract communicative strategy for how much to adopt a child interlocutor's referential perspective, which transferred to a novel child in the generalization session

**Partner type:** artificial (Pre-recorded 5-year-old child interlocutors and pre-recorded adult demonstrators (scripted to align on 77.8% or 22.2% of trials) presented by cover story as online partners; two demonstrator-child pairs across the learning session and a new child at generalization)

**Setting:** lab

**Stimuli:** pictures of people nameable by occupation- or appearance-based Mandarin references (plus object fillers), pre-recorded child and adult audio references, on-screen prompts; spoken naming responses and spoken predictions

### Main results and effect sizes

- Participants learned to predict the demonstrator's alignment: Group x Trial interaction on predictions (beta = 0.43, SE = 0.14, z = 3.08); predicted alignment rose over trials in the high-alignment group (beta = 0.28, SE = 0.09) and fell in the low-alignment group (beta = -0.25, SE = 0.08)
- Own alignment shifted toward the demonstrator during observation: Group x Session (beta = 0.46); high group increased (beta = 0.20), low group decreased (beta = -0.29)
- Learned changes generalized to a novel child: Perspective x Group x Session interaction (beta = 5.30); alignment effect rose from 0.51 to 0.76 in the high group (Perspective x Session beta = 2.18) and fell from 0.59 to 0.24 in the low group (Perspective x Session beta = -3.20)
- Stage 1 Rescorla-Wagner model captured prediction learning (overall McFadden R-squared = 0.266, AUC = 0.832; high group 82.6% accuracy, AUC = 0.793; low group 71.5% accuracy, AUC = 0.791); learning rates did not differ between groups (alpha approx. 0.24 vs 0.11; difference = 0.14, 95% CI [-0.15, 0.50])
- Stage 2: the time-split positive/negative prediction-error model (Model 3, TimePosNeg) beat imitation (delta elpd = -12.0, SE = 4.6), priming (delta elpd = -15.1, SE = 7.0), Simple PE (delta elpd = -14.3, SE = 6.3) and PosNeg (delta elpd = -16.1, SE = 6.3) by PSIS-LOO; same ordering with WAIC; McFadden R-squared = 0.149 (high) and 0.247 (low); accuracy 85.3% and 75.0%
- Second-half prediction errors drove alignment: high group W2_pos = 0.351 (95% CI [0.149, 0.564]), W2_neg = -0.392 ([-0.660, -0.127]); low group W2_neg = -0.194 ([-0.363, -0.029]), W2_pos = 0.151 ([-0.020, 0.321]); no first-half weights were credible
- Exploratory: post-observation perspective-taking ratings of the demonstrator were higher in the high-alignment group (7.28 vs 5.90; Group x Session F(1,162) = 12.20) with similar pre-observation ratings (6.65 vs 6.67); 88% (low) and 90% (high) of participants correctly identified the demonstrator's alignment level

**Effect sizes:**

- Standardized/log-odds LME betas: Group x Trial (predictions) beta = 0.43 (SE 0.14); high-group slope beta = 0.28 (SE 0.09); low-group slope beta = -0.25 (SE 0.08); Group x Session (alignment during observation) beta = 0.46; group slopes beta = 0.20 and -0.29; generalization three-way interaction beta = 5.30; Perspective x Session beta = 2.18 (high) and -3.20 (low); main effects Perspective beta = 4.52, Group beta = -0.71, Session beta = 1.57. Model fit: Stage 1 McFadden R-squared = 0.266, AUC = 0.832 (high: accuracy 82.6%, AUC 0.793; low: accuracy 71.5%, AUC 0.791); Stage 2 Model 3 McFadden R-squared = 0.149 (high) and 0.247 (low), accuracy 85.3% and 75.0%. Model comparison: delta elpd vs Model 3: imitation -12.0 (SE 4.6), priming -15.1 (SE 7.0), Simple -14.3 (SE 6.3), PosNeg -16.1 (SE 6.3). Posterior weights (log-odds): high W2_pos = 0.351 [0.149, 0.564], W2_neg = -0.392 [-0.660, -0.127]; low W2_pos = 0.151 [-0.020, 0.321], W2_neg = -0.194 [-0.363, -0.029]. Learning-rate group difference = 0.14, 95% CI [-0.15, 0.50]. Perspective-taking ratings: only F(1,162) = 12.20 reported (no effect size).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adult demonstrator interacting with a child interlocutor; both pre-recorded, presented as live online partners) [social] |
| Source content | action/policy (the demonstrator's aligned vs non-aligned referential choice on each naming trial; no reward or outcome feedback is delivered) [social] |
| Target type | other (Stage 1: the demonstrator's alignment tendency) and self (Stage 2: the observer's own communicative strategy, i.e., degree of perspective alignment with child interlocutors in general, including a novel child) [social] |
| Target content | action/policy (Stage 1: probability that the demonstrator aligns with the child's perspective; Stage 2: the observer's own alignment-choice policy toward child interlocutors) [social] |

## Algorithmic level

**Winning model:** Two-stage model. Stage 1 (predictions): RW on log-odds latent state, delta(t) = R(t) - sigma(x(t)); x(t+1) = x(t) + alpha * delta(t); P(predict align) = sigma(beta * x(t)); 3 params (alpha, beta, x(1)); group means alpha approx. 0.24 (high) and 0.11 (low). Stage 2 (own alignment; winning Model 3 'TimePosNeg' of 5): logit P(align at t) = Alignment(t0) + W1_pos * sum_j gamma^(t-j) delta_pos_j + W1_neg * sum_j gamma^(t-j) delta_neg_j for t < 18, and W2_pos / W2_neg for t >= 18, with gamma fixed at 0.8, delta_j in {-1, 0, +1} = demonstrator's actual choice minus participant's binary prediction, delta_pos = max(0, delta), delta_neg = max(0, -delta); fitted weights: high W2_pos = 0.351, W2_neg = -0.392; low W2_pos = 0.151, W2_neg = -0.194 (first-half weights not credible, values not reported)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta rule with logistic link (Stage 1); logistic regression of choice on time-discounted cumulative prediction-error sums with fixed discount factor (Stage 2)

**Class:** observational (action) prediction error learning; vicarious learning of a communicative policy from another's observed actions (compared against imitation and frequency-based priming accounts)

**MB / MF / Bayesian:** MF (Stage 1 is a model-free delta rule applied to the demonstrator's observed actions; the Stage 2 winning model is a descriptive logistic regression on time-discounted observational prediction errors with a fixed discount factor, not an RL value-learning model)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Stage 1 (per participant, hierarchical by group): alpha [S] = learning rate on observational action prediction errors (group means high approx. 0.24, low approx. 0.11; difference 0.14, 95% CI [-0.15, 0.50]); beta = inverse temperature of the prediction rule (fitted values not reported in the main text); x(1) = initial expectation of demonstrator alignment (prior normal(0, 1); fitted values not reported). Stage 2 Model 3: Alignment(t0) = individual baseline alignment rate (computed from the baseline session, not fitted); gamma = temporal discount factor fixed at 0.8 (taken from Zhou et al., 2024); W1_pos [S], W1_neg [S] = weights on discounted positive/negative PE sums in the first half (not credible in either group; values not reported); W2_pos [S], W2_neg [S] = second-half weights (high group: 0.351 [0.149, 0.564] and -0.392 [-0.660, -0.127]; low group: 0.151 [-0.020, 0.321] and -0.194 [-0.363, -0.029]); participant-level random intercepts. Imitation model: k (not reported). Priming model: theta (not reported).

**Update rule (LLM generated):**

```text
Stage 1 (Methods, 'Stage 1: Modelling predictions of demonstrator alignment'): "δ(t) = R(t) − σ(x(t)) [2]", "where R(t) is the demonstrator's actual alignment choice (0 = non-alignment, 1 = alignment), δ is the prediction error. The latent state is then updated according to the delta rule:" "x(t + 1) = x(t) + α × δ(t) [1]" [the paper prints the update as Eq. 1 after Eq. 2]; "P(predict alignment at trial t) = σ(β × x(t)) [3]". Stage 2, winning Model 3 (TimePosNeg), Methods, 'Stage 2': "Alignment(t) = Alignment(t0) + W1_pos Σ_{j=1}^{t} γ^{t−j} δpos_j + W1_neg Σ_{j=1}^{t} γ^{t−j} δneg_j, t < 18; Alignment(t0) + W2_pos Σ_{j=1}^{t} γ^{t−j} δpos_j + W2_neg Σ_{j=1}^{t} γ^{t−j} δneg_j, t ≥ 18 [6]", "where δpos_j = max(0, δ_j), δneg_j = max(0, −δ_j) and Rj is the demonstrator's alignment choice on trial j"; the losing alternatives are the single-weight Eq. 4, the PosNeg Eq. 5, the imitation model "Alignment(t) = Alignment(t0) + k × R(t) [7]" and the priming model "Alignment(t) = Alignment(t0) + θ Σ_{j=1}^{t} γ^{t−j} R_j [8]". (The summation signs and indices are mangled in the .txt — '@' for Σ, '!"#' for t−j, '#$%' for j=1 — and are restored here from the surrounding prose, which defines them explicitly.)
```

**Social term (LLM generated):**

```text
The prediction error is defined over another person's observed action: "δ(t) = R(t) − σ(x(t)) [2]", R(t) being the demonstrator's alignment choice, and α in "x(t + 1) = x(t) + α × δ(t) [1]" is the rate at which the observer updates the demonstrator's estimated alignment tendency (group means ≈ 0.24 in the high-alignment group and ≈ 0.11 in the low-alignment group, difference 0.14, 95% CI [−0.15, 0.50]). Those same observational prediction errors then move the observer's own behavior through W2_pos and W2_neg in Eq. 6 (high group 0.351 [0.149, 0.564] and −0.392 [−0.660, −0.127]; low group 0.151 [−0.020, 0.321] and −0.194 [−0.363, −0.029]; the first-half weights W1_pos and W1_neg were not credible in either group).
```

**Social parameter(s):** W2_pos and W2_neg (and W1_pos, W1_neg): weights with which time-discounted positive and negative observational prediction errors (demonstrator aligned when non-alignment was predicted, or vice versa) shift the observer's own alignment choices; alpha: rate at which the observer updates the predicted alignment tendency of the demonstrator from observed choices

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Stage 1: Rescorla-Wagner prediction model (only model at this stage) | Rescorla-Wagner delta rule on log-odds latent state, logistic choice rule | 3 per participant (alpha, beta, x(1)); hierarchical group-level means per condition | no comparison; fit summarized by McFadden R-squared, AUC, classification accuracy |
| Stage 2 Model 1: Simple | logistic regression on baseline alignment + single weight W on gamma-discounted sum of signed observational PEs (gamma = 0.8 fixed) | 1 weight (W) + participant random intercepts | PSIS-LOO (elpd), WAIC |
| Stage 2 Model 2: PosNeg | logistic regression with separate weights for discounted positive and negative PE sums | 2 weights (W_pos, W_neg) + random intercepts | PSIS-LOO (elpd), WAIC |
| Stage 2 Model 3: TimePosNeg (winning) | logistic regression with positive/negative PE weights split by first vs second half of observation (t < 18 vs t >= 18) | 4 weights (W1_pos, W1_neg, W2_pos, W2_neg) + random intercepts | PSIS-LOO (elpd), WAIC |
| Stage 2 Model 4: Imitation | logistic regression on baseline alignment + k times the demonstrator's most recent choice R(t) | 1 (k) + random intercepts | PSIS-LOO (elpd), WAIC |
| Stage 2 Model 5: Priming (exposure) | logistic regression on baseline alignment + theta times gamma-discounted cumulative frequency of demonstrator's aligned responses (gamma = 0.8 fixed) | 1 (theta) + random intercepts | PSIS-LOO (elpd), WAIC |

**Comparison metric:** PSIS-LOO cross-validation (expected log predictive density; differences reported with SE, all Pareto-k below 0.7), confirmed by WAIC; Stage 1 model assessed by McFadden R-squared, AUC and classification accuracy without comparison

**Fitting method:** individual-level-fit within hierarchical Bayesian models (Stan; 4 chains x 4,000 iterations, 2,000 warm-up; separate group-level parameters for the high and low alignment conditions; Stage 2 adapt_delta = 0.95; all R-hat <= 1.003, min ESS > 1,690)

**Fitted data:** choice behavior (Stage 1: binary spoken predictions of the demonstrator's aligned vs non-aligned naming; Stage 2: binary own aligned vs non-aligned naming choices in the participant-playing phase of the observation session)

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
| 8. Validate the winning model | Partial |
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

**Method:** behavioural (lab cubicle, PsychoPy, spoken responses recorded via headset microphone; post-experiment questionnaires)

**Population:** healthy adults (native Mandarin speakers; recruitment source and student status not stated; Chinese University of Hong Kong) (18-50 years (mean and SD not reported; 40 females of 88 recruited))

**Sample size:** N = 88 recruited (native Mandarin speakers, aged 18-50, 40 females); 4 excluded (2 missing audio, 2 insufficient verbal responses); N = 84 analyzed (42 high-alignment, 42 low-alignment; further split by perspective condition, cell sizes not reported)

**Publication type:** preprint (PsyArXiv)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our computational model captured only the trial-level influence of prediction errors within the observation session
- the between-session changes from baseline to generalization were modelled separately using model-independent methods, and an integrated model that jointly accounts for within-session learning dynamics and between-session behavioral transfer would provide a more complete account
- the demonstrator alignment rates used (77.8% high and 22.2% low) may not have been sufficiently extreme to produce robust positive prediction error effects, given that participants' baseline alignment rates already approached the high-alignment demonstrator's level
- our sample comprised Mandarin-speaking adults interacting with child interlocutors, and the stimuli involved referential choices in Chinese, so whether these findings extend to other languages, other types of alignment (e.g., syntactic), or other interlocutor asymmetries remains to be established
- the present data cannot determine whether observational learning operates through the same representational system as interactive alignment or through a distinct learning process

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

- model_mb_mf (MEDIUM: Stage 2 winning model is a regression with a fixed discount, classified as descriptive rather than MB/MF; Stage 1 RW is MF); model_params (MEDIUM: beta, x(1), first-half weights, k, theta values not in main text; the supplement is not accessible); all_models_tested n_params (MEDIUM: counts inferred from the equations; random-intercept and any intercept parameters not enumerated by the authors); population_category (MEDIUM: recruitment site and student status not stated; assumed healthy adults from CUHK); sample_size cell sizes (MEDIUM: perspective-condition split not reported); learning_about target (MEDIUM: coded as both other and self because the two modeling stages target different things); wc_rule8 (MEDIUM: model-vs-data trajectories, R-squared, AUC and accuracy are reported but no simulation-based posterior predictive check); effect_size (HIGH for reported values; the perspective-taking ANOVA has only a test statistic)

---

Study ID `2fa91897f41605cdd_s1` · [Open this study on the review website](../index.html#paper/zhang2026b)
