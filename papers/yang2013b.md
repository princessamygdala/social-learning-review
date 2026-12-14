# Yang et al. (2013), Study 2 of 3

**Infants' use of contextual cues in the generalization of effective actions from imitation**

Yang, D. J., Bushnell, E. W., Buchanan, D. W., & Sobel, D. M. (2013). Infants' use of contextual cues in the generalization of effective actions from imitation. *Journal of Experimental Child Psychology, 116*, 510–531. https://doi.org/10.1016/j.jecp.2012.09.013

2013 · peer-reviewed journal · [DOI: 10.1016/j.jecp.2012.09.013](https://doi.org/10.1016/j.jecp.2012.09.013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](yang2013a.md) · Study 2 · [Study 3](yang2013c.md)

Tags: behavioral, Healthy adults, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Infants do not favor the effective action on an object that looks different from the demonstration objects. What is learned from a demonstration is bounded by the inferred category rather than applied to anything that affords the same movement.

**Research question (LLM generated):** Whether infants still transfer the demonstrated effective action when the new object does not resemble the objects it was demonstrated on.

**Study focus (LLM generated):** Imitation / observational learning: generalization of an action's efficacy from a social demonstration to a new object, modeled as rational categorization when the test object differs in overall appearance from the demonstration objects

**Task description:** Same demonstrations and imitation opportunities as Experiment 1, but the hybrid test object carrying both demonstration handles differed from the demonstration objects in overall appearance.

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

- Prediction: Predicting whether the previously effective action will produce the audio-visual effect on a test toy that looks unlike the demonstration toys.
- Inference: Inferring whether a perceptually distinct test toy falls in the same category as the two similar demonstration toys and therefore shares their efficacy.
- Action / policy: Choosing which of the two handles on the novel test toy to touch and manipulate first.

**Partner type:** human (Live adult experimenter demonstrator, parent present but non-directive.)

**Setting:** lab

**Stimuli:** Physical toy objects (bunny set, cow set, pyramid), mechanical handles (push-button, pull-lever), novel sound effects as outcomes

**Keywords:** Imitation, Rational categorization, Causal reasoning, Infancy

### Main results and effect sizes

- Experiment 2 (N = 16) was identical to Experiment 1 except that the hybrid test toy came from the alternative set rather than the demonstration set, so that it looked distinct from the two objects on which efficacy had been learned
- Practice during demonstration was again equivalent (7.93 vs 9.5 s, t(15) = -0.58, p = .29; 7 infants versus 9, binomial p = .40)
- Infants showed no preference on the test toy in any respect: 8 touched the previously effective handle first and 8 the ineffective (chance), 9 versus 5 manipulated it first (binomial p = .21), and durations were equal for touching (12.63 vs 12.88 s, t(15) = -0.10) and manipulating (4.56 vs 5.50 s, t(15) = -0.42)
- Comparing the two experiments directly, the interaction of experiment and handle was significant for both touching (F(1,30) = 4.55, p = .041, eta2 = .05) and manipulating (F(1,30) = 4.35, p = .046, eta2 = .08) with no main effects, although the distributions of which handle was chosen first did not differ reliably between experiments (Fisher's exact p = .14 and p = .43)
- Infants therefore treat an action's efficacy as belonging to a specific kind of object rather than as a general property of the action, which the authors interpret as generalization being a problem of category membership

**Effect sizes:**

- 7.93 vs 9.5 s, t(15) = -0.58, p = .29; 7 infants versus 9, binomial p = .40; 12.63 vs 12.88 s, t(15) = -0.10; 4.56 vs 5.50 s, t(15) = -0.42; F(1,30) = 4.55, p = .041, eta2 = .05; F(1,30) = 4.35, p = .046, eta2 = .08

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

**Sample size:** N = 16 in the final sample; none had taken part in Experiment 1.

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

Study ID `ad82ebc97cc3bb9e3_s2` · [Open this study on the review website](../index.html#paper/yang2013b)
