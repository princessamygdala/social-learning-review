# Yang et al. (2013), Study 3 of 3

**Infants' use of contextual cues in the generalization of effective actions from imitation**

Yang, D. J., Bushnell, E. W., Buchanan, D. W., & Sobel, D. M. (2013). Infants' use of contextual cues in the generalization of effective actions from imitation. *Journal of Experimental Child Psychology, 116*, 510–531. https://doi.org/10.1016/j.jecp.2012.09.013

2013 · peer-reviewed journal · [DOI: 10.1016/j.jecp.2012.09.013](https://doi.org/10.1016/j.jecp.2012.09.013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](yang2013a.md) · [Study 2](yang2013b.md) · Study 3

Tags: behavioral, Healthy adults, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Variability across the demonstration objects widens generalization, so infants take the effective action to a dissimilar new object only when the evidence suggested a broad kind. A rational categorization model that assumes the demonstrator is trying to teach reproduces the pattern, which indicates that early imitation is guided jointly by inferences about categories and about the demonstrator's purpose.

**Research question (LLM generated):** Whether seeing the demonstration performed on objects that differ from each other in appearance broadens the range of objects to which infants will extend the effective action.

**Study focus (LLM generated):** Imitation / observational learning: generalization of an action's efficacy from a social demonstration to a new object, modeled as rational categorization contrasting demonstration objects that share an appearance with ones that differ (Same vs Varied condition)

**Task description:** The Experiment 2 condition was retested and contrasted with a condition in which the two demonstration objects differed in handle and efficacy AND in overall appearance, giving Same and Varied conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adult demonstrator); observed effective/ineffective actions on objects |
| Target (learns about) | World (object category membership and action efficacy generalizability) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (α fixed at 1; β learned within model) |
| θ, social parameter | β |
| Y, fit to | choice behavior (qualitative pattern matching to proportion of infants choosing effective handle first) |

## Computational level

**Players:** Single agent (infant participant), single demonstrator (adult experimenter)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Imitation; Observational learning; Instruction and teaching

**Agent goal:**

- Prediction: Predicting which handle on the novel pyramid test toy will produce the audio-visual effect.
- Inference: Inferring how broad a category the demonstrated objects define (narrow when the two demonstration toys look alike, broad when they differ) and whether the novel test toy falls inside it.
- Action / policy: Choosing which handle on the pyramid test toy to touch and manipulate first.

**Partner type:** human (Live adult experimenter demonstrator; testing run in collaboration with a second infant laboratory.)

**Setting:** lab

**Stimuli:** Physical toy objects (bunny set, cow set, pyramid), mechanical handles (push-button, pull-lever), novel sound effects as outcomes

**Keywords:** Imitation, Rational categorization, Causal reasoning, Infancy

### Main results and effect sizes

- Experiment 3 (N = 48) tested the categorization account by varying the demonstration objects themselves: infants in the same condition (n = 24) saw two objects alike in appearance, as in Experiment 2, while infants in the varied condition (n = 24) saw an effective object from one set and an ineffective one from the other, and all were tested on a third, entirely novel pyramid toy
- Practice was again equivalent in both conditions (same 12.96 vs 14.58 s, t(23) = -0.56; varied 11.87 vs 15.46 s, t(23) = -1.05; both binomial p = .42)
- The same condition replicated Experiment 2 with no preference on the novel toy (10 versus 10 touched the effective handle first; 10 versus 12 manipulated it first, binomial p = .42), while the varied condition replicated Experiment 1's initial choice (16 versus 5 touched the effective handle first, binomial p = .01; 17 versus 7 manipulated it first, p = .03)
- The two conditions differed directly (touching chi2(1, N = 41) = 3.03, p = .04, phi = 0.27; manipulating chi2(1, N = 46) = 3.05, p = .04, phi = 0.26), so seeing more variable demonstration objects broadens the category and licenses generalization to an object that resembles neither
- The generalization was weaker than in Experiment 1: infants in the varied condition chose the effective handle first but did not persist with it longer, with no significant effects in either duration ANOVA, consistent with developmental work showing generalization from imitation is more fragile than imitation itself
- A rational model of categorization extended with hierarchical learning of the feature-homogeneity parameter beta reproduced the ordinal pattern: in 10,000 Monte Carlo samples the novel test object was assigned to the demonstration category 41% of the time when the demonstration objects shared an appearance and 52% when they did not, and 80% when all three objects were alike as in Experiment 1; the model also predicted the persistence difference, since discovering the test handle is ineffective lowers the same-category probability from 80% to 62% in Experiment 1 but from 52% to 26% in the varied condition
- The model equates the relevance of appearance, handle and efficacy and so predicts only ordinal, not quantitative, agreement (it predicts 52% generalization where 16 of 21 infants generalized), and it requires a pedagogical assumption that the demonstrator selected the two objects to convey category membership rather than at random

**Effect sizes:**

- same 12.96 vs 14.58 s, t(23) = -0.56; varied 11.87 vs 15.46 s, t(23) = -1.05; both binomial p = .42; touching chi2(1, N = 41) = 3.03, p = .04, phi = 0.27; manipulating chi2(1, N = 46) = 3.05, p = .04, phi = 0.26

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adult demonstrator) [social] |
| Source content | action/policy (demonstrated effective vs. ineffective actions on objects) [social] |
| Target type | world (novel objects / object category membership) [non-social] |
| Target content | action/policy (efficacy of actions on novel category members) [non-social] |

## Algorithmic level

**Winning model:** Rational Model of Categorization (RMC) with hierarchical learning of β and pedagogical assumption (Dirichlet process; 2 params: α, β)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (rational categorization / Bayesian inference over category membership)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- α (coupling parameter): tendency for objects to be placed in the same category; set to 1
- β (feature homogeneity parameter) [S]: captures how much the model prefers that categories have homogeneous features; learned hierarchically from data; proposed from Exponential(1) prior

**Update rule (LLM generated):**

```text
P(C_i = c | C_−i, F, α, β) ∝ P(C_i = c | C_<i, α) P(F_i = f | C_i = c, β), with P(C_i = c | C_<i, α) = #{j: C_j ∈ C_<i, C_j = c} / (#{j: C_j ∈ C_<i} + α) if c is an existing category, α / (#{j: C_j ∈ C_<i} + α) if c is a new category, and P(F_i = f | F_−i, C_i = c, β) = (#{j: ·} + β) / (#{j: C_j = c} + n_f β); β learned with likelihood P(β = x | C, F, α) ∝ e^{−x} Π_c Π_f Π_{i=1}^{#{j:C_j=c}} (#{j: C_j ∈ c_<i, F_j = f} + x) / (#{j: C_j ∈ c_<i} + n_f x) (Appendix A, pp. 529–530)
```

**Social parameter(s):** β (feature homogeneity): learned from the pedagogical demonstration context — when demonstration objects are varied, β is learned to be weak (permitting broader categorization and thus generalization of socially demonstrated efficacy)

**Social parameter, fitted value:** β

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RMC with hierarchical β learning + pedagogical assumption | Bayesian (Dirichlet process) | 2 | qualitative fit to experimental conditions |
| Fully rational Dirichlet process (no pedagogical assumption, Gibbs sampling) | Bayesian (Dirichlet process) | 2 | qualitative fit |
| Modified Dirichlet process without hierarchical learning (β fixed at 1) | Bayesian (Dirichlet process) | 1 | qualitative fit |

**Comparison metric:** Qualitative fit (ordinal prediction matching across experimental conditions); no formal quantitative metric (e.g., BIC/AIC) reported

**Fitting method:** simulate-and-compare (Monte Carlo simulation, 10,000 samples)

**Fitted data:** choice behavior (qualitative pattern matching to proportion of infants choosing effective handle first)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Developmental psychology

**Method:** behavioral

**Population:** healthy adults (M=14.69)

**Sample size:** N = 48 in the final sample (28 girls, 20 boys; mean age 14.94 months, range 14.00-16.00), 24 per condition. A further 20 infants were tested but excluded for failing to produce a demonstrated action (14), fussiness (5) or experimenter error (1).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Cannot determine whether generalization is an object-centered categorical process or an action-centered encoding process
- model does not provide precise quantitative fit
- features in the model are treated as equally weighted, which may not reflect infant cognition
- developmental mechanisms underlying the 12-to-15-month transition in generalization ability are not addressed

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `effect_size`: MEDIUM — Cohen's d values (4.23, 4.50) are implausibly large; likely computational error in the original paper
- `model_params`: MEDIUM — α is fixed, β is learned but fitted values not reported
- `model_comparison_metric`: LOW — no formal quantitative comparison metric used; only qualitative ordinal fit
- `eligibility_flag`: MEDIUM — borderline on computational modeling criterion (qualitative fit only) and learning-over-time criterion (few-shot demonstration)
- `winning_model`: MEDIUM — "winning" is based on qualitative match, not formal model comparison

---

Study ID `ad82ebc97cc3bb9e3_s3` · [Open this study on the review website](../index.html#paper/yang2013c)
