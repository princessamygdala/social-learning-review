# Nafcha et al. (2024)

**Asymmetric cognitive learning mechanisms underlying the persistence of intergroup bias**

Nafcha, O., & Hertz, U. (2024). Asymmetric cognitive learning mechanisms underlying the persistence of intergroup bias. Communications Psychology, 2, 14. https://doi.org/10.1038/s44271-024-00061-0

2024 · peer-reviewed journal · [DOI: 10.1038/s44271-024-00061-0](https://doi.org/10.1038/s44271-024-00061-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How social learning processes (prior beliefs, learning rates and group-level attribution) are shaped by social identity and thereby support the formation, maintenance and persistence of intergroup bias when interacting with ingroup and outgroup players.

**Study focus (LLM generated):** Intergroup bias in social learning: how prior beliefs, learning rates and group-level attribution of observed competitive (zapping) versus cooperative (avoiding) actions differ for minimal ingroup versus outgroup targets, and how these asymmetries sustain intergroup bias.

**Task description:** Participants played a 100-turn multiplayer 'star-harvest' grid-world game with four other on-screen players (in fact bots) in which each turn they could either move to collect stars or sacrifice the move to zap another player, sending that player to a time-out zone for three turns. After a minimal-group manipulation in which participants chose a team color, two co-players shared the participant's color (ingroup) and two had the other color (outgroup); bots were programmed either as 'zappers' (zap a player competing for a star) or 'avoiders' (move away instead), in homogeneous (all same behavior) or heterogeneous (mixed) conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other bot-players' observed actions (zap vs. avoid) plus their minimal-group color affiliation |
| Target (learns about) | each bot-player's likelihood to zap, and (via group-level attribution) the zap likelihood of that player's fellow group members |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Bias, Prior_In, Prior_Out, w_dist_star, w_dist_Target, w_zap_Target, LR_Zap_In, LR_Zap_Out, LR_Avoid_In, LR_Avoid_Out, At_Zap_In, At_Zap_Out, At_Avoid_In, At_Avoid_Out (hierarchical fit: group-level means and SDs, individual-level values extractable) |
| Y, fit to | choice behavior (trial-by-trial binary zap vs. no-zap decisions, restricted to turns on which the participant shared a row or column with another player and could therefore zap) |

## Computational level

**Players:** Single agent (participant), multi-target (4 bot co-players: 2 ingroup, 2 outgroup in the group conditions; 4 differently colored bots in the neutral conditions)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Social exchange; Self in the social world; Prejudice and intergroup bias; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Intention and goal inference; Collective foraging and resource sharing; Social identity

**Agent goal:**

- Prediction: Predicting each of the four bot-players' likelihood to zap (PlayerZap belief updated by prediction error with separate learning rates for ingroup/outgroup zaps and avoidances, plus group-level attribution updates to the other member of the same color).
- Inference: Inferring whether each player is a zapper or an avoider and what their intentions are (post-task ratings of selfish intent to gain stars and harmful intent to prevent others from gaining stars), with attribution from one group member to another.
- Action / policy: Deciding on each turn whether to zap a target player or to move and collect stars, modeled as a logistic decision rule over group prior, zap bias, learned zap belief and situational distances.

**Partner type:** artificial (Four bot-players programmed as zappers (zap a competitor sharing their row/column when competing for a star) or avoiders (move away instead); participants were told they would play with four other players but were not told whether these were humans or bots, and were not debriefed about the mild deception.)

**Setting:** online

**Stimuli:** Colored square avatars on a 10x10 grid, stars, pink zapping rays, time-out zone; post-task star-allocation and intention-rating scales

### Main results and effect sizes

- Zapping rate depended on bot-player group identity, with outgroup > neutral > ingroup, persisting even in the all-avoiders condition (F(2, 1011.76) = 179.38, partial eta-squared = 0.26, 95% CI [0.22, 0.30])
- Zapping rate depended on bot-player behavior, with zappers zapped more than avoiders (F(1, 1400) = 77.84, partial eta-squared = 0.052, 95% CI [0.032, 0.077]); no significant interaction effects in the aggregate zap-rate analysis
- Exploratory time-bin analysis, homogeneous conditions: group effect (F(1, 1798) = 48.5, partial eta-squared = 0.012, 95% CI [0.01, 0.02]), time-bin effect (F(1, 1798) = 9.49, partial eta-squared = 0.002, 95% CI [0.003, 0.006]), no behavior effect (F(1, 1798) = 2.94, partial eta-squared = 0.002), time-bin x behavior interaction (F(2, 1798) = 5.27, partial eta-squared = 0.001, 95% CI [0.0001, 0.004])
- Exploratory time-bin analysis, heterogeneous conditions: group effect (F(1, 1798) = 29.3, partial eta-squared = 0.014, 95% CI [0.01, 0.03]), time-bin effect (F(1, 1798) = 6.23, partial eta-squared = 0.003), behavior effect (F(2, 1798) = 4.6, partial eta-squared = 0.002), no time-bin x behavior interaction (F(2, 1798) = 0.06, partial eta-squared < 0.0001)
- Path-crossing (moving into a zappable position): group identity effect (F(2, 1012) = 6.65, partial eta-squared = 0.013, 95% CI [0.002, 0.03]) and bot behavior effect (F(1, 1983.5) = 4.21, partial eta-squared = 0.002); participants cross-pathed more with ingroups and with avoiders
- Post-task star allocation, homogeneous conditions: more stars to ingroup than outgroup bots (F(1, 1798) = 475.9, partial eta-squared = 0.34, 95% CI [0.26, 0.38]); group x behavior interaction (F(1, 1798) = 11.9, partial eta-squared = 0.013)
- Post-task star allocation, heterogeneous conditions: group identity effect (F(2, 910) = 82.16, partial eta-squared = 0.15, 95% CI [0.11, 0.19]), behavior effect (F(1, 910) = 43.85, partial eta-squared = 0.045), group x behavior interaction (F(2, 910) = 5.24, partial eta-squared = 0.011), with zappers and avoiders treated alike only in the outgroup
- Post-task selfish-intention ratings: ingroups rated more selfish than outgroups (F(2, 1012) = 17.85, partial eta-squared = 0.03), zappers more selfish than avoiders (F(1, 1105.9) = 14.09, partial eta-squared = 0.01), higher in heterogeneous conditions (F(1, 674) = 6.84, partial eta-squared = 0.01)
- Post-task harm-intention ratings: zappers rated as more harmful than avoiders (F(1, 1196.8) = 341, partial eta-squared = 0.22, 95% CI [0.18, 0.26]); higher in heterogeneous than homogeneous conditions (F(1, 674) = 55.12, partial eta-squared = 0.08, 95% CI [0.04, 0.11])
- Model comparison favored the full prior + learning + attribution (PLA) model (WAIC = 4206.67, Akaike weight = 0.92) over prior + learning (PL: WAIC = 4211.63, dWAIC = 4.95, dSE = 5.66, weight = 0.08) and prior-only (P: WAIC = 4251.06, dWAIC = 44.39, dSE = 12.44, weight << 0.01)
- Three group-identity asymmetries in fitted PLA parameters: outgroup zap prior higher than ingroup prior (Prior_out - Prior_in mean = 0.75, 89% HDI [0.55, 0.96]); zap learning rates higher than avoid learning rates within each group (ingroup mean difference = 0.49, 89% HDI [0.03, 0.99]; outgroup mean difference = 0.63, 89% HDI [0.35, 0.92]); zap learning rate higher for outgroup than ingroup (mean difference = 0.13, 89% HDI [-0.27, 0.60]) while avoid learning rates were equivalent (mean difference = 0, 89% HDI [-0.34, 0.31]); attribution of avoidance higher for ingroup than outgroup (mean difference = 0.16, 89% HDI [-0.06, 0.44])
- Decision-rule weights: target player's estimated zap probability positively predicted zapping (w_TargetZap mean = 0.89, 89% HDI [0.53, 1.22]); distance from target negatively predicted zapping (89% HDI [-2.23, -1.46]); overall negative zap bias (Bias mean = -1.01, 89% HDI [-2.86, 0.90]) Correction: of the three group-identity asymmetries recorded here, only the outgroup prior and the difference between zapping and avoiding have intervals excluding no difference. The outgroup against ingroup updating difference and the attribution difference do not, and the paper’s own wording is that they tended to differ. [corrected 2026-09-30]

**Effect sizes:**

- Partial eta-squared throughout the behavioral analyses: group identity on zap rate 0.26 [0.22, 0.30]; bot behavior on zap rate 0.052 [0.032, 0.077]; path-crossing group 0.013, behavior 0.002; star allocation homogeneous group 0.34 [0.26, 0.38], interaction 0.013; star allocation heterogeneous group 0.15 [0.11, 0.19], behavior 0.045, interaction 0.011; selfish-intent group 0.03, behavior 0.01, homogeneity 0.01; harm-intent behavior 0.22 [0.18, 0.26], homogeneity 0.08 [0.04, 0.11]; time-bin analyses 0.001-0.014. Model comparison reported as WAIC, dWAIC, dSE and Akaike weights; parameter effects as posterior means with 89% HDIs (no standardized effect size). No p-values reported here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four bot co-players) and social structure (their ingroup/outgroup minimal-group color) [social] |
| Source content | action/policy (observed zap vs. avoid actions when a zap was possible) [social] |
| Target type | **joint** - other (the individual bot-player who acted) and group (that player's group members, via the group-level attribution mechanism) [social] |
| Target content | action/policy (the target player's likelihood to zap) [social] |

## Algorithmic level

**Winning model:** PLA model: prior + delta-rule learning + group-level attribution. Logistic decision rule p(zap) = Logit(Bias + Prior_in/Prior_out + w_StarDist*StarDist + w_TargetDist*TargetDist + w_TargetZap*TargetZap); belief update PlayerZap(t+1) = PlayerZap(t) + LR_Zap_In/Out*(1 - PlayerZap(t)) for observed zaps and + LR_Avoid_In/Out*(0 - PlayerZap(t)) for observed avoidances; a parallel update with attribution rates At_Zap_In/Out and At_Avoid_In/Out applied to the acting player's group members (OthersZap). 14 group-level parameters.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning with a logistic (softmax-type) choice rule, fitted as a hierarchical Bayesian model

**Class:** prediction error learning with group-level generalization (attribution) of observed actions, feeding a weighted-sum action selection rule

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Priors/decision rule: Bias (mean -1.01, 89% HDI [-2.86, 0.90]); Prior_In [S] (mean -0.87, 89% HDI [-2.76, 0.98]); Prior_Out [S] (mean -0.12, 89% HDI [-1.99, 1.76]); w_dist_star (Table 2 mean 0.03, 89% HDI [-0.04, 0.58]; main text reports this mean as 0.26 - see flagged_fields); w_dist_Target (Table 2 mean -0.18, 89% HDI [-2.23, -1.46]; main text reports this mean as -1.84 - see flagged_fields); w_zap_Target (mean 0.89, 89% HDI [0.53, 1.22]). Learning rates: LR_Zap_In [S] (mean 0.71, 89% HDI [0.27, 1.00]); LR_Zap_Out [S] (mean 0.84, 89% HDI [0.55, 1.00]); LR_Avoid_In [S] (mean 0.08, 89% HDI [0.00, 0.42]); LR_Avoid_Out [S] (mean 0.13, 89% HDI [0.02, 0.27]). Group-level attribution rates: At_Zap_In [S] (mean 0.19, 89% HDI [0.00, 0.60]); At_Zap_Out [S] (mean 0.22, 89% HDI [0.01, 0.48]); At_Avoid_In [S] (mean 0.14, 89% HDI [0.00, 0.44]); At_Avoid_Out [S] (mean 0.02, 89% HDI [0.00, 0.06]). All Rhat values 0.9998-1.0020. Values are posterior means of group-level parameters (Table 2).

**Update rule (LLM generated):**

```text
PlayerZap(t+1) = PlayerZap(t) + { LR_Zap^{In/Out} · (1 − PlayerZap(t)) [observed zap]; LR_Avoid^{In/Out} · (0 − PlayerZap(t)) [observed avoidance] } (Eq. 2, Methods 'Learning mechanism'); OthersZap(t+1) = OthersZap(t) + { At_Zap^{In/Out} · (1 − OthersZap(t)); At_Avoid^{In/Out} · (0 − OthersZap(t)) } (Eq. 3, Methods 'Group-Attribution'); p(Zap) = Logit(Bias + Prior_in/Prior_out + w_StarDist · StarDist + w_TargetDist · TargetDist + w_TargetZap · TargetZap) (Eq. 1)
```

**Social term (LLM generated):**

```text
Prior_in / Prior_out enter the decision rule p(Zap) = Logit(Bias + Prior_in/Prior_out + ...) (Eq. 1); the learned belief PlayerZap(t) about the target's zap likelihood enters as w_TargetZap · TargetZap (Eq. 1); learning rates LR_Zap^{In/Out}, LR_Avoid^{In/Out} (Eq. 2) and attribution rates At_Zap^{In/Out}, At_Avoid^{In/Out} (Eq. 3) are indexed by the target's group membership (Methods, Eqs. 1-3)
```

**Social parameter(s):** Prior_In / Prior_Out: group-identity-dependent prior likelihood of zapping a target based on ingroup versus outgroup color alone, independent of that target's behavior (outgroup prior higher than ingroup prior). LR_Zap_In/Out and LR_Avoid_In/Out: separate learning rates for updating beliefs about a target's zap likelihood from observed zaps versus avoidances, split by the target's group membership (zap learning rate highest for outgroup targets). At_Zap_In/Out and At_Avoid_In/Out: group-level attribution rates governing how strongly one player's observed zap or avoidance updates beliefs about that player's other group members (attribution of avoidance was near zero for outgroups, meaning outgroup cooperative acts did not generalize).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| P (prior only) | logistic decision rule with group-identity priors, no learning | not stated in paper; inferred 5 group-level parameters (Bias, Prior_in, Prior_out, w_StarDist, w_TargetDist); reported pWAIC (effective parameters) = 155.24 | WAIC = 4251.06 (SE 87.15), dWAIC = 44.39, dSE = 12.44, Akaike weight << 0.01 |
| PL (prior + learning) | Rescorla-Wagner delta rule + logistic decision rule | not stated in paper; inferred 10 group-level parameters (adds LR_Zap_In, LR_Zap_Out, LR_Avoid_In, LR_Avoid_Out, w_TargetZap); reported pWAIC = 178.47 | WAIC = 4211.63 (SE 87.13), dWAIC = 4.95, dSE = 5.66, Akaike weight = 0.08 |
| PLA (prior + learning + group-level attribution) - WINNING | Rescorla-Wagner delta rule with group-level generalization + logistic decision rule | not stated in paper; inferred 14 group-level parameters (adds At_Zap_In, At_Zap_Out, At_Avoid_In, At_Avoid_Out); reported pWAIC = 193.92 | WAIC = 4206.67 (SE 86.98), dWAIC = 0, Akaike weight = 0.92 |

**Comparison metric:** WAIC (with SE, dWAIC, dSE, pWAIC and Akaike weights), computed via the 'rethinking' R package

**Fitting method:** group-level-fit (hierarchical Bayesian fitting in Stan via rstan, Hamiltonian Monte Carlo; group-level parameter means and standard deviations fitted, with individual-level parameters extractable; weakly informative normal priors centered on 0, linear scale for weight and prior parameters and logit scale for priors, learning rates and attribution rates; non-centered parameterization of varying effects using a Cholesky decomposition of the correlation matrix)

**Fitted data:** choice behavior (trial-by-trial binary zap vs. no-zap decisions, restricted to turns on which the participant shared a row or column with another player and could therefore zap)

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

- N/A (no neuroimaging). Behavioral contrasts of interest were outgroup vs. ingroup vs. neutral target, zapper vs. avoider target, homogeneous vs. heterogeneous condition, and their interactions.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, Prolific)

**Population:** Healthy adults recruited online (Prolific); no clinical or special population (Mean 37.2 years (SD 12.34); range not reported)

**Sample size:** N = 680 online participants (357 men, 316 women, 2 non-binary, 5 not indicating gender), mean age 37.2 (SD 12.34); no participant excluded from the main behavioral analysis. Per condition (Supplementary Table 1): All-Avoiders Group 155, All-Avoiders Neutral 70, All-Zappers Group 137, All-Zappers Neutral 89, Mixed Group 148, Mixed Neutral 81. Computational model fitted only to the Mixed Group (heterogeneous, minimal-group) condition: 12 participants who zapped less than once were excluded and the model was fitted to 132 participants. A separate pilot sample of 189 participants across the six conditions was used only to generate bot-player and star trajectories for the pre-fitting model simulations. Preregistered target sample was N = 630.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- We used bot-players to manipulate the behavior the participants were exposed to in the different experimental conditions, which may cast some questions regarding the extent of the ecological validity of this work
- our findings regarding learning biases may unfold in a more complex manner in real interactive situations, where in addition to learning biases players actively display discriminatory behavior
- participants were not explicitly told that they were playing with algorithmic players, and it is very likely that they sustained some level of belief that the other players might be other human participants
- in the current study we used the minimal group procedure, allocating players to groups by a random color, and using more salient group identity, such as political party, religion, or race, might have elicited larger group effects
- future studies may benefit from such manipulations as well as from adding other group facilitating mechanisms, such as group-level incentives.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params / all_models_tested (w_dist_star and w_dist_Target posterior means): LOW. The main text and Table 2 give different means for these two parameters (0.26 vs 0.03 and -1.84 vs -0.18) with identical HDIs. I have recorded both and not chosen between them. | all_models_tested n_params: MEDIUM. The paper never states the number of free parameters per model; it reports only pWAIC (effective number of parameters in the hierarchical fit: 155.24, 178.47, 193.92). The counts 5, 10 and 14 are my inference from the model equations and Table 2, not stated by the authors. | model_mb_mf: MEDIUM. The paper does not use the model-based/model-free vocabulary. The learning mechanism is an explicit delta rule on observed actions, hence MF; the group-level attribution mechanism is a structured generalization across group members, which is a step toward a structured/category-based representation but is not model-based planning over a transition model. | sample_size (model-fitting subsample): MEDIUM. The 132 figure is stated directly but does not reconcile with the Mixed Group N of 148 in Supplementary Table 1. | learning_mode target type: MEDIUM. I marked the target as joint (individual other + group) because the attribution mechanism explicitly updates beliefs about non-acting group members; the paper does not itself use a source/target framework. | wc_rule2: MEDIUM. Three models were compared, but they are nested elaborations of a single architecture rather than structurally competing hypotheses; scored Yes because competing hypotheses about the contributing mechanisms are genuinely represented and dissociated. | wc_rule8: MEDIUM. The authors simulated the fitted model with estimated group-level parameters and compared the predicted zapping pattern to the observed pattern (Fig. 5C), which I scored as a posterior predictive check, but no quantitative fit statistic for that comparison is reported. | effect_size: HIGH for the ANOVA partial eta-squared values, which are given with 95% CIs in the text and supplement. No standardized effect size is available for the model parameters, only posterior means and 89% HDIs.

---

Study ID `c6c76e8d9dd672b1a_s1` · [Open this study on the review website](../index.html#paper/nafcha2024a)
