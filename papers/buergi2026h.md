# Buergi et al. (2026), Study 8 of 9

**A neural signature of adaptive mentalization (dataset 2e)**

Buergi, N., Aydogan, G., Konovalov, A., & Ruff, C. C. (2026). A neural signature of adaptive mentalization. Nature Neuroscience, 29(4), 934-944. https://doi.org/10.1038/s41593-026-02219-x

2026 · peer-reviewed journal · [DOI: 10.1038/s41593-026-02219-x](https://doi.org/10.1038/s41593-026-02219-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](buergi2026a.md) · [Study 2](buergi2026b.md) · [Study 3](buergi2026c.md) · [Study 4](buergi2026d.md) · [Study 5](buergi2026e.md) · [Study 6](buergi2026f.md) · [Study 7](buergi2026g.md) · Study 8 · [Study 9](buergi2026i.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How activity and connectivity in the brain track the trial-by-trial updating of beliefs about an opponent's level of strategic sophistication during repeated interactive games.

**Study focus (LLM generated):** Adaptive mentalization: trial-by-trial inference of an opponent's level of recursive reasoning (strategic sophistication) in repeated competitive games and flexible adjustment of one's own mentalization strategy

**Task description:** In the scanner, participants played six 40-trial runs of classic three-action rock-paper-scissors, each run against a CHASE-based artificial opponent fixed at level k = 0, 1 or 2 (each level twice, counterbalanced), while believing they were matched with a new human opponent in an adjacent lab after every run. On each round they chose a number, then saw the opponent's choice and win/loss/tie feedback; the final score was converted to CHF at 3:1.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; opponent's observed actions across rounds |
| Target (learns about) | other; opponent's level of recursive reasoning (strategy sophistication) and predicted next action |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α (level-0 attraction update rate), β (softmax inverse temperature), γ (inverse temperature on the opponent-level likelihood), λ (loss sensitivity), κ (own maximum level of sophistication) |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (one artificial opponent per 40-trial block, believed to be a new human opponent each match)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Learning strategies, modalities and selection; Strategic and recursive reasoning; Competition; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the opponent's next action in the repeated rock-paper-scissors-type game as a belief-weighted mixture over what a level-0, level-1 or level-2 opponent would play.
- Inference: Inferring the opponent's current level of strategic sophistication (k) from the sequence of their observed actions, via Bayesian updating of a belief distribution over levels (KL-divergence belief update).
- Action / policy: Selecting one's own action each round as a noisy best response to the belief-weighted prediction of the opponent's action, that is choosing the appropriate level-k strategy against the inferred opponent.
- Simulation / planning: Simulating recursive best responses (what the opponent would play against a nonstrategic player, what would beat that, and so on up to one's own maximum level kappa) to derive predicted opponent actions for each candidate level.

**Partner type:** artificial (Opponents were CHASE-based artificial agents fixed at sophistication level k = 0, 1 or 2 within 40-trial blocks; participants were told they were matched with other participants and a Turing-test-like check (datasets 1c and 2d) showed the bots were not distinguishable from human opponents.)

**Setting:** lab

**Stimuli:** numbers 1-3 on a circular display with dominance arrows; opponent's choice and numeric win/loss/tie feedback; points converted to CHF (3:1)

### Main results and effect sizes

- Level-0 rule: random-effects Bayesian model comparison favored action-frequency tracking over reward-based rules across all datasets (pooled PXP = 1 for human and for artificial opponents; human per dataset PXP = 0.49-0.81; artificial all > 0.99)
- CHASE outperformed ToMk, EWA-S, FP, RL and EWA across all nine datasets (whole-sample PXP = 1.00; artificial opponents PXP = 1.00; human opponents PXP > 0.99; individual datasets all PXP > 0.61; figure legend states > 0.85)
- Model recovery confusion matrix: CHASE uniquely identifiable; confusions only among EWA variants and RL
- Parameter recovery: r = 0.73 to 1 between generating and recovered parameters
- Posterior predictive checks (simulations with dataset 2e parameters): only CHASE reproduced within-block increases in the level-appropriate strategy against each bot level
- Against artificial opponents, final score (wins minus losses per trial) above chance at all opponent levels (k = 0: t(85) = 29.01; k = 1: t(85) = 14.71; k = 2: t(85) = 10.09; datasets 2d and 2e, n = 86) and declining with opponent sophistication (beta = -0.059, t(113.3) = -6.24)
- kappa = 3 in 79% of participants; about 78% inferred the correct level of each opponent (permutation threshold P < 0.05)
- Opponent-level belief updates (KL divergence) decreased within a game (beta = -0.038, t(84.4) = -20.6; linear mixed model)
- Higher inferred level k linked to slower responses controlling for opponent sophistication (dataset 2a: beta = 0.047, t(106.7) = 2.5; dataset 2e: beta = 0.032, t(47.8) = 2.1)
- Turing-test-like ratings did not differ between human and artificial opponents (overall D(54) = 0.14; per opponent D(324) = 0.10; datasets 1c and 2d, n = 54)
- Choice value (choice phase): positive activation in vmPFC/dmPFC and left dlPFC, deactivation in dACC (all PFWE < 0.05 SVC within Neurosynth theory-of-mind mask)
- Action prediction error (feedback): rTPJ, dACC, right dlPFC, right AI; deactivation in PCC
- Opponent-level belief update (KL divergence, feedback): bilateral TPJ, bilateral AI/vlPFC, dmPFC; deactivation in vmPFC; robust to controls for APE, reward, surprise and temporal trends
- gamma: no single-region activation correlate; higher gamma associated with stronger rTPJ seed connectivity to 11 of 15 social-brain ROIs (PFWE < 0.05), strongest with right AI, right dlPFC, left TPJ
- MVPA: level k decoded from whole-brain activity (balanced accuracy 39.19% choice, 43.33% feedback; chance 33%); BU decoded out of sample with LASSO-PCR (mean within-participant r = 0.82, 88% of participants r >= 0.5; pooled r = 0.49); social-brain voxels only r = 0.65; single ROIs left AI r = 0.38, dACC r = 0.24; voxel-level decoding explained 67.9% versus 34.8% variance for mean-ROI decoding
- Univariate and multivariate maps overlap in rTPJ and bilateral AI (PFDR < 0.05, 5,000 bootstraps)

**Effect sizes:**

- PXP (CHASE) > 0.61 for this dataset; performance decline beta = -0.059; BU decrease beta = -0.038; RT-level beta = 0.032; level decoding balanced accuracy 39.19% (choice) and 43.33% (feedback); BU decoding r = 0.82 (mean within-participant), r = 0.49 pooled, r = 0.65 social-brain voxels, r = 0.38 left AI, r = 0.24 dACC; variance explained 67.9% (voxel) vs 34.8% (mean-ROI); univariate ROI mean betas shown in Fig. 3 bar plots without numeric values

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (opponent) [social] |
| Source content | action (opponent's chosen action each round; win/loss/tie outcome shown but the winning level-0 rule tracks action frequencies, not rewards) [social] |
| Target type | other (opponent) [social] |
| Target content | state (mental state: opponent's level k of recursive reasoning / strategy) and action/policy (predicted next opponent action, derived from the level beliefs) [social] |

## Algorithmic level

**Winning model:** CHASE: level-0 attractions A(a)_t+1 = A(a)_t + alpha*(I(a) - A(a)_t); P(a|k=0) = softmax(beta*A); P(a|k>0) = softmax(Pi x ... softmax(Pi x P(a|k=0))) applied k times; likelihood over opponent levels L(k|a) = [P(a_opp|k=0), ..., P(a_opp|k=kappa-2)], distorted by L_hat = softmax(gamma*L); Bayesian update B(k)_t+1 = L_hat(k|a)_t*B(k)_t / sum_k L_hat*B; response P(a|kappa) = softmax(Pi x P(a|k) x B(k)); loss entries of Pi scaled by -lambda. 5 free parameters: alpha, beta, gamma, lambda, kappa. Belief update signal BU_t = KL(B_t || B_t-1).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating over a level-k cognitive hierarchy (delta-rule level-0 attractions, recursive softmax best response)

**Class:** opponent modeling / mentalizing: inference of the other's depth of recursive reasoning and prediction of their next action (best-response selection)

**MB / MF / Bayesian:** Bayesian (model-based inference over opponent levels; level-0 component is a delta rule)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha (attraction update / inverse forgetting rate for level-0 action-frequency tracking); beta (softmax inverse temperature, recursive reasoning and choice noise); gamma [S] (inverse temperature on the level likelihood, sensitivity to evidence about the opponent's level of sophistication; functions like a Bayesian learning rate for opponent-level beliefs); lambda (loss sensitivity, scales the -1 payoff entries); kappa [S] (own maximum level of sophistication / depth of mentalization, bounds the levels considered for the opponent). Mean fitted values are not reported in the main text (distributions in Supplementary Figs. 13-14, not accessible); the only value given is that kappa = 3 in 79% of participants (artificial-opponent datasets).

**Update rule (LLM generated):**

```text
Level-0 attractions (delta rule): A(a)t+1 = A(a)t + α × (I(a) − A(a)t) (equation (1), Methods, 'CHASE model', assumption A1). Level-0 choice: P(a|k = 0) = σ(A(a)|β) = exp(β × A(a)) / ∑a exp(β × A(a)) (equation (2)). Likelihood over opponent levels: L(k|a, κ) = [P(a = aOpp | k = 0), P(a = aOpp | k = 1), …] (κ−1 elements) (equation (4)). Belief update (the core update rule): B(k|a)t+1 = L(k|a)t × B(k)t / ∑k L(k|a)t × B(k)t (equation (5), Methods, 'CHASE model', assumption A3). Integrated best response: P(a|κ) = σ(Π × P(a|k) × B(k)) (equation (6)). Loss weighting: Πij = −λ if Πij = −1, Πij otherwise (equation (7)). Likelihood distortion: L̂(k|a) = σ(L(k|a)|γ) (equation (8)); "This distorted likelihood function is hence used in the BU in equation (5) in place of the undistorted likelihood L(k|a)". Five free parameters α, β, γ, λ, κ (Methods, 'Free parameters'). The trial-wise belief-update regressor is the KL divergence between successive belief distributions B(k).
```

**Social term (LLM generated):**

```text
The updated quantity is itself social: B(k) is the belief distribution over the opponent's level of recursive reasoning, updated by Bayes rule in equation (5), B(k|a)t+1 = L(k|a)t × B(k)t / ∑k L(k|a)t × B(k)t, from the likelihood of the observed opponent action under each level, L(k|a, κ) = [P(a = aOpp | k = 0), P(a = aOpp | k = 1), …] (equation (4)). The two social parameters enter as L̂(k|a) = σ(L(k|a)|γ) (equation (8); γ is "an inverse temperature parameter γ that captures the participant's sensitivity to evidence about the level of the opponent", described in the Results as having "an effect similar to a Bayesian learning rate") and as κ, the participant's own maximum level of sophistication bounding the levels considered for the opponent, in P(a|κ) = σ(Π × P(a|k) × B(k)) (equation (6)).
```

**Social parameter(s):** gamma: sensitivity to evidence about the opponent's level of recursive reasoning (governs the size of trial-wise opponent-level belief updates; correlated across participants with rTPJ functional connectivity); kappa: maximum depth of mentalization (highest level k the participant can represent for the opponent)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| CHASE (Cognitive Hierarchy Assessment; adaptive Bayesian level inference) | Bayesian belief updating over level-k cognitive hierarchy with delta-rule level-0 attractions and softmax response | 5 | AIC + random-effects Bayesian model selection (PXP) |
| ToMk (De Weerd et al. 2018 heuristic confidence-updating theory-of-mind model) | recursive level-k simulation with delta-rule confidence weights | not stated in main text | AIC + random-effects Bayesian model selection (PXP) |
| Self-tuning EWA (EWA-S) | experience-weighted attraction with change-detector and attention functions | 1 | AIC + random-effects Bayesian model selection (PXP) |
| Fictitious play (FP) | delta-rule tracking of opponent action frequencies with best response (CHASE with kappa = 1) | 2 | AIC + random-effects Bayesian model selection (PXP) |
| Reinforcement learning (RL) | delta rule on own rewarded actions (CHASE with kappa = 0, reward-based learning rule) | 2 | AIC + random-effects Bayesian model selection (PXP) |
| EWA (experience-weighted attraction) | hybrid RL/FP attraction updating | 3 | AIC + random-effects Bayesian model selection (PXP) |
| Level-0 learning-rule variants (preliminary comparison): action frequencies; experienced rewards; experienced + foregone rewards; action frequencies + rewards | delta-rule attraction updating | not stated in main text | random-effects Bayesian model selection (pooled PXP = 1 for action-frequency tracking) |

**Comparison metric:** AIC per participant and model, entered into random-effects Bayesian model selection (VBA toolbox); protected exceedance probability (PXP) reported per dataset and pooled

**Fitting method:** individual-level-fit (maximum likelihood: grid search plus MATLAB fminunc; one parameter set per participant across opponents; beliefs reset to uniform at each block)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: choice value, action prediction error, belief update); MVPA (SVM level decoding; LASSO-PCR out-of-sample BU decoding with leave-one-participant-out CV); seed-based functional connectivity (rTPJ seed to 15 social-brain ROIs, gamma as second-level covariate)

**Analysis type:** both

**Contrasts:**

- Choice value (CV) parametric modulator at choice: positive vmPFC/dmPFC, left dlPFC
- negative dACC
- Action prediction error (APE) at feedback: positive rTPJ, dACC, right dlPFC, right AI
- negative PCC
- Opponent-level belief update (BU, KL divergence) at feedback: positive bilateral TPJ, bilateral AI/vlPFC, dmPFC
- negative vmPFC
- gamma x mean feedback activation (second-level covariate): no significant region
- gamma x rTPJ seed connectivity at feedback: positive in 11 of 15 ROIs (PFWE < 0.05)
- MVPA: level k (SVM, balanced accuracy 43.33% at feedback) and BU (LASSO-PCR, r = 0.82) decoded out of sample

**Key regions:** Choice value in vmPFC/dmPFC and left dlPFC (dACC deactivation); action prediction error in rTPJ, dACC, right dlPFC and right AI (PCC deactivation); opponent-level belief update in bilateral TPJ, bilateral AI/vlPFC and dmPFC (vmPFC deactivation); gamma reflected in rTPJ connectivity with right AI, right dlPFC and left TPJ; whole-brain multivariate BU signature with consistent positive weights in bilateral AI, dorsal striatum and vlPFC and mixed patterns in rTPJ and dmPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, dlPFC, TPJ, insula, PCC/precuneus, STS, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Choice value (positive) vmPFC/dmPFC | 3 | 63 | 27 |
| Choice value (positive) left dlPFC | -31 | 3 | 58 |
| Choice value (negative) dACC | -1 | 12 | 51 |
| APE right TPJ | 48 | -49 | 27 |
| APE dACC | -7 | 21 | 48 |
| APE right dlPFC | 45 | 33 | 20 |
| APE right anterior insula | 36 | 24 | -5 |
| APE (negative) PCC | -1 | -49 | 20 |
| Belief update right TPJ | 51 | -43 | 16 |
| Belief update left TPJ | -58 | -46 | 37 |
| Belief update right AI/vlPFC | 39 | 27 | -2 |
| Belief update left AI/vlPFC | -46 | 24 | -5 |
| Belief update dmPFC | 6 | 51 | 44 |
| Belief update (negative) vmPFC | -4 | 45 | -9 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Philips Achieva; SPM12/SnPM, CONN, TDT, CanlabCore)

**Population:** healthy adults (university participant pool) (mean 23.44 +/- 2.57 years (all male); range not reported)

**Sample size:** N = 50 scanned (all male, age 23.44 +/- 2.57 years); 2 excluded for chance performance against the k = 0 bot; N = 48 analyzed

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- we applied our model only to one strategic setting (the RPS game) rather than to a general set of games or social situations that involve mentalization
- mentalization may encompass a broader range of dimensions, such as emotional empathy, beyond the ability to form higher-order beliefs
- future studies should test the extent to which the neural marker established here generalizes to other experimental settings assessing social interactions
- some participants reached a ceiling against highly sophisticated opponents, suggesting individual limits in reasoning depth
- the data distribution was assumed to be normal, but this assumption was not formally tested

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- all_models_tested (MEDIUM: ToMk and level-0 variant parameter counts not stated; EWA 'three free parameters' may or may not include beta); model_params (MEDIUM: no fitted means in main text); sample_size (LOW for per-dataset N: inferred from combined counts, see other_notes); task_description (MEDIUM: 'FP' nonzero-sum payoff details not described in main text); population_age_range (MEDIUM: only pooled means, no ranges); coordinates_peak (HIGH for the 14 peaks in the Fig. 3 legend; full cluster tables in Supplementary Tables 4-6 not accessible); analysis_type (HIGH: ROI/SVC primary with whole-brain MVPA and supplementary whole-brain univariate); population_age_range (MEDIUM: mean and SD only)

---

Study ID `91db4776f98d1a40f_s8` · [Open this study on the review website](../index.html#paper/buergi2026h)
