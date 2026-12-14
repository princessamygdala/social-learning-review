# Gershman et al. (2017), Study 4 of 4

**Learning the structure of social influence**

Gershman, S. J., Pouncy, H. T., & Gweon, H. (2017). Learning the structure of social influence. *Cognitive Science, 41*(Suppl. 3), 545–575. https://doi.org/10.1111/cogs.12480

2017 · peer-reviewed journal · [DOI: 10.1111/cogs.12480](https://doi.org/10.1111/cogs.12480)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](gershman2017a.md) · [Study 2](gershman2017b.md) · [Study 3](gershman2017c.md) · Study 4

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When asked directly, participants grouped themselves with the person linked to them indirectly rather than with the equally similar one, and the model's posterior over partitions tracked which groupings people produced. The structure inferred from behavior is available to explicit judgment, so it is a represented belief about the social world rather than only a description of choice.

**Research question (LLM generated):** Whether the latent groupings implied by patterns of social influence are something people explicitly represent when asked to sort themselves and others into groups.

**Study focus (LLM generated):** Social structure learning: explicit clustering of self and others into latent preference groups

**Task description:** Participants completed the same choice-and-observation blocks as Experiment 2 (75% overlap condition), observing the choices of individuals A, B and C, and were then asked to sort themselves and the three individuals into explicit groups.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Others' observed binary choices between items (source: other/group) |
| Target (learns about) | Latent social group structure; shared preference/utility structure (target: group/social structure) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted in this experiment (model posterior over partitions compared to grouping frequencies; β not used) |
| θ, social parameter | α |
| Y, fit to | Choice behavior (binary choice probabilities; grouping judgments in Exp 4; rating changes in Exp 5) |

## Computational level

**Players:** Single agent (participant), multi-target (2-3 other individuals with manipulated choice overlap)

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Preference learning; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting each individual's choice between the movie pair on each learning trial before the actual choice is revealed.
- Inference: Explicitly partitioning self, A, B and C into groups of similar movie preferences by dragging icons into boxes, compared against the model's posterior over the fourteen possible partitions.

**Partner type:** artificial (Three scripted on-screen individuals (A, B, C) with photographs and names, in the 75% overlap configuration of Experiment 2; the participant is represented by an avatar in the grouping display.)

**Setting:** online

**Stimuli:** Movie poster images (48 movies, 24 genre-matched pairs), binary choices, mystery items (question marks)

**Keywords:** Bayesian inference, Social cognition, Structure learning

### Main results and effect sizes

- Experiment 4 (N = 104) tested the latent grouping directly rather than through its influence on choice, asking participants at the end of each block to sort A, B, C and themselves into boxes by similarity of movie preference, an unsupervised categorization task
- Groupings placing the participant with B but not A were chosen more often than groupings placing them with A but not B (t(103) = 3.93), even though A and B had equal choice overlap with the participant, and this held when groupings in which A clustered with C were excluded (p < .005)
- Across the full set of 15 possible groupings, log model posterior probabilities correlated with the empirical frequencies (r = .57, p < .05), showing that the model's predictions about grouping hold independently of its predictions about choice

**Effect sizes:**

- t(103) = 3.93; r = .57, p < .05

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (multiple individuals A, B, C) [social] |
| Source content | action/policy (observed binary choices between items) [social] |
| Target type | group / social structure (latent group assignments) [social] |
| Target content | state (latent social group membership; shared utility functions/preferences) [social] |

## Algorithmic level

**Winning model:** Same CRP-based group-structure model, evaluated on its posterior over partitions rather than on choice: P+B groupings chosen more often than P+A (t(103)=3.93), and log model posterior correlated with empirical partition frequencies (r=.57).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / structure learning (Bayesian inference over latent group assignments)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- β (inverse temperature / response stochasticity): MLE = 11.05 (fit from Exp 1 via grid search over squared error; used for all subsequent experiments)
- α (concentration parameter of CRP): integrated out (uniform prior on [0.00001, 10]); not a free parameter
- γ (Dirichlet hyperparameter): fixed at 1 (uniform distribution); sensitivity analysis showed negligible effect of changing to 0.1 or 2

**Update rule (LLM generated):**

```text
Eq. 7 (Section 2.2, p. 552): P(z|C) = P(C|z)P(z) / Σ_z P(C|z)P(z) [posterior over group assignments z given all observed choices C]; prior Eq. 2 (p. 550): P(z|α) = α^K Γ(α) Π_k Γ(T_k) / Γ(M + α) [Chinese restaurant process], marginalised over α by Eq. 3 (p. 551): P(z) = ∫_α P(z|α)P(α)dα; likelihood Eq. 8 (p. 552): P(C|z) = ∫_θ P(C|θ, z)P(θ)dθ = Π_n Π_k [Γ(|X_n|γ) / Γ(T_k + |X_n|γ)] Π_c [Γ(L^c_kn + γ) / Γ(γ)]; choice prediction Eq. 4 (p. 551): P(c_m* = c | C) = Σ_z P(c_m* = c | z, C) P(z|C), with Eq. 5: P(c_m* = c | z, C) = (γ + L^c_{z_m *}) / (|X_*|γ + Σ_{c'∈X_*} L^{c'}_{z_m *}); Luce rule Eq. 6: p_m*(c) ∝ [P(c_m* = c | C)]^β
```

**Social term (LLM generated):**

```text
Eq. 5 (p. 551): P(c_m* = c | z, C) = (γ + L^c_{z_m *}) / (|X_*|γ + Σ_{c'} L^{c'}_{z_m *}), where L^c_kn 'is the number of individuals assigned to group k who chose object c on problem n': 'the probability of choosing c monotonically increases with the number of other individuals assigned to the same group who also chose c, averaging over uncertainty about the group assignments'; the group structure itself comes from the CRP prior, Eq. 2 (p. 550), whose concentration parameter α 'controls the tendency to create new groups'
```

**Social parameter(s):** α (concentration parameter) [S] — controls the tendency to create new social groups vs. assign individuals to existing groups. Higher α favors more groups (more social differentiation). In developmental simulations, lower α for younger children reflects stronger bias toward single-group (shared preferences) structure.

**Social parameter, fitted value:** α (range 0.00001–10)

### Model comparison

- [{"name": "Bayesian latent group model (CRP + Dirichlet-Multinomial)", "family": "Bayesian nonparametric", "n_params": 1, "metric": "squared error (grid search)"}]
- Note: Dyadic similarity models are discussed as a comparison class but are not formally fit — they serve as a theoretical contrast rather than a quantitatively compared alternative.

**Comparison metric:** Squared error minimization (grid search) for β; qualitative model comparison against dyadic similarity models (theoretical, not formal statistical comparison)

**Fitting method:** Group-level fit — β was fit to aggregate data from Experiment 1 by minimizing squared error between model predictions and group-level choice probabilities; same β used for Experiments 2-5 with no additional fitting.

**Fitted data:** Choice behavior (binary choice probabilities; grouping judgments in Exp 4; rating changes in Exp 5)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 104 adults (Amazon Mechanical Turk).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Although we used a Bayesian modeling framework to formalize latent grouping, other clustering algorithms (e.g., K-means) might also have been able to capture our findings"
- the model assumes a single grouping structure rather than cross-cutting categories
- social influence is modeled in one direction only (from others to participant)
- explicit group cues (age, gender, language) are ignored
- the model is agnostic to features of choices
- changes in ratings may reflect anticipated utility rather than actual preference change
- the model does not claim to infer "true preferences" but rather expected utility from group structure.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM — borderline learning-vs-inference; Bayesian inference over accumulated choices rather than iterative trial-by-trial learning
- model_comparison_metric: LOW — β fit by squared error grid search; no formal model comparison statistic (BIC, AIC, etc.) because only one model was formally tested
- social_param: MEDIUM — α is integrated out, not fit; its role as "social parameter" is interpretive (controls group differentiation tendency)
- wc_guidelines rule 7: HIGH — only one model formally fit; dyadic models discussed but not implemented

---

Study ID `a894d6f4ea6856b0c_s4` · [Open this study on the review website](../index.html#paper/gershman2017d)
