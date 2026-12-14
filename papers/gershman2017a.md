# Gershman et al. (2017), Study 1 of 4

**Learning the structure of social influence**

Gershman, S. J., Pouncy, H. T., & Gweon, H. (2017). Learning the structure of social influence. *Cognitive Science, 41*(Suppl. 3), 545–575. https://doi.org/10.1111/cogs.12480

2017 · peer-reviewed journal · [DOI: 10.1111/cogs.12480](https://doi.org/10.1111/cogs.12480)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](gershman2017b.md) · [Study 3](gershman2017c.md) · [Study 4](gershman2017d.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Whose endorsement counts is graded by how similar that person's past choices have been to one's own, so social influence is not a fixed property of a source but something inferred from accumulated evidence about shared taste.

**Research question (LLM generated):** Whether people are more influenced by another person whose revealed choices overlap more with their own.

**Study focus (LLM generated):** Social influence learning: whether an individual with greater choice overlap exerts more influence (dyadic similarity effect)

**Task description:** In each block participants chose between pairs of movie posters and then predicted and observed the choices of other individuals on the same pairs, before making 'Mystery Choice' trials in which they chose between options endorsed by different individuals. Two other individuals were observed, and their choice overlap with the participant was manipulated between conditions (25-75, 50-75, 75-75).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Others' observed binary choices between items (source: other/group) |
| Target (learns about) | Latent social group structure; shared preference/utility structure (target: group/social structure) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β (inverse temperature) |
| θ, social parameter | α |
| Y, fit to | Choice behavior (binary choice probabilities; grouping judgments in Exp 4; rating changes in Exp 5) |

## Computational level

**Players:** Single agent (participant), multi-target (2-3 other individuals with manipulated choice overlap)

**Agent constellation:** Group (Across 5 experiments, participants simultaneously observe 2-3 other individuals' choices per trial (movie-choice paradigm); this is multi-peer simultaneous exposure with no network/graph structure and no sequential chain, so Group fits best rather than Dyadic-observation (2 or more others observed at once, not just 1).)

**Topic (LLM generated):** Mentalizing and social inference; Learning strategies, modalities and selection; Groups, identity and social structure; Preference learning; Copy strategies; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting, trial by trial, which of two movie posters individual A and then individual B will choose, with the actual choice revealed as feedback.
- Inference: Inferring the latent group assignment of self and of individuals A and B (a Chinese restaurant process partition over shared multinomial choice parameters) from the pattern of choice overlap.
- Evaluation: Estimating expected utility of two entirely unknown ('mystery') movies from which same-group individual endorsed each one.

**Partner type:** artificial (Two on-screen individuals (A and B) shown with photographs and names, but their choices and their percentage overlap with the participant were experimenter-scripted; the paper does not state that participants were told whether they were real people.)

**Setting:** online

**Stimuli:** Movie poster images (48 movies, 24 genre-matched pairs), binary choices, mystery items (question marks)

**Keywords:** Bayesian inference, Social cognition, Structure learning

### Main results and effect sizes

- Experiment 1 (N = 172, in three between-subjects overlap conditions) varied how often individual A agreed with the participant (25%, 50% or 75%) while individual B always agreed on 75% of trials, then asked which of two unknown movies the participant would rather see after A and B chose opposite ones
- Participants followed the more similar individual B less as A's agreement with them increased (one-way ANOVA F(171) = 7.33): following B exceeded chance in the 25-75 condition (t(60) = 5.03) and the 50-75 condition (t(50) = 3.03, p < .005) but not when both agreed equally at 75-75 (p = .77), and the 25-75 condition followed B more than the 75-75 condition did (t(119) = 3.79)
- The latent-grouping model reproduced this graded pattern with a single free parameter, the choice inverse temperature (maximum-likelihood beta = 11.05), establishing the basic influence effect the later experiments dissociate from dyadic similarity

**Effect sizes:**

- one-way ANOVA F(171) = 7.33; t(60) = 5.03; t(50) = 3.03, p < .005; t(119) = 3.79; maximum-likelihood beta = 11.05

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

$$
P(z | C) = P(C | z) P(z) / \Sigma _z P(C | z) P(z)
$$

**Social term (LLM generated):**

$$
P(c_m = c | C) = \Sigma _z P(c_m = c | z, C) P(z | C)
$$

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

**Method:** behavioral / online (Amazon Mechanical Turk)

**Population:** healthy adults

**Sample size:** N = 172 adults (Amazon Mechanical Turk): 61, 51 and 60 in the 25-75, 50-75 and 75-75 conditions respectively. TurkGate prevented repeat participation within and across experiments.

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

Study ID `a894d6f4ea6856b0c_s1` · [Open this study on the review website](../index.html#paper/gershman2017a)
