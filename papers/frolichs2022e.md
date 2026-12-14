# Frolichs et al. (2022), Study 5 of 5

**Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2**

Frolichs, K. M. M., Rosenblau, G., & Korn, C. W. (2022). Incorporating social knowledge structures into computational models. Nature Communications, 13, 6205. https://doi.org/10.1038/s41467-022-33418-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-33418-2](https://doi.org/10.1038/s41467-022-33418-2) · [code/repository](https://github.com/dnhi-lab/PerLe)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](frolichs2022a.md) · [Study 2](frolichs2022b.md) · [Study 3](frolichs2022c.md) · [Study 4](frolichs2022d.md) · Study 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Generalization across similar items holds with more naturalistic sentence descriptions, but the anchoring on a population norm does not appear here. The similarity-based update seems to be the more general component, while whether people lean on a reference point depends on how the material is presented.

**Research question (LLM generated):** Whether the fine-grained, similarity-based account of trait learning generalizes to personality items phrased as behavioral statements rather than single adjectives.

**Study focus (LLM generated):** Trait inference / personality learning: generalization of the granularity models to sentence-form personality items.

**Task description:** Same learning task using 50 items from the German IPIP (sentences, e.g. "Starts conversations") rated 1-5, for five profiles each chosen to diverge from the population mean on a different Big-Five factor; 250 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's personality trait self-ratings (feedback); Source: other (stranger profiles) |
| Target (learns about) | Others' personality traits; Target: other (strangers) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), starting value |
| θ, social parameter | gamma |
| Y, fit to | choice behavior (trait rating predictions) |

## Computational level

**Players:** Single agent (participant), multi-target (4-5 stranger profiles per experiment)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting the target's 1-5 rating on the IPIP behavioral statement shown on the current trial.
- Inference: Inferring which Big-Five dimension each profile diverges on from statement-level feedback, generalizing across correlated statements.

**Partner type:** human (Profiles selected from real IPIP self-ratings in a large online dataset (Open Source Psychometrics Project, over 1 million respondents), each profile average on four factors and divergent on one; no interaction.)

**Setting:** lab

**Stimuli:** German personality trait adjectives or IPIP sentences, numerical feedback (1-8 Likert scale)

### Main results and effect sizes

- Experiment 5 tested generalization beyond single trait adjectives by using 50 sentence items from the German International Personality Item Pool (for example, statements about starting conversations or insulting people), five profiles, a 1-5 rather than 1-8 scale and 250 trials, run on the same participants immediately after Experiment 4
- Learning was weaker here: the decline in absolute prediction errors was small (r(48) = -0.311) and the GLM found no evidence of learning from any of its three regressors, which the authors attribute to the smaller rating scale and the smaller number of items per factor
- Fixed- and random-effects analyses selected Model 4 [Fine Granularity] alone: participants used a fine-grained representation of item similarity but, unlike in every previous experiment, did not appear to use a reference point
- Simulating the winning model on the same dataset reproduced a large decline in prediction errors (r(48) = -0.868), confirming the model captures learning even where the participants' own learning signal was weak

**Effect sizes:**

- r(48) = -0.311; r(48) = -0.868

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger profiles) [social] |
| Source content | outcome (trait self-rating feedback) [social] |
| Target type | other (strangers) [social] |
| Target content | state (personality traits) [social] |

## Algorithmic level

**Winning model:** Model 4 [Fine Granularity]: P(t+1, All) = P(t, All) + alpha*PE*SIM; 2 free params (alpha, starting value). No reference point.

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
SIM (Pearson-correlation similarity matrix between personality traits, computed from a separate >1 million-person IPIP sample) multiplies the PE in Eq. 5: P(t+1, All) = P(t, All) + α*PE*SIM; F in Eq. 1 is the other person's self-rating on the trait (Methods, p. 15)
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

**Sample size:** 30 tested, 28 final (2 excluded for missing trials; 15 female; mean age 25.38, SD 4.91). SAME PARTICIPANTS AS EXPERIMENT 4 — must not be counted twice in any N total.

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

Study ID `abfd52709b54c4481_s5` · [Open this study on the review website](../index.html#paper/frolichs2022e)
