# Danwitz et al. (2025), Study 2 of 2

**Observational learning of exploration-exploitation strategies in bandit tasks**

Danwitz, L., & von Helversen, B. (2025). Observational learning of exploration-exploitation strategies in bandit tasks. Cognition, 259, 106124. https://doi.org/10.1016/j.cognition.2025.106124

2025 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2025.106124](https://doi.org/10.1016/j.cognition.2025.106124)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](danwitz2025a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether, in a higher-powered replication with stronger incentives to copy, observational learning in a restless bandit operates through value-shaping or decision-biasing (unconditional or copy-when-uncertain), whether participants emulate the observed exploration strategy, and whether copying depends on influencer type or similarity.

**Study focus (LLM generated):** Observational learning of exploration-exploitation strategies: higher-powered replication testing whether copying operates through value-shaping or decision-biasing, whether it is unconditional or uncertainty-conditional (copy-when-uncertain), whether observers emulate the observed agent's exploration policy, and whether they prefer to copy explorative or similar agents (Experiment 2)

**Task description:** Participants played a restless nine-armed bandit online, choosing one of nine on-screen boxes on each of 100 trials per block and immediately seeing the points it paid, across a training block, a first individual block, an exploitative and an explorative influencer block in counterbalanced order, and a second individual block. In the social blocks a frame highlighted the box the fictitious 'highly skilled' former player was about to choose on the upcoming trial, with sequences simulated to be either explorative (phi = 1.9) or exploitative (phi = -0.9) but matched on expected payoff, and the influencer's own payoffs were never shown.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the influencer's chosen option on each upcoming trial (actions only, no outcomes shown) |
| Target (learns about) | world; which of nine drifting options pays best, and self; own exploration policy (directed and random exploration shifted toward the observed agent's) |
| f, model | Kalman filter |
| θ, parameters | β (determination), φ (directed exploration), ρ (perseveration), λ_uvs (value-shaping copying bonus) |
| Y, fit to | choice behavior (trial-wise selection among the nine boxes); self-report ratings were collected and correlated with fitted parameters but were not themselves fit |

## Computational level

**Players:** Single agent (participant), dyadic per block (one observed influencer at a time; two influencer identities across blocks: explorative and exploitative, with block order counterbalanced as a between-subject factor). Observation is one-way and non-interactive: the influencer sequence was pre-generated and did not respond to the participant. No random-frame control block in this experiment.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Observational learning; Imitation; Emulation; Copy strategies; Individual versus social learning trade-off; Exploration and exploitation; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the current expected reward and uncertainty of each of nine drifting options from own outcomes via a Kalman filter, with the influencer's upcoming choice adding a value bonus (value-shaping) or biasing choice directly (decision-biasing).
- Inference: Inferring the observed influencer's exploration strategy (explorative vs exploitative) and adjusting one's own directed and random exploration toward it, tested indirectly through parameter shifts (emulation) and directly through self-ratings of the influencers' strategies.
- Action / policy: Selecting which box to open on each trial, balancing directed exploration (phi), random exploration (beta), perseveration and copying of the influencer's shown choice (lambda), and deciding when to copy (unconditionally vs when own policy uncertainty is high).

**Partner type:** artificial (Fictitious former players whose sequences were simulated with the Kalman SMEP model (explorative phi = 1.9, exploitative phi = -0.9, 95th percentile of simulated reward), described to participants as highly skilled.)

**Setting:** online

**Stimuli:** Nine boxes in a 3x3 grid mapped to the numeric keypad; numeric point rewards revealed after each choice; a highlight frame marking the influencer's upcoming chosen box; on-screen cumulative reward and trial counter; verbal block-level performance feedback (made harsher than in Experiment 1); end-of-study 5-point Likert self-reports on own and influencers' exploration tendency and on copying.

### Main results and effect sizes

- Unconditional value-shaping (uvs) was again the most frequently best-fitting model: of 230 subject-blocks (115 participants x 2 social blocks), uvs won 83, decision-biasing-when-uncertain 49, unconditional-decision-biasing 42, value-shaping-when-uncertain 32, asocial 24
- Participants earned more in the social (exploitative and explorative) than in the two individual conditions (t(342) = 10.14, d = 0.92); only 8 participants (6.9%) beat the influencers in the first and 14 (12.17%) in the second individual block
- No difference between influencer types on reward: condition interaction F(1,113) = 2.17, partial eta squared = 0.02; no effect of condition order (F(1,113) = 0.82, partial eta squared = 0.01) or block number (F(1,113) = 0.02, partial eta squared < 0.01)
- Choices matched the influencer far more than in the first individual block: explorative 57.53% of trials (SD = 23.88%; d = 1.41); exploitative 63.29% (SD = 24.58%; d = 1.28), against 36.71% and 37.33% in Experiment 1, so the manipulation to raise copying succeeded
- Emulation supported: participants were more directedly exploratory (phi = 0.11, SD = 0.16 vs 0.05, SD = 0.29; F(1,113) = 4.23, partial eta squared = 0.04) and less deterministic, i.e. more randomly exploratory (beta = 0.11, SD = 0.06 vs 0.17, SD = 0.11; F(1,113) = 31.69, partial eta squared = 0.22), and switched more (38.39, SD = 13.41 vs 29.32, SD = 14.12; F(1,113) = 107.73, partial eta squared = 0.49) with the explorative than the exploitative influencer
- No preference to copy either influencer on the copying parameter (explorative lambda M = 2.90, SD = 2.96; exploitative M = 2.98, SD = 3.50; F(1,113) = 0.15), so the Experiment 1 preference for the explorative influencer did not replicate; raw matches were higher in the exploitative condition (F(1,113) = 9.97, partial eta squared = 0.08)
- Copying declined over the two social blocks: matches (F(1,113) = 9.68, partial eta squared = 0.08) and lambda (F(1,113) = 6.28, partial eta squared = 0.05) were higher in the first than the second social block
- Self-report tracked the model: self-rated copying correlated with lambda (exploitative r(115) = .64; explorative r(115) = .63) and with actual matches (r(115) = .70 and .56); participants correctly rated the explorative influencer as more explorative (d = 0.32); self-rated exploration correlated with beta (r(115) = -.19) but not significantly with phi (r(115) = .14)
- No effect of the participant's own exploration tendency or of observer-influencer similarity: no correlation between the absolute phi difference and lambda (r(230) = .12) or reward (r(230) = .10); a marginal tendency for less deterministic participants to copy the explorative influencer more (beta x condition interaction)
- Exploratory subgroup analysis (Supplement 5): splitting on mean lambda, low copiers (n = 144 merged) preferred the explorative influencer (d = 0.27) while high copiers (n = 31 merged) preferred the exploitative one (d = -0.20), and the emulation effect on phi was carried by high copiers (d = 0.85 vs d = -0.17)

**Effect sizes:**

- d = 0.92 (social vs individual conditions on reward); d = 1.41 and d = 1.28 (matching with explorative and exploitative influencer vs first individual block); partial eta squared = 0.04 (phi, condition), 0.22 (beta, condition), 0.49 (switches, condition); partial eta squared = 0.02 (reward, condition), 0.01 (condition order), < 0.01 (block number); partial eta squared = 0.08 (matches, condition interaction) and 0.08 (matches, block number); partial eta squared = 0.05 (lambda, block number); d = 0.20 and d = -0.52 (reward and switches, second vs first individual block); d = 0.32 (rating the explorative influencer as more explorative); r(115) = .64 and .63 (self-rated copying with lambda); r(115) = .70 and .56 (self-rated copying with matches); r(115) = -.19 (self-rated exploration with beta) and .14 n.s. (with phi); r(230) = .12 and .10 (similarity in phi with lambda and reward); r(114) = .23, .50, .52, .50 (test-retest of reward, switches, phi, reaction time across individual blocks); supplement subgroup d values: phi -0.32 (low) and 0.88 (high), beta -0.54 (low) and -0.72 (high), lambda 0.23 (low) and -0.26 (high)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a fictitious former player, the 'influencer', described to participants as highly skilled) [social] |
| Source content | action/policy. The trial-wise datum is the influencer's chosen box for the upcoming trial, i.e. an ACTION. No outcome of the influencer was ever displayed, so no outcome information was available. Across trials that stream of actions expresses a POLICY (explorative vs exploitative), and the emulation test concerns learning at that policy level. [social] |
| Target type | joint - world (the nine bandit arms and their drifting reward values) AND self (the observer's own exploration policy) [non-social] |
| Target content | joint - (a) outcome/value: which option pays best, since the winning copying parameter enters the softmax as a bonus on the individually estimated VALUE of the observed option (value-shaping) rather than overriding choice; and (b) action/policy: the observer's own directed (phi) and random (beta) exploration tendency, which in this experiment DID shift toward the observed agent's tendency, which the authors read as evidence of emulation. [non-social] |

## Algorithmic level

**Winning model:** Kalman SMEP + unconditional value-shaping (uvs). Kalman filter/Bayesian mean tracker learning rule with softmax choice: P_i, t = softmax(beta * mu_pre_ct, t + phi * sigma_pre_i, t + rho * I[i = choice_t-1] + J * lambda_uvs), where J = 1 for the influencer's chosen option. 4 free parameters (beta, phi, rho, lambda_uvs); asocial blocks fit with 3 (beta, phi, rho).

**Family:** Kalman filter

**Family, as the paper names it (from the paper):** Kalman filter (Bayesian mean tracker) with softmax choice rule, plus additive uncertainty, perseveration and social bonus terms (Kalman SMEP, after Chakroun et al., 2020)

**Class:** belief updating with uncertainty-directed exploration and value-based action selection; social information enters as an additive value bonus on the observed action (value-shaping), a pseudo-reward mechanism rather than a direct choice override

**MB / MF / Bayesian:** Bayesian (the authors describe the Kalman SMEP as a model-based reinforcement learning model; it is a Bayesian belief-tracking model, not a model-free delta rule and not a full tree-search model-based RL)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Free (fit per participant per block): beta = determination / inverse random exploration, bounded positive (explorative condition M = 0.11, SD = 0.06; exploitative M = 0.17, SD = 0.11); phi = directed exploration bonus weighting posterior uncertainty (explorative M = 0.11, SD = 0.16; exploitative M = 0.05, SD = 0.29); rho = perseveration (no numeric condition means reported; shown only graphically in Supplement Figure S3); lambda_uvs [S] = value-shaping copying bonus on the observed option (explorative M = 2.90, SD = 2.96; exploitative M = 2.98, SD = 3.50). Fixed: zeta = 0.985, theta = 50, sigma_o = 4, sigma_D = 3.25, initial mu_j,1 = 50 and sigma_j,1 = 4. Priors: beta ~ Gamma(2,4), phi ~ N(0,5), rho ~ N(0,10), lambda ~ U(0,1) for decision-biasing models and lambda ~ N(0,10) for value-shaping models.

**Update rule (LLM generated):**

$$
\mu ^{post}_{ct,t} = \mu ^{pre}_{ct,t} + _t \cdot  \delta _t with \delta _t = r_t - \mu ^{pre}_{ct,t}
$$

**Social term (LLM generated):**

```text
P_{i, t} = softmax(β ⋅ μ̂^pre_{ct, t} + EB + PB + J • λ_uvs) (Eq. 11, uvs model), where the indicator function J equals 1 for the option chosen by the influencer and 0 for all other options, and λ_uvs [−Inf, Inf] is the copying bonus added to the observed option in the softmax decision rule (Section 4.1)
```

**Social parameter(s):** lambda_uvs [S]: unconditional value-shaping copying parameter, a constant bonus added inside the softmax to the individually estimated value of the option chosen by the observed influencer, so copying is most likely when the observed option is already close in value to the participant's own preferred option. Competing social parameters tested: lambda_udb (probability of directly adopting the observed choice regardless of one's own value estimates), and lambda_dbwu / lambda_vswu (the same mechanisms scaled by trial-wise policy uncertainty, the scaled Shannon entropy H_t of the individual choice probabilities). A second, non-parametric social effect is the shift in the asocial parameters phi and beta between influencer conditions, which the authors use as an indirect index of emulation.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| as (asocial baseline) | Kalman filter + softmax with exploration and perseveration bonuses (Kalman SMEP) | 3 | LOOIC; best-fitting for 24 of 230 subject-blocks |
| udb (unconditional decision-biasing) | Kalman SMEP with choice-probability mixture: POL_i, t = (1 - lambda_udb) * P_i, t + J * lambda_udb | 4 | LOOIC; best-fitting for 42 of 230 |
| uvs (unconditional value-shaping) - WINNER | Kalman SMEP with additive softmax bonus J * lambda_uvs on the observed option | 4 | LOOIC; best-fitting for 83 of 230 |
| dbwu (decision-biasing when uncertain) | Kalman SMEP with entropy-scaled choice mixture: POL_i, t = (1 - lambda) * H_t * P_i, t + J * H_t * lambda_dbwu | 4 | LOOIC; best-fitting for 49 of 230 |
| vswu (value-shaping when uncertain) | Kalman SMEP with entropy-scaled softmax bonus J * H_t * lambda_vswu | 4 | LOOIC; best-fitting for 32 of 230 |

**Comparison metric:** LOOIC (leave-one-out information criterion; Vehtari, Gelman & Gabry, 2017), computed for each participant in each social block; reported as counts of participants best fit by each model. No LOOIC values, weights or group-level exceedance probabilities are reported.

**Fitting method:** individual-level-fit (Bayesian MCMC in Stan; 4 chains, 5000 iterations each, first 1000 discarded as burn-in; beta, phi, rho fit freely per subject per block, plus lambda in the social blocks; no hierarchical pooling described; convergence checked with R-hat, 7 of 8611 estimates across both experiments in the range 1.005 < R-hat < 1.02, including one lambda in vswu and five beta values in dbwu in this experiment). simulate-and-compare additionally used for parameter and model recovery and to generate the influencer sequences.

**Fitted data:** choice behavior (trial-wise selection among the nine boxes); self-report ratings were collected and correlated with fitted parameters but were not themselves fit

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioural online study)

**Key regions:** N/A (no neuroimaging; behavioural online study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural; online

**Population:** healthy adults; psychology undergraduate students; online sample (mean 23.61 years (SD = 4.76); range not reported)

**Sample size:** N=115 analyzed (125 recruited; 7 excluded for performing worse than chance or choosing the same option throughout a block, 1 for failing the instruction check, 1 for choosing boxes in a fixed positional pattern). 80 female, 34 male, 1 non-binary. Mean age 23.61 years (SD = 4.76). Study duration mean 22.90 (unit not stated in the extracted text, presumably minutes). Psychology bachelor students at an anonymized institution, tested online, paid in course credit or 5 euro. Target n = 100. NOTE: the stated exclusions (7 + 1 + 1) leave 116 of 125, not the reported 115.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Experiment 2 preregistered at https://osf.io/tghbz/; the decision-biasing vs value-shaping model comparison was added at a reviewer's request and was not preregistered, the analyses on the determination parameter beta were not preregistered, the similarity mixed models deviate from the preregistered specification because of collinearity, and the Supplement 5 subgroup analyses are explicitly labeled exploratory)

**Code / repository:** not reported

**Limitations (from the paper):**

- A general limitation of model comparison is the possibility of a better model not included in the analysis (Wilson & Collins, 2019)
- While the model recovery confirmed that our comparisons were meaningful within the space of models considered, there is still some confusion between models indicating that some participants might be fit better by another model than the indicated one
- The indirect nature of our emulation test limits this study. While changes in exploration tendencies suggest emulation, future research should examine precisely how participants form representations of the observed agent's goals and strategies, and how deliberate these processes are
- However, we found evidence for emulation only in the second, but not in the first experiment
- unlike in these studies, in our study participants were only informed about influencer's actions, but not their outcomes
- However, in our setup, similarity was not very salient
- Moreover, the finding that there is much learning across blocks poses questions on our approach of using the participants' exploration parameter in one of the individual blocks as a measure of the individual tendency
- However, these results are purely exploratory and more research is necessary to disentangle these effects
- We are well aware that these subtyping results are highly explorative and we do not want to over interpret them
- looking at the parameter recovery analyses, it is possible that the model does not distinguish well between high values of lambda

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM. Condition means for beta, phi and lambda come from Table 6 and section 6.3.4; no numeric mean for the perseveration parameter rho is reported for this experiment, only a figure (Supplement Figure S3), whose note additionally labels the plotted parameters as those of the 'Kalman SMEP cwu' model rather than the winning uvs model, which is inconsistent with the text. | sample_size: MEDIUM. The reported exclusions do not sum to the reported final N; the paper's own text is the source of the inconsistency. Duration 'the study took 22.90' has no unit in the extracted text. | model_mb_mf: MEDIUM. The authors call the Kalman SMEP 'a model-based reinforcement learning model', but it is a Bayesian belief tracker with softmax choice; both labels are recorded. | learning_mode_description target: MEDIUM. Coding the target as jointly world and self reflects the two separately tested effects (value-level copying and policy-level emulation); the split is spelled out in the field rather than compressed. | main_result emulation claim: MEDIUM. The authors themselves note the emulation test is indirect and did not replicate Experiment 1. | effect_size: HIGH for the reported values, but note the paper gives partial eta squared for the ANOVAs and Cohen's d for the t-tests, and no effect size at all for some F tests.

---

Study ID `f09938f64926823aa_s2` · [Open this study on the review website](../index.html#paper/danwitz2025b)
