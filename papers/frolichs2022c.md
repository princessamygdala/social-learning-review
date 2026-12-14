# Frolichs et al. (2022), Study 3 of 5

**Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2**

Frolichs, K. M. M., Rosenblau, G., & Korn, C. W. (2022). Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-33418-2](https://doi.org/10.1038/s41467-022-33418-2) · [code/repository](https://github.com/dnhi-lab/PerLe)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](frolichs2022a.md) · [Study 2](frolichs2022b.md) · Study 3 · [Study 4](frolichs2022d.md) · [Study 5](frolichs2022e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The result replicates with real profiles and a narrower trait set, indicating that fine-grained similarity-based updating was not an artifact of the particular items used. The contribution is mainly one of consolidation, showing that the account is stable across materials.

**Research question (LLM generated):** Whether fine-grained, population-anchored trait learning replicates when genuine self-report profiles are used and the traits are restricted to two personality factors.

**Study focus (LLM generated):** Trait inference / personality learning: replication of the Experiment 1 granularity result with veridical feedback restricted to two Big-Five factors.

**Task description:** Same task with veridical profiles (self-ratings taken from Experiment 2 participants), restricted to 60 traits from agreeableness and conscientiousness; four profiles, 240 trials.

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

**Agent constellation:** Dyadic-observation (Same task structure as Studies 1-2 (Experiments 4-5 in the paper, using fashion-model out-group profiles and IPIP items respectively): passive trial-by-trial learning from static self-rating feedback of unmet profiles, no live interaction.)

**Topic (LLM generated):** Mentalizing and social inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting the target's 1-8 self-rating on the agreeableness or conscientiousness adjective shown on the current trial.
- Inference: Inferring the target's position on agreeableness and conscientiousness, generalizing feedback on one adjective to correlated adjectives.

**Partner type:** human (Profiles were real self-ratings given by the participants of Experiment 2, presented with fabricated names and demographics; no interaction.)

**Setting:** lab

**Stimuli:** German personality trait adjectives or IPIP sentences, numerical feedback (1-8 Likert scale)

### Main results and effect sizes

- Experiment 3 (n = 59) separated the two things that changed between Experiments 1 and 2 by combining real self-ratings, as in Experiment 1, with the narrow two-factor item set of Experiment 2, testing whether the shift to coarse granularity was caused by the narrower traits or by the loss of veridical structure
- Participants learned (r(58) = -0.42) and all three GLM regressors were significant (t(58) = -3.44, -3.6269 and -9.4348, all p < 0.001)
- Model comparison returned Model 5 [Fine Granularity and Population Reference Point], replicating Experiment 1, which establishes that the coarse-granularity result of Experiment 2 was caused by the artificial construction of the profiles and not by the reduced range of traits
- Simulations again identified Model 5 as the best-performing strategy for this task, with simulated prediction errors declining as participants' did (r(58) = -0.764)

**Effect sizes:**

- r(58) = -0.42; t(58) = -3.44, -3.6269 and -9.4348, all p < 0.001; r(58) = -0.764

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger profiles) [social] |
| Source content | outcome (trait self-rating feedback) [social] |
| Target type | other (strangers) [social] |
| Target content | state (personality traits) [social] |

## Algorithmic level

**Winning model:** Model 5 [Fine Granularity & Population RP] (as Experiment 1); 3 free params.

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
RP (population-mean trait ratings, prior social knowledge) enters as γ*RP and SIM (trait-similarity matrix from independent samples) scales the PE in Eq. 6: P(t+1, All) = γ*RP + (1−γ)*(P(t, All) + α*PE*SIM); F in Eq. 1 is the other person's self-rating (Methods, p. 15)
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

**Sample size:** N = 59 tested, 59 final (30 female; mean age 25.37, SD 4.95); 2 runs removed for missing data.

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

Study ID `abfd52709b54c4481_s3` · [Open this study on the review website](../index.html#paper/frolichs2022c)
