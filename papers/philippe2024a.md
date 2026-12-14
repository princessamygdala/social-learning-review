# Philippe et al. (2024)

**Neurocomputational mechanisms involved in adaptation to fluctuating intentions of others**

Philippe, R., Janet, R., Khalvati, K., Rao, R. P. N., Lee, D., & Dreher, J.-C. (2024). Neurocomputational mechanisms involved in adaptation to fluctuating intentions of others. Nature Communications, 15, 3189. https://doi.org/10.1038/s41467-024-47491-2

2024 · peer-reviewed journal · [DOI: 10.1038/s41467-024-47491-2](https://doi.org/10.1038/s41467-024-47491-2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does the brain adapt to and arbitrate between cooperative and competitive intentions attributed to another agent when the mode of interaction fluctuates over time without being explicitly signaled?

**Study focus (LLM generated):** Learning and tracking another agent's fluctuating intentions (cooperative vs competitive) during repeated strategic interaction when the mode of interaction is never signaled; arbitration between a cooperative and a competitive mentalizing expert.

**Task description:** Participants in the scanner played 163 trials of an iterated dyadic card-matching game, believing they were playing in real time against another person via a computer; on each trial they chose one of two cards and won 10 cents if their card color matched the other player's. Unbeknownst to them the other player was an algorithm that alternated, without any signal, between blocks of 10 cooperative trials (a coordination game, in which the algorithm tried to match them) and blocks of 13 competitive trials (a matching-pennies game, in which it tried to mismatch them).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (a partner/opponent believed to be human, in fact an algorithm); their card choices and stay/switch pattern, plus the jointly determined win/loss outcome |
| Target (learns about) | the other's fluctuating intention (cooperative vs competitive) and their next choice |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | eta1 (weight of the first-order prediction error), eta2 (weight of the second-order / influence prediction error), opponent temperature, controller slope β, controller bias δ, cooperative expert temperature, competitive expert temperature |
| Y, fit to | choice behavior (trial-by-trial binary card choices). Latent variables from the already-fitted winning model (reliability difference Delta, decision value, reward prediction error) were then entered as parametric regressors in the fMRI GLMs; the models were not fit to neural data or to response times. |

## Computational level

**Players:** Single agent (participant), dyadic (one 'other player', in fact an artificial agent presented as a human partner); the participant is never told whether the other is a partner or an opponent

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Learning strategies, modalities and selection; Uncertainty and change; Intention and goal inference; Strategic and recursive reasoning; Competition; Cooperation, collaboration and coordination; Strategy arbitration and selection; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which card color the other player will choose next, so as to match it; each influence-learning expert computes a decision value for staying on the same target and a reward prediction error at outcome.
- Inference: Inferring whether the other player currently intends to cooperate or compete: a controller computes the signed reliability difference (delta) between the cooperative and competitive experts plus an individual competitive bias (delta bias), and classifies each trial as cooperative or competitive.
- Action / policy: Selecting whether to stay on the previous card or switch, according to the expert-weighted decision value (consistent choice is optimal in the coordination game, random switching in matching pennies).

**Partner type:** artificial (Participants were told they played another person via a computer interface; in fact the other player was an algorithm that predicted the participant's choice from the two previous choices and outcomes and matched it (cooperative blocks of 10 trials) or mismatched it (competitive blocks of 13 trials).)

**Setting:** lab

**Stimuli:** Four playing cards on screen (two face-down for the other player, one black king and one red king face up for the participant); binary win/loss feedback shown as a one-euro coin or a crossed-out one-euro coin

### Main results and effect sizes

- Participants won more often in Cooperative blocks (mean 60%, reported std 1%) than in Competitive blocks (mean 44%, reported std 1%) (two-tailed Wilcoxon signed-rank, CI95 [0.10; 0.24])
- The 'Cooperativity signature of the AA' (participant wins then AA stays, or participant loses then AA switches) raised the probability of staying on the same target at t-1 (estimate = 0.05, CI [0.01; 0.09]) and t-2 (estimate = 0.05, CI [0.02; 0.08]) but not t-3; winning at t-1 raised staying (estimate = 0.16, CI [0.09; 0.24]), i.e. a win-stay/lose-switch tendency
- Random-effects Bayesian model selection on free energy favored the Mixed-intentions Influence model (two influence-learning experts arbitrated by a reliability-difference controller) over all competitors (protected exceedance probability pEP = 0.98)
- Only the Mixed-intentions Influence model, and not the cooperative or competitive expert alone, reproduced the effect of the AA's cooperativity signature on the probability to stay; each expert alone recovered only its own behavioral signature (competitive expert probability to stay 0.508, CI [0.499; 0.518]; cooperative expert 0.521, CI [0.512; 0.530])
- Behavior depended on the intention the controller attributed, not on the true block: main effect of arbitration valence on staying (estimate = 0.239, CI [0.142; 0.336]) and an arbitration valence x reward PE(t-1) interaction (estimate = 0.185, CI [0.037; 0.333]); the same interaction using the actual Cooperative vs Competitive block was absent (estimate = 0.007, CI [-0.056; 0.069])
- The controller's reliability difference was itself predicted by the AA's cooperativity signature at t-1 (estimate = 0.59, CI [0.393; 0.794]) and t-2 (estimate = 0.06, CI [0.003; 0.125]), by the last outcome (estimate = 1.99) and by the AA's switch at t-3 (estimate = -0.097)
- Removing the second-order mentalizing term from the influence model reduced the log-likelihood by 5.39% (CI [2.47; 8.31])
- Ventral striatum (14, 12, -2; Z = 5.08) and mPFC/vmPFC (6, 46, -6; Z = 4.46) tracked the signed reliability difference between the cooperative and competitive experts at decision time (whole-brain FWE cluster corrected); no region tracked the reverse contrast
- Reward prediction error at outcome engaged bilateral dorsal striatum (17, 6, -12; Z = 8.79 and -14, 3, -11; Z = 8.78), PCC (2, -35, 38; Z = 5.30) and bilateral angular gyrus/TPJ (45, -30, 47; Z = 4.71 and -54, -62, 39; Z = 4.34)
- Reward PE was encoded more strongly on trials the controller classified as competitive than cooperative in right dlPFC (35, 11, 36; Z = 4.41) and right angular gyrus/TPJ (50, -50, 32; Z = 4.32); no region showed the reverse, and a control GLM splitting trials by the true block rather than by the attributed intention showed no difference even at a lower threshold
- gPPI from a combined vmPFC + ventral striatum seed showed stronger coupling on competitive- than cooperative-classified trials with left IPS (-48, -44, 58; Z = 4.52) and right dlPFC (38, 34, 34; Z = 4.33); global and local network efficiency did not differ between the two classified modes (global efficiency T(26) = 0.75)
- The decision value from the winning model explained ventral striatum (6, 12, 0), bilateral dlPFC (-36, 33, 44 and 30, 24, 42) and MTG (65, -56, -8) activity better than the decision value from a simple RL model
- Absolute fit of the winning model was modest: balanced accuracy mean 62%, range 40-83% across participants

**Effect sizes:**

- Protected exceedance probability pEP = 0.98 for the Mixed-intentions Influence model in the main Bayesian model selection; pEP = 0.83 for the 'difference of unsigned decision value' definition of reliability among four candidate controller signals. R-squared = 0.21 (CI [0.10; 0.36]) for the group-level correlation between the two experts' choice probabilities; R-squared = 0.005 between the two experts' reliabilities; R-squared = 0.0045 between the cooperative and competitive components of the decision value. Balanced accuracy of the winning model: mean 62% (range 40-83%). Log-likelihood decrease of 5.39% (CI [2.47; 8.31]) when the second-order mentalizing term is removed. Behavioral regressions report marginal-effect 'estimates' with 95% CIs rather than standardized effect sizes: cooperativity signature t-1 estimate = 0.05 [0.01; 0.09]; t-2 estimate = 0.05 [0.02; 0.08]; winning t-1 estimate = 0.16 [0.09; 0.24]; arbitration valence estimate = 0.239 [0.142; 0.336]; valence x rPE(t-1) estimate = 0.185 [0.037; 0.333]; block type x rPE(t-1) estimate = 0.007 [-0.056; 0.069]; reliability-difference regression estimates 0.59 [0.393; 0.794], 0.06 [0.003; 0.125], 1.99, -0.097. Neuroimaging effects are reported as peak Z scores and cluster sizes (Z range 3.82-8.79). No Cohen's d, eta-squared, standardized beta, R-squared for the brain analyses, Bayes factor or odds ratio is reported anywhere in the paper or supplement.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the 'other player', in fact an artificial agent the participant believes is another participant) [social] |
| Source content | action/policy (the other's revealed card and its stay/switch pattern) AND outcome - **joint** (the win/loss is jointly produced: the participant wins only if both players choose the same color, so the outcome is non-social in its delivery, monetary, but jointly determined) [social] |
| Target type | other (the other player) [social] |
| Target content | state (mental state; the other's intention - cooperative vs competitive) AND action/policy (the other's next card choice, tracked as p*, the predicted probability the other plays a given target) [social] |

## Algorithmic level

**Winning model:** Mixed-intentions Influence model (two influence-learning experts, cooperative and competitive, arbitrated by a reliability-difference controller; 7 free parameters: eta1, eta2, opponent temperature, controller slope beta, controller bias delta, cooperative expert temperature, competitive expert temperature)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / temporal-difference reinforcement learning extended with a second-order influence (Taylor-expanded mentalizing) term, run as two parallel experts combined through a sigmoid mixture-of-experts controller

**Class:** prediction error learning with recursive belief attribution and dynamic arbitration between competing strategies (mixture of experts weighted by predictive reliability)

**MB / MF / Bayesian:** MB. The two experts hardcode the cooperative and competitive payoff matrices and carry an explicit second-order model of how the other updates in response to the participant's own actions, so learning is model-based rather than model-free. The authors never apply the MB/MF labels to their own model (they use the terms only when citing arbitration work in other domains), so this classification is inferred - MEDIUM confidence.

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- Seven free parameters, enumerated in the Supplementary Fig. 4 parameter-recovery caption: (1) weight of the first-order prediction error, eta1 - the learning rate on the other's action prediction error; (2) weight of the second-order prediction error, eta2 [S] - the mentalizing/influence term capturing how one's own actions shift the other's strategy, and the only term whose sign distinguishes the cooperative from the competitive expert; (3) opponent's temperature [S] - the inverse temperature attributed to the other's decision rule, used to invert the decision function and recover second-order beliefs p** and q**; (4) controller slope beta [S] - inverse temperature of the arbitration sigmoid over the reliability difference; (5) controller bias delta [S] - individual bias toward attributing competitive (delta > 0) or cooperative (delta < 0) intentions; (6) cooperative expert temperature [S]; (7) competitive expert temperature [S]. MEAN FITTED VALUES ARE NOT REPORTED anywhere in the paper or supplement. The supplement gives only a matrix of mean between-parameter correlations (Supplementary Table 1) and states explicitly: 'we do not interpret the value of these parameters'. Notable parameter covariations there include cooperative temperature with the weight of the first-order PE (r = -0.414, CI [-0.557; -0.272]), controller bias with the weight of the first-order PE (r = 0.275, CI [0.174; 0.376]) and opponent's temperature with the weight of the first-order PE (r = 0.270, CI [0.173; 0.367]).

**Update rule (LLM generated):**

```text
p*_{t+1} = p*_t + η_1 (P_t − p*_t) + η_2 2β p*_t (1 − p*_t)(Q_t − q**_t) in cooperative; p*_{t+1} = p*_t + η_1 (P_t − p*_t) − η_2 2β p*_t (1 − p*_t)(Q_t − q**_t) in competitive (Eq. 11); q*_{t+1} = q*_t + η_1 (Q_t − q*_t) + η_2 k_1 2β q*_t (1 − q*_t)(P_t − p**_t) (Eq. 12); q**_t = 1/2 − (1/2β) ln((1 − p*)/p*), p**_t = 1/2 + (1/2β) ln((1 − p*)/p*) in competitive, p**_t = 1/2 − (1/2β) ln((1 − q*)/q*) in cooperative (Eq. 13); controller: P^t_coop = 1 / (1 + e^{β(|V^t_coop| − |V^t_comp| − δ)}) (Eq. 26) (Supplementary Methods, 'Influence model' and 'Mixture of experts', fetched supplement)
```

**Social term (LLM generated):**

```text
η_1 (P_t − p*_t) is the action prediction error on the other's choice P_t against the predicted opponent strategy p*_t; ± η_2 2β p*_t (1 − p*_t)(Q_t − q**_t) is the influence (second-order mentalizing) term, where Q_t is the player's own action and q**_t 'the inferred probabilities that the opponent has of the player themself (second-order beliefs)'; the sign of this term is the only difference between the cooperative and competitive experts (Supplementary Eq. 11-13); controller Eq. 26 with bias δ
```

**Social parameter(s):** controller bias delta - each individual's standing tendency to attribute competitive rather than cooperative intentions to the other (delta > 0 competitive, delta < 0 cooperative); it was carried into the second-level fMRI analysis as a covariate in every GLM. Also social: the weight of the second-order prediction error eta2, the mentalizing term representing how one's own choices influence the other's future strategy, whose sign is the only thing that separates the cooperative from the competitive expert; and the opponent's temperature, the inverse temperature the participant ascribes to the other's decision rule. Mean fitted values for none of these are reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Mixed-intentions Influence model (Inf, 2 experts) - WINNER | influence learning (RL + second-order mentalizing term), mixture of experts | 7 | free energy -> random-effects BMS, pEP = 0.98 |
| Influence model, competitive version | influence learning (RL + second-order mentalizing term) |   | free energy -> random-effects BMS |
| Influence model, cooperative version | influence learning (RL + second-order mentalizing term) |   | free energy -> random-effects BMS |
| 1-ToM, mixed intentions (2 experts) | recursive Bayesian theory of mind (k-ToM, Devaine/Daunizeau) |   | free energy -> random-effects BMS |
| 1-ToM, competitive version | recursive Bayesian theory of mind (k-ToM) |   | free energy -> random-effects BMS |
| 1-ToM, cooperative version | recursive Bayesian theory of mind (k-ToM) |   | free energy -> random-effects BMS |
| Bayesian Sequence Learner (BSL), depth 2 | Bayesian sequence learning (Laplace-Kalman update) |   | free energy -> random-effects BMS |
| Bayesian Sequence Learner (BSL), depth 3 | Bayesian sequence learning (Laplace-Kalman update) |   | free energy -> random-effects BMS |
| Reinforcement learning (RL) | Rescorla-Wagner | 2 | free energy -> random-effects BMS |
| Win-Stay/Lose-Switch (WSLS) | heuristic |   | free energy -> random-effects BMS |
| Random Bias (RB) | heuristic |   | free energy -> random-effects BMS |
| Fictitious play (first order) | fictitious play (game-theoretic belief learning) |   | tested but reported as not passing the model recovery analysis; not included in the main comparison figure |
| Active inference (POMDP) | active inference / partially observable Markov decision process |   | tested but reported as not passing the model recovery analysis; not included in the main comparison figure |
| Hierarchical Gaussian Filter (HGF, 4 levels) | hierarchical Bayesian filtering |   | tested but reported as not passing the model recovery analysis; not included in the main comparison figure |
| Mixed-intentions Influence model with a static (fixed) arbitrator | mixture of experts with a fixed rather than dynamic weight |   | control BMS; the dynamic version still won |
| Mixed-intentions Influence model with three alternative controller signals (difference of unsigned PE; difference of signed PE; difference of entropy) | mixture of experts, alternative reliability definitions |   | BMS among four reliability definitions; 'difference of unsigned decision value' won with pEP = 0.83 |

**Comparison metric:** Free energy as a lower bound on model evidence (VBA toolbox), entered into a group-level random-effects Bayesian model selection that accounts for outliers and the number of free parameters; protected exceedance probability (pEP) reported.

**Fitting method:** individual-level-fit - each participant fitted separately using a variational Bayesian method (VBA toolbox, Daunizeau et al.), all priors left at toolbox defaults, free parameters chosen to minimize model free energy; followed by group-level random-effects Bayesian model selection across participants.

**Fitted data:** choice behavior (trial-by-trial binary card choices). Latent variables from the already-fitted winning model (reliability difference Delta, decision value, reward prediction error) were then entered as parametric regressors in the fMRI GLMs; the models were not fit to neural data or to response times.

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

**fMRI model type:** model-based fMRI (parametric regressors) with univariate GLMs (GLM0-GLM6, SPM12, DARTEL normalization, non-orthogonalized parametric modulators), plus a generalized psychophysiological interaction (gPPI) seed-to-voxel connectivity analysis and a graph-theoretic global/local efficiency analysis using the CONN toolbox. No MVPA, RSA or DCM.

**Analysis type:** whole-brain

**Contrasts:**

- Reliability difference Delta (= reliability of cooperative minus competitive expert) as a parametric regressor at decision time, GLM1: ventral striatum, mPFC/vmPFC, hippocampus, left superior frontal gyrus (whole-brain FWE cluster corrected). Reverse contrast (Rcomp - Rcoop): no region.
- Reward prediction error at outcome, GLM2 (collapsed over classified modes): bilateral dorsal striatum, PCC, bilateral angular gyrus/TPJ, bilateral cerebellum. Negative: no region.
- PE on trials classified competitive > trials classified cooperative, GLM2: right dlPFC, right angular gyrus/TPJ, medial superior frontal gyrus (Z = 4.41, 4.32, 3.82). Cooperative > competitive: no region.
- Same competitive > cooperative split using the TRUE block type rather than the model's classification, GLM3: no difference in activation even at a lower threshold (p > 0.01), and a paired t-test between the GLM2 and GLM3 contrasts favored the classification-based split (right angular gyrus 48, -50, 32
- right dlPFC 30, 8, 53
- left angular gyrus -33, -59, 44).
- GLM4, adding the trial-by-trial probability that the AA switches target as a non-orthogonalized nuisance regressor: right dlPFC (30, 9, 42) and angular gyrus (51, -50, 33) still show the competitive > cooperative PE effect, ruling out an explanation by the higher volatility of competitive blocks.
- gPPI, seed = combined vmPFC + ventral striatum from GLM1, at decision time, competitive-classified > cooperative-classified trials: left IPS, right dlPFC, cerebellum. Cooperative > competitive: one medial posterior cluster (4, -46, 16).
- Decision value of the two experts (GLM0): common ventral striatal activation for both experts
- direct comparison of the two experts' decision values yielded no separate region (P > 0.95 FWE cluster corrected). Common PE regions for the two experts: ventral putamen, anterior medial PFC, PCC, lateral OFC.
- GLM5 vs GLM6 (Supplementary Note 2): decision value for staying computed by the winning model vs by a simple RL model - ventral striatum, bilateral dlPFC and MTG were better explained by the winning model.

**Key regions:** Ventral striatum and vmPFC/mPFC track the controller's signed reliability difference between the cooperative and competitive experts at decision time. Reward prediction error at outcome engages dorsal striatum, PCC and bilateral angular gyrus/TPJ irrespective of which expert is favored. A right-lateralized dlPFC-TPJ/IPS network encodes prediction error more strongly on trials the controller classifies as competitive, and these regions show increased coupling with the vmPFC/ventral striatum controller seed on those same trials. Decision values and prediction errors of the two experts engage common, not separate, brain regions.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, TPJ, dlPFC, dmPFC, PCC/precuneus, striatum, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| GLM1, reliability difference Delta (Supplementary Table 2) - Ventral striatum | 14 | 12 | -2 |
| GLM1, reliability difference Delta - Left hippocampus | -32 | -44 | -2 |
| GLM1, reliability difference Delta - mPFC/vmPFC | 6 | 46 | -6 |
| GLM1, reliability difference Delta - Right hippocampus | 32 | -36 | 10 |
| GLM1, reliability difference Delta - Left superior frontal gyrus | -15 | -10 | 69 |
| GLM1, reliability difference Delta - Left ventral striatum (main text only, absent from Supplementary Table 2) | -13 | 7 | -6 |
| GLM2, reward prediction error at outcome (Supplementary Table 3) - Right dorsal striatum | 17 | 6 | -12 |
| GLM2, reward prediction error at outcome - Left dorsal striatum | -14 | 3 | -11 |
| GLM2, reward prediction error at outcome - Left cerebellum | -44 | -74 | -45 |
| GLM2, reward prediction error at outcome - Right cerebellum | 29 | -71 | -29 |
| GLM2, reward prediction error at outcome - Posterior cingulate cortex | 2 | -35 | 38 |
| GLM2, reward prediction error at outcome - Right angular gyrus/TPJ | 45 | -30 | 47 |
| GLM2, reward prediction error at outcome - Left angular gyrus/TPJ | -54 | -62 | 39 |
| LM2, reward prediction error at outcome - Right orbitofrontal cortex (main text only, absent from Supplementary Table 3) | 44 | 36 | -14 |
| x (main text only, absent from Supplementary Table 3; z = +8 is not an orbital coordinate, label likely wrong or a typo) | -44 | 52 | 8 |
| GLM2, PE competitive-classified > cooperative-classified (Supplementary Table 4) - Right dlPFC | 35 | 11 | 36 |
| etitive-classified > cooperative-classified - Right angular gyrus/TPJ (called 'IPS' at this coordinate in the main text) | 50 | -50 | 32 |
| GLM2, PE competitive-classified > cooperative-classified - Medial superior frontal gyrus | -2 | 30 | 47 |
| petitive-classified > cooperative-classified, Fig. 5b main-text coordinates (do not match Supplementary Table 4) - dlPFC | 30 | 9 | 42 |
| GLM2, PE competitive-classified > cooperative-classified, Fig. 5b main text - right TPJ | 51 | -50 | 33 |
| GLM2, ventral striatum ROI used for the Fig. 5c beta extraction - Right ventral striatum | 17 | 6 | -12 |
| GLM2, ventral striatum ROI used for the Fig. 5c beta extraction - Left ventral striatum | -14 | 3 | -11 |
| GLM2, Fig. 5c - Rostral anterior cingulate cortex | 6 | 42 | -3 |
| gPPI, seed vmPFC + ventral striatum, competitive-classified > cooperative-classified (Supplementary Table 5) - Left IPS | -48 | -44 | 58 |
| gPPI, competitive > cooperative - Right dlPFC | 38 | 34 | 34 |
| gPPI, competitive > cooperative - Left cerebellum/occipital | -38 | -78 | -26 |
| gPPI, competitive > cooperative - Midline cerebellum/occipital | -2 | -82 | -36 |
| gPPI, cooperative-classified > competitive-classified - Posterior midline (precuneus/PCC region, unlabeled in the table) | 4 | -46 | 16 |
| gPPI, main text only - Left TPJ (not present in Supplementary Table 5, which lists -48, -44, 58 instead) | -42 | -40 | 50 |
| GLM5, decision value for staying from the winning model (Supplementary Note 2) - Ventral striatum | 14 | 11 | -2 |
| GLM5 > GLM6, winning-model decision value better than RL decision value - Ventral striatum | 6 | 12 | 0 |
| GLM5 > GLM6 - Left dlPFC | -36 | 33 | 44 |
| GLM5 > GLM6 - Right dlPFC | 30 | 24 | 42 |
| GLM5 > GLM6 - Middle temporal gyrus | 65 | -56 | -8 |
| GLM2 vs GLM3, classified-intention split beyond true-block split (Supplementary Note 2) - Right angular gyrus | 48 | -50 | 32 |
| GLM2 vs GLM3 - Right dlPFC | 30 | 8 | 53 |
| GLM2 vs GLM3 - Left angular gyrus | -33 | -59 | 44 |
| GLM2 vs GLM3 - Left dlPFC (lower threshold, p < 0.01 FWE) | -39 | -2 | 26 |
| GLM4, volatility control - Right dlPFC | 30 | 9 | 42 |
| GLM4, volatility control - Right angular gyrus | 51 | -50 | 33 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adults (general community and university sample, Lyon, France); no clinical or patient group (20-40 years (M = 27, SD = 5.1))

**Sample size:** N = 31 (aged 20-40, M = 27, SD = 5.1; 17 women; sex self-reported, gender not collected). All screened for psychological or physical illness and head injury. No data were excluded from the behavioral analyses, but 3 participants who always attributed the same intention to the artificial agent were dropped from GLM2 (leaving 28 for the classified-trial fMRI contrasts; the graph-efficiency test reports T(26)). Each participant completed 163 trials; behavioral regressions used the 158 trials after the 5 random initialization trials. No statistical method was used to predetermine the sample size.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper has no dedicated limitations section
- the following are the authors' own statements, drawn from the Discussion, Methods and Supplementary Information. 'The fact that we did not observe that each expert is encoded in separate brain regions may be seen as a limitation, since the behavioral model assumes two "experts" learning in parallel'
- 'Other models (active inference, fictitious learning and Hierarchical Gaussian Filter) were also tested but did not pass the model recovery analyses, and are only reported in the Supp. Methods for completeness'
- 'Sex-based analyses were not performed because the n is relatively low to compare between men and women'
- 'No statistical method was used to predetermine the sample size'
- 'there are covariations between the free parameters of our generative model (mixed-intention influence learning). However, we do not interpret the value of these parameters'
- 'in our setting the only information that can be integrated by participants is their own choices, rewards and the history of the choices made by the other (i.e., AA)... The resulting complexity and uncertainty might reduce the benefit of model-based strategies... and might increase the use of simpler trial and error learning'
- 'an important limitation of the classical RL model is that it does not exploit higher-order structures such as interdependencies between different stimuli, actions, and subsequent rewards' (a limitation attributed to the competitor model rather than to their own).

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_mb_mf - MEDIUM. The authors never label their own model model-based or model-free; the MB classification is inferred from the hardcoded payoff matrices and the explicit second-order model of the other's updating.
- model_params - HIGH for the list of seven parameters (verbatim from the Supplementary Fig. 4 caption), but mean fitted values are genuinely absent from the paper and supplement; see cannot_find.
- all_models_tested (n_params) - LOW for every model except the winner (7, from Supplementary Fig. 4) and RL (2: alpha and beta, from Supplementary Eqs. 1-3). The paper never tabulates the number of free parameters per model.
- all_models_tested (membership and count) - MEDIUM. Methods say 11 models, Supplementary Note 1 says 16 others in Fig. 2b, the Fig. 2b caption names 10. The Methods also state that k-ToM depths one and two were run for each version, but no 2-ToM variant is named in the figure.
- coordinates_peak - MEDIUM overall. The supplementary tables are HIGH confidence and reproduced verbatim, but several main-text coordinates have no counterpart in those tables and one (-44, 52, 8, labeled left OFC) has a label inconsistent with its z value. Both sets are reported here with the discrepancy marked.
- analysis_type - MEDIUM. Recorded as whole-brain because every reported statistical map is whole-brain FWE cluster corrected. The gPPI seed (vmPFC + ventral striatum) was functionally defined from GLM1 rather than anatomically, and Fig. 5c extracts betas from 8 mm spheres on contrast peaks, but neither is the basis of an inferential ROI test.
- effect_size - MEDIUM. The paper reports marginal-effect estimates with CIs, R-squared values, protected exceedance probabilities, balanced accuracy and peak Z scores, but no standardized effect size in the conventional sense; the 'estimate' values are marginal effects on probability, not standardized coefficients.
- sample_size (fMRI subgroup) - MEDIUM. N = 31 for behavior and GLM1 is explicit; the 28 remaining for GLM2 after dropping 3 participants is stated as an exclusion but the resulting N is never printed, and one test reports T(26).
- model_mb_mf, model_family, model_class - the influence model is an RL model carrying a mentalizing term, so the family straddles the RL/game-theoretic boundary; recorded as RL-with-influence-term per the authors' own description ('Each expert model is an expanded RL model').

---

Study ID `03263fb86040dc999_s1` · [Open this study on the review website](../index.html#paper/philippe2024a)
