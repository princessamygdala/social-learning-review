# Shafto et al. (2014), Study 3 of 3

**A rational account of pedagogical reasoning: Teaching by, and learning from, examples**

Shafto, P., Goodman, N. D., & Griffiths, T. L. (2014). A rational account of pedagogical reasoning: Teaching by, and learning from, examples. *Cognitive Psychology, 71*, 55-89.

2014 · peer-reviewed journal · [DOI: 10.1016/j.cogpsych.2013.12.004](https://doi.org/10.1016/j.cogpsych.2013.12.004)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](shafto2014a.md) · [Study 2](shafto2014b.md) · Study 3

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Asked to show how a set of variables are related, people choose interventions that are most diagnostic for a learner who reasons about their intent, and learners resolve otherwise ambiguous evidence differently when they take it to have been selected for them. The pedagogical account thus covers causal knowledge and not only simple concepts, which is where much of what people learn from one another lies.

**Research question (LLM generated):** Whether the same account of teaching and learning by example extends to causal structure, where teaching means choosing which interventions to demonstrate.

**Study focus (LLM generated):** Pedagogical reasoning about probabilistic causal structure: choosing informative interventions and inferring causal graphs from a teacher's interventions

**Task description:** After familiarizing themselves with probabilistic causal relations among three novel variables by intervening freely, participants in the Teaching-Pedagogical Learning condition chose two interventions per trial (six trials, two per structure: common cause, common effect, chain) to show a learner how the variables were related, without seeing the results of those teaching interventions; the other conditions instead chose two interventions to discover the structure themselves. All participants then completed a paper learning task of ten scenarios, each showing two interventions and their outcomes, rating each of 12 possible causal structures from 0 (definitely incorrect) to 100 (definitely correct).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (teacher); pedagogically selected examples/interventions |
| Target (learns about) | world; concept identity (rectangle boundaries, prototype distribution, causal structure) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (α fixed at 1; causal strength .9 and background rate .05 fixed) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (teacher example selections and learner concept inferences/ratings) |

## Computational level

**Players:** Single agent (participant), dyadic (absent teacher or learner partner -- no live interaction; cover story of pedagogical partner)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Learning strategies, modalities and selection; Instruction and teaching; Strategic and recursive reasoning; Intention and goal inference; Active versus passive learning

**Agent goal:**

- Inference: Inferring which of 12 candidate causal structures relates the three variables, given two interventions and their outcomes plus a belief about why those interventions were chosen; the pedagogical reading resolves ambiguous data and surprising events that random sampling leaves ambivalent.
- Action / policy: Choosing which two variables to intervene on, either to teach a learner or to discover the structure oneself.
- Simulation / planning: As teacher, simulating which causal structure a learner would infer from a candidate pair of interventions in order to pick the most disambiguating pair.
- Rule acquisition: Acquiring the probabilistic causal structure (common cause, common effect or chain) linking three novel variables.

**Partner type:** artificial (No partner present. Learning-task scenarios were experimenter-constructed booklets framed either as interventions chosen by a teacher intending to help or as chosen by someone exploring for themselves.)

**Setting:** lab

**Stimuli:** Exp 1: points on a grid board labeled inside/outside a rectangle; Exp 2: line segments varying in length (prototype distribution); Exp 3: causal structures among three variables with noisy-or relations, interventions and outcomes

**Keywords:** Learning, Teaching, Bayesian model

### Main results and effect sizes

- Experiment 3 extended the account to probabilistic causal structure, with 86 participants (Teaching-Pedagogical Learning n = 30, Pedagogical Learning n = 30, Non-Pedagogical Learning n = 26) choosing pairs of interventions on three-variable causal networks to teach a learner, then inferring structures from interventions themselves
- Teachers' choices were highly non-random and strongly matched the pedagogical model's predictions for all three structures: common effect (chi2(5) = 115.08, r = 0.96), causal chain (chi2(5) = 124.32, r = 0.94) and common cause (chi2(5) = 74.38, r = 0.97)
- The decisive test is the ambiguous cases, where the data are equally consistent with a common cause and a causal chain and a random-sampling model is therefore indifferent: both pedagogical conditions made confident, differentiated inferences (Teaching-Pedagogical t(88) = 2.22, p < .05 and t(58) = 4.21; Pedagogical t(88) = 5.11 and t(58) = 2.98, p < .005) while the non-pedagogical condition largely did not (t(76) = 0.73, p = 0.47; t(50) = 2.24, p < .05), with the preference for the common cause explanation larger in the pedagogical conditions (F(1,54) = 9.33, p < .01 and F(1,54) = 3.88, p = .054)
- For surprising events, where an intervention produces two different results on separate occasions, only participants who had first taught showed the predicted inferences (t(58) = 2.19, p < .05; t(178) = 2.01, p < .05), with no differences in the Pedagogical (p = .69 and .53) or Non-Pedagogical (p = .88 and .61) conditions, replicating Experiment 1's finding that engaging in teaching sharpens pedagogical learning
- Taken across the three experiments, teachers select examples the model predicts for rule-based, prototype and causally structured concepts alike, and learners' inferences follow the pedagogical model when examples are described as taught and random sampling when they are described as random

**Effect sizes:**

- chi2(5) = 115.08, r = 0.96; chi2(5) = 124.32, r = 0.94; chi2(5) = 74.38, r = 0.97; Teaching-Pedagogical t(88) = 2.22, p < .05 and t(58) = 4.21; Pedagogical t(88) = 5.11 and t(58) = 2.98, p < .005; t(76) = 0.73, p = 0.47; t(50) = 2.24, p < .05; F(1,54) = 9.33, p < .01 and F(1,54) = 3.88, p = .054; t(58) = 2.19, p < .05; t(178) = 2.01, p < .05

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (teacher) [social] |
| Source content | action/policy (example selection strategy) [social] |
| Target type | world (concept structure) [non-social] |
| Target content | state (concept identity -- rule-based, prototype, or causal structure) [non-social] |

## Algorithmic level

**Winning model:** Pedagogical sampling model instantiated over a hypothesis space of 12 three-variable causal structures with probabilistic (noisy) causal links, contrasted with a non-pedagogical (random/exploratory intervention) sampling account; evaluated on the distribution of chosen intervention pairs in teaching and on the pattern of structure ratings in learning.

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

**Sample size:** N = 86 University of Louisville undergraduates (course credit): Teaching-Pedagogical Learning n = 30, Pedagogical Learning n = 30, Non-Pedagogical Learning n = 26 (the paper's sentence says 'one of two conditions' but lists three; 30 + 30 + 26 = 86).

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
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `ade766e02a2dd4206_s3` · [Open this study on the review website](../index.html#paper/shafto2014c)
