# Lindström et al. (2021), Study 1 of 3

**A computational reward learning account of social media engagement**

Lindström, B., Bellander, M., Schultner, D. T., Chang, A., Tobler, P. N., & Amodio, D. M. (2021). A computational reward learning account of social media engagement. *Nature Communications*, *12*, 1311. https://doi.org/10.1038/s41467-020-19607-x

2021 · peer-reviewed journal · [DOI: 10.1038/s41467-020-19607-x](https://doi.org/10.1038/s41467-020-19607-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](lindstrom2021b.md) · [Study 3](lindstrom2021c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Naturally occurring online behavior is well described by the same learning rules used for nonsocial reward: people post again sooner when the recent rate of likes has been high and wait longer when it has been low, and the relationship takes the form long documented for reward rate and response vigor. This locates the pull of social media in ordinary reward learning rather than in anything specific to the platform, and shows that laboratory learning models can be fitted to behavior recorded outside the laboratory.

**Research question (LLM generated):** Whether the timing of people's posts on real social media platforms follows reward learning principles, with likes acting as the reward.

**Study focus (LLM generated):** Social reward learning in real-world social media: whether likes function as social rewards that govern the rate of posting behavior

**Task description:** Observational analysis of naturally occurring social media behavior in which users post user-generated images and receive likes as social feedback, with the latency between successive posts as the dependent variable. Study 1 used an archival Instagram dataset and Study 2 three scraped special-interest discussion forums (men's fashion, women's fashion, gardening), with the same reward learning model fitted to each dataset.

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

**Agent constellation:** Group (Covers Studies 1-3 jointly as given in the manifest: real-world social media posting with likes received from anonymous groups of followers/forum members (Studies 1-2), and an online experiment with manipulated numbers of likes from ostensible online users (Study 3). In all cases feedback comes from many simultaneous/aggregate others without an explicit network/graph structure being modeled.)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Motivation and social value orientation; Social approval as reinforcement; Evaluative feedback from an agent

**Agent goal:**

- Evaluation: Tracking R-bar, the average rate of social reward (likes per unit time) delivered by the platform, which sets the opportunity cost of delay and against which each new batch of likes is evaluated.
- Action / policy: Setting how soon to post again: the R-bar-L model is a policy-gradient variant of R-learning that directly updates a parametrized response policy over posting latency (tau) rather than storing option values.

**Partner type:** human (Likes came from the real, anonymous Instagram audience of each user; the dataset was fully anonymized and no partner was scripted.)

**Setting:** digital platform

**Stimuli:** User-generated images (Instagram photos, clothing photos, garden photos, memes); social feedback in the form of "likes" (integer counts)

### Main results and effect sizes

- Study 1 analyzed 851,946 posts from 2,039 Instagram users, treating posting as free-operant behavior in a Skinner box, with a single response (posting) followed by social reward (likes), and the latency between successive posts as the dependent measure
- Two model-independent checks established sensitivity to reward before any model was fitted: a hyperbolic function explained the relationship between likes and response rates better than a linear one (mean R2 = 0.43), reproducing the quantitative law of effect from animal learning, and Granger causality analysis showed the history of likes improved prediction of posting latency over its own lagged values (Z = 23.65)
- The average-reward reinforcement-learning model, with three parameters (learning rate, initial policy and effort cost sensitivity), explained the timing of posts better than a no-learning model for about 70% of users (mean Akaike weight 0.7, 99% CI [0.68, 0.81]; t(2038) = 23.1), with a Bayesian random-effects exceedance probability of 1
- The model's central prediction held in the data: posting latency was shorter when the model-derived average reward rate was high than when it was low (beta = -0.18, SE = 0.003, t = -54.59), an 18% reduction corresponding to about 8 hours, or 0.34% per 1% increase in subjective reward rate
- The effect of average reward rate on latency was stronger in individuals the model fit better (interaction beta = -0.04, SE = 0.008, t = -5.5), and generative simulations from the median fitted parameters reproduced the observed high-versus-low difference, so the model does not merely fit but generates the effect
- Four families of alternative models were ruled out: without effort cost or average reward rate parameters, with fixed or increasing effort cost, without an instrumental response policy, and based on foraging theory, all fitting worse
- Individuals with more Instagram followers showed non-linearly diminishing subjective value of likes, suggesting habituation to social reward

**Effect sizes:**

- mean R2 = 0.43; Z = 23.65; mean Akaike weight 0.7, 99% CI [0.68, 0.81]; t(2038) = 23.1; beta = -0.18, SE = 0.003, t = -54.59; interaction beta = -0.04, SE = 0.008, t = -5.5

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
No separate social term: R_t in δ_t = R_t − C/τ_Post, t − R̄_t*τ_Post, t (Eq. 2) is the number of likes received for the post, treated as a generic reward (Methods, p. 8)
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

**Study design:** mixed (experimentally increased vs decreased social reward rate (number of likes) in online meme-posting experiment (Study 3); Studies 1-2 are observational analyses of real social-media data)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** unclear

**Sample size:** Combined N_users = 4,168 across four datasets: Instagram N_users = 2,039, N_obs = 851,946 (mean 418 posts/user); styleforum.net N_users = 541, N_obs = 36,139; forum.purseblog.com N_users = 773, N_obs = 36,434; garden.org N_users = 813, N_obs = 118,148 (forum total N_obs = 190,721, N_users = 2,127).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no mention of preregistration in the paper).

**Role of modeling:** characterization (The RL model characterized posting behavior and was used for computational phenotyping (k-means clusters of alpha/P/C); in the Study 3 experiment the manipulated reward rate lengthened/shortened posting latency as the model predicts, with model-derived R-hat tracking the manipulation.)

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

- Incorporating relational considerations in the RL model, such as reciprocity or network proximity, represents an important goal for future research.
- It is possible that certain demographic factors, such as age, may moderate the effect of reward learning in online behavior.
- Our R-L model could be modified to include action selection as a part of the response policy.
- These findings present an opportunity for future experimental research to establish the causal nature of social comparison and to explore its boundary conditions.
- The link we establish between online response latencies and the average social reward rate warrant further exploration of the underlying brain mechanisms.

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

Study ID `ac42c30ad279615ee_s1` · [Open this study on the review website](../index.html#paper/lindstrom2021a)
