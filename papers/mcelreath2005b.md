# McElreath et al. (2005), Study 2 of 3

**Applying evolutionary models to the laboratory study of social learning**

McElreath, R., Lubell, M., Richerson, P. J., Waring, T. M., Baum, W., Edsten, E., Efferson, C., & Paciotti, B. (2005). Applying evolutionary models to the laboratory study of social learning. *Evolution and Human Behavior*, *26*(6), 483-508.

2005 · peer-reviewed journal · [DOI: 10.1016/j.evolhumbehav.2005.04.003](https://doi.org/10.1016/j.evolhumbehav.2005.04.003)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](mcelreath2005a.md) · Study 2 · [Study 3](mcelreath2005c.md)

Tags: behavioral, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Use of one other person's choice depended on the environment: participants sought social information more when their own experience was noisy and less when conditions kept changing, and they moved between straightforward copying and using the peer as confirmation. Social learning here is deployed according to circumstances rather than as a fixed disposition.

**Research question (LLM generated):** Whether people copy a single peer's choice in proportion to its availability, or use it mainly to confirm what they already believe.

**Study focus (LLM generated):** Social learning from a single peer: linear imitation versus confirmation-based use of one other person's choice, and how reliance on it tracks task difficulty and environmental fluctuation

**Task description:** Participants performed the same 6-farm, 120-decision crop-choice bandit, but after the first season on each farm could click a button to view the most recent planting decision (not the yield) of one randomly chosen anonymous member of their own group. Participants were told that all members of their group faced identical means, variances and simultaneous environmental switches.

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

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Individual versus social learning trade-off; Copy strategies; Observational learning; Imitation; Social information seeking; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which crop has the higher mean yield on the current farm, using both one's own past yields and one peer's most recent planting choice.
- Evaluation: Combining the individually learned crop value (the Memory Decay estimate L_i) with the peer's observed choice through the weight alpha in the Linear Imitation and Confirmation models.
- Action / policy: Deciding whether to click to view the peer's last planting decision, and which crop to plant that season.

**Partner type:** human (Real, anonymous co-participants: sessions of 6-10 were split into 12 anonymous groups of 4-6, and the software passed one randomly chosen group member's most recent planting decision to the participant on request.)

**Setting:** lab

**Stimuli:** Abstract crop choice labels ("wheat"/"potatoes"), numerical yield feedback

**Keywords:** Social learning, Judgment, Conformity, Cultural evolution

### Main results and effect sizes

- Experiment 2 (55 participants in 12 groups of four to six, 6,360 decisions) added the option of clicking to see the most recent planting decision, but not the yield, of one randomly chosen anonymous group member, testing linear imitation against a Confirmation strategy in which a peer's matching choice is used to keep one's own behavior
- Access to social information varied enormously between people: 20 of 55 participants never or almost never clicked, while the rest spread across the whole range; averaged across participants, clicking peaked at 0.5 in the second season and declined to just above 0.2 by the last, and only about 20% were still viewing social information by the end of a farm
- Access followed the theoretical predictions: within participants, clicking increased with yield variance (odds ratio 0.852 for the low-variance farms) and decreased when the means could fluctuate (odds ratio 1.144 for no fluctuation), with a modest interaction retained in the best-AIC model
- Model fits were treatment-dependent: at low variance with no fluctuation Linear Imitation fit best (Akaike weight 0.78), at low variance with fluctuation Confirmation fit best (weight 0.99), and at high variance the individual and both social models all earned support with Confirmation consistently somewhat better than Linear Imitation
- Reliance on social learning was modest throughout (alpha estimates 0.04 to 0.42), and the authors caution that the better fit of social models applies only to the minority who actually clicked, since many participants must be described as pure individual learners

**Effect sizes:**

- Odds ratio 0.852 for clicking at low yield variance; odds ratio 1.144 for no environmental fluctuation; Akaike weights 0.78 (Linear Imitation, low variance no fluctuation) and 0.99 (Confirmation, low variance with fluctuation); social-reliance alpha estimates 0.04-0.42

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (all group members' choices) [social] |
| Source content | action/policy (group members' crop choices, frequency-based) [social] |
| Target type | world (which crop is more profitable) [non-social] |
| Target content | state (world state; which option has higher mean) [non-social] |

## Algorithmic level

**Winning model:** No single overall winner; Memory Decay (individual), Linear Imitation (Memory Decay plus a social weight alpha, Eq. 1) and Confirmation (Eq. 2) were compared by AIC/Akaike weights within each treatment cell. Linear Imitation best at low yield variance with no fluctuation (w = 0.78); Confirmation best when fluctuation was possible (w = 0.99); at high variance all three models earn support with Confirmation consistently slightly ahead. Conformity (Eq. 3) is not estimable with a single visible peer.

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
Linear Imitation: Pr_n(i) = (1 − a)·L_i^n + a·(x_i^{n−1}/N) (Eq. 1, Section 4; x_i^{n−1} = number of observable targets who chose i in round n−1, N = number of targets, a = reliance on imitation vs individual learning). Confirmation: Pr_n(i) = (1 − a)·L_i^n + a·{ (x_i^{n−1}/N)·[c^{n−1} = i: 1; c^{n−1} ≠ i: L_i^n] + ((N − x_i^{n−1})/N)·[c^{n−1} = i: L_i^n; c^{n−1} ≠ i: 0] } (Eq. 2; c^{n−1} = the individual's own choice in round n−1)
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

**Sample size:** N = 55 UC Davis undergraduates, none of whom took part in Experiment 1; sessions of 6-10 split into 12 anonymous groups (eight of 4, three of 5, one of 6); 6,360 decisions analyzed.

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

Study ID `a066703107fbc2fe0_s2` · [Open this study on the review website](../index.html#paper/mcelreath2005b)
