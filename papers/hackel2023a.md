# Hackel et al. (2023), Study 1 of 4

**Social concepts simplify complex reinforcement learning**

Hackel, L. M., & Kalkstein, D. A. (2023). Social concepts simplify complex reinforcement learning. Psychological Science, 34(9), 968-983. https://doi.org/10.1177/09567976231180587

2023 · peer-reviewed journal · [DOI: 10.1177/09567976231180587](https://doi.org/10.1177/09567976231180587)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](hackel2023b.md) · [Study 3](hackel2023c.md) · [Study 4](hackel2023d.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the presence of familiar social roles (helper and recipient of help) that are congruent with task structure leads people to generalize reward across scenes more and faster than when characters embody no social roles.

**Study focus (LLM generated):** Experiment 1a: generalization of reward across abstract social roles; whether the presence of familiar social relational roles (helper vs. recipient of help) that are congruent with task transition structure increases generalization of reward across scenes and reduces the cognitive cost of that generalization

**Task description:** Participants completed 152 rounds of a two-step sequential decision task in which they chose one of two characters shown in a social scene, deterministically transitioned to that character's company stock, and pressed a button to receive a dividend (0-9 points, drifting) as a gift. Each participant was randomly assigned either to a no-social-roles condition (characters standing still, no interaction) or a congruent-social-roles condition (one character helping another, with both helpers owning the same stock and both recipients of help owning the other stock).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | world; own reward outcome (stock dividend) after approaching a character |
| Target (learns about) | which character / abstract social role (helper vs. recipient of help) is rewarding |
| f, model | hybrid model-based and model-free |
| θ, parameters | β, α, λ, w, π, ρ, d |
| Y, fit to | choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression, not fitted by the computational model |

## Computational level

**Players:** Single agent (participant), multi-target (4 depicted characters across 2 scenes); characters are static photographic stimuli with no agency and give no feedback

**Agent constellation:** Individual

**Topic (LLM generated):** Groups, identity and social structure; Learning strategies, modalities and selection; Structure learning and generalization; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the dividend (0-9 points, drifting) that each character's stock will deliver, updated from reward feedback via second-stage prediction errors.
- Action / policy: Choosing which of two characters to approach on each first-stage trial so as to reach the currently more rewarding stock.
- Rule acquisition: Acquiring the abstract relational structure of the task: which characters lead to which stock and that characters in the same social role (helper vs recipient of help) share a stock, so reward can be generalized across scenes.

**Partner type:** none (The choice options were static photographs of people depicted in a scene (a helper and a recipient of help, or two people standing still); they never acted, gave feedback or interacted with the participant. The only outcome was a drifting stock dividend (points toward a raffle). No social counterpart in the sense of an agent.)

**Setting:** online

**Stimuli:** Photographic social scenes depicting pairs of people (either standing still or one helping the other: helping up someone who fell, performing the Heimlich maneuver); colorful animal company logos (Brown Parrot Corporation, Purple Porcupine Company); numeric point rewards

### Main results and effect sizes

- Greater generalization across task structure in the congruent-social-roles condition (median w = .66) than the no-roles condition (median w = .38), rank-sum z = -2.84 (d = 0.50)
- Faster first-stage reaction times in the congruent-roles condition (M = 590.68 ms, SD = 106.88) than the no-roles condition (M = 665.82 ms, SD = 136.93), b = -39.56, SE = 9.41, t(148) = -4.20 (d = 0.61)
- Lower scene-switch cost in reaction time in the congruent-roles condition (Condition x Starting State interaction), b = 5.15, SE = 2.47, t(148.39) = 2.08, 95% CI [0.31, 9.99]
- Supplementary lagged logistic regression: Reward x Condition interaction in choice, b = 0.15, SE = 0.06, z = 2.51, OR = 1.16, 95% CI [1.03, 1.30] (Table S7)
- Results held when restricted to the 110 participants with perfect transition knowledge (w difference: z = 2.18; RT effect b = -35.63, SE = 10.11, t(111.92) = -3.53)

**Effect sizes:**

- d = 0.50 (w, congruent vs. no roles); d = 0.61 (reaction time, congruent vs. no roles); OR = 1.16, 95% CI [1.03, 1.30] (Reward x Condition on choice); unstandardized mixed-model betas as listed in main_result. Authors used rank-sum tests for w because of non-normality and report Cohen's d computed from condition means and SDs.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task-delivered stock dividend); the cue that is approached is a social stimulus (a depicted person) but delivers no social feedback [non-social] |
| Source content | outcome (monetary dividend, 0-9 points, Gaussian drift) [non-social] |
| Target type | social structure (abstract relational role: helper vs. recipient of help) and other (individual depicted characters) [social] |
| Target content | action/policy (which character or abstract social role to approach) and its expected outcome value [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF two-step model (Kool et al., 2017): SARSA(lambda) model-free values + model-based planning over deterministic transitions, combined by weight w; softmax with stimulus and response stickiness plus decay of unchosen values (7 params: beta, alpha, lambda, w, pi, rho, d). Only this model was fitted in Experiment 1a; no model comparison.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Temporal-difference reinforcement learning: SARSA(lambda) model-free component plus model-based planning over the transition model, mixed by a weighting parameter, with softmax choice rule

**Class:** Prediction error learning combined with prospective planning; value-based action selection

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- beta (inverse temperature; median 1.23 congruent, 1.09 no-roles); alpha (learning rate; median 0.81 congruent, 0.84 no-roles); lambda (eligibility trace; median 0.57 congruent, 0.59 no-roles); w (model-based weight / degree of generalization across structure; median 0.66 congruent, 0.38 no-roles) [S in interpretation only]; pi (stimulus stickiness/perseveration; median 0.29 both conditions); rho (response-key stickiness; median -0.04 congruent, -0.11 no-roles); d (decay of unchosen values toward the reward mean of 4.5; median 0.18 congruent, 0.25 no-roles). Values from Table S1 (medians; 25th/75th percentiles also given).

**Update rule (LLM generated):**

$$
Q2(s2_t, a2_t) = Q2(s2_t, a2_t) + \alpha  \delta _{2,t}
$$

**Social parameter(s):** No parameter is formally defined as social in Experiment 1a. The weighting parameter w is the parameter of interest and is interpreted by the authors as the degree of generalization across abstract (here, social-role-aligned) structure rather than as prospection per se; its social meaning comes from the between-subjects social-role manipulation, not from the model form.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid model-based/model-free two-step model (Kool et al., 2017) | SARSA(lambda) + model-based planning, softmax | 7 | not applicable - single model fitted, no model comparison performed in Experiment 1a |

**Comparison metric:** None - a single model was fitted. Condition differences in the fitted w parameter were tested with Wilcoxon rank-sum tests and Cohen's d.

**Fitting method:** individual-level-fit; maximum a posteriori (MAP) estimation with weak empirical priors (beta ~ Gamma(1.2, 5); stickiness parameters pi, rho ~ (0.15, 1.42); Beta(1.1, 1.1) for all parameters bounded 0-1)

**Fitted data:** choice behavior (first- and second-stage choices); reaction times analyzed separately with mixed-effects regression, not fitted by the computational model

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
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

**Population:** Healthy adults, online community sample (United States) (M = 39.21 years, SD = 11.90; adults)

**Sample size:** N = 175 recruited (68 women, 105 men, 2 preferred not to disclose; age M = 39.21, SD = 11.90); 151 retained after exclusions for response rate < 80% and mean RT beyond 2 SD of the group mean. Between-subjects: no-social-roles vs. congruent-social-roles.

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Code / repository:** not reported

**Limitations (from the paper):**

- Experiments 1a and 1b did not qualitatively dissociate these strategies, given that both strategies predict generalization
- these studies leave ambiguous whether familiar social roles truly led participants to adopt a different learning strategy or whether social roles simply facilitated model-based prospection
- in Experiments 1a and 1b, it is likely that participants did use their model of task structure to recognize that helpers owned the same stock, after which they learned in terms of the social roles
- although we expect these findings to apply to anyone who quickly recognizes a given role, these experiments were conducted with adults in the United States, and future work can test the extent to which these findings generalize to other samples
- in the present work, social roles were not inherently related to task structure, allowing us to experimentally dissociate the influence of each, however, in daily life, it is likely that people use relational categories because these categories usually do relate to reward structure

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM - no parameter is formally social; w is designated the parameter of interest by the authors and its social interpretation is inferential. model_class: MEDIUM - inferred from the model form described in the supplement, not labeled as such by the authors. eligibility_flag: MEDIUM - judgement call on whether static depicted characters constitute a social learning target. wc_rule3: HIGH - no simulation of the model before fitting is described for Experiment 1a. wc_rule8: HIGH - the generative/posterior-predictive simulations described in the supplement are explicitly for Experiments 2a-2b only.

---

Study ID `832c4d140b3aad0c5_s1` · [Open this study on the review website](../index.html#paper/hackel2023a)
