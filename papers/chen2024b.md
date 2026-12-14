# Chen et al. (2024), Study 2 of 2

**A hierarchical Bayesian model of adaptive teaching**

Chen, A. M., Palacci, A., Velez, N., Hawkins, R. D., & Gershman, S. J. (2024). A hierarchical Bayesian model of adaptive teaching. *Cognitive Science*, *48*(7), e13477. https://doi.org/10.1111/cogs.13477

2024 · peer-reviewed journal · [DOI: 10.1111/cogs.13477](https://doi.org/10.1111/cogs.13477) · [code/repository](https://osf.io/ubxjr.Bothexperimentswerepreregistered)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](chen2024a.md) · Study 2

Tags: preregistered, code available, online, Healthy adults, Computer science / AI

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learners are not passive recipients of instruction: they spend resources to repair a teacher's assumptions about them, and do so selectively when the teacher's examples suggest the assumption is off. Correcting the teacher improved what they ended up believing, so communication works better when both sides model each other.

**Research question (LLM generated):** Whether learners will incur a cost to correct a teacher's mistaken model of what they already know.

**Study focus (LLM generated):** Adaptive learning from teaching: when learners strategically pay to correct a teacher's model of their prior knowledge

**Task description:** Participants played tourists learning the proportion of orange versus purple turtles on an island; on each trial they were shown their own prior knowledge, received a first lesson of up to five turtles from a simulated teacher, and could pay \$0.05 to send the teacher a message indicating whether they thought the island was 30% or 70% orange before receiving a second lesson. After both lessons they reported their final estimate of the island proportion.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; learner feedback (Exp 1) / teacher's example selections (Exp 2) |
| Target (learns about) | other's background knowledge / mental states (what the partner knows) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none fitted (α_T = 4, α_L = 4, w = 0.01, c = 0.01 fixed) |
| θ, social parameter | The entire model is inherently social |
| Y, fit to | choice behavior (number of turtles selected; feedback decisions) |

## Computational level

**Players:** - Experiment 1: Single agent (participant as teacher), dyadic (simulated learner partner)
- Experiment 2: Single agent (participant as learner), dyadic (simulated teacher partner)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Belief and knowledge inference

**Agent goal:**

- Inference: Jointly inferring the true proportion of orange versus purple turtles and whether the teacher knew the learner's own prior exactly or only that it was skewed, from the composition of the first lesson.
- Evaluation: Weighing the \$0.05 cost of sending feedback against the expected gain in probability of ending the trial with the correct island proportion.
- Action / policy: Deciding whether to pay to send the teacher a message stating whether the island is 30% or 70% orange before the second lesson.
- Simulation / planning: Anticipating how the teacher would revise their second set of examples if told the learner's belief, and how the learner's own final belief would change as a result.

**Partner type:** artificial (The 'tour guide' teacher was an agent simulated from the hierarchical Bayesian model; its second lesson was generated on the fly from the participant's feedback decision.)

**Setting:** online

**Stimuli:** Colored turtles (orange and purple), proportion estimates, binary feedback

**Keywords:** Pedagogy, Theory of mind, Communication, Social cognition, Bayesian modeling

### Main results and effect sizes

- Experiment 2 (N = 119, preregistered) reversed the roles, placing participants as tourists receiving examples from a simulated teacher and deciding, at a cost of \$0.05, whether to send a guess about the island proportion back to the teacher before a second lesson, across 12 trials crossing two learner priors with six possible example sets
- Exploratory checks confirmed the setup worked: learners were more accurate after the second set of examples than after the first (65.8% versus 49.7% correct; b = 0.35, z = 6.65), and participants who sent a guess performed better regardless of how much the teacher knew (b = 0.71, z = 5.89), with no main effect of teacher knowledge (b = 0.04, z = 0.60, p = .550) and no interaction (b = -0.17, z = -1.40, p = .159)
- The confirmatory prediction held: learners were less likely to send a guess as the teacher's examples contained more turtles in the majority color of the learner's own prior, that is as the examples looked more like what the learner already believed (linear term b = -35.83, z = -5.18; quadratic term b = -14.33, z = -3.00, p = .003)
- The relationship is nonmonotonic, as the model predicts, which is why the number of turtles was coded as a quadratic term
- A nonhierarchical model cannot produce this pattern because it does not use the teacher's first examples to reason about what the teacher knows and to anticipate whether feedback would help, so learners here are actively deciding how to teach their teacher about themselves rather than passively receiving instruction
- Taken with Experiment 1, the paper's contribution is a hierarchical Bayesian account in which teacher and learner each reason about the other's mind and resolve structured uncertainty about each other as well as about the concept

**Effect sizes:**

- 65.8% versus 49.7% correct; b = 0.35, z = 6.65; b = 0.71, z = 5.89; b = 0.04, z = 0.60, p = .550; b = -0.17, z = -1.40, p = .159; linear term b = -35.83, z = -5.18; quadratic term b = -14.33, z = -3.00, p = .003

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (learner/teacher partner) [social] |
| Source content | action/policy (examples selected by teacher; feedback/estimates from learner) [social] |
| Target type | other (learner/teacher partner) [social] |
| Target content | state (mental state; background knowledge / beliefs) [social] |

## Algorithmic level

**Winning model:** Learner-side component of the same hierarchical Bayesian teaching model (Eq. 16): the learner evaluates the expected improvement in the teacher's second example set if the teacher's belief about the learner's prior is corrected, and sends feedback when that expected gain exceeds the fixed communication cost; the simulated teacher then uses the received feedback to update its model of the learner and select a second example set. Human choices to send feedback and final proportion estimates are compared with the model's predictions; supplement reports simulation sweeps over the cost weight c.

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (theory of mind / pedagogical reasoning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\alpha_T$ = 4: teacher inverse temperature parameter (controls softmax selection of examples)
- $\alpha_L$ = 4: learner inverse temperature parameter (controls softmax feedback decision)
- w = 0.01: teacher action cost (cost per example sent)
- c = 0.01: learner action cost (cost of sending feedback) [S — social parameter, governs cost of social communication]

**Update rule (LLM generated):**

$$
P_L(\theta , \tau  | Y_1, \phi ) \propto  P_T(Y_1 | \theta , \phi , \tau ) P(\theta ) P(\tau )
$$

**Social term (LLM generated):**

```text
U(feedback; Y_1, φ) = (1 − c) · log P_L(correct | Y_1, φ, feedback) − c · I(feedback) (Eq. 13); P_L(feedback | Y_1, φ) ∝ exp(α_L · U(feedback; Y_1, φ)) (Eq. 14); P_L(θ_final | Y_1, φ, feedback = yes) = ∫_τ ∫_φ P_L(θ_final | Y_1, Y_2, φ) Σ P_T(Y_2 | Y_1, φ, τ) P_T(φ | θ̂_L, Y_1, τ) P_L(τ | Y_1, φ) dτ dφ (Eq. 16)
```

**Social parameter(s):** The entire model is inherently social — it formalizes theory of mind reasoning where each agent maintains beliefs about the other's knowledge state. The teacher's utility function (Eq. 1) incorporates the learner's posterior, and the learner's utility function (Eq. 13-14) anticipates the teacher's downstream behavior. The inverse temperature parameters ($\alpha_T$, $\alpha_L$) and cost parameters (w, c) all govern social communication decisions.

**Social parameter, fitted value:** The entire model is inherently social

### Model comparison

- [{"name": "Hierarchical Bayesian pedagogy model", "family": "Hierarchical Bayesian", "n_params": 4, "metric": "qualitative model-data comparison"}]
- Note: The paper references a "nonhierarchical model" as a comparison baseline (prior work by Shafto et al., 2014) but does not formally compare models using quantitative model comparison metrics. The hierarchical model's predictions are evaluated qualitatively against human behavior patterns.

**Comparison metric:** LOW confidence — no formal quantitative model comparison conducted; comparison is qualitative

**Fitting method:** MEDIUM confidence — described as simulate-and-compare; parameters fixed rather than fitted

**Fitted data:** choice behavior (number of turtles selected; feedback decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Computer science / AI

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N=119 adults from the United States recruited via Amazon Mechanical Turk (CloudResearch interface); no participants excluded; base pay \$3 with up to \$6 performance bonus, roughly 15 minutes. Participants were told that some teachers knew their prior knowledge and some did not; a between-trial manipulation varied whether the teacher's beliefs were drawn from the participant's own prior or from a population.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Experiment 1: https://osf.io/7xbcg; Experiment 2: https://osf.io/utmxq)

**Code / repository:** [https://osf.io/ubxjr.Bothexperimentswerepreregistered](https://osf.io/ubxjr.Bothexperimentswerepreregistered)

**Limitations (from the paper):**

- The proportion estimation task uses a simplified 2-component mixture that does not capture the complexity of real-world learner populations or concepts
- real-world interactions are longer and richer than a single exchange of examples and feedback
- the framework models knowledge states only as beliefs about the correct concept and immediate prior experience, not richer forms of background knowledge
- participants showed evidence of heuristic strategies rather than exact Bayesian marginalization
- doing exact Bayesian inference may be intractable for more complex concepts or multiple rounds of interaction
- teachers' and students' goals may not be aligned in practice
- socioeconomic status, gender, and race affect teacher-student interactions but are not modeled

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

---

Study ID `a72733d5dd128ea96_s2` · [Open this study on the review website](../index.html#paper/chen2024b)
