# Anlló et al. (2024), Study 1 of 2

**Experience and advice consequences shape information sharing strategies**

Anlló, H., Salamander, G., Raihani, N., Palminteri, S., & Hertz, U. (2024). Experience and advice consequences shape information sharing strategies. *Communications Psychology*, *2*, 123. https://doi.org/10.1038/s44271-024-00175-5

2024 · peer-reviewed journal · [DOI: 10.1038/s44271-024-00175-5](https://doi.org/10.1038/s44271-024-00175-5) · [code/repository](https://osf.io/v2q5p)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](anllo2024b.md)

Tags: preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Advice-giving tracked how settled the adviser's own preference had become through their private learning, and was more likely after outcomes that confirmed that preference. The information that circulates in a group is therefore filtered by where each individual sits on their own learning curve, and is biased toward conclusions already reached rather than toward what is most informative.

**Research question (LLM generated):** What determines when a person chooses to pass their own experience on to others as advice.

**Study focus (LLM generated):** Advice giving / information sharing: how an adviser's own accumulated experiential knowledge in a reinforcement-learning bandit task shapes their trial-by-trial decision to broadcast their choice as advice to others

**Task description:** Participants completed a 2-armed bandit task (framed as a fishing trip) where they chose between two lakes to maximize fish yield over three expeditions of varying difficulty (Easy, Medium, Hard), and on each trial decided whether to broadcast their choice as advice to future participants.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes on chosen option (fish yield) |
| Target (learns about) | World; value of choice options (lakes) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature) |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), unidirectional advice to unspecified future participants

**Agent constellation:** Cascade [medium confidence] (The bandit-task learning itself is solitary; the only social element is a one-way broadcast of advice to an unspecified, non-live pool of future participants who never appear or respond within the session, so no live interactive or observed partner exists in-task.)

**Topic (LLM generated):** Advice, instruction and communicated information; Instruction and teaching; Exploration and exploitation [medium confidence]

**Agent goal:**

- Prediction: Predicting the fish yield of each of two lakes from experienced outcomes, via Q-learning value updates driven by the reward prediction error (initial Q = 0.5), across Easy (6.5/3.5), Medium (6/4) and Hard (5.5/4.5) expeditions.
- Action / policy: Two coupled action selections per trial: which lake to fish from, and whether to publish that choice as advice for future participants (decided after choosing but before seeing the outcome).

**Partner type:** human (Advice recipients were described as future human participants performing the same task; they were never present and no advice was received in return, so there was no live counterpart during the session.)

**Setting:** online

**Stimuli:** Abstract lakes (2-armed bandit), numerical fish yield feedback (Gaussian-distributed rewards)

### Main results and effect sizes

- Advice-giving increased with trial progression and was higher on easier blocks (Block main effect: χ²(2) = 28, p < .001; Trial number: OR = 1.22)
- Choice probability (from Q-learning) strongly predicted advice-giving (P(choice) main effect: OR = 19.89, χ²(1) = 1206, p < .001)
- Positive prediction errors predicted higher advice probability (PE: OR = 1.72, χ²(1) = 18, p < .001)
- Social anxiety × P(choice) interaction: more socially anxious participants more likely to advise during exploitation (OR = 1.28, χ²(1) = 7, p = .008)
- PTM altruism marginally predicted higher advice (OR = 1.34, χ²(1) = 4, p = .046)
- 36.2% of participants were "over-advisers" (advised on every trial)
- Advised trials were more accurate than non-advised trials

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (fish yield / reward) [non-social] |
| Target type | world (option/lake values) [non-social] |
| Target content | stimulus (reward value of options) [non-social] |

## Algorithmic level

**Winning model:** Q-learning (1 α, 1 β; hierarchical Bayesian fit via Stan)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) — individual-level, logit-transformed; governs value updating
- β (inverse temperature) — individual-level, exp-transformed; governs choice stochasticity
- Group-level: α_group, β_group, σ_α, σ_β, ρ (correlation between α and β)
- No social parameters — model fitted to choice data only, not to advising

**Update rule (LLM generated):**

```text
PE = Reward − Q(choice) (Eq. 1); Q(choice) = Q(choice) + α_i · PE (Eq. 2); p(choice)_t = exp(β_i · Q(choice)_t) / (exp(β_i · Q(choice)_t) + exp(β_i · Q(unchosen)_t)) (Eq. 3) (Methods, Study 1, 'Computational modelling'; initial Q = 0.5, rewards divided by 10)
```

**Social term (LLM generated):**

```text
No social term in the learning model; advice giving is modelled separately by mixed-effects logistic regression on the model-derived P(choice) and PE, e.g. P(advice) ~ P(choice) × AC × (PTM altruism score + SPIN fear score) (Methods, Study 2 pre-registered analyses)
```

**Social parameter(s):** None. The Q-learning model captures non-social reward learning. Advice-giving was modeled via mixed-effects logistic regression using model-derived P(choice) and PE as predictors, not via a social parameter in the computational model itself.

### Model comparison

- Only one model was fitted. The authors explicitly state: "the models implemented here were limited to the extensively tried and tested classical versions of the Q-learning framework... pitting these models against alternative possible better models including different sets of parameters was beyond the scope of the present work."
- [{"name": "Q-learning", "family": "Q-learning", "n_params": 2, "metric": "Bayesian hierarchical (Stan)"}]

**Comparison metric:** N/A — only one model tested

**Fitting method:** Individual-level fit (hierarchical Bayesian; individual parameters derived from group-level via Cholesky decomposition)

**Fitted data:** Choice behavior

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

## Study methodology, limitations and future directions

**Study design:** experiment (advice consequences between-participants (no cost / monetary cost / reputation / responsibility) and task/block difficulty (easy/medium/hard))

**Field of study:** Psychology

**Method:** Behavioral / online

**Population:** healthy adults (M=36.8 (SD=11.7))

**Sample size:** N = 373 (187 male, 186 female); median age 35 (M = 36.8, SD = 11.7). After excluding over-advisers: N = 238.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/v2q5p, January 30, 2022)

**Role of modeling:** characterization (Model-derived accumulated knowledge P(choice) and prediction error were used as predictors of advice-giving (advice rose with P(choice) and positive PE); advice-consequence conditions shifted overall advice frequency (monetary lowered, reputation raised it) without extinguishing the P(choice) relationship, and social anxiety interacted with P(choice).)

**Code / repository:** [https://osf.io/v2q5p](https://osf.io/v2q5p)

**Limitations (from the paper):**

- "more ecological settings with actual exposure to real-world social consequence and real social expectations may result in a heightened importance of psychosocial individual differences like social anxiety and altruism"
- "lack of second-order confidence measures"
- "trial progression could affect our results in unexpected ways" (boredom, attention, confidence fluctuations, evidence accumulation thresholds)
- "focused here only on two individual traits, prosociality and social anxiety, and on a limited number of potential consequences of advice giving

**Future directions (from the paper):**

- Future lines of research should consider the impact of the incentive structure on information sharing across cultures, which may balance social and monetary incentives differently.
- Future efforts considering real-time multiplayer paradigms should recover at least some measure of confidence, as it is likely that a confident-by-proxy scenario could explain the differences between heeding curated advice vs. direct imitation.
- Future work should target these elements, possibly by including race models, drift-diffusion models and subjective metacognitive trial-by-trial checks.
- It is possible that more ecological settings with actual exposure to real-world social consequence and real social expectations may result in a heightened importance of psychosocial individual differences like social anxiety and altruism.
- We also observed significant effects of prosocial tendencies, which were not observed in the first experiment and therefore require future investigations.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `social_param`: None — LOW confidence. The computational model has no social parameter; the social element is in the regression, not the RL model.
- `eligibility_flag`: MEDIUM confidence. This is a borderline case: the computational model (Q-learning) is non-social and fitted to non-social choice data. The social component (advice-giving) is the dependent variable in statistical models, not in the computational model. Depending on review criteria strictness, this may not qualify as a "computational model of social learning."
- `model_comparison_metric`: N/A — only 1 model tested. HIGH confidence this is absent.
- `winning_model` formula details: Q-learning equations are fully specified (Eqs. 1-10). HIGH confidence.

## Task figure

![Task figure](../task_figures/ae55e9533511109cd.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ae55e9533511109cd_s1` · [Open this study on the review website](../index.html#paper/anllo2024a)
