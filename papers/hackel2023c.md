# Hackel et al. (2023), Study 3 of 4

**Social concepts simplify complex reinforcement learning**

Hackel, L. M., & Kalkstein, D. A. (2023). Social concepts simplify complex reinforcement learning. Psychological Science, 34(9), 968-983. https://doi.org/10.1177/09567976231180587

2023 · peer-reviewed journal · [DOI: 10.1177/09567976231180587](https://doi.org/10.1177/09567976231180587)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hackel2023a.md) · [Study 2](hackel2023b.md) · Study 3 · [Study 4](hackel2023d.md)

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether people attach reward directly to abstract social roles in a model-free manner, such that they overgeneralize reward across roles even in a scene where roles are unrelated to task structure, a pattern that model-based prospection would not produce.

**Study focus (LLM generated):** Experiment 2a: overgeneralization of reward across familiar social roles; whether people attach reward directly to abstract social roles in a model-free manner, tested by adding a third scene in which social roles are unrelated to task transition structure so that role-based, model-free and model-based strategies make qualitatively different predictions

**Task description:** Participants completed 180 trials of the same two-step task, now learning about three social scenes each featuring a helper and a recipient of help; in two scenes social roles were congruent with task structure (both helpers owned one stock, both recipients the other), while in a third scene each character owned a unique stock so that role was unrelated to task structure. This created three trial-pair types (same scene, different scene with same task structure, different scene with unrelated task structure) that dissociate model-free, model-based and role-based learning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world; own reward outcome (stock dividend) after approaching a character |
| Target (learns about) | which abstract social role (helper vs. recipient of help) is rewarding, including where the role is irrelevant to task structure |
| f, model | hybrid model-based and model-free |
| θ, parameters | β, α, λ, w, π, ρ, d, g |
| Y, fit to | choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression using model-derived trial-by-trial value estimates as predictors |

## Computational level

**Players:** Single agent (participant), multi-target (6 depicted characters across 3 scenes); characters are static photographic stimuli with no agency and give no feedback

**Agent constellation:** Individual

**Topic (LLM generated):** Groups, identity and social structure; Learning strategies, modalities and selection; Structure learning and generalization; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the drifting dividend of each character's stock from reward feedback, with model-free values generalized to other characters in the same social role (scaled by g).
- Action / policy: Choosing which of two characters to approach on each trial (same scene, same-structure scene, or unrelated-structure scene) to obtain reward.
- Rule acquisition: Learning which characters share stocks across three scenes (two with role-congruent structure, one with unique stocks) and, for role-based learners, an abstract rule that 'helpers' or 'recipients of help' are rewarding regardless of stock ownership.

**Partner type:** none (The choice options were static photographs of people depicted in a scene (a helper and a recipient of help, or two people standing still); they never acted, gave feedback or interacted with the participant. The only outcome was a drifting stock dividend (points toward a raffle). No social counterpart in the sense of an agent.)

**Setting:** online

**Stimuli:** Photographic social scenes depicting helping, all featuring characters of the same gender to reduce variability from social categories; colorful animal company logos; numeric point rewards

### Main results and effect sizes

- Model-free contribution: participants chose the same social role after reward on consecutive same-scene trials, b = 1.25, SE = 0.08, z = 15.36
- Model-based prospection contribution: reward effect also present on different-scene, same-task-structure trials, b = 0.82, SE = 0.07, z = 11.68; decline relative to same-scene trials, b = 0.51, SE = 0.09, z = 5.50
- Role-based learning (overgeneralization): reward effect above chance even on different-scene, unrelated-task-structure trials, b = 0.33, SE = 0.05, z = 6.19, OR = 1.40, 95% CI [1.26, 1.55]; decline relative to same-task-structure trials, b = 0.56, SE = 0.09, z = 6.54
- Model comparison: the full model with role-based learning and role-based perseveration won, protected exceedance probability = .95 (median g = .51)
- Reaction times fastest for same-scene trials (M = 622 ms, SD = 102), slower for same-task-structure trials (M = 697 ms, SD = 131), b = 75.28, SE = 7.59, t(59.81) = 9.92, and slowest for unrelated-task-structure trials (M = 745 ms, SD = 135), b = 121.10, SE = 9.14, t(59.91) = 13.25
- Exploratory latent-value analysis: reaction times were not significantly faster for higher model-based value, b = -6.84, SE = 4.40, t(93.07) = -1.56, but were faster for higher model-free value, b = -20.61, SE = 3.71, t(82.75) = -5.56, and higher role-based value, b = -22.53, SE = 3.42, t(63.80) = -6.59; contrast of role-based vs. model-based coefficients, chi-square(1) = 6.57 (b = -15.69, SE = 6.12)
- Effects held in the 33 participants with perfect transition knowledge (reward effect on unrelated-structure trials b = 0.29, SE = 0.05, z = 5.27)

**Effect sizes:**

- OR = 1.40, 95% CI [1.26, 1.55] for the reward effect on unrelated-task-structure trials; OR = 2.69, 95% CI [2.24, 3.22] for Reward x Same Scene; OR = 1.74, 95% CI [1.48, 2.06] for Reward x Same Task Structure; protected exceedance probability = .95 for the winning model; median g = .51. Remaining effects reported as unstandardized mixed-model coefficients with Wald 95% CIs; no Cohen's d reported for this experiment.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task-delivered stock dividend); the approached cue is a social stimulus but delivers no social feedback [non-social] |
| Source content | outcome (monetary dividend, 0-9 points, drifting independently across stocks) [non-social] |
| Target type | social structure (abstract relational role: helper vs. recipient of help) and other (individual depicted characters) [social] |
| Target content | action/policy (which abstract social role to approach) and its expected outcome value [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF two-step model extended with role-based generalization applied to both learning and perseveration: model-free updates and the perseveration indicator generalize from the chosen character to other characters in the same social role, scaled by g; decay of unchosen same-role values scaled by 1-g (8 params: beta, alpha, lambda, w, pi, rho, d, g). Median g = .51; protected exceedance probability = .95.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Temporal-difference reinforcement learning: SARSA(lambda) model-free component plus model-based planning over the transition model, mixed by a weighting parameter, with softmax choice, stickiness terms and a categorical generalization parameter over social roles

**Class:** Prediction error learning with conceptual/categorical generalization of value and of choice perseveration; prospective planning; value-based action selection

**MB / MF / Bayesian:** MB/MF hybrid (with an additional model-free role-based generalization component)

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- beta (inverse temperature; median 1.00); alpha (learning rate; median 0.77); lambda (eligibility trace; median 0.64); w (model-based weight; median 0.28); pi (stimulus stickiness; median 0.35); rho (response-key stickiness; median -0.12); d (decay of unchosen values toward 4.5; median 0.17); g [S] (role-based generalization; median 0.51). Values from Table S4 (medians; 25th/75th percentiles also given).

**Update rule (LLM generated):**

$$
Q2(s2_t, a2_t) = Q2(s2_t, a2_t) + \alpha  \delta _{2,t}
$$

**Social term (LLM generated):**

```text
No separate equation: 'Model-free updates (Equations 3 and 5) were applied to all stimuli in the same social role as the chosen stimulus, scaled by a generalization parameter g between 0 and 1; the traditional hybrid model is equivalent to a model in which g = 0. In the model allowing role-based perseveration, the indicator variable for perseveration was set to 1 for the stimulus most recently chosen and g for other stimuli in the same social role. Decay of values for unchosen stimuli in the chosen social role was scaled by 1−g' (Supplemental Material, 'Computational Modeling')
```

**Social parameter(s):** g [S] - the role-based generalization parameter, bounded 0 to 1, giving the extent to which model-free value updating and choice perseveration transfer from a chosen character to other characters embodying the same abstract social role (helper or recipient of help); decay of unchosen same-role values is scaled by 1-g. g = 0 recovers the standard hybrid model. Median g = .51.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Traditional hybrid model (g = 0) | SARSA(lambda) + model-based planning, softmax | 7 | protected exceedance probability = .025 |
| g free, learning only | Hybrid RL with role-based generalization of model-free updating | 8 | protected exceedance probability = .025 |
| g free, learning and perseveration | Hybrid RL with role-based generalization of model-free updating and of perseveration | 8 | protected exceedance probability = .95 (winning model) |

**Comparison metric:** Bayesian model selection with protected exceedance probability (Stephan et al., 2009) as implemented in the mfit package for Matlab (Gershman, 2016); Table S5

**Fitting method:** individual-level-fit; maximum a posteriori (MAP) estimation with weak empirical priors (beta ~ Gamma(1.2, 5); stickiness parameters pi, rho ~ (0.15, 1.42); Beta(1.1, 1.1) for parameters bounded 0-1; beta bounded 0-20, stickiness bounded -20 to 20)

**Fitted data:** choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression using model-derived trial-by-trial value estimates as predictors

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
| 8. Validate the winning model | Yes |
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

**Population:** Healthy adults, online community sample (United States) (M = 37.32 years, SD = 9.68; adults)

**Sample size:** N = 60 recruited (31 women, 29 men; age M = 37.32, SD = 9.68); 57 retained after the same exclusions. Within-participants design; sample size set heuristically given the within-participants design and large number of trials.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/Q7H_G8Y); the reaction-time exclusion rule was omitted from the preregistration in error and the reaction-time analyses were exploratory in this experiment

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
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3: HIGH - simulations are reported only after fitting, as a posterior predictive check, so rule 3 is scored No while rule 8 is Yes. wc_rule2: HIGH - three models representing distinct hypotheses were compared. model_class: MEDIUM - phrasing inferred from the model description in the supplement. eligibility_flag: MEDIUM - judgement call on whether static depicted characters constitute a social learning target. all_models_tested n_params: MEDIUM - parameter counts inferred from the parameter tables (Table S1 lists 7 for the base model, Table S4 adds g), not stated explicitly by the authors.

---

Study ID `832c4d140b3aad0c5_s3` · [Open this study on the review website](../index.html#paper/hackel2023c)
