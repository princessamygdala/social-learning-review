# Yang et al. (2013), Study 1 of 3

**Infants' use of contextual cues in the generalization of effective actions from imitation**

Yang, D. J., Bushnell, E. W., Buchanan, D. W., & Sobel, D. M. (2013). Infants' use of contextual cues in the generalization of effective actions from imitation. *Journal of Experimental Child Psychology, 116*, 510–531. https://doi.org/10.1016/j.jecp.2012.09.013

2013 · peer-reviewed journal · [DOI: 10.1016/j.jecp.2012.09.013](https://doi.org/10.1016/j.jecp.2012.09.013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](yang2013b.md) · [Study 3](yang2013c.md)

Tags: behavioral, Healthy adults, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Fifteen-month-olds carry a demonstrated effective action over to a new object when it looks like the objects used in the demonstration. Imitation is therefore not the storage of an action paired with a particular object but the application of an action to a perceived kind.

**Research question (LLM generated):** Whether infants extend an action they have seen work on one object to a new object, and what determines the reach of that generalization.

**Study focus (LLM generated):** Imitation / observational learning: generalization of an action's efficacy from a social demonstration to a new object, modeled as rational categorization when the demonstration objects look alike

**Task description:** 15-month-olds saw two identical-looking objects with different handles, one affording an action that produced an audio-visual effect and one that did not, and imitated both actions. They were then given a hybrid object carrying both handles, and the experimenters recorded which handle the infant first touched and acted on.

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

**Agent constellation:** Dyadic-observation (A single adult experimenter demonstrates effective/ineffective actions to the infant, who then acts on a test toy; the experimenter does not respond to the infant's subsequent actions, matching the Dyadic-observation definition (one demonstrator, no live exchange back).)

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Imitation; Observational learning; Instruction and teaching

**Agent goal:**

- Prediction: Predicting which handle on the novel hybrid toy (the previously effective press-button or pull-knob) will produce the audio-visual effect.
- Inference: Inferring whether the hybrid test toy belongs to the same category as the two demonstration toys, under the assumption that the demonstrator showed those two objects for a reason (the model's pedagogical sampling assumption).
- Action / policy: Choosing which handle to touch and manipulate first, and how long to persist with it, on the test toy.

**Partner type:** human (A live adult experimenter demonstrated the actions across the table from the infant, with a parent present but instructed to stay non-directive.)

**Setting:** lab

**Stimuli:** Physical toy objects (bunny set, cow set, pyramid), mechanical handles (push-button, pull-lever), novel sound effects as outcomes

**Keywords:** Imitation, Rational categorization, Causal reasoning, Infancy

### Main results and effect sizes

- Experiment 1 (N = 16 15-month-olds) showed infants two similar single-handled toys from the same set, one whose handle produced an effect when pressed or pulled and one whose handle did not, then offered a hybrid toy carrying both handles, on which neither worked
- During demonstration infants practiced both actions about equally (effective handle M = 12.56 s vs ineffective M = 8.25 s, t(15) = 1.44, p = .09; 8 infants favored the effective handle, 6 the ineffective, 2 equal, binomial p = .40), so any test preference cannot be an artefact of unequal practice
- On the test toy infants systematically went to the previously effective handle: 11 of 14 touched it first (binomial p = .03) and 12 of 15 manipulated it first (p = .02)
- They also persisted with it, touching it longer than the previously ineffective handle (16.00 vs 9.38 s, t(15) = 3.46, p = .002) and manipulating it longer (7.25 vs 2.25 s, t(15) = 2.84, p = .006), even though it produced no effect at test
- Because left/right position, action type and order of practice were all counterbalanced, the preference can only reflect infants having encoded which handle movement caused an effect, so imitation of a goal-directed action is not mimicry of the movement or of the object's affordance

**Effect sizes:**

- effective handle M = 12.56 s vs ineffective M = 8.25 s, t(15) = 1.44, p = .09; 8 infants favored the effective handle, 6 the ineffective, 2 equal, binomial p = .40; 16.00 vs 9.38 s, t(15) = 3.46, p = .002; 7.25 vs 2.25 s, t(15) = 2.84, p = .006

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

**Study design:** experiment (perceptual similarity between demonstration and test objects across three imitation experiments (same vs different vs varied))

**Field of study:** Developmental psychology

**Method:** behavioral

**Population:** healthy adults (M=14.69)

**Sample size:** N = 16 in the final sample (9 girls, 7 boys; mean age 14.87 months, range 14.00-15.97). A further 11 infants were tested but excluded for experimenter error (2), fussiness (4) or failing to produce a demonstrated action (5).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The rational categorization model's coupling assumption explained why infants generalized an action's efficacy only when objects were construed as members of the same category, matching the graded generalization observed across the similarity conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Cannot determine whether generalization is an object-centered categorical process or an action-centered encoding process
- model does not provide precise quantitative fit
- features in the model are treated as equally weighted, which may not reflect infant cognition
- developmental mechanisms underlying the 12-to-15-month transition in generalization ability are not addressed

**Future directions (from the paper):**

- Teasing apart these two potential approaches to the effect of context on generalization (object-centered categorization versus action-centered encoding) could be a focus for future research.
- We would predict that presenting children with additional common or distinctive features, such as giving all of the objects the same label versus giving the effective and ineffective objects different labels during the demonstration, might change how infants generalize.
- The amount of generalization might increase if children acted first on these toys themselves as opposed to imitating another's actions
- conversely, generalization might decrease if children only observed another act on them.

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

Study ID `ad82ebc97cc3bb9e3_s1` · [Open this study on the review website](../index.html#paper/yang2013a)
