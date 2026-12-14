# Shafto et al. (2014), Study 2 of 3

**A rational account of pedagogical reasoning: Teaching by, and learning from, examples**

Shafto, P., Goodman, N. D., & Griffiths, T. L. (2014). A rational account of pedagogical reasoning: Teaching by, and learning from, examples. *Cognitive Psychology, 71*, 55-89.

2014 · peer-reviewed journal · [DOI: 10.1016/j.cogpsych.2013.12.004](https://doi.org/10.1016/j.cogpsych.2013.12.004)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](shafto2014a.md) · Study 2 · [Study 3](shafto2014c.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Both where the examples actually came from and what the learner believes about their source shape how far the category is extended, and the two combine as the coupled teacher and learner account predicts. Taking evidence to have been chosen deliberately licenses a stronger conclusion from the same observations.

**Research question (LLM generated):** Whether believing that examples were selected by a helpful teacher changes how broadly people generalize a newly taught category.

**Study focus (LLM generated):** Pedagogical reasoning about a graded prototype category (line length / 'widget' concept) and its effect on generalization breadth

**Task description:** As teachers, participants saw 27 cards showing lines varying in length and chose three to teach the novel category 'widget' to someone else. As learners, a separate group saw three examples - either teacher-selected or randomly drawn - together with a cover story stating that the examples had been chosen by a helpful teacher or drawn at random (2x2 crossing of sampling scheme and instruction: TT, TR, RT, RR), and then rated 9 probe items from 0 to 10 for category membership.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (teacher); pedagogically selected examples/interventions |
| Target (learns about) | world; concept identity (rectangle boundaries, prototype distribution, causal structure) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (α fixed at 1; uniform prior) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (teacher example selections and learner concept inferences/ratings) |

## Computational level

**Players:** Single agent (participant), dyadic (absent teacher or learner partner -- no live interaction; cover story of pedagogical partner)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Strategic and recursive reasoning; Intention and goal inference

**Agent goal:**

- Inference: Inferring the extent of the 'widget' category (the distribution of line lengths) from three exemplars, conditioned on whether a helpful teacher or a random process is believed to have produced them.
- Action / policy: Choosing which three of the 27 widgets to present as teaching examples.
- Simulation / planning: As teacher, simulating what a learner would conclude about the distribution of line lengths from a candidate triplet, which drives the observed small-medium-large choice pattern.

**Partner type:** mixed (In the Teacher sampling conditions the three exemplars had genuinely been selected by human participants from the teaching task; in the Random sampling conditions they were machine-generated draws, and the cover story about their origin was crossed with the true source. No partner was present.)

**Setting:** lab

**Stimuli:** Exp 1: points on a grid board labeled inside/outside a rectangle; Exp 2: line segments varying in length (prototype distribution); Exp 3: causal structures among three variables with noisy-or relations, interventions and outcomes

**Keywords:** Learning, Teaching, Bayesian model

### Main results and effect sizes

- Experiment 2 moved from crisp rule-based concepts to a graded prototype concept, the distribution of line lengths in a category of "widgets", with 28 participants in the teaching task choosing three of 27 examples and 84 in the learning task
- The two sampling accounts make opposite predictions here: strong sampling predicts three medium-sized examples drawn in proportion to their probability (76% MMM), while the pedagogical model predicts one small, one medium and one large so as to mark both the mean and the extent of the distribution (49% SML)
- Teachers chose one small, one medium and one large about 46% of the time and three medium examples only 14% of the time, and comparing the full distribution over the 28 chosen triads the pedagogical model fit significantly better than strong sampling (chi2(1) = 69.04)
- The learning task crossed the actual sampling scheme (teacher-chosen or random) with the cover story participants were given, and generalization was narrower under the teacher cover story as predicted (main effect of cover story F(1,80) = 10.70, MSE = .196, p < .005), with a smaller main effect of the true sampling scheme (F(1,80) = 6.41, p < .05) and no interaction (F(1,80) = 1.23, p = .27)
- The predicted ordering of generalization breadth across the four conditions (Teacher/Random broadest, then Random/Random, Teacher/Teacher, Random/Teacher narrowest) was borne out, indicating people's inferences are sensitive to the described sampling process and not only to the data

**Effect sizes:**

- chi2(1) = 69.04; main effect of cover story F(1,80) = 10.70, MSE = .196, p < .005; F(1,80) = 6.41, p < .05; F(1,80) = 1.23, p = .27

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (teacher) [social] |
| Source content | action/policy (example selection strategy) [social] |
| Target type | world (concept structure) [non-social] |
| Target content | state (concept identity -- rule-based, prototype, or causal structure) [non-social] |

## Algorithmic level

**Winning model:** The same pedagogical sampling framework instantiated over a one-dimensional prototype hypothesis space, predicting an ordering of generalization breadth (Random/Teacher most restricted, then Random/Random and Teacher/Teacher, with Teacher/Random broadest); qualitative and quantitative correspondence with the observed generalization gradients was the evaluation criterion.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (pedagogical inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha (teaching optimality parameter, fixed at 1) -- controls how strongly teacher maximizes learner's posterior; alpha = 1 corresponds to probability matching via Luce choice rule
- Prior P(h) -- uniform over hypothesis space (fixed, not fitted)
- Likelihood P(d|h) -- derived from generative model specific to each experiment (weak sampling for Exp 1, normal distribution for Exp 2, noisy-or Bayes net for Exp 3)
- Exp 3 additional: causal transmission rate = .9, background rate = .05 (fixed from training)

**Update rule (LLM generated):**

$$
P_{learner}(h|d) = P_{teacher}(d|h) P(h) / \Sigma _{h\prime } P_{teacher}(d|h\prime ) P(h\prime )
$$

**Social term (LLM generated):**

$$
P_{teacher}(d|h) \propto  (P_{learner}(h|d))^a
$$

**Social parameter(s):** alpha -- teaching optimality parameter controlling how helpfully the teacher selects examples for the learner (when alpha -> infinity, teacher perfectly maximizes learner posterior; alpha = 0 reduces to random sampling)

**Social parameter, fitted value:** alpha = 1

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Pedagogical sampling model | Bayesian belief updating | 1 | likelihood ratio test / qualitative fit |
| Weak sampling (random) | Bayesian belief updating | 0 | qualitative comparison |
| Strong sampling | Bayesian belief updating | 0 | likelihood ratio test |

**Comparison metric:** Likelihood ratio test (Exp 2: chi-squared); correlation between model predictions and human data (Exp 3); qualitative fit comparison throughout

**Fitting method:** simulate-and-compare (model predictions generated from computational model and compared qualitatively and quantitatively to human data; no individual-level parameter fitting)

**Fitted data:** choice behavior (teacher example selections and learner concept inferences/ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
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

N/A -- no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral

**Population:** undergraduates

**Sample size:** Teaching task N = 28 University of California, Berkeley undergraduates (course credit). Learning task N = 84 members of the UC Berkeley community (course credit or \$10/hr), crossed over four conditions. These are DIFFERENT samples; the paper does not report a single combined N for Experiment 2.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We have focused on cases of simple concept learning, cases that are much simpler than those that may be encountered in educational contexts"
- "A critical issue for future work will be generalizing these results to more ecologically valid domains and where the problem of learning includes the possibility of encountering novel concepts"
- recursive reasoning is "extremely demanding and the resource demands grow with the recursion depth" -- possible that participants use approximate or cached computations rather than full recursive reasoning.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

---

Study ID `ade766e02a2dd4206_s2` · [Open this study on the review website](../index.html#paper/shafto2014b)
