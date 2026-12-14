# Duff et al. (2026), Study 1 of 2

**The Role of Reinforcement Learning in Pragmatic Reasoning Tasks: Modeling and Validating the Sources of Individual Differences**

Duff, J., Mayn, A., & Demberg, V. (2026). The role of reinforcement learning in pragmatic reasoning tasks: Modeling and validating the sources of individual differences. Open Mind: Discoveries in Cognitive Science, 10, 336-390. https://doi.org/10.1162/opmi.a.341

2026 · peer-reviewed journal · [DOI: 10.1162/opmi.a.341](https://doi.org/10.1162/opmi.a.341)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](duff2026b.md)

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the poor performance and large individual differences seen in reference-game measures of pragmatic inference can be reproduced by a resource-rational model in which comprehenders start with simpler interpretation strategies and adapt through reinforcement learning.

**Study focus (LLM generated):** Pragmatic (Gricean) inference in a reference game modeled as resource-rational strategy adaptation via reinforcement learning; simulation of the ACT-R model fitted to the previously published human dataset of Mayn and Demberg (2026), explaining individual differences and trial-by-trial adaptation from variation in negative-feedback strength (F_NEG) and persistence

**Task description:** Re-analysis of Mayn and Demberg (2026): 228 participants each played 66 rounds of a pictorial reference game (12 simple, 12 complex critical trials, 35 unambiguous and 9 fully ambiguous fillers), selecting which of three shape-color icons a fictional speaker, restricted to a four-message bank, intended with a single-feature icon message; no trial feedback. The ACT-R model was first surveyed over a 20 x 10 grid of F_NEG and persistence values (5,000 simulated participants), then normal population distributions over both parameters were fitted to the human accuracy data and compared against simpler ACT-R variants and RSA mixture models.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self; internal success/failure of the attempted interpretive strategy (no external feedback in the Mayn & Demberg 2026 task) |
| Target (learns about) | self; the utility of literal vs first-order vs second-order interpretive strategies (depth of reasoning about the fictional speaker) |
| f, model | cognitive architecture (ACT-R) |
| θ, parameters | mu_F_NEG, sigma_F_NEG, mu_persistence, sigma_persistence (population hyper-parameters; all ACT-R mechanism settings, incl. utility learning rate α = 0.2, fixed) |
| Y, fit to | choice behavior (participant-level log-odds of target selection on simple and complex trials in each quarter of the experiment) |

## Computational level

**Players:** Single agent (participant as comprehender), fictional speaker (no live partner); simulated ACT-R agents in parallel

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Learning strategies, modalities and selection; Language and communication; Strategic and recursive reasoning; Intention and goal inference; Strategy arbitration and selection

**Agent goal:**

- Inference: Inferring which of three icons the speaker intended with an ambiguous single-feature message, by reasoning about the messages a literal or first-order speaker would have chosen
- Evaluation: Evaluating the utility (success versus time cost) of literal, first-order and second-order interpretive strategies from internal success or failure signals across trials
- Action / policy: Selecting which interpretive strategy to apply on each trial and when to disengage from a failing strategy or guess (persistence threshold)

**Partner type:** artificial (A fictional speaker whose single-feature icon messages were experimenter-generated under a four-message bank; no live partner)

**Setting:** unclear

**Stimuli:** abstract geometric icons (circle/square/triangle in red/green/blue) as referents; single-feature icons as messages; four-message bank (circle, triangle, red, green)

### Main results and effect sizes

- Across the F_NEG (0.50-10.00) x persistence (24-33) grid, simulated accuracy ranged 50-100% per condition with more target selections on simple than complex trials (Figure 4)
- Fitted population hyper-parameters (Table 3): mu_F_NEG = 1.04 [0.50, 1.78], sigma_F_NEG = 4.74 [4.08, 5.42], mu_persist = 24.56 [24.00, 25.37], sigma_persist = 6.86 [6.05, 7.66]
- A simulated sample of 228 agents reproduced the by-condition accuracy distribution of Mayn and Demberg (2026): simple 82.23% vs complex 59.94% (human: 72.1% vs 62.1%)
- Bayesian logistic regression on the simulated data (Table A.1): condition beta = -0.81 [-0.89, -0.72]; F_NEG beta = 0.65 [0.56, 0.74]; persistence beta = 0.77 [0.68, 0.86]; condition x F_NEG = -0.12 [-0.20, -0.04]; condition x persistence = -0.45 [-0.53, -0.37]; F_NEG x persistence = 0.29 [0.21, 0.37] (super-additive)
- Simulated adaptation: simple trials 71.35% (first quarter) to 88.10% (last quarter); complex 50.54% to 67.85%; the human data showed no improvement on simple trials (about 70% throughout), so the model over-predicts simple-trial adaptation
- Simulated RTs: correct responses slower on critical than unambiguous trials (log-normal beta = 0.289 [0.287, 0.292]) and slightly faster on complex than simple trials (-0.025 [-0.030, -0.019]) because of a larger share of quick lucky guesses
- LOO model comparison (Table 4): full ACT-R model ELPD_LOO = -4183.52 (SE 90.00) beat A2 fixed-F_NEG (-4566.29), B1 three-type RSA (-4568.20), B2 flexible RSA (-4569.39), A1 fixed-persistence (-4635.86) and A3 fully-fixed (-4701.21)

**Effect sizes:**

- Standardized regression coefficients (log-odds) with 95% HDPIs from Bayesian regressions on simulated data: F_NEG beta = 0.65, persistence beta = 0.77, interaction beta = 0.29; ELPD_LOO differences between models (full model about 383 ELPD units above the next best). No d, r or R-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (the outcome of one's own strategy execution; in the ACT-R model the reward is an internal signal, positive when a strategy yields a single referent and negative otherwise) [non-social] |
| Source content | outcome (success/failure of the attempted strategy); in the Mayn and Demberg (2026) task no trial feedback was given, so the only learning signal is the internal success/failure of each strategy [non-social] |
| Target type | self (the utility of one's own interpretive strategies); the strategies themselves differ only in how deeply they model the speaker, so what is adapted is the depth of mentalizing applied to a fictional speaker [non-social, with a social element] |
| Target content | action/policy (which interpretive strategy to apply) [non-social] |

## Algorithmic level

**Winning model:** Winning model in both LOO comparisons: the full ACT-R model. Interpretation strategies (A) literal, (B) first-order, (C) second-order are production-rule chains; ACT-R utility learning (a temporal-difference variant of reinforcement learning, Fu & Anderson 2006) updates the utility of the production that launched each strategy with a positive reward when the strategy returns a single referent and a negative reward of magnitude F_NEG otherwise; the highest-utility production (plus logistic noise) is selected; the cycle of strategy selection/rejection repeats until success or until internal time exceeds the persistence threshold, at which point the model guesses. Population-level normal hyper-distributions over F_NEG and persistence were fitted. Exact update equation not written in the paper; standard ACT-R/pyactr utility learning reconstructed (labelled reconstruction): U_i(n) = U_i(n-1) + alpha * [R_i(n) - U_i(n-1)], where R_i(n) = reward magnitude minus the time elapsed between production i firing and the reward (footnote 11: 'the length of the temporal offset between rule selection and reward is subtracted from these to yield the discounted reward'). Fixed settings: alpha = 0.2, utility noise scale 0.6, initial utilities for (A)/(B)/(C) = 5.0/-2.5/-5.0, retrieval threshold -1.0, strength of association 3.2, activation noise 0.15.

**Family:** cognitive architecture (ACT-R)

**Family, as the paper names it (from the paper):** ACT-R cognitive architecture with production-rule utility learning (temporal-difference variant of reinforcement learning; Fu & Anderson 2006), population hyper-parameters as normal distributions; alternatives were Rational Speech Act (Bayesian recursive-reasoning) mixture models

**Class:** resource-rational strategy selection: reinforcement learning of the utility of interpretive strategies (depth of reasoning about a speaker), with a time-based persistence threshold for giving up and guessing

**MB / MF / Bayesian:** MF (ACT-R utility learning is model-free reward-based updating of production utilities; the RSA alternatives are Bayesian)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Free (population hyper-parameters fitted by NUTS in pymc): mu_F_NEG = 1.04 [95% HDPI 0.50, 1.78]; sigma_F_NEG = 4.74 [4.08, 5.42]; mu_persistence = 24.56 [24.00, 25.37]; sigma_persistence = 6.86 [6.05, 7.66] (Table 3; distributions truncated to the simulated grid, F_NEG 0.50-10.00, persistence 24-33 ACT-R internal time units). Fixed: utility learning rate alpha = 0.2; utility noise scale 0.6; initial utilities strategy (A) 5.0, (B) -2.5, (C) -5.0; retrieval threshold -1.0; strength of association 3.2; activation noise 0.15; base-level learning and spreading activation at pyactr defaults. Strength of positive reward not explicitly stated (footnote 11 uses 5 as an illustrative parameterization). No parameter is social [S]: none.

**Social parameter(s):** None. The two individually varying parameters, F_NEG (strength of negative feedback / penalty for a failed strategy) and persistence (internal-time threshold before guessing), are explicitly domain-general. The social content lies in the strategy set (A literal, B first-order, C second-order reasoning about the speaker) whose utilities are learned, not in any parameter. In the RSA alternatives, the listener-type weights (L0/L1/L2) and the greediness alpha (Gamma a_alpha, b_alpha) describe depth of speaker modeling.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full ACT-R model (F_NEG and persistence both vary across the population) | ACT-R production-rule utility learning (temporal-difference variant of RL) with normal population hyper-distributions | 4 hyper-parameters (mu, sigma for F_NEG and persistence); inferred | ELPD_LOO = -4183.52 (SE 90.00); best |
| (A1) ACT-R with fixed persistence | ACT-R utility learning, only F_NEG varies | 3 (mu, sigma F_NEG; persistence center); inferred | ELPD_LOO = -4635.86 (SE 54.47) |
| (A2) ACT-R with fixed F_NEG | ACT-R utility learning, only persistence varies | 3 (F_NEG center; mu, sigma persistence); inferred | ELPD_LOO = -4566.29 (SE 107.14) |
| (A3) Fully-fixed ACT-R | ACT-R utility learning, no meaningful population variation | 2 (centers of F_NEG and persistence); inferred | ELPD_LOO = -4701.21 (SE 44.83) |
| (B1) Three-type RSA (Franke & Degen 2016) | Rational Speech Act mixture model (L0, L1, L2 listener types) with Gamma-distributed greediness alpha | type weights (2 free), a_alpha, b_alpha, sigma; ~5; inferred | ELPD_LOO = -4568.20 (SE 33.96) |
| (B2) Flexible three-type RSA (type weights vary by experiment quarter) | Rational Speech Act mixture model with quarter-specific type weights | type weights per quarter (8 free), a_alpha, b_alpha, sigma; ~11; inferred | ELPD_LOO = -4569.39 (SE 33.93) |

**Comparison metric:** Leave-one-out cross-validation: expected log predictive density (ELPD_LOO, PSIS-LOO via arviz) with standard errors; Pareto-k diagnostics used to judge reliability

**Fitting method:** group-level-fit (population hyper-parameters mu and sigma of F_NEG and persistence fitted by Bayesian NUTS sampling in pymc, 10,000 draws, marginalizing over individual participant values via a mixture over a 200-cell simulation grid; individual parameters are not estimated) combined with simulate-and-compare (ACT-R simulations of samples from the fitted population compared with human data)

**Fitted data:** choice behavior (participant-level log-odds of target selection on simple and complex trials in each quarter of the experiment)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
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

**Field of study:** Cognitive science

**Method:** computational modeling / simulation fitted to previously collected behavioral data (Mayn & Demberg 2026; testing modality of the original data not stated in this paper)

**Population:** healthy adults (Mayn & Demberg 2026 sample; details not given in this paper) (not reported in this paper)

**Sample size:** N = 228 human participants from Mayn and Demberg (2026) (subset who passed reference-game exclusion criteria and had not taken a Raven's-like test in the prior six months); demographics not reported in this paper. Plus 5,000 simulated agents (20 F_NEG x 10 persistence values x 25 runs) and a simulated sample of 228 agents

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (the simulation section carries no preregistration; only the subsequent experiment was preregistered)

**Code / repository:** not reported

**Limitations (from the paper):**

- our model as parameterized here does not easily explain this latter group [consistent literal respondents]
- even the participants sampled here with the lowest adaptation parameters would be predicted to adapt away from literal interpretation over the course of the experiment
- expected adaptation rates were closely matched to observed adaptation in complex trials, but on simple trials, expectations are far too high
- these aspects of the model's predictions cannot directly be validated against previous work, as we have no previous insight into the effects of these exact parameters
- while the particular assumptions [about the nature of effort] are sure to be incorrect in some way, we think they are a good place to begin
- this was a simplifying assumption
- in principle these parameters may be correlated in the population
- none of the procedures takes into account any differences in prior probability or salience across the referents
- we kept our focus here to a very simple task, which we assume is novel to our participants
- ACT-R does not lend itself to non-symbolic computation inside defined procedures

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description (source/target coding is my inference; the paper does not use this vocabulary; the social status of the target is ambiguous; MEDIUM); method (testing modality of the Mayn & Demberg 2026 data not stated here; MEDIUM); winning_model equation (reconstructed from standard ACT-R utility learning, not written in the paper; MEDIUM); all_models_tested n_params (hyper-parameter counts inferred from Appendix B descriptions; MEDIUM); model_params positive reward magnitude (only an illustrative value of 5 given in footnote 11; LOW); wc_rule8 (posterior-predictive style simulation comparisons exist, Figures 5-7 and Table A.1, but no formal PPC statistic; HIGH for Yes on the contract's 'or equivalent' wording); wc_rule1 (the experiment being scored is a re-used dataset designed by others; Yes on the basis that the reference game targets the process; MEDIUM); eligibility_flag social-context judgment (borderline; MEDIUM); sample_size demographics (not reported in this paper; HIGH that they are absent)

---

Study ID `034979572e0a4bbdc_s1` · [Open this study on the review website](../index.html#paper/duff2026a)
