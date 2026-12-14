# Rosenblau et al. (2018)

**A computational account of optimizing social predictions reveals that adolescents are conservative learners in social contexts**

Rosenblau, G., Korn, C. W., & Pelphrey, K. A. (2018). A computational account of optimizing social predictions reveals that adolescents are conservative learners in social contexts. *The Journal of Neuroscience*, *38*(4), 974–988.

2018 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.1044-17.2017](https://doi.org/10.1523/JNEUROSCI.1044-17.2017)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Both age groups combined a projection of their own tastes with feedback-driven correction in the same proportion, but adolescents corrected less on each error and so remained further from the other person's actual preferences. Development in mentalizing here lies in the willingness to revise an estimate of someone else rather than in the strategy used, and this was accompanied by weaker medial prefrontal representation of the predicted preference and greater reliance on stimulus-level processing in adolescents.

**Research question (LLM generated):** How adolescents and adults learn to predict what other people like, and whether they rely on their own preferences or on feedback about the other person.

**Study focus (LLM generated):** Preference inference learning / mentalizing learning — How adolescents and adults learn to predict others' preferences from trial-by-trial feedback, and how this develops across adolescence.

**Task description:** Participants predicted the preferences of three peers (from their own age group) for activity, fashion, and food items on a 10-point Likert scale, then received trial-by-trial feedback showing the peer's actual rating. After the fMRI task, participants rated their own preferences for the same and additional items.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (peer); feedback about peer's actual preference rating for items |
| Target (learns about) | Other (peer); peer's preferences (mental states) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, γ |
| θ, social parameter | α |
| Y, fit to | Choice behavior (preference ratings on 10-point Likert scale) |

## Computational level

**Players:** Single agent (participant), multi-target (3 peers from own age group)

**Agent constellation:** Dyadic-observation (Participants predict and receive feedback about three different peers across trials (multiple targets), with no explicit network/graph structure or fixed sequential-chain ordering among the peers.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on a 10-point scale, how much a specific peer likes each pictured activity, fashion or food item, and updating from the peer's actual rating.
- Inference: Inferring the peer's underlying preference profile (a mental state), generalized across items within a category rather than learned item by item.
- Simulation / planning: Using one's own preference for the item as a stand-in for the peer's preference, the 'own preference' term that the winning combination model weights against accumulated feedback.

**Partner type:** human (Three real age-matched peers whose actual survey preference ratings (selected to be maximally distinguishable) served as trial-by-trial feedback; targets were not present and did not interact.)

**Setting:** lab

**Stimuli:** Pictures of activity, fashion, and food items; 10-point Likert scale ratings; short vignettes introducing each peer

**Keywords:** adolescence, fMRI, mPFC, mental state inference, preferences, reinforcement learning

### Main results and effect sizes

- Adolescents had higher mean absolute PEs than adults (t(43) = -4.037, p = 2.19 × 10⁻⁴)- Combination model best described behavior in both groups (fixed-effect log-group BF > 3 over next-best model; random-effect exceedance probability > 0.9 for combination model family)- γ parameter (OP vs RL weighting) did not differ between groups (Mann-Whitney U = 234, N₁ = 21, N₂ = 24, p = 0.682)- Adolescents had lower learning rates α than adults (t(43) = -4.22, p = 2.44 × 10⁻³ Bonferroni corrected)- Quadratic relationship between age and learning rate in adolescents (B = 0.016, SE = 0.006, t = 2.743, F(2,16) = 5.097, p = 0.014, r² = 0.252)- mPFC activity correlated more with estimated ratings in adults vs adolescents (whole-brain cluster, peak z = 3.77 at [2, 46, 16])- Fusiform cortex activity correlated more with PEs in adolescents vs adults (whole-brain cluster, 2369 voxels, peak z = 4.02 at [28, -92, -6])- PE neural encoding scaled with SRS social traits in adolescents: mPFC cluster (peak z = 6.69 at [-2, 40, 30]), lateral occipital/fusiform clusters

**Effect sizes:**

- Adolescents had higher mean absolute PEs than adults (t(43) = -4.037, p = 2.19 × 10⁻⁴)- Combination model best described behavior in both groups (fixed-effect log-group BF > 3 over next-best model; random-effect exceedance probability > 0.9 for combination model family)- γ parameter (OP vs RL weighting) did not differ between groups (Mann-Whitney U = 234, N₁ = 21, N₂ = 24, p = 0.682)- Adolescents had lower learning rates α than adults (t(43) = -4.22, p = 2.44 × 10⁻³ Bonferroni corrected)- Quadratic relationship between age and learning rate in adolescents (B = 0.016, SE = 0.006, t = 2.743, F(2,16) = 5.097, p = 0.014, r² = 0.252)- mPFC activity correlated more with estimated ratings in adults vs adolescents (whole-brain cluster, peak z = 3.77 at [2, 46, 16])- Fusiform cortex activity correlated more with PEs in adolescents vs adults (whole-brain cluster, 2369 voxels, peak z = 4.02 at [28, -92, -6])- PE neural encoding scaled with SRS social traits in adolescents: mPFC cluster (peak z = 6.69 at [-2, 40, 30]), lateral occipital/fusiform clusters

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (peer) [social] |
| Source content | outcome (other's actual preference rating as feedback) [social] |
| Target type | other (peer) [social] |
| Target content | state (mental state; preferences) [social] |

## Algorithmic level

**Winning model:** Combination model (Model 3): ER_{t+1} = γ × (ER_t + α × PE_t) + (1 − γ) × OP_{t+1}; 2 free parameters (α, γ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): free parameter weighting PE update. Adults mean higher than adolescents (t(43) = -4.22, p = 2.44 × 10⁻³). [S] — social learning rate- γ (weighting parameter): trade-off between RL-based estimate and own preference. No group difference (U = 234, p = 0.682). [S] — social anchoring/egocentric bias parameter

**Update rule (LLM generated):**

```text
Materials and Methods 'Computational models', Model 3 (combination) (J Neurosci 38(4): 977-979) and Fig. 1C: ER_{t+1} = γ [ER_t + α PE_t] + (1 − γ) OP_{t+1} with PE_t = F_t − ER_t ['ER: estimated rating; PE: feedback − ER; α: learning rate'; Model 2 RL ratings: ER_{t+1} = ER_t + α PE_t; ER initialized to 5.5 for the first item of a new subcategory]
```

**Social term (LLM generated):**

```text
Same equation: the term (1 − γ) OP_{t+1} — 'Model 3 includes the free weighting parameter γ, which formalizes the assumption that participants use a weighted combination of RL and their OPs to predict the others' preferences' (Model 3 description, p. 979); the feedback F_t is the other person's actual preference rating
```

**Social parameter(s):** γ — formalizes the weighted combination of RL-based social feedback and own preference (egocentric anchoring) when predicting others' preferences. α — social learning rate for updating predictions about others based on PE.

**Social parameter, fitted value:** α

### Model comparison

- 1. Model 1 (No-learning): linear regression of OP → ER
- 2 params (b₀, b₁)
- BIC
- 2. Model 2 (RL ratings): Rescorla-Wagner
- 1 param (α)
- BIC
- 3. Model 3 (Combination): RL + OP weighting
- 2 params (α, γ)
- BIC — **WINNER (adults)**
- 4. Model 4 (RL-self-other-diff): RL on self-other difference
- 1 param (α_DIFF)
- BIC
- 5. Model 5 (RL ratings α-cat): RL with category-specific α
- 3 params
- BIC
- 6. Model 6 (Combination-α-cat): Combination with category-specific α
- 4 params
- BIC
- 7. Model 7 (Combination-γ-cat): Combination with category-specific γ
- 4 params
- BIC
- 8. Model 8 (Combination-α-γ-cat): Combination with category-specific α and γ
- 6 params
- BIC
- 9. Model 9 (Decay RL ratings): RL + decay
- 2 params (α, d)
- BIC
- 10. Model 10 (Decay combination): Combination + decay
- 3 params (α, γ, d)
- BIC
- 11. Model 11 (Combination-α-person): Combination with person-specific α
- 4 params (α₁, α₂, α₃, γ)
- BIC
- 12. Model 12 (Combination-γ-person): Combination with person-specific γ
- 4 params (α, γ₁, γ₂, γ₃)
- BIC — **best fixed-effect in adolescents (but not conclusively better than Model 3 in random-effects)**
- 13. Model 13 (Combination-α-γ-person): Combination with person-specific α and γ
- 6 params
- BIC

**Comparison metric:** BIC (fixed-effects: log-group Bayes Factor summed across participants; random-effects: Bayesian Model Selection via SPM12 spm_BMS, protected exceedance probabilities)

**Fitting method:** Individual-level fit (nonlinear Nelder-Mead simplex search via MATLAB fminsearch, minimizing sum of squared errors per participant)

**Fitted data:** Choice behavior (preference ratings on 10-point Likert scale)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors: model-estimated ratings and PEs entered as trial-by-trial parametric modulators in GLM)

**Analysis type:** Whole-brain (FWE corrected at p < 0.001, cluster-defining threshold z = 2.3)

**Contrasts:**

- Estimated ratings (combination model) × brain activity during rating phase: Adults > Adolescents — mPFC cluster (peak z = 3.77)
- Estimated PEs (combination model) × brain activity during feedback phase: Adolescents > Adults — bilateral fusiform cortex (peak z = 4.02)
- PE encoding × SRS social traits in adolescents — mPFC, lateral occipital, fusiform
- PE encoding × age² in adolescents — fusiform, precentral, lateral occipital, cerebellum

**Key regions:** caudate, putamen, mPFC, AI, FFA, thalamus

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, vmPFC, dmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| mPFC | 2 | 46 | 16 |
| mPFC | -10 | 44 | 14 |
| mPFC | 4 | 54 | -10 |
| mPFC | 6 | 48 | -6 |
| mPFC | -6 | 38 | 14 |
| mPFC | -4 | 62 | -6 |
| mPFC | 2 | 48 | 12 |
| mPFC | 4 | 48 | 6 |
| mPFC | 6 | 48 | -6 |
| mPFC | 2 | 38 | 8 |
| mPFC | 6 | 48 | -2 |
| mPFC | 4 | 58 | 2 |
| Occipital fusiform gyrus | 28 | -92 | -6 |
| Occipital fusiform | 36 | -82 | -16 |
| Occipital fusiform | -12 | -90 | -8 |
| Occipital fusiform | -18 | -86 | -10 |
| Occipital fusiform | -22 | -86 | -12 |
| Occipital pole | 18 | -92 | -8 |
| Caudate | -16 | -6 | 20 |
| Caudate | -14 | 0 | 18 |
| Putamen | -22 | -2 | 10 |
| Thalamus | -14 | -18 | 18 |
| Thalamus | 16 | -22 | 12 |
| Caudate | 24 | 10 | 16 |
| Occipital fusiform cortex | -18 | -84 | -10 |
| Inferior temporal gyrus | 58 | -44 | -14 |
| Temporal fusiform cortex | 38 | -36 | -22 |
| Temporal fusiform gyrus | -44 | -42 | -14 |
| Inferior temporal gyrus | -52 | -52 | -14 |
| Lateral occipital cortex | 40 | -76 | -14 |
| Occipital pole | -2 | -92 | 8 |
| mPFC | -2 | 40 | 30 |
| Superior frontal gyrus | 6 | 26 | 62 |
| Occipital pole | -20 | -98 | -10 |
| Temporal occipital fusiform cortex | -46 | -58 | -18 |
| Occipital fusiform cortex | -18 | -86 | -10 |
| Precentral gyrus | -40 | 4 | 26 |
| Lateral occipital cortex | 48 | -76 | -4 |
| Cerebellum CrusII | 6 | -84 | -24 |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** mixed (23–36)

**Sample size:** N = 45 (21 adults, 12 female, age 28.4 ± 4.0, range 23–36; 24 adolescents after exclusions from original 28, 10 female, age 13.5 ± 2.2, range 10–17). SRS available for N = 21 adolescents.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rate alpha was lower in adolescents than adults (more conservative updating) and scaled quadratically with age; gamma did not differ between age groups.)

**Code / repository:** not reported

**Limitations (from the paper):**

- We acknowledge the relatively small sample size of adolescents and adults, who were recruited from the Yale University area"
- "We also acknowledge the possibility of untested models to account for social learning about other persons' preferences"
- "While the sample sizes and the model selection strategies are typical for most current studies, future studies should replicate and further fine-tune the behavioral and neural models of social learning in larger and more diverse samples." [HIGH — direct quotes from Discussion]

**Future directions (from the paper):**

- While the sample sizes and the model selection strategies are typical for most current studies, future studies should replicate and further fine-tune the behavioral and neural models of social learning in larger and more diverse samples.
- We also acknowledge the possibility of untested models to account for social learning about other persons' preferences.
- Future studies could profitably apply a similar approach to investigate social decision making of adolescents suffering from psychiatric conditions.
- The correlation between neural encodings of PEs and social traits could suggest that overly strong PE sensitivity may sometimes hinder, rather than support, social learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- wc_3 (simulate): MEDIUM — noise robustness simulations present but no full model simulation prior to fitting
- wc_8 (validate): MEDIUM — robustness checks but no formal posterior predictive check
- wc_10 (transparency): MEDIUM — no public data/code sharing mentioned

---

Study ID `a635c02bbe34f52fb_s1` · [Open this study on the review website](../index.html#paper/rosenblau2018a)
