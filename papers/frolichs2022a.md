# Frolichs et al. (2022), Study 1 of 5

**Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2**

Frolichs, K. M. M., Rosenblau, G., & Korn, C. W. (2022). Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-33418-2](https://doi.org/10.1038/s41467-022-33418-2) · [code/repository](https://github.com/dnhi-lab/PerLe)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](frolichs2022b.md) · [Study 3](frolichs2022c.md) · [Study 4](frolichs2022d.md) · [Study 5](frolichs2022e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Forming an impression of someone is not trait-by-trait association. People generalize each new piece of evidence to traits that resemble it and anchor their estimates on a population norm, which means models of social learning describe behavior better once existing knowledge structure is written into the update rule rather than left out of it.

**Research question (LLM generated):** Whether learning what a stranger is like relies on structured prior knowledge, specifically the similarity relations among personality traits and a sense of what people in general are like.

**Study focus (LLM generated):** Trait inference / personality learning: baseline test of whether learning about others' Big-Five traits uses fine- vs coarse-grained trait structure and a population reference point.

**Task description:** Participants estimated on a 1-8 scale how each of four unknown people had rated themselves on 60 personality trait adjectives spanning all five Big-Five factors, receiving that person's actual self-rating as feedback after every estimate. Profiles were real self-ratings from an earlier sample (Korn et al., 2012); 60 trials per profile, 240 trials total.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's personality trait self-ratings (feedback); Source: other (stranger profiles) |
| Target (learns about) | Others' personality traits; Target: other (strangers) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), γ (reference-point weight), starting value |
| θ, social parameter | gamma |
| Y, fit to | choice behavior (trait rating predictions) |

## Computational level

**Players:** Single agent (participant), multi-target (4-5 stranger profiles per experiment)

**Agent constellation:** Dyadic-observation (Paper explicitly states participants 'never met these people' and learned via trial-by-trial feedback (the other person's own self-rating) rather than direct interaction. Each of the 4-5 profiles per experiment constitutes a separate one-on-one passive-learning episode (sequential, not simultaneous), so the topology is dyadic-observation, repeated across profiles.)

**Topic (LLM generated):** Mentalizing and social inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting, on each trial, the number (1-8) the target person gave themselves on the currently displayed trait adjective, before seeing that self-rating as feedback.
- Inference: Inferring each target's standing on the underlying Big-Five personality dimensions from feedback on individual adjectives, and inferring untested traits from correlated ones via the granularity structure.

**Partner type:** human (Profiles were the real self-ratings of people from an earlier lab sample (Korn et al., 2012), presented with fabricated names and demographics; participants never met or interacted with them.)

**Setting:** lab

**Stimuli:** German personality trait adjectives or IPIP sentences, numerical feedback (1-8 Likert scale)

### Main results and effect sizes

- Experiment 1 (n = 35; four real profiles, 60 trait adjectives spanning all five Big-Five factors, 240 trials) found prediction errors decreased over trials (r(58) = -0.523), confirming that participants learned
- Both fixed- and random-effects Bayesian model comparison selected Model 5 [Fine Granularity and Population Reference Point], meaning participants used population averages as a starting point and additionally scaled each update by the fine-grained similarity between the current trait and every other trait in the set, rather than generalizing only within a Big-Five factor
- A model-free GLM agreed: of three regressors capturing standard Rescorla-Wagner learning, coarse within-factor generalization and fine-grained item correlations, only the fine-grained regressor was significant (t(34) = -1.7109, p = 0.0481; the others p = 0.8198 and p = 0.8974)
- Simulations disregarding participants' behavior confirmed Model 5 was also the best-performing strategy available for this task, so participants adopted a good strategy rather than merely a describable one
- Parameter recovery was satisfactory (learning rate r >= 0.79, weighting parameter r >= 0.97, starting value r >= 0.82) and all five models were correctly recovered in at least 96.5% of simulations

**Effect sizes:**

- r(58) = -0.523; t(34) = -1.7109, p = 0.0481; the others p = 0.8198 and p = 0.8974

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger profiles) [social] |
| Source content | outcome (trait self-rating feedback) [social] |
| Target type | other (strangers) [social] |
| Target content | state (personality traits) [social] |

## Algorithmic level

**Winning model:** Model 5 [Fine Granularity & Population RP]: P(t+1, All) = gamma*RP + (1-gamma)*(P(t, All) + alpha*PE*SIM); 3 free params (alpha, gamma, starting value).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with structured knowledge representations)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) [0-1] -- controls speed of updating
- gamma (weighting parameter) [0-1] [S] -- weights reference point vs. trial-by-trial learning; higher gamma = more reliance on prior social knowledge (reference point)
- starting value [1-8] -- initial estimate for each factor/trait
- SIM (similarity matrix) [S] -- fixed correlation structure between personality trait items, derived from independent sample; scales PE generalization across traits
- RP (reference point) [S] -- fixed population average personality trait ratings; represents prior social knowledge/stereotypes

**Update rule (LLM generated):**

$$
P(t + 1, All) = \gamma *RP + (1 - \gamma )*(P(t, All) + \alpha *PE*SIM)
$$

**Social term (LLM generated):**

```text
γ*RP: the population reference point RP (mean trait ratings of an average person from the same group) weighted by γ; and SIM, the trait-similarity (correlation) matrix that generalizes the PE across all traits ('traits that are more similar get updated more', p. 15); the learned quantity P is the estimate of another person's personality traits
```

**Social parameter(s):** - gamma [S]: Weighting between prior social knowledge (reference point about population/stereotype) and trial-by-trial learning from feedback - SIM [S]: Personality trait similarity matrix enabling generalization across related traits during social learning - RP / STE [S]: Reference points representing prior social knowledge about a population (students) or stereotypic group (fashion models)

**Social parameter, fitted value:** gamma

### Model comparison

- 1. Model 1 - No Learning (linear regression on RP): P = RP * b1 + b0
- 2 params
- BIC
- 2. Model 2 - Coarse Granularity (RW by Big-5 factor): P(t+1, F) = P(t, F) + alpha * PE
- 2 params (alpha, starting value)
- BIC
- 3. Model 3 - Coarse Granularity + Population RP: P(t+1, F) = gamma * RP + (1-gamma) * (P(t, F) + alpha * PE)
- 3 params (alpha, gamma, starting value)
- BIC
- 4. Model 4 - Fine Granularity (RW with similarity matrix): P(t+1, All) = P(t, All) + alpha * PE * SIM
- 2 params (alpha, starting value)
- BIC
- 5. Model 5 - Fine Granularity + Population RP: P(t+1, All) = gamma * RP + (1-gamma) * (P(t, All) + alpha * PE * SIM)
- 3 params (alpha, gamma, starting value)
- BIC
- 6. Model 1-STE (Exp 4 only): No Learning with stereotypic RP
- 2 params
- BIC
- 7. Model 3-STE (Exp 4 only): Coarse + Stereotypic RP
- 3 params
- BIC
- 8. Model 5-STE (Exp 4 only): Fine + Stereotypic RP
- 3 params
- BIC
- 9. Model 1-SELF: No Learning with self-ratings as RP
- 2 params
- BIC
- 10. Model 3-SELF: Coarse + Self RP
- 3 params
- BIC
- 11. Model 5-SELF: Fine + Self RP
- 3 params
- BIC
- 12. Models 2-5 with split positive/negative learning rates (alpha+, alpha-)
- +1 param each
- BIC

**Comparison metric:** BIC (fixed-effects: log-group Bayes factor; random-effects: posterior exceedance probability via SPM12 BMS)

**Fitting method:** individual-level-fit (Nelder-Mead simplex algorithm minimizing SSE per participant)

**Fitted data:** choice behavior (trait rating predictions)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** N/A (behavioral study; no neuroimaging in this article)

**Analysis type:** N/A (behavioral study; no neuroimaging in this article)

**Contrasts:**

- N/A (behavioral study
- no neuroimaging in this article)

**Key regions:** N/A (behavioral study; no neuroimaging in this article)

### Peak coordinates (MNI)

N/A (behavioral study; no neuroimaging in this article)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral (online/lab, 5 experiments)

**Population:** healthy adults (18–40)

**Sample size:** N = 35 tested, 35 final (23 female; mean age 24.37, SD 3.66); ages 18-40; 1 run removed for missing data.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial -- Experiments 4 and 5 were preregistered on OSF (https://osf.io/8r6gv); Experiments 1-3 were not preregistered.

**Code / repository:** [https://github.com/dnhi-lab/PerLe](https://github.com/dnhi-lab/PerLe)

**Limitations (from the paper):**

- Total trait items per profile was low (50-60)
- numerical feedback on integer scale rather than verbal feedback as in real life
- learning about others based on passive feedback rather than active social interaction
- only two extremes of granularity tested (coarse/fine) rather than intermediate levels
- limited stimuli in Exp 5 (only 50 items, 10 per factor)
- high correlations between GLM regressors complicate interpretation.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

---

Study ID `abfd52709b54c4481_s1` · [Open this study on the review website](../index.html#paper/frolichs2022a)
