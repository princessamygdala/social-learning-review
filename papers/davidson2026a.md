# Davidson et al. (2026)

**Increased Behavioural Sensitivity to 'Likes' During COVID-19 Social Distancing**

Davidson, B. C., Turner, G., Palminteri, S., Tomova, L., Eichstaedt, J. C., Salecha, A., Subrahmanya, S., Gunschera, L. J., & Orben, A. (2026). Increased behavioural sensitivity to 'likes' during COVID-19 social distancing. PsyArXiv. https://doi.org/10.31234/osf.io/65tdz_v2

2026 · preprint · [DOI: 10.31234/osf.io/65tdz_v2](https://doi.org/10.31234/osf.io/65tdz_v2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether COVID-19 social distancing changed social media reward sensitivity, that is, whether Twitter users' posting frequency became more strongly driven by the 'likes' their posts received relative to a reward-insensitive habitual process, and whether this differed between the early and later stages of social distancing.

**Study focus (LLM generated):** Social media reward learning (social approval learning): whether COVID-19 social distancing (prolonged social isolation and environmental uncertainty) changed how strongly Twitter users' posting frequency was driven by the 'likes' their posts received, relative to a value-free habitual process, using a natural-experiment design on digital trace data

**Task description:** No experimental task: 535 US Twitter users (geo-located to New York or California) were observed retrospectively over 2019-2022 as they posted freely on the platform and received 'likes' from other users on each post. Each user's inter-post latency (time from one post to the next, posts within 300 s grouped) was the behavior of interest and the 'likes' on the preceding post were the outcome, with posts classified by an OxCGRT-derived change-point analysis as falling in a 'high' (roughly March 2020 to April/June 2021) or 'low' social distancing period.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group (social): aggregate 'likes' from other Twitter users on one's own posts (reward); plus self (non-social): own previous posting latencies (habit) |
| Target (learns about) | self: expected social reward ('likes') of one's own posting and one's own posting-latency policy |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | omega_H (habit weight), alpha_R_P (positive learning rate on 'likes' PEs), alpha_R_N (negative learning rate), C (vigour cost constant), alpha_a (action learning rate); the best-fitting social-distancing variant RLH2HW adds a second habit weight (6) |
| Y, fit to | naturalistic behavior: inter-post latencies (time between successive tweets) with 'like' counts as rewards |

## Computational level

**Players:** Single agent (each Twitter user), many-to-one audience (an undefined number of other platform users whose 'likes' are aggregated per post); no dyadic or reciprocal interaction structure

**Agent constellation:** Group

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Social approval as reinforcement; Social exclusion and isolation

**Agent goal:**

- Prediction: Predicting the expected number of 'likes' on the next post, updated with separate learning rates for positive and negative like prediction errors.
- Action / policy: Setting the latency to the next post as a habit-weighted mixture of a reward-driven policy (expected likes against vigour cost) and a habitual policy tracking past latencies.

**Partner type:** human (Real Twitter users who liked the posts; an undefined audience, no designated partner.)

**Setting:** digital platform

**Stimuli:** Naturalistic tweets (own posts); numeric 'like' counts per post as social feedback; post timestamps (inter-post latency in days); no experimenter-controlled stimuli or monetary outcomes

### Main results and effect sizes

- Among seven candidate models the hybrid habit plus model-free RL models won; summed AICw made a hybrid model 16.88 times more likely than any non-hybrid model, and the double-learning-rate hybrid (RLH2) was 1.24 times more likely than the single-learning-rate hybrid (RLH1); RLH2 was carried forward
- Population mean RLH2 parameters: habit weight 0.86, vigour cost 9.83, positive learning rate 0.20, negative learning rate 0.12, action learning rate 0.18
- Habit weight was lower during 'high' than 'low' social distancing (multiple regression controlling for number of posts, mean posting latency and state: b = -0.052, standardized beta = -0.263, 99% CI [-0.444, -0.082], adjusted R2 of the model = .057), i.e., posting latency was more strongly driven by 'likes' on previous posts during social distancing
- Action learning rate (habitual controller) was higher during 'high' social distancing (b = 0.038, beta = 0.179, 99% CI [0.004, 0.355], adjusted R2 = .117), but a model letting action learning rate vary by period (AICw = 0.217) did not beat the baseline RLH2 (AICw = 0.279)
- No period differences in positive learning rate (beta = -0.007), negative learning rate (beta = 0.045) or vigour cost (beta = -0.175)
- The RLH2 variant with a separate habit weight per social distancing period (RLH2HW) had the highest mean AICw (0.307) against baseline RLH2 (0.279) and the action-learning-rate variant (0.217); robust to control variants (Fig S4)
- Exploratory early vs late 'high' social distancing split: no difference in habit weight (beta = -0.107); vigour cost was lower early than late (beta = -0.480)
- Descriptives: shorter mean posting latency during 'high' social distancing (1.55 vs 2.23 days, z = -11.0) and fewer mean 'likes' per post (6.19 vs 11.6, z = -2.43) but no difference in median 'likes' per user (1.32 vs 1.42, z = 1.30)
- Recovery: parameter difference recovery for habit weight r = .713 (80 posts per period) and r = .964 (500 posts per period); the generative RLH2HW model was recovered as best fitting in synthetic data (AICw .212 at 80 posts, .384 at 500 posts)

**Effect sizes:**

- Standardized regression coefficients (beta) for the social distancing effect on each RLH2 parameter: habit weight -0.263 (99% CI [-0.444, -0.082]), action learning rate 0.179 (99% CI [0.004, 0.355]), vigour cost -0.175, positive learning rate -0.007, negative learning rate 0.045; adjusted R2 of the whole regression models .057 (habit weight), .117 (action learning rate), .091 (cost), .025 (positive LR), .004 (negative LR); early vs late habit weight beta = -0.107, vigour cost beta = -0.480; AICw likelihood ratios: hybrid vs non-hybrid 16.88, RLH2 vs RLH1 1.24; mean AICw RLH2HW 0.307 vs RLH2 0.279 vs RLH2ALR 0.217; recovery correlations r = .713 and .964. Descriptive comparisons reported as z statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (the anonymous Twitter audience whose 'likes' are summed per post; reinforcement learning controller) and self (own previous posting latencies; habitual controller, non-social) [social] |
| Source content | outcomes (number of 'likes' received on each post, treated as reward) plus action/policy (non-social: own past inter-post latencies feeding the action prediction error) [social] |
| Target type | self (one's own posting behavior) [non-social, self-directed] |
| Target content | outcome (expected 'likes', i.e., expected social reward of one's own next post) and action/policy (own posting latency policy) [social] |

## Algorithmic level

**Winning model:** RLH2 (hybrid habit + model-free RL with separate positive/negative learning rates; 5 params: omega_H, alpha_R_P, alpha_R_N, C, alpha_a), then RLH2HW (RLH2 with a separate habit weight for high vs low social distancing; 6 params) as the best-fitting social distancing variant. Policy_t = omega_H * H_t + (1 - omega_H) * C / R-hat_t; tau_post, t ~ Exp(mean = Policy_t); R-hat_{t+1} = R-hat_t + alpha_R * (R_t - R-hat_t) with alpha_R = alpha_R_P if delta > 0 and alpha_R_N if delta < 0; H_{t+1} = H_t + alpha_a * (tau_post, t - H_t). Mean fitted values (RLH2): omega_H = 0.86, C = 9.83, alpha_R_P = 0.20, alpha_R_N = 0.12, alpha_a = 0.18.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule prediction error updating (reward prediction error on 'likes' and action prediction error on latency), combined in a weighted hybrid habit and model-free RL policy over an exponential response-latency distribution

**Class:** prediction error learning driving response vigour (posting latency), with weighted arbitration between a value-free habitual controller and a reward-driven controller; valence-asymmetric learning

**MB / MF / Bayesian:** MF (hybrid of a value-free habitual controller and a model-free RL controller; no model-based component)

**Learning algorithm class (LLM generated):** hybrid RL

**Parameters** ([S] marks a social parameter):

- omega_H (habit weight; weight on the habitual vs the 'likes'-driven RL policy; population mean 0.86) [S, indirectly: 1 - omega_H is the weight given to social reward]; alpha_R_P (positive learning rate on 'likes' prediction errors; mean 0.20) [S]; alpha_R_N (negative learning rate on 'likes' prediction errors; mean 0.12) [S]; C (vigour cost constant; mean 9.83); alpha_a (action learning rate in the habitual controller; mean 0.18). Means are population means of the RLH2 model without period-specific variants (Supplementary Text S4). Period-specific estimates for RLH2HW are shown in Fig 3 only; numeric per-period means are not reported.

**Update rule (LLM generated):**

```text
τPost t ~ Exp(Policyt) (2, as printed in this paper). Habit controller: δH t = τPost t − Ht (4); Ht+1 ⟵ Ht + αa ∗ δH t (5); Policyt+1 = Ht+1 (6). Reward controller: δRt = Rt − R̂t (7); R̂t+1 ⟵ R̂t + αR ∗ δRt (8); Policyt+1 = C / R̂t+1 (9). Valence asymmetry: αR = αR^P if δRt > 0, αR^N if δRt < 0 (10). Hybrid: Policyt = (ωH ∗ Policyt^H) + ((1 − ωH) ∗ Policyt^R) (11). (Supplement, 'Habit Model', 'Model Free Reinforcement Learning Models' and 'Hybrid Model Free Reinforcement Learning and Habit Models'; equation numbers as printed in this paper, which are offset by one from the companion paper.)
```

**Social term (LLM generated):**

```text
Rt is the number of 'likes' on post t, so δRt = Rt − R̂t (equation (7)) is a social-approval prediction error, updated with valence-specific rates αR^P = 0.20 and αR^N = 0.12 (equations (8) and (10)). The social-distancing effect is carried by the habit weight in Policyt = (ωH ∗ Policyt^H) + ((1 − ωH) ∗ Policyt^R) (equation (11)): in the winning variant RLH2HW, ωH is estimated separately for high vs low social distancing and is lower (i.e. more weight on the 'likes'-driven controller) during social distancing (standardized β = −0.263).
```

**Social parameter(s):** Habit weight omega_H (its complement 1 - omega_H is the weight on the RL controller learning from 'likes'; lower during social distancing, standardized beta = -0.263) and the positive and negative learning rates alpha_R_P and alpha_R_N on 'like' prediction errors, which quantify sensitivity to social approval feedback

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| FP (Fixed Policy) | constant policy (baseline, no learning) | 1 | AICw |
| CP (Changing Policy) | exponential time trend Policy_t = a - b * exp(-c * t) (baseline, no learning) | 3 | AICw |
| HP (Habitual Policy) | delta-rule action prediction error on own latencies (value-free habit) | 1 | AICw |
| RL1 (single learning rate model-free RL) | Rescorla-Wagner reward prediction error on 'likes' with vigour cost C | 2 | AICw |
| RL2 (double learning rate model-free RL) | Rescorla-Wagner with separate positive/negative learning rates and vigour cost | 3 | AICw |
| RLH1 (hybrid habit + single-LR RL) | weighted sum of habit and RL policies (habit weight omega_H) | 4 | AICw |
| RLH2 (hybrid habit + double-LR RL) - winner of the seven-model comparison | weighted sum of habit and valence-asymmetric RL policies | 5 | AICw (mean AICw 0.279 in the social distancing comparison) |
| RLH2 with social distancing variants of all five parameters | RLH2, each parameter estimated separately for high and low social distancing | 10 | AICw |
| RLH2HW (habit weight varies by social distancing) - best-fitting social distancing variant | RLH2 with two habit weights | 6 | AICw (mean 0.307) |
| RLH2ALR (action learning rate varies by social distancing) | RLH2 with two action learning rates | 6 | AICw (mean 0.217) |
| Control RLH2 variants with social distancing versions of non-significant parameters (positive LR, negative LR, cost; Fig S4) | RLH2 with one parameter duplicated by period | 6 | AICw (values only in Fig S4, not in text) |

**Comparison metric:** Akaike Information Criterion weights (AICw), mean across users; summed-AICw likelihood ratios for model classes (hybrid vs non-hybrid, valence-biased vs not)

**Fitting method:** individual-level-fit (maximum likelihood; negative log-likelihood minimized per user with R optim); period-specific parameter variants estimated within the same per-user fit

**Fitted data:** naturalistic behavior: inter-post latencies (time between successive tweets) with 'like' counts as rewards

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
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

**Method:** behavioural (observational digital trace data from Twitter; retrospective natural experiment; no neuroimaging)

**Population:** general population adult social media users (US Twitter users geo-located to New York and California); no demographic or clinical data (not reported (no demographic data available))

**Sample size:** N = 535 Twitter users (from 1,583 sampled; 553,945 posts; 331,640 in 'low' and 222,305 in 'high' social distancing; at least 80 posts per user per period), geo-located to New York and California; no age, gender or other demographic data available

**Publication type:** preprint

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- the study is a retrospective natural experiment and, as a result, lacks individual-level demographic or contextual data, which restricts insights into the mechanisms that may mediate or moderate observed associations, nor the representativeness of the sample
- differences in household size, mental health or age could shape how COVID-19 social distancing may translate into differences in social media use and social reward learning
- it remains unclear whether the observed associations are domain-general or specific to social (or social media) reward learning
- the hybrid habit-model free reinforcement learning model simplifies posting behaviour into two main components and may underrepresent the cognitive complexity of digital social media posting, for example posting is shaped not only by individual reinforcement but also by social observation and vicarious reinforcement from observing others' posts
- behavioural patterns may be further shaped by broader contextual factors such as time constraints, employment status, or sleep
- the model that considered social distancing-specific action learning rates did not improve model fit relative to the baseline hybrid model, suggesting that any differences in action learning rate are of limited explanatory value

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- citation year (the text carries no date; 2026 taken from the manifest for the v2 PsyArXiv version; MEDIUM); learning_mode_description (the paper does not use source/target language; coding the 'likes' source as 'group' and the target as 'self' is my inference; the habitual controller is non-social; MEDIUM); model_params mean values (population means from the RLH2 model without period variants, quoted in Supplementary Text S4 as simulation inputs, not from a parameter table; MEDIUM); all_models_tested n_params for FP and HP (1 each inferred from the text; initial values of H and R-hat are not described as free; MEDIUM); wc_rule3 (simulations exist but were run after fitting for recovery and sensitivity purposes, not as a pre-fit exploration of model behavior; MEDIUM); wc_rule6 (recovery from one generative model only, no confusion matrix; MEDIUM); wc_rule8 (no posterior predictive check found; the sensitivity simulation refits synthetic data but does not compare simulated with observed behavior; MEDIUM); model_mb_mf (labelled MF because both controllers are model-free/value-free; the habitual controller has no value at all; MEDIUM); population_age_range (not available; HIGH that it is absent); eligibility (social context is one-directional aggregate approval from an audience rather than an interactive partner; retained as eligible because the reward is real social feedback from other humans; MEDIUM)

---

Study ID `2454ff940bfe46fe6_s1` · [Open this study on the review website](../index.html#paper/davidson2026a)
