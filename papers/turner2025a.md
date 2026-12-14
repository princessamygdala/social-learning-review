# Turner et al. (2025)

**A computational model of reward learning and habits on social media. [Preprint]**

Turner, G., Gunschera, L. J., Subrahmanya, S., Salecha, A., Eichstaedt, J. C., & Lockwood, P. L. (2026). A computational model of reward learning and habits on social media. *Nature Communications*. https://doi.org/10.1038/s41467-026-73547-6

2025 · preprint · [DOI: 10.1038/s41467-026-73547-6](https://doi.org/10.1038/s41467-026-73547-6)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, online, Adolescents, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Posting was best described as a mixture of reward-driven and habitual control, with the most frequent posters showing the most habitual and least goal-directed control, and no relationship to wellbeing. Social reward learning models can be applied to naturalistic behavioral records, and doing so places habit rather than reward sensitivity at the center of heavy use.

**Research question (LLM generated):** Whether posting on social media is driven by the social approval a post receives or by habit.

**Study focus (LLM generated):** Reward learning and habit formation on social media (Twitter/X). Whether posting behavior is driven by goal-directed reinforcement learning, habits, or a hybrid of both.

**Task description:** Users post on Twitter/X and receive Likes as social feedback. The model characterizes how the latency between successive posts is modulated by the history of Likes received (goal-directed RL component) and by the history of previous posting latencies (habitual component). This is naturalistic social media data, not a laboratory task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group (Twitter followers); social reward outcomes (Likes on posts) |
| Target (learns about) | self; own posting behavior/policy (posting latency) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_r (reward learning rate), α_a (action learning rate), C (vigour cost), ω_h (habit weight) |
| θ, social parameter | alpha_a |
| Y, fit to | choice behavior (posting latencies as continuous variable) |

## Computational level

**Players:** Single agent (participant), multi-target (followers on Twitter/X providing Likes)

**Agent constellation:** Group (The user posts on Twitter/X and receives Likes aggregated from a large, unspecified crowd of followers (no explicit network/graph structure is modeled), consistent with the Group category (crowd feedback).)

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Strategy arbitration and selection; Social approval as reinforcement [medium confidence]

**Agent goal:**

- Evaluation: Estimating the expected reward rate of posting from the history of Likes received, updated by reward prediction errors on each post's Like count.
- Action / policy: Setting the next action, i.e. the latency before posting again, as a weighted combination of a goal-directed policy driven by expected Likes and a habitual policy driven by the history of previous posting latencies.

**Partner type:** human (Real Twitter/X followers whose aggregate Likes constitute the reward signal; no scripted or experimental partner.)

**Setting:** digital platform

**Stimuli:** Real-world Twitter posting data; rewards operationalized as number of Likes per post; also tested with Retweets and Likes+Retweets combined

### Main results and effect sizes

- Model comparison: RLH1 (hybrid RL-habit, single learning rate) was the winning model in the confirmatory sample (mean AICw = 0.290), outperforming pure RL, pure habit, and baseline models
- Model falsification: Empirical data showed significant RL behavioral signature (b = -0.031 [SE = 0.002], p < 0.001), falsifying non-RL models
- Posting latency negatively predicted habit weight (b = -0.022 [SE = 0.005], p < 0.001)
- Posting latency positively predicted action learning rate (b = 0.047 [SE = 0.005], p < 0.001)
- Posting latency did not predict reward learning rate (b = 0.006 [SE = 0.006], p = 0.343)
- Age positively predicted habit weight (b = 0.001 [SE = 0.001], p = 0.015)
- Males had higher habit weight than females (t(1182) = -1.96, p = 0.050)
- No significant relationship between wellbeing (AHI) and any model parameter

**Effect sizes:**

- Habit weight ~ posting latency: b = -0.022 [SE = 0.005]
- Action learning rate ~ posting latency: b = 0.047 [SE = 0.005]
- Habit weight ~ age: b = 0.001 [SE = 0.001]
- Habit weight ~ gender: t(1182) = -1.96
- RL signature (empirical): b = -0.031 [SE = 0.002]
- Note: standardized effect sizes (Cohen's d, r, etc.) not reported

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (followers providing Likes) [social] |
| Source content | outcome (number of Likes received on posts) [social] |
| Target type | self [non-social] |
| Target content | action/policy (posting latency / frequency) [non-social] |

## Algorithmic level

**Winning model:** RLH1: Hybrid RL-Habit model (single learning rate). Policy_t = omega_h * Policy[H]_t + (1 - omega_h) * Policy[G]_t, where Policy[H] is habitual (action TD learning) and Policy[G] = C / R-hat (goal-directed RL). 4 free parameters: alpha_r (reward LR), alpha_a (action LR), C (vigour cost), omega_h (habit weight).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning (dual-system: goal-directed PE learning + habitual action PE learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_r (reward learning rate): controls recency-weighting of reward prediction errors. Confirmatory median = 0.032 (RLH1)
- C (vigour cost constant): scales relationship between expected reward and posting latency. Confirmatory median = 1.424 (RLH1)
- alpha_a (action learning rate) [S]: controls recency-weighting of action prediction errors in habitual system. Confirmatory median = 0.136 (RLH1)
- omega_h (habit weight) [S]: relative weight of habitual vs goal-directed controller, 0 = fully goal-directed, 1 = fully habitual. Confirmatory median = 0.944 (RLH1)

**Update rule (LLM generated):**

```text
Habit: δ_A, t = τ_post, t − H_t (Equation 3); H_{t+1} ← H_t + α_A ∗ δ_A, t (Equation 4); Policy[H]_{t+1} = H_{t+1} (Equation 5). Reward: δ_R, t = R_t − R̂_t (Equation 6); R̂_{t+1} ← R̂_t + α_R ∗ δ_R, t (Equation 7); Policy[G]_{t+1} = C / R̂_{t+1} (Equation 8). RLH1: Policy_t = (ω_h ∗ Policy[H]_t) + ((1 − ω_h) ∗ Policy[G]_t) (Equation 10) [Methods 4.e 'Computational models', preprint lines 887-993]
```

**Social term (LLM generated):**

$$
\delta _R,t = R_t - R_t
$$

**Social parameter(s):** omega_h (habit weight) — governs the balance between habitual (perseverative) and goal-directed (reward-maximizing) posting behavior; relates to individual differences in age, gender, and posting frequency. Also alpha_a (action learning rate) — indexes consistency/predictability of posting behavior over time.

**Social parameter, fitted value:** alpha_a = 0.136

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fixed Policy (FP) | Baseline | 1 | AICw = 0.085 |
| Changing Policy (CP) | Baseline | 3 | AICw = 0.152 |
| Habitual Policy (HP) | Habit (TD action learning) | 1 | AICw = 0.061 |
| RL1 (single LR) | Reinforcement learning | 2 | AICw = 0.042 |
| RL2 (double LR) | Reinforcement learning | 3 | AICw = 0.088 |
| RLH1 (RL-habit, single LR) | Hybrid RL-habit | 4 | AICw = 0.290 |
| RLH2 (RL-habit, double LR) | Hybrid RL-habit | 5 | AICw = 0.283 |

**Comparison metric:** AICw (Akaike Information Criterion weights), individual-level MLE. Also used Bayesian model comparison (BMS) via VBA package. Model falsification used as complementary absolute criterion.

**Fitting method:** individual-level-fit (MLE using R 'optim' function, with minimum n_params * 10 random start values)

**Fitted data:** choice behavior (posting latencies as continuous variable)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** behavioral (online / computational modeling of naturalistic social media data)

**Population:** adolescents (13–99)

**Sample size:** N = 2,696 total Twitter users (discovery sample: N = 1,138 [706 female]; confirmatory sample: N = 1,558 [998 female]); ages 13-99 (mean = 36, SD = 14 in both samples); 684,943 posts total; minimum 80 posts per user

**Publication type:** preprint

**Preregistered:** Yes (https://osf.io/jybhx; confirmatory analyses preregistered after discovery sample analyses; three documented deviations from preregistration)

**Role of modeling:** mediator / correlate (no manipulation; naturalistic Twitter data. Higher posting frequency correlated with higher habit weight and lower action learning rate; age and gender predicted habit weight (older users and men more habitual); no relation to wellbeing)

**Code / repository:** not reported

**Limitations (from the paper):**

- Both our model and dataset are simplifications of a complex process"
- model considers only two generative processes (habitual and model-free RL) whereas in reality many more cognitive processes govern posting (e.g., model-based RL, social learning)
- model assumes rewards delivered on ratio schedule such that Likes do not depend on posting latency
- model assumes all posts are the same action
- related model parameters to individual differences only via cross-sectional correlations
- future research needed for causal pathways via longitudinal modelling or experimental intervention

**Future directions (from the paper):**

- Future work will be needed to establish whether, and if so under what conditions, humans exhibit a positivity bias when learning from social media rewards.
- Future work which relates our model parameters to negative wellbeing in clinical and nonclinical groups could both help extend computational psychiatry to more ecologically valid contexts and elucidate how negative wellbeing relates to social media behavior.
- Future research is needed to dissect the causal pathways between these cognitive processes and individual differences of interest, for example via longitudinal modeling or experimental intervention.
- Future work could reintroduce parameters into the model to account for more complexity, for example more complex cognitive processes, different actions such as posts with different types of content, and other types of rewards or punishments.
- The model could be used in future to describe and compare the cognitive processes underlying other actions, for example passive social media behaviors such as scrolling for newsfeed rewards, or other real-world online or offline behaviors.
- We hope that this proof-of-concept for identifying individual differences in social media use will prompt future researchers to investigate other individual differences as well as interactions.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- doi: LOW confidence — no DOI found in document; appears to be a preprint
- publication_type: MEDIUM confidence — format consistent with preprint but no explicit statement of where submitted/posted (no "bioRxiv" or "PsyArXiv" header visible)
- effect_size: MEDIUM confidence — only unstandardized regression coefficients reported; no standardized effect sizes
- learning_mode source type: MEDIUM confidence — Likes come from followers (social/group) but could also be conceptualized as "world" (platform-mediated feedback)

---

Study ID `a1a5092dd3224df6e_s1` · [Open this study on the review website](../index.html#paper/turner2025a)
