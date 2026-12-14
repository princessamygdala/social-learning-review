# Lindström et al. (2021), Study 3 of 3

**A computational reward learning account of social media engagement**

Lindström, B., Bellander, M., Schultner, D. T., Chang, A., Tobler, P. N., & Amodio, D. M. (2021). A computational reward learning account of social media engagement. *Nature Communications*, *12*, 1311. https://doi.org/10.1038/s41467-020-19607-x

2021 · peer-reviewed journal · [DOI: 10.1038/s41467-020-19607-x](https://doi.org/10.1038/s41467-020-19607-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2021a.md) · [Study 2](lindstrom2021b.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Raising the rate of likes shortens the interval before the next post, which supports reading likes as reinforcers rather than as a correlate of who happens to post frequently. The causal test converts an observational pattern into a claim about the mechanism driving engagement.

**Research question (LLM generated):** Whether experimentally changing the rate at which posts receive likes causally changes how soon people post again.

**Study focus (LLM generated):** Causal test of social reward learning: whether experimentally manipulating the rate of likes changes posting latency

**Task description:** In a 25-minute online session, MTurk participants could post 'memes' as often and whenever they wished and received likes (0-19) from ostensible other users, and could themselves like others' posts. The average number of likes received per post was manipulated between the first and second half of the session (low reward 0-9 vs high reward 10-19, drawn from a uniform distribution, direction of change counterbalanced across participants).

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

- Evaluation: Tracking the subjective average social reward rate R-bar from the stream of likes received, which the authors reconstructed per participant and used in place of the experimental condition label to predict latencies.
- Action / policy: Choosing how soon to post the next meme during the free-operant session.

**Partner type:** artificial (Likes (0-19 per post) came from ostensible other online 'users' but were drawn from an experimenter-set uniform distribution implementing the low (0-9) and high (10-19) reward conditions.)

**Setting:** online

**Stimuli:** User-generated images (Instagram photos, clothing photos, garden photos, memes); social feedback in the form of "likes" (integer counts)

### Main results and effect sizes

- Study 3 was an online experiment (n = 176; 2,206 posts) designed to test causally what Studies 1 and 2 had established correlationally, having participants post memes as often as they liked during a 25-minute session while receiving likes from ostensible other users
- The social reward rate was manipulated within participants by increasing or decreasing the average likes received between the first and second halves of the session (low reward 0-9 likes per post, high reward 10-19, drawn from a uniform distribution, with the direction of change counterbalanced)
- Average post latency was longer under the low than the high reward rate (beta = 0.109, SE = 0.044, z = 2.47, p = .013), a 10.9% difference, which is the paper's direct evidence that social reward rate causally shapes posting behavior rather than merely covarying with it
- The same effect appeared when the manipulation was replaced by the model's own subjective reward rate estimate, generated for the subset with enough responses (n = 156): latency was longer when the subjective reward rate was low (beta = 0.28, SE = 0.045, z = 6.24), tying the experimental result directly to the model fitted to the real-world data
- Participants reporting more Instagram followers showed weaker effects of likes on their behavior, paralleling the diminishing subjective value of likes found among high-follower users in Study 1 and supporting the experiment's validity as a model of real social media use

**Effect sizes:**

- beta = 0.109, SE = 0.044, z = 2.47, p = .013; beta = 0.28, SE = 0.045, z = 6.24

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (anonymous online users providing likes) [social] |
| Source content | outcome (number of likes received per post) [social] |
| Target type | self (own posting policy/response latency) [non-social] |
| Target content | action/policy (optimal timing/latency of posting) [non-social] |

## Algorithmic level

**Winning model:** Same R-bar L policy-gradient R-learning model (alpha, P, C) fitted to the experimental posting latencies; fitted parameters were compared with those obtained from the real social media data of Studies 1-2, and average post latency was longer under the low reward rate (beta = 0.109, SE = 0.044, z = 2.47, a 10.9% difference).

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
No separate social term: R_t in Eq. 2 is the number of likes received on the simulated Instagram-like platform, treated as a generic reward (Methods, p. 8)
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

**Sample size:** N = 176 participants; total number of posts = 2,206; posts analyzed with the computational model were restricted to the subset of participants with a sufficient number of responses.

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

Study ID `ac42c30ad279615ee_s3` · [Open this study on the review website](../index.html#paper/lindstrom2021c)
