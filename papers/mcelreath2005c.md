# McElreath et al. (2005), Study 3 of 3

**Applying evolutionary models to the laboratory study of social learning**

McElreath, R., Lubell, M., Richerson, P. J., Waring, T. M., Baum, W., Edsten, E., Efferson, C., & Paciotti, B. (2005). Applying evolutionary models to the laboratory study of social learning. *Evolution and Human Behavior*, *26*(6), 483-508.

2005 · peer-reviewed journal · [DOI: 10.1016/j.evolhumbehav.2005.04.003](https://doi.org/10.1016/j.evolhumbehav.2005.04.003)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](mcelreath2005a.md) · [Study 2](mcelreath2005b.md) · Study 3

Tags: behavioral, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** With several peers visible, participants moved from proportional copying toward disproportionate majority following when the environment fluctuated, which is exactly when individual experience is least trustworthy. Conformity emerges as a response to uncertainty rather than being a constant feature of social learning.

**Research question (LLM generated):** Whether people weight the majority disproportionately when several peers' choices are visible, and under what conditions.

**Study focus (LLM generated):** Frequency-dependent social learning (conformity) from multiple peers, and its dependence on task difficulty and environmental fluctuation

**Task description:** Participants performed the same crop-choice bandit, but the social-information button now revealed the most recent planting decisions of ALL other members of their group as an unordered, unidentifiable vector of choices, making majority-rule (conformist) strategies possible. Yields, farm structure and fluctuation probability were as in the previous experiments.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (single peer, Exp 2) / group (all group members, Exp 3); observed crop choice behavior (actions) |
| Target (learns about) | world; which of two crops has higher mean yield |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | b (choice sensitivity), c (memory decay), a (reliance on social learning) |
| θ, social parameter | a |
| Y, fit to | choice behavior |

## Computational level

**Players:** - Exp 1: Single agent (participant), no social targets
- Exp 2: Single agent (participant), single anonymous peer observable (groups of 4-6)
- Exp 3: Single agent (participant), multi-target (all group members observable; groups of 4-7)

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Individual versus social learning trade-off; Copy strategies; Observational learning; Imitation; Conformity and majority influence; Social information seeking; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which crop has the higher mean yield on the current farm from own yields plus the distribution of all groupmates' most recent planting choices.
- Evaluation: Combining the individually learned crop value with the frequency of each choice among N observable targets through the reliance weight alpha in the Linear Imitation and Conformity models.
- Action / policy: Deciding whether to click for the vector of groupmates' choices, and which crop to plant.

**Partner type:** human (Real, anonymous co-participants: nine groups of 4-7 drawn from sessions of 6-10; participants saw an unidentifiable randomized vector of their groupmates' most recent crop choices and never their payoffs.)

**Setting:** lab

**Stimuli:** Abstract crop choice labels ("wheat"/"potatoes"), numerical yield feedback

**Keywords:** Social learning, Judgment, Conformity, Cultural evolution

### Main results and effect sizes

- Experiment 3 (49 participants in nine groups of four to seven, 5,880 decisions) let participants view the most recent planting decisions of all other group members, making frequency-dependent Conformity possible for the first time
- The access pattern replicated Experiment 2, with more clicking at high variance and less when means could fluctuate (odds ratios 0.917 and 1.541), and there was no relationship between group size and click frequency (0.29, 0.45, 0.36 and 0.25 for groups of four, five, six and seven), even though larger groups carry more information
- Linear Imitation and Conformity both fit much better than pure individual learning or Confirmation, and Confirmation did comparatively poorly everywhere, even against pure individual learning
- Conformity won only where the environment could fluctuate: with fluctuation at low variance it clearly outfit Linear Imitation (Akaike weight 1.00 versus 1.55e-04) and at high variance the two were essentially tied, whereas without fluctuation Linear Imitation was better regardless of variance (weights 0.99 and 0.93)
- At the individual level in the high-variance fluctuating treatment, 38 of 49 participants' choices were best predicted by Conformity and 11 by Linear Imitation, so conformist transmission appears only when there is a possibility of change in the environment
- Reliance on social learning was higher than in Experiment 2 (alpha up to 0.60 for Linear Imitation and 0.54 for Conformity) but fell as yield variance rose, which runs against the theoretical prediction that harder environments should increase social learning, a discrepancy the authors note between the click data, which fit the prediction, and the fitted reliance parameters, which do not

**Effect sizes:**

- Odds ratios 0.917 (low variance) and 1.541 (no fluctuation) for social information access; Akaike weight 1.00 for Conformity vs 1.55e-04 for Linear Imitation under low variance with fluctuation, and 0.99 and 0.93 for Linear Imitation without fluctuation; Conformity best for 38 of 49 individuals in the high-variance fluctuating treatment; social-reliance alpha up to 0.60 (Linear Imitation) and 0.54 (Conformity)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (all group members' choices) [social] |
| Source content | action/policy (group members' crop choices, frequency-based) [social] |
| Target type | world (which crop is more profitable) [non-social] |
| Target content | state (world state; which option has higher mean) [non-social] |

## Algorithmic level

**Winning model:** Linear Imitation and Conformity both clearly outperform Memory Decay and Confirmation. Linear Imitation is the better predictor when environmental fluctuation is absent (at both yield variances); Conformity is better when fluctuation is possible and yield variance is low, and ties with Linear Imitation when fluctuation is possible and variance is high (38 of 49 participants individually best fit by Conformity in the sigma = 4, p = .05 cell).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / belief-weighted choice with social information integration

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- b: choice sensitivity / inverse temperature (logit parameter); fitted values range 0.17-0.79 across conditions
- c: memory decay weight on previous estimate vs. new observation; fitted values 0.00-0.21; when c = 0, only most recent yield matters
- a [S]: reliance on social learning (0 = pure individual, 1 = pure social); fitted values 0.00-0.60 across conditions

**Update rule (LLM generated):**

```text
m_i^n = c·m_i^{n−1} + (1 − c)·y_i^{n−1} (Table 1, Memory Decay; individual-learning component L_i^n of all social models)
```

**Social term (LLM generated):**

```text
Linear Imitation: Pr_n(i) = (1 − a)·L_i^n + a·(x_i^{n−1}/N) (Eq. 1). Conformity: Pr_n(i) = (1 − a)·L_i^n + a·{ 1 if x_i^{n−1} > N/2; 0 if x_i^{n−1} < N/2; L_i^n if x_i^{n−1} = N/2 } (Eq. 3, Section 4)
```

**Social parameter(s):** a -- weight of social information relative to individual learning in choice probability. Controls the mixture between individual Memory Decay model and social learning strategy (Linear Imitation, Confirmation, or Conformity).

**Social parameter, fitted value:** a

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayes 1 | Bayesian updating | 1 | AIC |
| Bayes 2 | Bayesian updating (running mean) | 1 | AIC |
| Memory Decay | Parameterized exponential weighting | 2 | AIC |
| Memory Decay | Individual learning | 2 | AIC |
| Linear Imitation | Memory Decay + linear social | 3 | AIC |
| Confirmation | Memory Decay + confirmation social | 3 | AIC |
| Memory Decay | Individual learning | 2 | AIC |
| Linear Imitation | Memory Decay + linear social | 3 | AIC |
| Confirmation | Memory Decay + confirmation social | 3 | AIC |
| Conformity | Memory Decay + majority rule social | 3 | AIC |

**Comparison metric:** AIC, Akaike weights (w), D (goodness-of-fit relative to random model)

**Fitting method:** group-level-fit (maximum likelihood across all individuals within each treatment condition; also individual-level fits reported for some comparisons)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Anthropology / Cultural evolution

**Method:** behavioral

**Population:** undergraduates

**Sample size:** N = 49 UC Davis undergraduates recruited from classrooms, none of whom had participated in Experiments 1 or 2; nine anonymous groups (two of 4, three of 5, two of 6, two of 7); 5,880 decisions analyzed.

**Publication type:** peer-reviewed journal

**Preregistered:** No / Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- results from laboratory studies like this one need to be validated in naturalistic or quasi-naturalistic settings"
- "students in Western societies are repeatedly admonished to 'think for themselves'... Students in university are trained to learn in particular ways that are unlikely to be representative of most adults"
- "parameter and strategy estimates from any one sample are notoriously prone to overfitting"
- "these experiments obviously explore only a tiny fraction of the universe of meaningful learning environments and potential strategies available to people"
- "we have the wrong models. All models are simplifications"
- "many individuals never or almost never viewed social information

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM -- only AIC/Akaike weights and D reported; no standardized effect sizes (Cohen's d, r, etc.)
- model_class: MEDIUM -- classified as "prediction error learning / belief-weighted choice" but the Memory Decay model is not a standard PE model; it is a weighted average updating rule
- model_mb_mf: MEDIUM -- classified as MF; the Memory Decay model updates estimates based on observed yields without a generative model of the environment, but "MF" is typically RL terminology and this is not strictly RL

---

Study ID `a066703107fbc2fe0_s3` · [Open this study on the review website](../index.html#paper/mcelreath2005c)
