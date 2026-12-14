# Frolichs et al. (2022), Study 4 of 5

**Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2**

Frolichs, K. M. M., Rosenblau, G., & Korn, C. W. (2022). Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-33418-2](https://doi.org/10.1038/s41467-022-33418-2) · [code/repository](https://github.com/dnhi-lab/PerLe)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](frolichs2022a.md) · [Study 2](frolichs2022b.md) · [Study 3](frolichs2022c.md) · Study 4 · [Study 5](frolichs2022e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The starting point people use when forming an impression is group-specific: with a visibly distinct out-group, estimates are anchored on the stereotype of that group rather than on people in general. Simulations showed that the most accurate strategy for these particular profiles would have been not to learn at all and simply to use the general population reference point, which these profiles happened to sit unusually close to; participants nevertheless went on updating trial by trial and went on anchoring on the stereotype.

**Research question (LLM generated):** Whether people abandon a general population anchor in favor of a group-specific stereotype when the person they are learning about belongs to a distinctive out-group.

**Study focus (LLM generated):** Trait inference / personality learning: do people swap a population reference point for a stereotypic (out-group) one?

**Task description:** Same task, but the four profiles were real self-ratings from female fashion models (an out-group), using the same 60 traits and five factors as Experiment 1. Before learning, participants pre-rated their impression of the average fashion model on all 60 traits, supplying the stereotypic reference point.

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

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Trait and impression learning; Group attributes and stereotypes; Intergroup impression formation

**Agent goal:**

- Prediction: Predicting each fashion model's 1-8 self-rating on the trait adjective shown on the current trial.
- Inference: Inferring individual out-group members' Big-Five trait profiles while starting from an inferred stereotype of the average fashion model, and generalizing feedback across correlated traits.

**Partner type:** human (Real self-ratings from 30 female fashion models collected in a separate online study; four profiles selected and presented with fictionalized first names, age and career details.)

**Setting:** lab

**Stimuli:** German personality trait adjectives or IPIP sentences, numerical feedback (1-8 Likert scale)

### Main results and effect sizes

- Experiment 4 (n = 29) was preregistered and swapped the in-group profiles for an out-group, professional fashion models, adding three models in which the reference point is a stereotypical rather than a population average
- Participants held distinct stereotypical expectations: reference points derived from ratings of an average fashion model differed from student reference points (M = 5.13, SD = .32 versus M = 6.01, SD = .69; paired t(59) = -9.7137)
- As preregistered, the winning model was Model 5-STE [Fine Granularity and Stereotypic Reference Point], so participants kept the fine-grained similarity structure but substituted a stereotype-based starting point; the GLM agreed that only the fine-grained regressor was significant (t(28) = -2.6794, p = 0.0061)
- Participants learned (r(58) = -0.307) but simulations showed the best-performing strategy here would have been Model 1 [No Learning], so the fine-grained similarity structure and stereotypical reference points were used even where they were not advantageous, which the authors read as evidence for how pervasive these default strategies are
- Parameter recovery was robust (learning rate r >= 0.81, starting value r >= 0.74, weighting r >= 0.94) with models distinguishable in at least 97.5% of simulations

**Effect sizes:**

- M = 5.13, SD = .32 versus M = 6.01, SD = .69; paired t(59) = -9.7137; t(28) = -2.6794, p = 0.0061; r(58) = -0.307

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger profiles) [social] |
| Source content | outcome (trait self-rating feedback) [social] |
| Target type | other (strangers) [social] |
| Target content | state (personality traits) [social] |

## Algorithmic level

**Winning model:** Model 5-STE [Fine Granularity & Stereotypic RP]: Model 5 form with RP = participant pre-rated average fashion model; 3 free params. A learning model won the fit; separately, the best-PERFORMING model in simulation was Model 1 [No Learning] with the population RP, i.e. best-fitting is not best-performing here.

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
PE_t = F_t - P_t
$$

**Social term (LLM generated):**

```text
STE (stereotypic view held by the participant prior to learning, used as the reference point) enters as γ*STE in Eq. 9: P(t+1, All) = γ*STE + (1−γ)*(P(t, All) + α*PE*SIM); SIM scales the PE across traits (Methods, p. 15)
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

**Method:** online / behavioral

**Population:** healthy adults (18–40)

**Sample size:** 30 tested, 29 final (1 excluded for missing trials; 15 female; mean age 25.38, SD 4.91). SAME PARTICIPANTS AS EXPERIMENT 5, same session — not an independent sample.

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

Study ID `abfd52709b54c4481_s4` · [Open this study on the review website](../index.html#paper/frolichs2022d)
