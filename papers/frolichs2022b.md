# Frolichs et al. (2022), Study 2 of 5

**Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2**

Frolichs, K. M. M., Rosenblau, G., & Korn, C. W. (2022). Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-33418-2](https://doi.org/10.1038/s41467-022-33418-2) · [code/repository](https://github.com/dnhi-lab/PerLe)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](frolichs2022a.md) · Study 2 · [Study 3](frolichs2022c.md) · [Study 4](frolichs2022d.md) · [Study 5](frolichs2022e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The grain at which people generalize about a person adapts to the structure actually present in the evidence, becoming broad and factor-level when fine-grained similarity carries no information. The knowledge structures recruited during social learning are therefore selected to fit the environment rather than applied uniformly.

**Research question (LLM generated):** Whether people fall back on coarser, factor-level generalization when the usual similarity relations among traits are removed from the profiles they are learning about.

**Study focus (LLM generated):** Trait inference / personality learning: does granularity shift to coarse when the natural similarity structure between traits is removed?

**Task description:** Same estimate-then-feedback trait learning task, but the four profiles were artificially constructed (factor means of 5 or 7 plus Gaussian noise) so the real correlation structure between traits was absent. Only 60 traits from two Big-Five factors (agreeableness, conscientiousness) were used; 240 trials.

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

**Agent constellation:** Dyadic-observation (Same task structure as Study 1 (Experiments 2-3 in the paper): participants passively learn from static self-rating feedback of unmet profiles with no live interaction, sequentially across 4-5 profiles.)

**Topic (LLM generated):** Mentalizing and social inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting the target's self-rating (1-8) on the trait adjective shown on the current trial.
- Inference: Inferring the target's standing on agreeableness and conscientiousness from adjective-level feedback, when adjective-to-adjective similarity is uninformative.

**Partner type:** artificial (The four profiles were artificially simulated (factor means of 5 or 7 with SD 1 noise, rounded and capped) and given names matching the participant's gender; participants were not told the profiles were fabricated.)

**Setting:** lab

**Stimuli:** German personality trait adjectives or IPIP sentences, numerical feedback (1-8 Likert scale)

### Main results and effect sizes

- Experiment 2 (n = 41) removed the veridical structure of trait self-ratings by constructing profiles artificially from 60 positive adjectives drawn from only two Big-Five factors, agreeableness and conscientiousness, so that no fine-grained similarity structure was available to exploit
- Participants learned (prediction errors declined, r(58) = -0.546) but the winning model shifted to Model 3 [Coarse Granularity and Population Reference Point], showing that granularity is adapted to the structure actually present rather than fixed
- The GLM here found all three regressors significant (t(40) = -5.4617, -5.7377 and -7.7059, all p < 0.001), so participants used both coarse and fine granularity, although the authors caution that these regressors were correlated
- Simulations indicated the optimal strategy would have been Model 2 [Coarse Granularity] without any reference point, so participants used coarse granularity appropriately but could have improved by abandoning population reference points altogether
- Parameter recovery was satisfactory (learning rate r >= 0.85, weighting r >= 0.98, starting value r >= 0.75) and models were distinguishable in at least 99% of simulations

**Effect sizes:**

- prediction errors declined, r(58) = -0.546; t(40) = -5.4617, -5.7377 and -7.7059, all p < 0.001

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger profiles) [social] |
| Source content | outcome (trait self-rating feedback) [social] |
| Target type | other (strangers) [social] |
| Target content | state (personality traits) [social] |

## Algorithmic level

**Winning model:** Model 3 [Coarse Granularity & Population RP]: P(t+1, F) = gamma*RP + (1-gamma)*(P(t, F) + alpha*PE); 3 free params (alpha, gamma, starting value).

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
RP (reference point = mean self-rating per trait of an independent population sample, i.e. prior social knowledge about an average person) enters as γ*RP in Eq. 4: P(t+1, F) = γ*RP + (1−γ)*(P(t, F) + α*PE); the feedback F in PE_t = F_t − P_t (Eq. 1) is the other person's self-rating (Methods, p. 14–15)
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

**Sample size:** N = 42 tested (28 female; mean age 23.67, SD 3.19). DISCREPANCY IN SOURCE: Table 2 lists nFinal = 42, but all reported analyses and figure legends state n = 41 — not silently resolved.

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

Study ID `abfd52709b54c4481_s2` · [Open this study on the review website](../index.html#paper/frolichs2022b)
