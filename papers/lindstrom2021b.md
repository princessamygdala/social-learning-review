# Lindström et al. (2021), Study 2 of 3

**A computational reward learning account of social media engagement**

Lindström, B., Bellander, M., Schultner, D. T., Chang, A., Tobler, P. N., & Amodio, D. M. (2021). A computational reward learning account of social media engagement. *Nature Communications*, *12*, 1311. https://doi.org/10.1038/s41467-020-19607-x

2021 · peer-reviewed journal · [DOI: 10.1038/s41467-020-19607-x](https://doi.org/10.1038/s41467-020-19607-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2021a.md) · Study 2 · [Study 3](lindstrom2021c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same relation between received approval and how quickly people post again appears across several unrelated online communities, so it is not a feature of one platform's design or audience. Consistency across settings strengthens the case that the pattern reflects a general learning process rather than platform-specific incentives.

**Research question (LLM generated):** Whether the reward-rate account of posting generalizes beyond one platform to other, special-interest online communities.

**Study focus (LLM generated):** Replication and extension of the social-reward account of posting across three special-interest social media sites

**Task description:** Observational analysis of naturally occurring posting behavior on three social media sites focused on special-interest topics (men's fashion, women's fashion, gardening), limited to posts with user-generated images within image-based threads, relating the average received like rate to the latency between successive posts.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (anonymous social media users); social reward outcomes (likes received on posts) |
| Target (learns about) | Self; own posting policy/response vigor (optimal timing between successive posts) |
| f, model | actor-critic |
| θ, parameters | α (learning rate), P (initial response policy), C (effort cost sensitivity) |
| Y, fit to | choice behavior (specifically, inter-post latencies / response timing) |

## Computational level

**Players:** - Studies 1-2: Single agent (social media user), multi-target (anonymous group of followers/forum members providing likes)
- Study 3: Single agent (participant), multi-target (ostensible online users providing likes)

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Motivation and social value orientation; Social approval as reinforcement; Evaluative feedback from an agent

**Agent goal:**

- Evaluation: Estimating the running average rate of likes received on one's own posts on each forum, and (in the social comparison extension) evaluating that rate relative to the likes other users receive.
- Action / policy: Updating the response policy governing how long to wait before posting the next image.

**Partner type:** human (Likes came from the real forum memberships of styleforum.net, forum.purseblog.com and garden.org; data were publicly accessible and fully anonymized.)

**Setting:** digital platform

**Stimuli:** User-generated images (Instagram photos, clothing photos, garden photos, memes); social feedback in the form of "likes" (integer counts)

### Main results and effect sizes

- Main Results:
- Higher average reward rate predicted faster posting in all three datasets: men's fashion (beta = -0.08, SE = 0.016, t = -5.1); women's fashion (beta = -0.16, SE = 0.02, t = -7.1); gardening (beta = -0.18, SE = 0.02, t = -12.09)
- Latencies between posts were 8%, 16% and 18% shorter when the average reward rate was high rather than low

**Effect sizes:**

- Study 1: beta = -0.18 (R-bar on tau_Post); ~18% latency reduction high vs low R-bar; AIC_W = 0.70
- Study 2: betas = -0.08, -0.16, -0.18 across three platforms; AIC_W = 0.77 (pooled)
- Study 3: beta = 0.109 (~10.9% difference in posting latency between reward conditions)
- Hyperbolic fits: R-squared = 0.43 (Instagram), 0.37 (Study 2 platforms)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (anonymous online users providing likes) [social] |
| Source content | outcome (number of likes received per post) [social] |
| Target type | self (own posting policy/response latency) [non-social] |
| Target content | action/policy (optimal timing/latency of posting) [non-social] |

## Algorithmic level

**Winning model:** R-bar L model, a policy-gradient version of R-learning with 3 parameters (alpha = learning rate for the average social reward rate R-bar, P = initial policy, C = effort cost sensitivity), predicting posting latency tau_Post(t) = e^(Policy(t) - alpha x R-bar(t)); it beat four alternative accounts (including a fixed-policy model and a foraging-theory model) by individual-level AIC weights, and model-derived R-bar predicted empirical latencies in every dataset.

**Family:** actor-critic

**Family, as the paper names it (from the paper):** Policy gradient reinforcement learning (R-learning variant)

**Class:** Prediction error learning / reward rate maximization

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate; 0 < alpha <= 1): step size for all update equations (policy, R-bar)
- P (initial response policy; 0 <= P <= infinity): sets starting tau_Post at t=1
- C (effort cost sensitivity; 0 < C <= infinity): user-specific subjective cost of posting; penalizes fast responding
- [No parameter explicitly marked [S], but the entire model is applied to social reward (likes). C could be considered social-context-relevant as it reflects the effort cost of social media posting specifically.]  Mean fitted values: Not reported in the main text (median best-fitting parameters used for generative simulations but numeric values not provided in accessible text).

**Update rule (LLM generated):**

$$
\tau _{Post},t = e^{Policy_t - \alpha *R_t}
$$

**Social term (LLM generated):**

```text
No separate social term: R_t in Eq. 2 is the number of likes received for the post, treated as a generic reward (Methods, p. 8)
```

**Social parameter(s):** No parameter is explicitly designated as a "social" parameter. The model treats likes as generic rewards. The effort cost parameter C is specific to the social media posting context but is not formally social in the RL framework.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| R-bar L model | Policy gradient RL (R-learning) | 3 | AIC_W, BMS exceedance probability |
| No learning model | Baseline (stable response rate) | 1 | AIC_W, BMS exceedance probability |
| R-bar L without effort cost (C) | Policy gradient RL | 2 | AIC_W |
| R-bar L without R-bar parameter | Policy gradient RL | 2 | AIC_W |
| R-bar L with fixed effort cost | Policy gradient RL | 3 | AIC_W |
| R-bar L with increasing effort cost | Policy gradient RL | 3 | AIC_W |
| Model without instrumental response policy | Non-instrumental | not specified | AIC_W |
| Foraging theory model | Foraging/optimal foraging | not specified | AIC_W |

**Comparison metric:** AIC weights (AIC_W), Bayesian random effects model comparison (exceedance probability), Granger causality

**Fitting method:** individual-level-fit (parameters optimized for each individual user)

**Fitted data:** choice behavior (specifically, inter-post latencies / response timing)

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** unclear

**Sample size:** Three datasets: men's fashion N_obs = 36,139 posts / N_users = 541; women's fashion N_obs = 36,434 / N_users = 773; gardening N_obs = 118,148 / N_users = 813. Total N = 2,127 users.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no mention of preregistration in the paper).

**Code / repository:** not reported

**Limitations (from the paper):**

- The analysis focused on timing rather than content of posts, limiting understanding of what people learn to post
- economic motives on Instagram could confound reward learning
- no demographic characterization of users in Studies 1-2
- cannot speak to neurobiological basis from behavioral data alone
- the model does not incorporate relational considerations (reciprocity, network proximity)
- negative feedback (downvotes) not modeled
- the experimental task (Study 3) simplified real social media
- correlational nature of big data in Studies 1-2 necessitates caution regarding social comparison findings.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_params` (mean fitted values): MEDIUM -- median best-fitting parameters used for simulations but numeric values not reported in accessible main text. Likely in supplement.
- `all_models_tested` (n_params for alternatives): LOW -- Supplementary Note 6 not accessible; exact parameter counts for some alternative models unknown.
- `social_param`: MEDIUM -- no parameter is explicitly social; the model applies generic RL to social rewards without a distinct social mechanism.
- `learning_mode target_type`: MEDIUM -- classified target as "self / action-policy" (learning about own posting behavior), though this is in a social context. Could be debated.

---

Study ID `ac42c30ad279615ee_s2` · [Open this study on the review website](../index.html#paper/lindstrom2021b)
