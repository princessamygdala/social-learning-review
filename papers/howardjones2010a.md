# Howard-Jones et al. (2010)

**The neural mechanisms of learning from competitors**

Howard-Jones, P. A., Bogacz, R., Yoo, J. H., Leonards, U., & Demetriou, S. (2010). The neural mechanisms of learning from competitors. NeuroImage, 53(2), 790-799. https://doi.org/10.1016/j.neuroimage.2010.06.027

2010 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2010.06.027](https://doi.org/10.1016/j.neuroimage.2010.06.027)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do humans learn from a competitor's observed actions and outcomes in a competitive foraging task, and how does the brain represent the variables required for learning from competitors (the competitor's actions and the prediction error arising from the competitor's feedback)?

**Study focus (LLM generated):** Learning from a competitor: how a player uses a competitor's observed actions and observed outcomes to update the values of options in a competitive foraging task, and how the brain codes the competitor's action and the prediction error arising from the competitor's feedback. Single study (one sample, one task, one model fit).

**Task description:** Sixteen scanned participants alternated turns with a computer competitor in a 4-armed bandit foraging task adapted from Daw et al. (2006), each choosing one of four on-screen bandit boxes per turn (bandits 1-2 with a left-hand button, 3-4 with a right-hand button) and seeing the resulting points, first for their own choice and then for the competitor's. Bandit payoffs drifted over trials, so the player could exploit both their own and the competitor's feedback to track which bandit was currently best, competing for a GBP 50 prize awarded to whoever beat the competitor by the largest margin.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | **joint**: own reward outcome on the chosen bandit (self, non-social) and the competitor's observed choice and reward outcome (other, social framing; competitor is an algorithm) |
| Target (learns about) | world; the current payoff values of the four drifting bandits, i.e. which action to take or avoid next |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | m0 (initial action value), λ (value decay rate), θ (decay target), eta_p (learning rate for own feedback), eta_c (learning rate for competitor feedback) [all five fixed across players]; β (softmax inverse temperature, one per player) |
| Y, fit to | choice behavior (which of the four bandits the player selected on each trial) |

## Computational level

**Players:** Single agent (participant), dyadic (one automated computer competitor). Turn-taking and asymmetric: the player always moved first, then observed the competitor's choice and outcome. The competitor was an e-greedy algorithm (e = 0.25) whose difficulty had been calibrated in pre-scan pilot trials; participants knew the competitor's decisions were computer generated.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Learning strategies, modalities and selection; Modulators and contexts of learning; Competition; Observational learning; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting the expected payoff (action value m_i) of each of the four drifting bandits from the player's own reward prediction error and from the competitor's feedback (competitor's / egocentric prediction error).
- Action / policy: Selecting which bandit to sample next (softmax over action values), including learning to avoid the actions that produced the competitor's unexpected losses and choosing when to explore rather than exploit.

**Partner type:** artificial (A computer competitor following an epsilon-greedy rule (epsilon = 0.25, calibrated in pre-scan pilot trials); players knew the competitor's decisions were computer generated.)

**Setting:** lab

**Stimuli:** Four purple on-screen boxes representing bandits, which turned red when selected; integer point payouts (1-100) displayed in the center of the chosen bandit; running score boxes; two bar indicators showing the fraction of the 3 s decision window elapsed. No faces, avatars, or biological motion; the competitor's 'action' was conveyed only by a box changing color.

### Main results and effect sizes

- Model comparison by AIC favored variant 4, which allowed separate learning rates for the player's own and the competitor's feedback (AIC: variant 1 = 4884, variant 2 = 4358, variant 3 (Kalman filter, Daw et al. 2006) = 4392, variant 4 = 4353, variant 5 = 4883).
- Best-fitting group-level parameters of variant 4: m0 = 53.3, lambda = 0.89, theta = 54.1, eta_p = 0.87 (own feedback), eta_c = 0.72 (competitor's feedback); the authors read the similarity of the two rates as players learning 'only slightly less from the competitor's feedback than from their own'. No confidence intervals, standard errors, or statistical comparison of eta_p vs eta_c are reported.
- Observing the competitor's left vs right choices activated the player's right primary motor and dorsal premotor cortex (and the mirror pattern for right vs left), overlapping the regions active when the player made the same action themselves; conjunction-null ROI analysis in a 6 mm sphere at the player's motor-cortex peak was significant for left-handed (p_FWE-corr = 0.005) and right-handed (p_FWE-corr = 0.026) actions.
- Player's own prediction error (delta_p) correlated with nucleus accumbens activity bilaterally in the a priori ROI (right p_FWE-corr = 0.001; left p_FWE-corr = 0.001); no region correlated with the raw magnitude of the player's own points at p < 0.001 uncorrected.
- No region showed activity positively correlated with the competitor's prediction error (delta_c) at p < 0.001 uncorrected; the egocentric prediction error (delta_e = -delta_c) correlated with right nucleus accumbens activity in the ROI analysis (p_FWE-corr = 0.007), which the authors read as the phasic dopaminergic response coding delta_e rather than delta_c.
- delta_e also correlated with activity across regions associated with response inhibition: right IFG (peak Z = 3.37), right MFG (Z = 3.26), cingulate gyrus, globus pallidus pars externa, bilateral premotor cortex, left insula, left inferior parietal lobule, bilateral precuneus and left lateral OFC; unhypothesized activity in right frontopolar cortex (Z = 4.08), left cuneus and right parahippocampal gyrus survived p < 0.0001 uncorrected.
- Activity negatively correlated with the points won by the competitor was found in posterior medial frontal cortex (peak -2, 39, 35; Z = 3.79); no region correlated positively with the competitor's points.
- Exploratory (vs exploitative) choices by the player engaged right IFG and DLPFC, plus right precuneus, substantia nigra and subthalamic nucleus (surviving p < 0.0001 uncorrected); 17% of the players' selections were exploratory, against 36% reported for the comparable non-competitive task of Daw et al. (2006).
- Across participants, the proportion of exploratory selections correlated negatively with total reward earned (r = -0.74).
- Post hoc, right frontopolar delta_e-related activity (first eigenvariate of the peak voxel) correlated with a behavioral index of choosing an alternative to the competitor's newly chosen bandit (r = 0.53).
- Egocentric prediction error was higher before the player's exploratory than exploitative selections (unpaired t-test; no effect size reported); mean own reward preceding exploratory selections r_p = 59.8 vs 71.5 preceding exploitative selections.

**Effect sizes:**

- r = -0.74 (proportion of exploratory selections vs total reward earned, across participants); r = 0.53 (right FPC delta_e activity vs alternative-seeking behavior, post hoc, n = 16). Model comparison reported as raw AIC (4884 / 4358 / 4392 / 4353 / 4883 for variants 1-5). All imaging effects are reported as peak Z scores (range 3.13-5.11) with cluster extents, plus p_FWE-corr values for the a priori ROIs; no Cohen's d, eta-squared, R-squared, standardized beta or Bayes factors are reported anywhere in the paper or supplement.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (non-social; the player's own chosen bandit and its payoff) and other (social framing; the competitor, which was in fact an automated e-greedy algorithm the players knew was computer generated) [**joint**] |
| Source content | outcome (the player's own points, r_p; the competitor's points, r_c) and action/policy (which of the four bandits the competitor selected, signaled by a color change and coded by the hand that would have made it) [**joint**] |
| Target type | world (the payoff values of the four bandits, whose means drifted as a decaying Gaussian random walk) [non-social] |
| Target content | action/policy (action values m_i, i.e. which bandit to select next; in the dual-value formulation, an inhibitory value n_i attached to the competitor's losing actions) [non-social] |

## Algorithmic level

**Winning model:** Variant 4: delta-rule action-value learning with value decay and separate learning rates for own vs competitor feedback (m0, lambda, theta, eta_p, eta_c; plus one softmax beta per player). Own feedback: m_i <- m_i + eta_p*delta_p, delta_p = r_p - m_i. Competitor feedback: m_i <- m_i + eta_c*delta_c, delta_c = r_c - m_i. Decay each trial: m_i <- lambda*m_i + (1 - lambda)*theta. Choice: P(i) = exp(beta*m_i) / sum_j exp(beta*m_j). Fitted values m0 = 53.3, lambda = 0.89, theta = 54.1, eta_p = 0.87, eta_c = 0.72.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule action-value learning with exponential value decay toward a baseline, and a softmax choice rule

**Class:** prediction error learning, extended to vicarious/observational value updating from another agent's outcomes

**MB / MF / Bayesian:** MF (model-free; the winning model is a delta-rule action-value learner with no transition/state model). Variant 3, the losing Kalman-filter alternative, was Bayesian.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- m0 = 53.3 (initial action value); lambda = 0.89 (decay rate of action values); theta = 54.1 (value toward which unchosen action values decay); eta_p = 0.87 (learning rate for the player's own feedback); eta_c = 0.72 [S] (learning rate for the competitor's feedback); beta (softmax inverse temperature) was the only free parameter per player, all others fixed across players -- individual beta values are not reported. Competitor (task, not participant) parameters: e = 0.25 (e-greedy exploration); payoff drift lambda = 0.9836, theta = 50, diffusion SD sigma_d = 2.8, observation SD sigma_o = 4.

**Update rule (LLM generated):**

```text
m_i ← m_i + η δ_p, where δ_p = r_p − m_i (1); m_i ← m_i + η δ_c, where δ_c = r_c − m_i (2); m_i ← λ m_i + (1 − λ) θ (4); P(i) = exp(β m_i) / Σ_{j=1}^{4} exp(β m_j) (5); variant 4 uses different learning rates η_p and η_c in Eqs. (1) and (2) (Introduction and Materials and methods, 'Computational model', pp. 790-792)
```

**Social term (LLM generated):**

$$
m_i \leftarrow  m_i + \eta _c \delta _c, \delta _c = r_c - m_i
$$

**Social parameter(s):** eta_c [S] = 0.72, the learning rate applied to the prediction error arising from the competitor's feedback (delta_c = r_c - m_i), separate from eta_p = 0.87 for the player's own feedback. Its separation from eta_p is what makes variant 4 win the model comparison. In the Discussion's dual-value reformulation the corresponding social quantity is eta applied to the egocentric prediction error delta_e = -delta_c, updating an inhibitory value n_i for the competitor's losing actions.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Variant 1: single learning rate, no decay | Rescorla-Wagner / delta rule with softmax | 2 group-level (m0, eta) plus one beta per player | AIC = 4884 |
| Variant 2: single learning rate with value decay | Rescorla-Wagner / delta rule with decay and softmax | 4 group-level (m0, eta, lambda, theta) plus one beta per player | AIC = 4358 |
| Variant 3: Kalman filter model of Daw et al. (2006) | Kalman filter (Bayesian belief updating with a dynamic learning rate) | 6 group-level (m0, lambda, theta, sigma_0, sigma_d_hat, sigma_o_hat) plus one beta per player | AIC = 4392 |
| Variant 4 (WINNER): value decay plus separate learning rates for player's and competitor's feedback | Rescorla-Wagner / delta rule with decay, dual learning rates and softmax | 5 group-level (m0, lambda, theta, eta_p, eta_c) plus one beta per player | AIC = 4353 |
| Variant 5: separate learning rates for player's and competitor's feedback, no decay | Rescorla-Wagner / delta rule with dual learning rates and softmax | 3 group-level (m0, eta_p, eta_c) plus one beta per player | AIC = 4883 |
| Dual-value model (proposed in the Discussion; not separately fitted) | Rescorla-Wagner / delta rule with two value stores, m_i learned from own feedback and an inhibitory n_i learned from the egocentric prediction error (n_i <- n_i + eta*delta_e), choice driven by m_i - n_i | same as variant 4 | not fitted separately; the supplement gives an inductive proof that it produces identical choice probabilities and identical prediction errors to variant 4, so the two are behaviorally indistinguishable in these data |

**Comparison metric:** AIC (Akaike Information Criterion, AIC = -2 log L + 2k) computed on the pooled likelihood across all players

**Fitting method:** group-level-fit; maximum-likelihood estimation by Nelder-Mead simplex on the summed likelihood of all players' choices. Per-player fitting was attempted first but abandoned: it 'led to unreasonable estimates for the parameters (e.g. learning rates significantly above 1)', so all parameters were held constant across players except beta, which was free per player.

**Fitted data:** choice behavior (which of the four bandits the player selected on each trial)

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

**fMRI model type:** model-based fMRI (parametric regressors) -- delta_p, delta_c/delta_e, r_p, r_c, choice probability P(c_t) and choice type derived from the winning model, plus conjunction-null analysis and a priori ROI analyses

**Analysis type:** both (whole-brain SPM at p < 0.001 uncorrected with a 10-voxel extent threshold, with unhypothesized activity re-tested at p < 0.0001 uncorrected; plus a priori ROI analyses in bilateral nucleus accumbens 4 mm spheres at +/-10, 5.5, -4 and a 6 mm motor-cortex sphere for the action conjunction)

**Contrasts:**

- Player's left vs right (and right vs left) bandit selections -- handedness of own action (Supplementary Table 2)
- Observing competitor's left vs right (and right vs left) selections -- handedness of observed action (Supplementary Table 3
- right primary motor cortex and dorsal premotor)
- Conjunction null of player's own and observed competitor's action handedness, ROI 6 mm sphere at player's motor-cortex peak (left-handed p_FWE-corr = 0.005
- right-handed p_FWE-corr = 0.026)
- Parametric regressor: player's own reward magnitude r_p -- no suprathreshold activity at p < 0.001 uncorrected
- Parametric regressor: player's own prediction error delta_p -- dorsal striatum/caudate whole-brain (Supplementary Table 4)
- NAcc ROI right p_FWE-corr = 0.001, left p_FWE-corr = 0.001
- Parametric regressor: competitor's reward magnitude r_c -- no positive activity
- negative correlation in pMFC (-2, 39, 35
- Z = 3.79
- Supplementary Table 5)
- Parametric regressor: competitor's prediction error delta_c -- no positively correlated regions at p < 0.001 uncorrected
- Parametric regressor: egocentric prediction error delta_e = -delta_c -- right IFG, right MFG, cingulate, GPe, bilateral premotor, left insula, left IPL, bilateral precuneus, left lateral OFC, right FPC (Supplementary Table 6)
- right NAcc ROI p_FWE-corr = 0.007
- Choice type: exploratory vs exploitative selections by the player -- right IFG, DLPFC, right precuneus, substantia nigra, subthalamic nucleus (Supplementary Table 7)

**Key regions:** Observed competitor actions re-activate the player's own hand-specific primary motor and dorsal premotor cortex. Own-outcome prediction error (delta_p) in bilateral nucleus accumbens and dorsal caudate. Egocentric prediction error at the competitor's feedback (delta_e, high when the competitor unexpectedly loses) in right nucleus accumbens plus a response-inhibition network -- right IFG, right MFG, cingulate, globus pallidus pars externa, bilateral premotor, left insula, left inferior parietal lobule and left lateral OFC -- with right frontopolar cortex tracking the appraisal of alternatives. Competitor's low reward magnitude in posterior medial frontal cortex. Player's exploratory choices in right IFG, DLPFC, substantia nigra and subthalamic nucleus.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, dlPFC, STS, TPJ, dmPFC, ACC, hippocampus, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Nucleus accumbens ROI spheres (4 mm radius, from Neto et al. 2008) | 10 | 5.5 | -4 |
| Nucleus accumbens ROI spheres (4 mm radius, from Neto et al. 2008) | -10 | 5.5 | -4 |
| Motor-cortex conjunction ROI (6 mm sphere, left precentral gyrus) | -38 | -22 | 62 |
| Motor-cortex conjunction ROI (6 mm sphere, right precentral gyrus) | 38 | -15 | 45 |
| Cerebellum (L) | -8 | -73 | -13 |
| Lingual gyrus (L, BA17) | -10 | -85 | 3 |
| Primary motor cortex (R, BA4) | 28 | -28 | 68 |
| Primary somatosensory cortex (R, BA3) | 38 | -32 | 55 |
| Primary somatosensory cortex (R, BA2) | 50 | -25 | 44 |
| Putamen (R) | 30 | 0 | -7 |
| Cingulate (R, BA31) | 12 | -25 | 40 |
| Medial frontal gyrus (R, BA32) | 8 | 10 | 48 |
| Precuneus (L, BA7) | -16 | -72 | 40 |
| Lateral globus pallidus (R) | 22 | -9 | 6 |
| Premotor cortex (R, BA6) | 32 | 2 | 50 |
| Premotor cortex (R, BA6) | 14 | -5 | 63 |
| Thalamus (R) | 6 | -15 | 8 |
| Superior temporal gyrus/postcentral gyrus (R, BA22/43) | 55 | -7 | 8 |
| Middle occipital gyrus (R, BA18) | 18 | -89 | 14 |
| Lingual gyrus (R, BA18) | 18 | -76 | 6 |
| Primary somatosensory cortex (L, BA3) | -30 | -32 | 66 |
| Primary motor/somatosensory cortex (L, BA4/3) | -49 | -18 | 50 |
| Cerebellum (R) | 22 | -54 | -21 |
| Cuneus (R, BA17) | 14 | -89 | 12 |
| Primary motor cortex (L, BA4) | -38 | -22 | 62 |
| Lingual gyrus (L, BA17) | -6 | -93 | 1 |
| Middle occipital gyrus (L, BA18) | -22 | -89 | 12 |
| Anterior cingulate (L, BA24) | -2 | 25 | 1 |
| Cerebellum (L) | -20 | -52 | -29 |
| Primary motor cortex (R, BA4) | 38 | -15 | 45 |
| Supplementary motor area (R, BA6) | 10 | -30 | 66 |
| Cerebellum (R) | 20 | -66 | -34 |
| Middle frontal gyrus (R, BA8) | 22 | 27 | 39 |
| Precuneus (labelled R, BA19; x is negative as printed) | -18 | -82 | 39 |
| Primary motor cortex (R, BA4) | 24 | -20 | 60 |
| Anterior cingulate (R, BA25) | 4 | 3 | -10 |
| Subcallosal gyrus (L, BA25) | -6 | 1 | -10 |
| Caudate (L) | -18 | 27 | 2 |
| Inferior occipital gyrus (L, BA18) | -36 | -82 | -11 |
| Parahippocampal gyrus (L, BA19) | -40 | -45 | -4 |
| Inferior temporal gyrus (L, BA37) | -40 | -62 | -2 |
| Cerebellum (R) | 46 | -48 | -25 |
| Lingual gyrus (R, BA18) | 24 | -94 | -5 |
| Fusiform gyrus (R, BA37) | 34 | -43 | -11 |
| Premotor cortex (R, BA6) | 18 | 28 | 54 |
| Middle and superior frontal gyrus (L, BA11) | -38 | 54 | -10 |
| Cerebellum (R) | 20 | -64 | -42 |
| Precuneus (R, BA7/19) | 30 | -74 | 50 |
| Superior temporal gyrus (R, BA38) | 48 | 18 | -26 |
| Insula (L, BA13) | -38 | -44 | 20 |
| Cerebellum (R) | 8 | -80 | -36 |
| Thalamus (L) | -10 | -24 | 18 |
| Caudate (L) | -14 | -12 | 18 |
| Precuneus (L, BA19) | -42 | -76 | 42 |
| Precentral gyrus (R, BA44) | 52 | 8 | 16 |
| Globus pallidus/putamen (R) | 18 | -6 | -8 |
| Premotor cortex (R, BA6) | 38 | 12 | 49 |
| Paracentral lobule (L, BA5) | 0 | -41 | 67 |
| Inferior parietal lobule (L, BA40) | -36 | -48 | 56 |
| Primary somatosensory cortex (L, BA1) | -55 | -15 | 45 |
| Posterior medial frontal cortex (L, BA6/32) | -2 | 39 | 35 |
| Superior and middle frontal gyrus (R, BA10) | 20 | 68 | 18 |
| Inferior frontal gyrus (R, BA44) | 52 | 4 | 26 |
| Putamen (L) | -24 | 22 | 0 |
| Superior frontal gyrus (L, BA10) | -20 | 56 | 24 |
| Transverse temporal gyrus (L, BA41) | -48 | -20 | 10 |
| Middle temporal gyrus (L, BA21) | -64 | -28 | 0 |
| Superior temporal gyrus (L, BA42) | -58 | -28 | 18 |
| Middle temporal gyrus (R, BA22) | 68 | -32 | 2 |
| Superior temporal gyrus (R, BA21) | 66 | -24 | -4 |
| Cerebellum (R) | 28 | -40 | -50 |
| Primary motor cortex (labelled R, BA37 as printed) | 30 | -28 | 54 |
| Cingulate gyrus (R, BA24) | 4 | -10 | 28 |
| Precuneus (L, BA19) | -34 | -70 | 37 |
| Precuneus (R, BA7) | 22 | -59 | 60 |
| Inferior parietal lobule (L, BA40) | -48 | -37 | 41 |
| Cuneus (L, BA18) | -16 | -86 | 21 |
| Lingual gyrus (L, BA17) | -6 | -91 | 0 |
| Cerebellum (L) | -2 | -61 | -12 |
| Frontopolar cortex (R, BA10) | 34 | 62 | -1 |
| Premotor cortex (L, BA6) | -24 | -3 | 57 |
| Premotor cortex (R, BA6) | 34 | 2 | 35 |
| Cingulate gyrus (R, BA32/24) | 16 | 4 | 35 |
| Posterior lateral orbitofrontal cortex (L, BA47) | -38 | 35 | -3 |
| Insula (L, BA13) | -38 | 22 | 16 |
| Parahippocampal gyrus (R, BA35) | 24 | -15 | -24 |
| Anterior cingulate (R, BA25) | 2 | 6 | -7 |
| Middle temporal gyrus (R, BA21) | 51 | 2 | -32 |
| Middle temporal gyrus (L, BA21) | -63 | -24 | -9 |
| Anterior cingulate (R, BA32) | 17 | 30 | -8 |
| Cerebellum (R) | 38 | -68 | -35 |
| Putamen/globus pallidus (R) | 28 | -4 | -5 |
| Inferior frontal gyrus (R, BA9) | 60 | 7 | 29 |
| Middle frontal gyrus (R, BA9) | 48 | 29 | 32 |
| Substantia nigra (R) | 12 | -16 | -8 |
| Subthalamic nucleus (L) | -10 | -12 | -3 |
| Precuneus (R, BA7) | 18 | -64 | 44 |
| Inferior frontal gyrus (R, BA47) | 32 | 21 | -11 |
| Cerebellum (L) | -20 | -50 | -29 |
| Middle frontal gyrus (R, BA46) | 44 | 32 | 24 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (unpaid volunteers, incentivized by a competitive GBP 50 prize); no clinical or developmental subgroup (20-34 years; mean 25.5, SD 3.8)

**Sample size:** N = 16 healthy adults (8 male, 8 female), aged 20-34 years, mean age 25.5 (SD 3.8), all right-handed by the Edinburgh Handedness Inventory. All 16 completed both 30 min scanning sessions (150 trials each, 300 trials total). Separate pre-scan pilot trials with the same 16 players calibrated the competitor's e parameter (75 trials at each of e = 0.5, 0.25, 0).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper has no dedicated limitations section
- the following are the authors' own qualifications, quoted or closely paraphrased from the Methods and Discussion. Fitting a separate model to each player 'led to unreasonable estimates for the parameters (e.g. learning rates significantly above 1), which suggested that the amount of behavioral data from a single player was not sufficient to constrain the model'
- the dual-value model 'predicts the same behavior as the model described in the Introduction, and hence these two models are indistinguishable on the basis of our behavioral data'
- 'Future experimental paradigms may succeed in disentangling players' responses to the competitor's feedback and their subsequent decision, allowing such a prediction to be tested'
- 'The exact role of the neural representation of the competitor's actions in the player's brain cannot be determined from the present study, but would be an interesting area for future research'
- two interpretations of the delta_e / response-inhibition correlation are offered as 'not mutually exclusive' and are not distinguished by the data
- the pMFC result 'may also be attributable to increased conflict and the need to consider multiple and exploratory responses' rather than to error monitoring
- the 12 mm smoothing kernel was 'relatively large', 'reflecting our intention to make group inferences with 16 subjects'.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak (MEDIUM): the supplement labels its columns only 'Peak voxel coordinates' and never names the stereotactic space; MNI is inferred from the Methods statement that data were 'spatially normalised to the Montreal Neurological Institute template'. The right-IFG z value is a genuine main-text/supplement conflict, resolved in other_notes but flagged here as MEDIUM. Two verbatim label inconsistencies (a precuneus peak marked 'R' with negative x; a 'primary motor cortex' peak assigned BA 37) are reproduced as printed.
- model_params (MEDIUM for the reported means): m0, lambda, theta, eta_p and eta_c are single group-level point estimates, not per-participant means; per-participant beta values are never reported, so no mean beta can be given.
- effect_size (HIGH for what is present, but note the absence): only two Pearson r values are reported in the whole paper; everything else is Z scores, raw AIC and p values.
- model_mb_mf (MEDIUM): 'model-free' is our classification of a delta-rule action-value learner; the paper never uses model-based/model-free terminology.
- players / eligibility_flag (HIGH): the competitor being an algorithm is stated directly in the text.
- analysis_type (HIGH): both whole-brain and ROI analyses are explicitly described.
- learning_mode_description target coding (MEDIUM): coding the target as non-social 'world' is our judgment. The player learns bandit values, not anything about the competitor; the competitor is only a source. A reviewer who treats 'learning which action the competitor's failure marks as bad' as learning about the other's policy could code the target differently.
- study_focus_short (MEDIUM): the paper calls this competitive learning; 'observational' is our gloss for the competitor-feedback channel.

---

Study ID `6b9617f4869518b47_s1` · [Open this study on the review website](../index.html#paper/howardjones2010a)
