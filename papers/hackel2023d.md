# Hackel et al. (2023), Study 4 of 4

**Social concepts simplify complex reinforcement learning**

Hackel, L. M., & Kalkstein, D. A. (2023). Social concepts simplify complex reinforcement learning. Psychological Science, 34(9), 968-983. https://doi.org/10.1177/09567976231180587

2023 · peer-reviewed journal · [DOI: 10.1177/09567976231180587](https://doi.org/10.1177/09567976231180587)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hackel2023a.md) · [Study 2](hackel2023b.md) · [Study 3](hackel2023c.md) · Study 4

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the overgeneralization of reward across familiar social roles observed in Experiment 2a replicates in a preregistered experiment under a more conservative design that makes model-based use of task structure easier.

**Study focus (LLM generated):** Experiment 2b: preregistered replication of the overgeneralization test under a more conservative design, in which the scene whose role structure is unrelated to task structure is made visually distinct (female rather than male characters) so that participants can more readily recognize its distinct transition structure

**Task description:** Participants completed 180 trials of the three-scene two-step task used in Experiment 2a, in which two scenes had social roles congruent with task structure and a third scene had roles unrelated to it. To make model-based use of task structure easier and the test of role-based learning more conservative, the unrelated-structure scene featured female characters while the two congruent scenes featured male characters, and stock colors were changed so no stock matched a character's clothing.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world; own reward outcome (stock dividend) after approaching a character |
| Target (learns about) | which abstract social role (helper vs. recipient of help) is rewarding, including where the role is irrelevant to task structure and the scene is visually distinct |
| f, model | hybrid model-based and model-free |
| θ, parameters | β (inverse temperature), α (learning rate), λ (eligibility trace), w (model-based weight), π (stimulus stickiness), ρ (response-key stickiness), d (decay of unchosen values), g (role-based generalization) |
| Y, fit to | choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression using model-derived trial-by-trial value estimates as predictors |

## Computational level

**Players:** Single agent (participant), multi-target (6 depicted characters across 3 scenes); characters are static photographic stimuli with no agency and give no feedback

**Agent constellation:** Individual

**Topic (LLM generated):** Groups, identity and social structure; Learning strategies, modalities and selection; Structure learning and generalization; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the drifting dividend of each character's stock from reward feedback, with model-free values generalized across characters sharing a social role.
- Action / policy: Choosing which of two characters to approach on each trial to obtain reward.
- Rule acquisition: Learning the character-to-stock structure across three scenes (with the unrelated-structure scene visually distinct) and, for role-based learners, the abstract rule that a given social role is rewarding.

**Partner type:** none (The choice options were static photographs of people depicted in a scene (a helper and a recipient of help, or two people standing still); they never acted, gave feedback or interacted with the participant. The only outcome was a drifting stock dividend (points toward a raffle). No social counterpart in the sense of an agent.)

**Setting:** online

**Stimuli:** Photographic social scenes depicting helping, with the unrelated-structure scene featuring female characters and the two congruent scenes featuring male characters (Fig. S1); colorful animal company logos with recolored stocks; numeric point rewards

### Main results and effect sizes

- Role-based overgeneralization replicated: reward effect above chance on different-scene, unrelated-task-structure trials, b = 0.17, SE = 0.04, z = 4.10, OR = 1.19, 95% CI [1.09, 1.29]
- Reward x Same Scene, b = 1.26, SE = 0.12, z = 10.73, OR = 3.53, 95% CI [2.80, 4.44]; Reward x Same Task Structure, b = 0.76, SE = 0.10, z = 7.58, OR = 2.15, 95% CI [1.76, 2.61]
- Model comparison: the full model with role-based learning and role-based perseveration won, protected exceedance probability = .99 (median g = .41)
- Reaction times slower for same-task-structure trials, b = 85.88, SE = 6.99, t(67.09) = 12.28, and slowest for unrelated-task-structure trials, b = 130.74, SE = 9.16, t(65.11) = 14.27, relative to same-scene trials
- Model-based control was higher than in Experiment 2a, consistent with the visual cue reducing its cognitive cost: median w = .44 vs. .28, rank-sum z = -2.36
- Preregistered latent-value reaction-time analysis: faster responses for higher model-free value, b = -26.65, SE = 3.76, t(93.90) = -7.09, and role-based value, b = -16.81, SE = 3.33, t(64.21) = -5.05; the model-based effect was also significant here, b = -10.02, SE = 4.15, t(107.87) = -2.42, and the role-based vs. model-based contrast was not significant, b = -6.79, SE = 5.90, t(64.21) = -1.15
- Effects held in the 45 participants with perfect transition knowledge (reward effect on unrelated-structure trials b = 0.18, SE = 0.04, z = 4.21)

**Effect sizes:**

- OR = 1.19, 95% CI [1.09, 1.29] for the reward effect on unrelated-task-structure trials; OR = 3.53, 95% CI [2.80, 4.44] for Reward x Same Scene; OR = 2.15, 95% CI [1.76, 2.61] for Reward x Same Task Structure; protected exceedance probability = .99 for the winning model; median g = .41. Remaining effects reported as unstandardized mixed-model coefficients with Wald 95% CIs; no Cohen's d reported for this experiment.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task-delivered stock dividend); the approached cue is a social stimulus but delivers no social feedback [non-social] |
| Source content | outcome (monetary dividend, 0-9 points, drifting independently across stocks) [non-social] |
| Target type | social structure (abstract relational role: helper vs. recipient of help) and other (individual depicted characters) [social] |
| Target content | action/policy (which abstract social role to approach) and its expected outcome value [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF two-step model extended with role-based generalization applied to both learning and perseveration: model-free updates and the perseveration indicator generalize from the chosen character to other characters in the same social role, scaled by g; decay of unchosen same-role values scaled by 1-g (8 params: beta, alpha, lambda, w, pi, rho, d, g). Median g = .41; protected exceedance probability = .99.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Temporal-difference reinforcement learning: SARSA(lambda) model-free component plus model-based planning over the transition model, mixed by a weighting parameter, with softmax choice, stickiness terms and a categorical generalization parameter over social roles

**Class:** Prediction error learning with conceptual/categorical generalization of value and of choice perseveration; prospective planning; value-based action selection

**MB / MF / Bayesian:** MB/MF hybrid (with an additional model-free role-based generalization component)

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- beta (inverse temperature; median 1.01); alpha (learning rate; median 0.78); lambda (eligibility trace; median 0.69); w (model-based weight; median 0.44); pi (stimulus stickiness; median 0.47); rho (response-key stickiness; median -0.14); d (decay of unchosen values toward 4.5; median 0.30); g [S] (role-based generalization; median 0.41). Values from Table S4 (medians; 25th/75th percentiles also given).

**Update rule (LLM generated):**

```text
Q2(s2_t, a2_t) = Q2(s2_t, a2_t) + α δ_{2, t}; δ_{2, t} = r_t − Q2(s2_t, a2_t); QMF(s1_t, a1_t) = QMF(s1_t, a1_t) + α δ_{1, t}; δ_{1, t} = Q2(s2_t, a2_t) − QMF(s1_t, a1_t); QMF(s1_t, a1_t) = QMF(s1_t, a1_t) + λ α δ_{2, t}; Q_MB(s1_t, a1_t) = Q2(S(s1_t, a1_t), A(s1_t, a1_t)); Q_net(s1_t, a1_t) = w Q_MB(s1_t, a1_t) + (1 − w) Q_MF(s1_t, a1_t); unchosen: Q(s_t, a_t) = Q(s_t, a_t) + d(μ − r_t); P(s_{i, t}) = exp(β(Q_net(s_{i, t}, a) + π·rep(a) + ρ·resp(a))) / Σ_{a'} exp(β(Q_net(s_{i, t}, a') + π·rep(a') + ρ·resp(a'))) (Supplemental Material, 'Model-Fitting', Word equation objects; Eqs. 1-8)
```

**Social term (LLM generated):**

```text
No separate equation: 'Model-free updates (Equations 3 and 5) were applied to all stimuli in the same social role as the chosen stimulus, scaled by a generalization parameter g between 0 and 1; the traditional hybrid model is equivalent to a model in which g = 0. In the model allowing role-based perseveration, the indicator variable for perseveration was set to 1 for the stimulus most recently chosen and g for other stimuli in the same social role. Decay of values for unchosen stimuli in the chosen social role was scaled by 1-g' (Supplemental Material, 'Model-Fitting', paragraph after Eq. 8)
```

**Social parameter(s):** g [S] - the role-based generalization parameter, bounded 0 to 1, giving the extent to which model-free value updating and choice perseveration transfer from a chosen character to other characters embodying the same abstract social role; decay of unchosen same-role values is scaled by 1-g. g = 0 recovers the standard hybrid model. Median g = .41.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Traditional hybrid model (g = 0) | SARSA(lambda) + model-based planning, softmax | 7 | protected exceedance probability = .006 |
| g free, learning only | Hybrid RL with role-based generalization of model-free updating | 8 | protected exceedance probability = .006 |
| g free, learning and perseveration | Hybrid RL with role-based generalization of model-free updating and of perseveration | 8 | protected exceedance probability = .99 (winning model) |

**Comparison metric:** Bayesian model selection with protected exceedance probability (Stephan et al., 2009) as implemented in the mfit package for Matlab (Gershman, 2016); Table S5

**Fitting method:** individual-level-fit; maximum a posteriori (MAP) estimation with weak empirical priors (beta ~ Gamma(1.2, 5); stickiness parameters pi, rho ~ (0.15, 1.42); Beta(1.1, 1.1) for parameters bounded 0-1; beta bounded 0-20, stickiness bounded -20 to 20)

**Fitted data:** choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression using model-derived trial-by-trial value estimates as predictors

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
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

- N/A - no neuroimaging

**Key regions:** N/A - no neuroimaging

### Peak coordinates (MNI)

N/A - behavioral study, no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online; Cloud Research platform)

**Population:** Healthy adults, online community sample (United States) (M = 38.97 years, SD = 11.28; adults)

**Sample size:** N = 65 recruited (25 women, 39 men, 1 preferred not to disclose; age M = 38.97, SD = 11.28); 60 retained after the same exclusions. Within-participants design; sample size set by a simulation-based power analysis using Experiment 2a data.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/269_BW5); the reaction-time analyses were preregistered in this experiment

**Code / repository:** not reported

**Limitations (from the paper):**

- An alternative interpretation of Experiments 2a and 2b is that participants did use model-based inference to generalize across roles, building a model of the task in which stocks owned by characters in the same role were correlated with one another
- an intermediate alternative is that participants ignored stocks as part of their generative model of the task and inferred over time that helpers have correlated outcomes
- although we expect these findings to apply to anyone who quickly recognizes a given role, these experiments were conducted with adults in the United States, and future work can test the extent to which these findings generalize to other samples
- although we examined relational categories, other kinds of categories might also facilitate generalization, such as categories describing social groups
- although we examined social structure, people may easily generalize reward in nonsocial settings whenever they have expertise and fluency with structure
- in the present work, social roles were not inherently related to task structure, allowing us to experimentally dissociate the influence of each, however, in daily life, it is likely that people use relational categories because these categories usually do relate to reward structure

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3: MEDIUM - scored Partial because the Experiment 2b sample size was set by a simulation-based power analysis using the fitted model and Experiment 2a data, which is a simulation carried out before fitting Experiment 2b data, but no parameter-space simulation of model behavior is otherwise described. wc_rule8: MEDIUM - scored Partial because the generative-model section of the supplement is headed 'Experiments 2a-2b' but all reported simulation statistics and Fig. S2 refer to Experiment 2a only. effect_size and main_result: MEDIUM for the Table S6 reaction-time values, whose reported confidence intervals are internally inconsistent with the point estimates; point estimates and test statistics are reported here. model_class: MEDIUM - phrasing inferred from the supplement. eligibility_flag: MEDIUM - judgement call on whether static depicted characters constitute a social learning target.

---

Study ID `832c4d140b3aad0c5_s4` · [Open this study on the review website](../index.html#paper/hackel2023d)
