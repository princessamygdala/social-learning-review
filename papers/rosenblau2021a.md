# Rosenblau et al. (2021)

**Neurocognitive mechanisms of social inferences in typical and autistic adolescents**

Rosenblau, G., Korn, C. W., Dutton, A., Lee, D., & Pelphrey, K. A. (2021). Neurocognitive mechanisms of social inferences in typical and autistic adolescents. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging*, *6*(8), 782–791. https://doi.org/10.1016/j.bpsc.2020.07.002

2021 · peer-reviewed journal · [DOI: 10.1016/j.bpsc.2020.07.002](https://doi.org/10.1016/j.bpsc.2020.07.002)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Typically developing adolescents combined their own preferences, weighted by how similar the peer seemed, with the population average and with feedback, and their prediction errors were carried by dorsal striatum. Autistic adolescents' judgments were better described by a model with no trial-by-trial learning and leaned more on their own preferences, even though their prediction errors were no larger, which locates the difference in the strategy used to exploit social information rather than in accuracy.

**Research question (LLM generated):** How adolescents infer their peers' everyday preferences, and whether autistic adolescents draw on the same combination of self-similarity, group norms and trial-by-trial feedback.

**Study focus (LLM generated):** Learning others' preferences; social inference learning; preference similarity-based social learning in typical vs. autistic adolescents

**Task description:** Adolescents in the fMRI scanner rated how much 3 peers from their age group liked various items (activities, fashion, food) on a 10-point scale, receiving trial-by-trial feedback about the peer's actual preference rating after each prediction. In a separate online survey, 99 adolescents rated their own preferences for the same items, establishing population preference structures.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (peer); trial-by-trial feedback about peer's actual preference rating for items |
| Target (learns about) | Other (peer); peer's preferences for everyday items (activities, fashion, food) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), γ (trade-off weight) [Similarity Combination model, TD group]; beta_0, beta_1 [No-Learning model, ASD group by BIC] |
| θ, social parameter | r |
| Y, fit to | choice behavior (preference ratings) |

## Computational level

**Players:** Single agent (participant), multi-target (3 peers; sequential profiles). Two groups: TD adolescents (n=26) and adolescents with ASD (n=20).

**Agent constellation:** Dyadic-observation [medium confidence] (Learner infers preferences of 3 distinct peer profiles across trials/blocks (not a single dyadic partner, no live back-and-forth, no network/hierarchy structure manipulated); closest fit is Group given more than one non-network social target, though exposure is not strictly simultaneous.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Groups, identity and social structure; Preference learning; Self-other distinction; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting, on a 10-point scale, how much each of three peers likes each item (activities, fashion, food) before seeing the peer's actual rating.
- Inference: Inferring each peer's underlying preference structure by combining a prior from average population preferences with prediction error updating scaled by the similarity between items within and between categories.

**Partner type:** human (Three real peer preference profiles from the participants' age group; feedback showed the peers' actual preference ratings. The peers were not present and there was no interaction.)

**Setting:** lab

**Stimuli:** Pictures of everyday items (activities, fashion, food; 120 items total), numeric preference ratings (1–10 Likert scale), trial-by-trial numeric feedback

### Main results and effect sizes

- TD adolescents best described by Similarity Combination model (BIC and AIC weight = 1); ASD group best described by No-Learning model (BIC) or Combination model (AIC)
- TD adolescents made more generalized descriptions of peers post-task: more predefined categories (χ² = 22.6, p < .001) and personality traits (χ² = 3.52, p = .004) mentioned
- No group difference in average unsigned PE magnitude (median TD = 2.49, median ASD = 2.49; χ² = 0.07, p = .790)
- In ASD group, IQ predicted PE magnitude (ρ = −0.571, p = .02); no such relationship in TD (Fisher's r-to-z = 2.82, p = .002)
- Nonlinear age–PE relationship in TD group (age²: β = −0.003, r² = .257, p = .004)
- Similarity Comb model evidence correlated with social skills across groups (r = .43, p_FDR = .048) and in ASD only (r = .62, p_FDR = .034)
- Model-derived PEs (Similarity Comb) encoded in right caudate/putamen in TD (peak z = 3.84)
- Own preferences encoded more strongly in angular gyrus/precuneus in ASD > TD (peak z = 3.53)
- Model-free PEs correlated with MPFC activity in TD only (peak z = 3.5)

**Effect sizes:**

- IQ–PE correlation in ASD: ρ = −0.571
- Fisher's r-to-z (IQ–PE group difference) = 2.82
- Age² effect on PE in TD: r² = .257
- Similarity Comb BIC–SRS correlation across groups: r = .43
- Similarity Comb BIC–SRS correlation in ASD: r = .62
- Posterior predictive check split-half parameter correlations (TD): r(α) = 0.51, r(γ) = 0.80
- Posterior predictive check split-half parameter correlations (ASD): r(slope) = 0.48, r(intercept) = 0.45

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (peer) [social] |
| Source content | outcome (peer's actual preference rating as feedback) [social] |
| Target type | other (peer) [social] |
| Target content | state (mental state; preferences) [social] |

## Algorithmic level

**Winning model:** - TD group: Similarity Combination model (2 free params: α [learning rate], γ [trade-off between RL + similarity and population mean preferences]); ER_{t+1} = γ[ER_t + α·PE_t·r(i, I)] + (1−γ)·MP_{t+1} - ASD group (BIC): No-Learning model (2 free params: β₀ [intercept], β₁ [slope]); ER = β₀ + β₁·OP

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (similarity-scaled); self-projection (No-Learning)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- Similarity Combination model (TD winning):
- α (learning rate): scales PE updating (range 0–1); mean fitted value not explicitly reported in text but distribution shown in Figure 3B
- γ (trade-off parameter): weight between similarity-scaled RL component and population mean preferences (range 0–1) [S — trade-off between social knowledge sources]
- r(i, I): preference similarity — correlation between population preferences for current item i and all subsequent items I (fixed, derived from survey; not a free parameter) [S]
- MP (mean population preference): average preference rating from 99-adolescent survey (fixed) [S]
- No-Learning model (ASD winning by BIC):
- β₀ (intercept): intercept of linear transformation from own to other's preferences
- β₁ (slope): slope of linear transformation from own to other's preferences

**Update rule (LLM generated):**

```text
Methods, 'Computational Model Space: Main Models', Model 7 (Similarity-Combination) (p. 784): ER_{t+1} = γ[ER_t + αPE_t r(i, I)] + (1 − γ)MP_{t+1}, with PE_t = F_t − ER_t (F_t = the other person's actual preference rating); decay variant in Supplement: ER_{t+1} = 5.5 + d((ER_t + αPE_t) − 5.5)
```

**Social term (LLM generated):**

```text
Model 7 (p. 784): ER_{t+1} = γ[ER_t + αPE_t r(i, I)] + (1 − γ)MP_{t+1}, where MP is the 'mean preference rating' of the adolescent population survey and r(i, I) 'the correlation r between preferences of the independent population of 100 adolescents for the current item i and all subsequent items in the task set I'; ASD winning model (No-Learning, Model 1): ER = b_0 + b_1 × OP (OP = participant's own preferences)
```

**Social parameter(s):** - γ (trade-off parameter) [S]: controls reliance on similarity-weighted PE learning vs. average population preferences — quantifies how much participant uses social knowledge (peer population structure) vs. individual feedback-based learning - r(i, I) (preference similarity) [S]: correlation structure derived from peer population survey — captures shared social preference structure - MP (mean population preference) [S]: average preference from the adolescent population, representing prior social knowledge

**Social parameter, fitted value:** r

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| No-Learning | Linear regression | 2 | BIC/AIC |
| RL-Ratings | Rescorla-Wagner | 1 | BIC/AIC |
| Combination (Comb) | RW + own preferences | 2 | BIC/AIC |
| Simple Prior | Linear regression | 2 | BIC/AIC |
| Combination Simple Prior | RW + population mean | 2 | BIC/AIC |
| Similarity RL | Similarity-weighted RW | 1 | BIC/AIC |
| Similarity Combination | Similarity-weighted RW + population mean | 2 | BIC/AIC |
| RL ratings decay | RW with decay | 2 | BIC/AIC |
| Comb decay | RW + own preferences with decay | 3 | BIC/AIC |
| Simple Prior decay | RW + population mean with decay | 3 | BIC/AIC |

**Comparison metric:** BIC (primary), AIC, AIC weights (relative likelihood)

**Fitting method:** individual-level-fit (nonlinear Nelder-Mead simplex search minimizing sum of squared errors per participant)

**Fitted data:** choice behavior (preference ratings)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — two GLMs: GLM1 (model-free PE as parametric regressor) and GLM2 (model-derived PE and model-predicted ratings as parametric regressors)

**Analysis type:** whole-brain (family-wise cluster corrected at z = 2.3, p < .001)

**Contrasts:**

- GLM1: Model-free PE parametric modulation during feedback phase (TD: MPFC
- peak z = 3.5)
- GLM1: Own preferences parametric modulation during rating phase (ASD > TD: angular gyrus/precuneus)
- GLM2: Model-derived PE (Similarity Comb) parametric modulation during feedback phase (TD: caudate/putamen
- peak z = 3.84)
- GLM2: Own preferences parametric modulation during rating phase (ASD > TD: angular gyrus
- peak z = 3.53)

**Key regions:** caudate, putamen, mPFC, precuneus

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, dmPFC, ACC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Frontal Pole | 22 | 48 | 30 |
| Frontal Pole | 10 | 48 | 42 |
| Frontal Pole | 26 | 34 | 24 |
| Medial Prefrontal Cortex | 18 | 34 | 23 |
| Medial Prefrontal Cortex | 16 | 38 | 23 |
| Medial Prefrontal Cortex | 10 | 54 | 14 |
| Angular Gyrus (R) | 24 | −54 | 42 |
| Angular Gyrus (R) | 42 | −46 | 56 |
| Angular Gyrus (R) | 32 | −52 | 50 |
| Angular Gyrus (R) | 28 | −56 | 50 |
| Angular Gyrus (R) | 46 | −46 | 56 |
| Angular Gyrus (R) | 46 | −54 | 44 |
| Caudate (R) | 22 | 10 | 14 |
| Caudate (R) | 18 | 12 | 10 |
| Putamen (R) | 24 | 6 | 2 |
| Putamen (R) | 22 | 0 | 10 |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** clinical (9–18)

**Sample size:** N = 46 fMRI (26 TD [11 female; age 9–18, M = 13.7 ± 2.5] + 20 ASD [12 female; age 10–20, M = 14.8 ± 2.8; 4 excluded from original 24]); N = 99 online survey (55 female; age 11–18, M = 15.7 ± 1.4)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Winning model and parameters were used to contrast pre-existing diagnostic groups: typically developing adolescents were best fit by a Similarity-Combination model (PE updating scaled by preference similarity) whereas ASD adolescents were best fit by a No-Learning model with near-zero learning rates; model evidence correlated with social-responsiveness/social-skill scores, and model-derived PEs vs own-preference encoding differed between groups in putamen vs angular gyrus.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Large age range may have precluded detecting systematic group differences in brain regions that undergo significant development during adolescence, such as the prefrontal cortex
- study lacks a representative sample of ASD preference profiles to rule out that adolescents with ASD rely on representations about peers with ASD
- could not investigate whether participants represent preference similarities with a multivariate approach (e.g., RSA) because feedback changes the representation of items
- study did not assess whether learning strategies generalize to online social interactions
- second-person neuroscience approach needed for ecological validity

**Future directions (from the paper):**

- To firmly establish the roles of these regions in encoding decision variables during social learning of individuals with ASD, this finding has to be replicated in future studies with larger sample sizes and more restricted age ranges.
- Future studies should assess whether ASD preference profiles differ from those of TD individuals and, if so, should probe whether individuals with ASD use knowledge representations of peers with ASD during social learning.
- To test the neural representation of the preference similarity matrix, future studies should add pure estimation trials to the task, in which participants cannot learn because they do not receive feedback.
- Future studies should explore whether the learning strategies identified here generalize to learning during on-line social interactions, taking a second-person approach to social neuroscience.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- winning_model (ASD): MEDIUM confidence — BIC and AIC disagree (No-Learning vs. Comb); authors present both but emphasize No-Learning based on BIC and parameter interpretation
- model_mb_mf: MEDIUM confidence — Similarity Comb classified as MB because it uses a structured similarity matrix, but could be considered a hybrid; the similarity structure is fixed/precomputed rather than learned online
- mean fitted parameter values: LOW confidence — exact mean fitted values for α and γ not reported numerically in text; distributions shown in Figure 3B only
- wc_guidelines rule 10: MEDIUM — no explicit data/code sharing statement found

## Task figure

![Task figure](../task_figures/a8cdfbc3ac27cf4e3.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a8cdfbc3ac27cf4e3_s1` · [Open this study on the review website](../index.html#paper/rosenblau2021a)
