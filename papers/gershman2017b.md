# Gershman et al. (2017), Study 2 of 4

**Learning the structure of social influence**

Gershman, S. J., Pouncy, H. T., & Gweon, H. (2017). Learning the structure of social influence. *Cognitive Science, 41*(Suppl. 3), 545–575. https://doi.org/10.1111/cogs.12480

2017 · peer-reviewed journal · [DOI: 10.1111/cogs.12480](https://doi.org/10.1111/cogs.12480)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](gershman2017a.md) · Study 2 · [Study 3](gershman2017c.md) · [Study 4](gershman2017d.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Influence is not reducible to pairwise similarity: an indirect link through a third person raises a target's influence even when direct overlap is held equal, indicating that people infer latent groupings of who belongs with whom rather than computing similarity one person at a time. The grouping model reproduced the direction of this pattern with no parameters fitted to these data, the inverse temperature being carried over from Experiment 1, though the authors note it does not capture the overall level of choice probability, only the ordering.

**Research question (LLM generated):** Whether influence depends on direct similarity to a person, or on inferred membership in a shared latent group, tested by adding a third individual who links the participant to one of two otherwise equally similar others.

**Study focus (LLM generated):** Social structure learning: differential social influence when dyadic similarity is equated, tested by adding a third individual who links the participant to one of the other two

**Task description:** In each block participants chose between pairs of movie posters and then predicted and observed the choices of other individuals on the same pairs, before making 'Mystery Choice' trials in which they chose between options endorsed by different individuals. Three individuals (A, B, C) were observed. A and B had equal choice overlap with the participant, while C's overlap with the participant was manipulated (75% vs 25%) with 75% overlap with B, so that P, B and C could be grouped together.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Others' observed binary choices between items (source: other/group) |
| Target (learns about) | Latent social group structure; shared preference/utility structure (target: group/social structure) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted in this experiment (β = 11.05 carried over from Exp 1; α integrated out; γ fixed at 1) |
| θ, social parameter | α |
| Y, fit to | Choice behavior (binary choice probabilities; grouping judgments in Exp 4; rating changes in Exp 5) |

## Computational level

**Players:** Single agent (participant), multi-target (2-3 other individuals with manipulated choice overlap)

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Learning strategies, modalities and selection; Groups, identity and social structure; Preference learning; Copy strategies; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting each of the three individuals' choices between the presented movie pair before their actual choice is revealed.
- Inference: Inferring which latent preference group the participant belongs to given that C overlaps 75% with B and either 75% or 25% with the participant, with A and B equated at 50% overlap with the participant.
- Evaluation: Estimating which of two unknown mystery movies is more likely to be enjoyable, given which individual endorsed it.

**Partner type:** artificial (Three scripted on-screen individuals (A, B, C) with photographs and names; overlap percentages between every pair were set by design.)

**Setting:** online

**Stimuli:** Movie poster images (48 movies, 24 genre-matched pairs), binary choices, mystery items (question marks)

**Keywords:** Bayesian inference, Social cognition, Structure learning

### Main results and effect sizes

- Experiment 2 (N = 152) equated dyadic similarity by having both A and B agree with the participant on 50% of trials, and instead varied a third individual C who always agreed with B on 75% of trials and with the participant on either 75% or 25%, a manipulation a dyadic-similarity account predicts should have no effect
- Participants were more likely to follow B in the 75% than the 25% condition (t(151) = 3.31, p < .005), which no account based on pairwise choice overlap can produce
- The model predicted the direction of this difference with no free parameters at all, reusing the inverse temperature estimated in Experiment 1, although it did not capture the overall scaling of choice probability

**Effect sizes:**

- t(151) = 3.31, p < .005

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (multiple individuals A, B, C) [social] |
| Source content | action/policy (observed binary choices between items) [social] |
| Target type | group / social structure (latent group assignments) [social] |
| Target content | state (latent social group membership; shared utility functions/preferences) [social] |

## Algorithmic level

**Winning model:** Bayesian nonparametric structure-learning model: Chinese restaurant process prior over assignments of individuals (including the participant) to latent groups, with Dirichlet-multinomial (gamma = 1, fixed) group-level choice likelihoods and alpha marginalized over; choices via softmax with inverse temperature beta = 11.05 fitted by maximum likelihood in Exp 1 and reused with NO free parameters in Exps 2-3. Compared against a dyadic-similarity account, which predicts indifference in Exps 2-3.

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

**Sample size:** N = 152 adults (Amazon Mechanical Turk). Two blocks per condition.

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
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM — borderline learning-vs-inference; Bayesian inference over accumulated choices rather than iterative trial-by-trial learning
- model_comparison_metric: LOW — β fit by squared error grid search; no formal model comparison statistic (BIC, AIC, etc.) because only one model was formally tested
- social_param: MEDIUM — α is integrated out, not fit; its role as "social parameter" is interpretive (controls group differentiation tendency)
- wc_guidelines rule 7: HIGH — only one model formally fit; dyadic models discussed but not implemented

---

Study ID `a894d6f4ea6856b0c_s2` · [Open this study on the review website](../index.html#paper/gershman2017b)
