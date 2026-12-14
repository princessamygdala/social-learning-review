# Buergi et al. (2026), Study 9 of 9

**A neural signature of adaptive mentalization (dataset 2f)**

Buergi, N., Aydogan, G., Konovalov, A., & Ruff, C. C. (2026). A neural signature of adaptive mentalization. Nature Neuroscience, 29(4), 934-944. https://doi.org/10.1038/s41593-026-02219-x

2026 · peer-reviewed journal · [DOI: 10.1038/s41593-026-02219-x](https://doi.org/10.1038/s41593-026-02219-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](buergi2026a.md) · [Study 2](buergi2026b.md) · [Study 3](buergi2026c.md) · [Study 4](buergi2026d.md) · [Study 5](buergi2026e.md) · [Study 6](buergi2026f.md) · [Study 7](buergi2026g.md) · [Study 8](buergi2026h.md) · Study 9

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the neural signature of adaptive mentalization generalizes out of sample to an independent and demographically more diverse fMRI sample.

**Study focus (LLM generated):** Adaptive mentalization: trial-by-trial inference of an opponent's level of recursive reasoning (strategic sophistication) in repeated competitive games and flexible adjustment of one's own mentalization strategy

**Task description:** In the scanner, participants played nine 40-trial runs of classic three-action rock-paper-scissors, three runs against each CHASE-based artificial opponent level (k = 0, 1, 2; counterbalanced), believing they faced new human opponents in an adjacent lab. On each round they chose a number, then saw the opponent's choice and win/loss/tie feedback; the final score was converted to CHF at 3:1.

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
- Dataset 2f (bot, RPS-3, fMRI replication): CHASE best model (per-dataset PXP > 0.61; Fig. 2b)
- Univariate replication within discovery clusters: all clusters with P < 0.01 in the discovery sample replicated except dlPFC for SV and left TPJ for BU; spatial correlation of t maps across samples BU r = 0.72, APE r = 0.55, SV r = 0.42
- gamma-connectivity: 9 of 11 rTPJ connections replicated (Puncorrected < 0.05; not replicated: left amygdala, dACC)
- Pretrained BU neural signature applied without retraining: r = 0.67 (74% of participants r >= 0.5; permutation P < 0.0002)

**Effect sizes:**

- PXP (CHASE) > 0.61; cross-sample spatial correlation of t maps BU r = 0.72, APE r = 0.55, SV r = 0.42; pretrained BU signature r = 0.67 (74% of participants r >= 0.5)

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

**fMRI model type:** model-based fMRI (parametric regressors for CV, APE, BU; inference restricted to discovery-sample clusters, age and sex as covariates); MVPA (pretrained LASSO-PCR BU signature applied without retraining); seed-based functional connectivity (rTPJ seed, gamma covariate)

**Analysis type:** ROI

**Contrasts:**

- CV, APE and BU parametric modulators tested within the significant clusters from dataset 2e: all clusters with discovery P < 0.01 replicated except dlPFC (SV) and left TPJ (BU)
- gamma x rTPJ seed connectivity: 9 of 11 discovery connections replicated (Puncorrected < 0.05)
- left amygdala and dACC not replicated
- Pretrained BU neural signature: out-of-sample r = 0.67

**Key regions:** Replicated choice value in vmPFC/dmPFC (dACC deactivation); action prediction error in rTPJ, dACC, right dlPFC, right AI; belief update in rTPJ, bilateral AI/vlPFC, dmPFC (vmPFC deactivation); gamma-related rTPJ connectivity with most social-brain ROIs

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Philips Achieva; replication sample)

**Population:** healthy adults from the general population (control group of a clinical study; recruited via online ads) (mean 32 +/- 8.2 years (57% female); range not reported)

**Sample size:** N = 47 scanned (57% female, age 32 +/- 8.2 years, education 16 +/- 3.1 years; control group of a separate clinical study); 1 excluded; N = 46 analyzed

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

- all_models_tested (MEDIUM: ToMk and level-0 variant parameter counts not stated; EWA 'three free parameters' may or may not include beta); model_params (MEDIUM: no fitted means in main text); sample_size (LOW for per-dataset N: inferred from combined counts, see other_notes); task_description (MEDIUM: 'FP' nonzero-sum payoff details not described in main text); population_age_range (MEDIUM: only pooled means, no ranges); coordinates_peak (HIGH that none are in the main text; replication used discovery clusters, whose peaks are listed in the dataset 2e row); analysis_type (MEDIUM: ROI-restricted univariate plus whole-brain pretrained multivariate signature)

---

Study ID `91db4776f98d1a40f_s9` · [Open this study on the review website](../index.html#paper/buergi2026i)
