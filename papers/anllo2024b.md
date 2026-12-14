# Anlló et al. (2024), Study 2 of 2

**Experience and advice consequences shape information sharing strategies**

Anlló, H., Salamander, G., Raihani, N., Palminteri, S., & Hertz, U. (2024). Experience and advice consequences shape information sharing strategies. *Communications Psychology*, *2*, 123. https://doi.org/10.1038/s44271-024-00175-5

2024 · peer-reviewed journal · [DOI: 10.1038/s44271-024-00175-5](https://doi.org/10.1038/s44271-024-00175-5) · [code/repository](https://osf.io/v2q5p)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](anllo2024a.md) · Study 2

Tags: preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Charging for advice sharply reduced how often people gave it, while reputational stakes increased it; both weakened the link between advice and the adviser's actual confidence. Incentives around communication shape not only how much information circulates but how faithfully it represents what the adviser has learned.

**Research question (LLM generated):** Whether attaching costs, reputational stakes, or responsibility to advice changes how closely advice reflects the adviser's own knowledge.

**Study focus (LLM generated):** How monetary, reputational, and responsibility consequences of advising modulate the relationship between experiential knowledge (via RL) and advice-giving behavior.

**Task description:** Same 2-armed bandit fishing task as Study 1, but with four between-subjects conditions for advice consequences: No cost (replication), Monetary (small cost to advise), Reputation (public adviser rating), and Responsibility (advice compels future participants' choices).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes on chosen option |
| Target (learns about) | World; value of choice options (lakes) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature) |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), unidirectional advice to future participants; 4 between-subjects conditions

**Agent constellation:** Cascade [medium confidence] (Same fishing bandit task as Study 1; the added monetary/reputation/responsibility consequence conditions change the cost/incentive of broadcasting advice but do not introduce a live partner who interacts with or responds to the participant in-session.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Instruction and teaching; Reputation; Exploration and exploitation; Social presence and audience; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting each lake's fish yield through Q-learning updates on experienced outcomes, exactly as in Study 1.
- Evaluation: Weighing the consequences of advising against confidence in one's own choice: paying 1 fish to publish, risking a public adviser rating, or accepting responsibility for future participants' choices.
- Action / policy: Choosing a lake and then deciding whether to publish that choice as advice under the assigned consequence condition.

**Partner type:** human (Advice recipients were framed as future human participants; in the Reputation condition participants were told a public adviser rating would accompany their advice, and in the Responsibility condition that their advice would determine future participants' choices. No counterpart was present during the session.)

**Setting:** online

**Stimuli:** Abstract lakes (2-armed bandit), numerical fish yield feedback, advice consequence framing (monetary cost / reputation rating / responsibility)

### Main results and effect sizes

- Advice consequences modulated advising (AC main effect: χ²(3) = 56, p < .001)
- Monetary cost strongly inhibited advice (mean advice: Money = 0.27, No cost = 0.60, Reputation = 0.76, Responsibility = 0.64)
- P(choice) still predicted advice (OR = 8.17, χ²(1) = 666, p < .001)
- P(choice) × AC interaction: χ²(3) = 80, p < .001 — monetary and reputational consequences flattened the relationship
- P(choice) × SPIN interaction replicated (χ²(1) = 27, p < .001)
- Triple interaction P(choice) × AC × SPIN: χ²(3) = 22, p < .001
- Triple interaction P(choice) × AC × PTM: χ²(3) = 25, p < .001
- Prosociality × P(choice) interaction emerged (OR = 0.40, χ²(1) = 4, p = .036)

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

- Same as Study 1: α (learning rate), β (inverse temperature), plus group-level hyperparameters.

**Update rule (LLM generated):**

```text
PE = Reward − Q(choice) (Eq. 1); Q(choice) = Q(choice) + α_i · PE (Eq. 2); p(choice)_t = exp(β_i · Q(choice)_t) / (exp(β_i · Q(choice)_t) + exp(β_i · Q(unchosen)_t)) (Eq. 3) (Methods, Study 1 'Computational modelling'; the same Q-learning model was fitted to the Study 2 data, Methods Study 2 'Reinforcement learning analyses')
```

**Social term (LLM generated):**

```text
No social term in the learning model; advice giving is modelled separately by mixed-effects logistic regression on the model-derived P(choice) and PE with advice-consequence condition (AC) as a factor, P(advice) ~ P(choice) × AC × (PTM altruism score + SPIN fear score) (Methods, Study 2)
```

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning | Q-learning | 2 | Bayesian hierarchical (Stan) |

**Comparison metric:** N/A — only one model tested

**Fitting method:** Individual-level fit (hierarchical Bayesian)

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

**Population:** healthy adults

**Sample size:** N = 210 (4 conditions of ~53 each; per condition ~53 male/female, mean age ~37). After excluding over-advisers: N = 165.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/gws8t, January 6, 2023)

**Role of modeling:** characterization (Model-derived accumulated knowledge P(choice) and prediction error were used as predictors of advice-giving (advice rose with P(choice) and positive PE); advice-consequence conditions shifted overall advice frequency (monetary lowered, reputation raised it) without extinguishing the P(choice) relationship, and social anxiety interacted with P(choice).)

**Code / repository:** [https://osf.io/v2q5p](https://osf.io/v2q5p)

**Limitations (from the paper):**

- Same as Study 1 (reported in a single Limitations section covering both studies).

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
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source+target |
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

Study ID `ae55e9533511109cd_s2` · [Open this study on the review website](../index.html#paper/anllo2024b)
