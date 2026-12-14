# Hackel et al. (2023), Study 2 of 4

**Social concepts simplify complex reinforcement learning**

Hackel, L. M., & Kalkstein, D. A. (2023). Social concepts simplify complex reinforcement learning. Psychological Science, 34(9), 968-983. https://doi.org/10.1177/09567976231180587

2023 · peer-reviewed journal · [DOI: 10.1177/09567976231180587](https://doi.org/10.1177/09567976231180587)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hackel2023a.md) · Study 2 · [Study 3](hackel2023c.md) · [Study 4](hackel2023d.md)

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether social roles that are congruent with task structure ease reward generalization relative to incongruent roles when the stimulus content (helping scenes) is held constant across conditions.

**Study focus (LLM generated):** Experiment 1b: generalization of reward across abstract social roles with stimulus content held constant; whether social roles congruent with task transition structure (vs. incongruent with it) increase generalization and reduce reaction-time cost, ruling out engagement differences between interacting and non-interacting scenes

**Task description:** Participants completed 152 rounds of the same two-step sequential decision task, with all participants now viewing scenes that always featured a helper and a recipient of help (helping up someone who fell; comforting someone in distress), so that stimulus content was matched across conditions. Participants were randomly assigned to a congruent-roles condition (both helpers owned the same stock, both recipients of help owned the other) or an incongruent-roles condition (the helper in each scene owned the same stock as the recipient of help in the other scene).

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

- Prediction: Predicting the drifting dividend of each character's stock from reward feedback.
- Action / policy: Choosing which character to approach in each first-stage scene to reach the more rewarding stock.
- Rule acquisition: Acquiring the mapping from characters (and their helper / recipient roles) to stocks, and using it to align scenes and generalize reward across them when roles are congruent with task structure.

**Partner type:** none (The choice options were static photographs of people depicted in a scene (a helper and a recipient of help, or two people standing still); they never acted, gave feedback or interacted with the participant. The only outcome was a drifting stock dividend (points toward a raffle). No social counterpart in the sense of an agent.)

**Setting:** online

**Stimuli:** Photographic social scenes always depicting helping (helping up someone who fell; comforting someone in distress); colorful animal company logos; numeric point rewards

### Main results and effect sizes

- Greater generalization across task structure in the congruent-roles condition (median w = .67) than the incongruent-roles condition (median w = .35), rank-sum z = -5.48 (d = 0.76)
- Faster first-stage reaction times in the congruent-roles condition, b = -28.50, SE = 6.68, t(239.67) = -4.26 (d = 0.51), 95% CI [-41.60, -15.40]
- Lower scene-switch cost in reaction time in the congruent-roles condition (Condition x Starting State interaction), b = 9.67, SE = 1.98, t(235.80) = 4.90, 95% CI [5.80, 13.54]
- Supplementary lagged logistic regression: Reward x Condition interaction, b = 0.18, SE = 0.04, z = 4.40, OR = 1.20, 95% CI [1.10, 1.30]; negative Reward x Condition x Starting State interaction indicating less model-free (stimulus-bound) learning under congruent roles, b = -0.05, SE = 0.02, z = -2.85, OR = 0.95, 95% CI [0.92, 0.99] (Table S7)
- Results held when restricted to the 185 participants with perfect transition knowledge (w difference: z = -5.18; RT effect b = -43.98, SE = 7.00, t(182.78) = -6.28)

**Effect sizes:**

- d = 0.76 (w, congruent vs. incongruent roles); d = 0.51 (reaction time); OR = 1.20, 95% CI [1.10, 1.30] (Reward x Condition on choice); OR = 0.95, 95% CI [0.92, 0.99] (Reward x Condition x Starting State). Rank-sum tests used for w because of non-normality; Cohen's d computed from condition means and SDs.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task-delivered stock dividend); the cue that is approached is a social stimulus (a depicted person) but delivers no social feedback [non-social] |
| Source content | outcome (monetary dividend, 0-9 points, Gaussian drift) [non-social] |
| Target type | social structure (abstract relational role: helper vs. recipient of help) and other (individual depicted characters) [social] |
| Target content | action/policy (which character or abstract social role to approach) and its expected outcome value [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF two-step model (Kool et al., 2017): SARSA(lambda) model-free values + model-based planning over deterministic transitions, combined by weight w; softmax with stimulus and response stickiness plus decay of unchosen values (7 params: beta, alpha, lambda, w, pi, rho, d). Only this model was fitted in Experiment 1b; no model comparison.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Temporal-difference reinforcement learning: SARSA(lambda) model-free component plus model-based planning over the transition model, mixed by a weighting parameter, with softmax choice rule

**Class:** Prediction error learning combined with prospective planning; value-based action selection

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- beta (inverse temperature; median 1.00 congruent, 1.00 incongruent); alpha (learning rate; median 0.86 congruent, 0.74 incongruent); lambda (eligibility trace; median 0.63 congruent, 0.70 incongruent); w (model-based weight / degree of generalization across structure; median 0.67 congruent, 0.35 incongruent) [S in interpretation only]; pi (stimulus stickiness; median 0.50 congruent, 0.46 incongruent); rho (response-key stickiness; median -0.07 congruent, -0.13 incongruent); d (decay of unchosen values toward 4.5; median 0.17 congruent, 0.23 incongruent). Values from Table S1 (medians).

**Update rule (LLM generated):**

$$
Q2(s2_t, a2_t) = Q2(s2_t, a2_t) + \alpha  \delta _{2,t}
$$

**Social parameter(s):** No parameter is formally defined as social in Experiment 1b. The weighting parameter w is the parameter of interest and is interpreted by the authors as the degree of generalization across abstract (social-role-aligned) structure; its social meaning comes from the congruent-vs-incongruent role manipulation, not from the model form.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid model-based/model-free two-step model (Kool et al., 2017) | SARSA(lambda) + model-based planning, softmax | 7 | not applicable - single model fitted, no model comparison performed in Experiment 1b |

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

**Population:** Healthy adults, online community sample (United States) (M = 40.09 years, SD = 11.50; adults)

**Sample size:** N = 277 recruited (122 women, 153 men, 2 nonbinary; age M = 40.09, SD = 11.50); 242 retained after the same exclusions. Preregistered target was 275; two extra participants completed without requesting payment and results were unchanged when they were excluded. Between-subjects: congruent- vs. incongruent-social-roles.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/SPB_PL9)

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
| Computational | source: none; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM - no parameter is formally social; the social interpretation of w is inferential. model_class: MEDIUM - inferred from the model form described in the supplement. eligibility_flag: MEDIUM - judgement call on whether static depicted characters constitute a social learning target. wc_rule3 and wc_rule8: HIGH - no simulation or posterior predictive check is described for Experiment 1b (the generative-model section of the supplement covers Experiments 2a-2b only).

---

Study ID `832c4d140b3aad0c5_s2` · [Open this study on the review website](../index.html#paper/hackel2023b)
