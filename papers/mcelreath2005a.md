# McElreath et al. (2005), Study 1 of 3

**Applying evolutionary models to the laboratory study of social learning**

McElreath, R., Lubell, M., Richerson, P. J., Waring, T. M., Baum, W., Edsten, E., Efferson, C., & Paciotti, B. (2005). Applying evolutionary models to the laboratory study of social learning. *Evolution and Human Behavior*, *26*(6), 483-508.

2005 · peer-reviewed journal · [DOI: 10.1016/j.evolhumbehav.2005.04.003](https://doi.org/10.1016/j.evolhumbehav.2005.04.003)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](mcelreath2005b.md) · [Study 3](mcelreath2005c.md)

Tags: behavioral, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A simple decaying memory of past outcomes described choices better than Bayesian alternatives, and people became less decisive as outcomes grew noisier. Establishing the asocial baseline first is what later allows anything extra to be attributed to social information rather than to a misspecified individual learner.

**Research question (LLM generated):** What individual learning rule people use in a fluctuating two-option environment, as a baseline against which social learning can be measured.

**Study focus (LLM generated):** Baseline individual (asocial) reinforcement learning in a fluctuating two-armed bandit; establishing the individual-learning model used as the substrate for the social models

**Task description:** Participants repeatedly chose which of two crops ('wheat' or 'potatoes') to plant in each of 20 seasons on each of 6 sequentially encountered farms (120 decisions), seeing only their own most recent yield as feedback. Yield variance was manipulated across farms (sigma^2 = 0.25, 4, 16) and on the last three farms the identity of the better crop could switch on any season with probability 1/20.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (single peer, Exp 2) / group (all group members, Exp 3); observed crop choice behavior (actions) |
| Target (learns about) | world; which of two crops has higher mean yield |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | b (choice sensitivity), c (memory decay) |
| θ, social parameter | a |
| Y, fit to | choice behavior |

## Computational level

**Players:** - Exp 1: Single agent (participant), no social targets
- Exp 2: Single agent (participant), single anonymous peer observable (groups of 4-6)
- Exp 3: Single agent (participant), multi-target (all group members observable; groups of 4-7)

**Agent constellation:** Individual [low confidence] (The manifest combines three distinct experiments into a single study entry, but the interaction topology actually differs across them: Experiment 1 = Individual (no social target at all); Experiment 2 = Dyadic-observation (one anonymous peer's prior choice observable, no live exchange); Experiment 3 = Group (all 4-7 group members' prior choices observable simultaneously, supporting conformity strategies). Coded here as Group to reflect the paper's most complex/culminating design (Experiment 3), but a single value cannot fully capture all three experiments' constellations.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the mean yield of wheat versus potatoes on the current farm from one's own most recent yield observations.
- Evaluation: Maintaining and updating an estimated mean yield for each crop (m_i) and weighting the difference between the two estimates by beta when choosing.
- Action / policy: Choosing which of the two crops to plant in each of 20 seasons on each of six farms.

**Partner type:** none (Participants sat in sessions of 6-10 but interacted only with their own terminal; no social information of any kind was available.)

**Setting:** lab

**Stimuli:** Abstract crop choice labels ("wheat"/"potatoes"), numerical yield feedback

**Keywords:** Social learning, Judgment, Conformity, Cultural evolution

### Main results and effect sizes

- Experiment 1 (36 participants, 4,320 planting decisions) established the individual-learning baseline for the later social experiments, using a repeated crop-choice task that is a Gaussian two-armed bandit with a finite horizon, with yield variance manipulated across farms (variances 0.25, 4 and 16) to make learning easy or hard
- Task difficulty behaved as intended: the proportion of correct planting decisions rose steadily across seasons at the low standard deviation and stayed near chance far longer at the high one, so the authors used sigma = 0.5 and sigma = 4 as the easy and difficult treatments in Experiments 2 and 3
- Three candidate learning models were compared, two Bayesian and one Memory Decay model in which the weight on past yields is a free parameter (gamma) rather than derived from the variance
- Memory Decay was the best-fitting model for 32 of 36 individuals (Bayes 1 for three, Bayes 2 for one), with mean gamma = 0.11 (range 0 to 0.50, median 0.065), and it also won in every one of the six pooled treatment conditions by AIC (Akaike weights 0.72 to 1.00)
- The fitted parameters were interpretable: choice became more random with respect to observed payoffs as both yield variance and the probability of environmental fluctuation increased (beta falling from 0.53 to 0.21), and gamma fell when variance was low or fluctuation likely, a quasi-Bayesian pattern in which old data are discounted when they are either uninformative or liable to be out of date

**Effect sizes:**

- Memory Decay best-fitting for 32 of 36 individuals; Akaike weights 0.72-1.00 across the six treatment conditions; mean gamma = 0.11 (range 0-0.50, median 0.065); beta falling from 0.53 to 0.21 with increasing variance and fluctuation

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (all group members' choices) [social] |
| Source content | action/policy (group members' crop choices, frequency-based) [social] |
| Target type | world (which crop is more profitable) [non-social] |
| Target content | state (world state; which option has higher mean) [non-social] |

## Algorithmic level

**Winning model:** Memory Decay: m_i^n = c*m_i^(n-1) + (1-c)*y_i^(n-1) with softmax choice (free parameters beta, c). Fits much better than Bayes 1 (known variance Bayesian updating) and Bayes 2 (running mean) by AIC/Akaike weights, even accounting for its extra parameter.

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
m_i^n = c·m_i^{n−1} + (1 − c)·y_i^{n−1} (Table 1, 'Memory Decay'; applies when crop i was chosen in round n−1, otherwise m_i^n = m_i^{n−1}); choice Pr_n(i) = exp(b·m_i^n) / (exp(b·m_i^n) + exp(b·m_j^n)) (Section 3)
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

**Study design:** experiment (task difficulty (payoff variance), environmental fluctuation, and amount of social information available (none/one peer/whole group))

**Field of study:** Anthropology / Cultural evolution

**Method:** behavioral (laboratory microsociety experiment)

**Population:** undergraduates

**Sample size:** N = 36 UC Davis psychology-subject-pool undergraduates (plus 8 additional participants run in a separate motivation-check session); tested in groups of 6-10 but making purely individual decisions with no interaction; 4,320 decisions analyzed.

**Publication type:** peer-reviewed journal

**Preregistered:** No / Not reported

**Role of modeling:** characterization (Estimated reliance on social learning (a) increased with task difficulty (higher payoff variance) and decreased with environmental fluctuation, and the best-fitting social-learning strategy shifted across conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- results from laboratory studies like this one need to be validated in naturalistic or quasi-naturalistic settings"
- "students in Western societies are repeatedly admonished to 'think for themselves'... Students in university are trained to learn in particular ways that are unlikely to be representative of most adults"
- "parameter and strategy estimates from any one sample are notoriously prone to overfitting"
- "these experiments obviously explore only a tiny fraction of the universe of meaningful learning environments and potential strategies available to people"
- "we have the wrong models. All models are simplifications"
- "many individuals never or almost never viewed social information

**Future directions (from the paper):**

- Further work will be needed to understand how the cues that the experiment provides activate existing strategies designed for learning in natural settings.
- New experiments using a different mechanism for manipulating the difficulty of individual learning would help to reconcile the discrepancy between theory and our experimental results.
- We found good evidence of individual variation in strategy in all three experiments, yet have made little effort to explain it
- we hope to address covariance with other individual characteristics in later work.
- Replication, of both parameter estimates and general results, both cross-culturally and across cultural domains, is essential.
- Results from laboratory studies like this one need to be validated in naturalistic or quasi-naturalistic settings, scaling individual-level process models up to predict large-scale dynamics.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM -- only AIC/Akaike weights and D reported; no standardized effect sizes (Cohen's d, r, etc.)
- model_class: MEDIUM -- classified as "prediction error learning / belief-weighted choice" but the Memory Decay model is not a standard PE model; it is a weighted average updating rule
- model_mb_mf: MEDIUM -- classified as MF; the Memory Decay model updates estimates based on observed yields without a generative model of the environment, but "MF" is typically RL terminology and this is not strictly RL

---

Study ID `a066703107fbc2fe0_s1` · [Open this study on the review website](../index.html#paper/mcelreath2005a)
