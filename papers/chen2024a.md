# Chen et al. (2024), Study 1 of 2

**A hierarchical Bayesian model of adaptive teaching**

Chen, A. M., Palacci, A., Velez, N., Hawkins, R. D., & Gershman, S. J. (2024). A hierarchical Bayesian model of adaptive teaching. *Cognitive Science*, *48*(7), e13477. https://doi.org/10.1111/cogs.13477

2024 · peer-reviewed journal · [DOI: 10.1111/cogs.13477](https://doi.org/10.1111/cogs.13477) · [code/repository](https://osf.io/ubxjr.Bothexperimentswerepreregistered)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](chen2024b.md)

Tags: preregistered, code available, online, Healthy adults, Computer science / AI

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Teaching is treated here as an inference problem about the learner rather than a matter of presenting representative evidence. People tailor the examples they give to a presumed set of learner beliefs, and correct course once the learner's response shows those beliefs were misjudged, which makes the audience model a working part of instruction.

**Research question (LLM generated):** Whether teachers choose examples by reasoning about what the learner already believes, and revise their choices when feedback reveals that assumption to be wrong.

**Study focus (LLM generated):** Adaptive teaching: how teachers select examples for a learner whose prior beliefs are uncertain, and how they revise those examples after learner feedback

**Task description:** Participants played tour guides who knew the true proportion of orange versus purple turtles on an island (70/30 or 30/70) and had to teach a simulated tourist by sending sets of up to five colored turtles, knowing only that the tourist's prior was skewed but not in which direction. In the primary condition they sent a first lesson, received the tourist's proportion estimate as feedback, and then sent a second lesson; three control conditions removed the feedback, or made the tourist's prior explicitly known, or restricted teaching to a single one-shot lesson.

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

**Agent constellation:** Dyadic-interactive [medium confidence] (The manifest lists a single study entry covering both Experiment 1 (participant as teacher, selecting examples for and receiving feedback from a simulated learner partner) and Experiment 2 (participant as learner, receiving examples from and deciding whether to send feedback to a simulated teacher partner). Both experiments involve a bidirectional communicative exchange between the participant and one simulated partner (examples <-> feedback), so this is coded as Dyadic-interactive rather than passive Dyadic-observation, even though the partner is simulated rather than live.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Belief and knowledge inference

**Agent goal:**

- Inference: Inferring which of two possible background priors the learner holds (skewed 9:1 toward the majority color versus 1:9 away from it) from the learner's reported proportion estimate after the first lesson.
- Evaluation: Trading the informativity of a lesson (log posterior the learner would assign to the true proportion) against the per-example cost of sending more turtles.
- Action / policy: Choosing the composition and size of the first and second lessons (how many orange versus purple turtles to send).
- Simulation / planning: Anticipating how the base learner's posterior over the island proportion would shift under each candidate set of up to five turtles, in order to choose the set that best moves the learner toward the true proportion.

**Partner type:** artificial (The 'tourist' learner was an agent simulated from the authors' hierarchical Bayesian model; its feedback estimate was drawn from the posterior mean of the simulated learner model, and no other person was involved.)

**Setting:** online

**Stimuli:** Colored turtles (orange and purple), proportion estimates, binary feedback

**Keywords:** Pedagogy, Theory of mind, Communication, Social cognition, Bayesian modeling

### Main results and effect sizes

- Experiment 1 (N = 193, preregistered) cast participants as teachers conveying the proportion of orange to purple turtles on an island by selecting examples for a simulated learner whose prior beliefs were skewed but, in most conditions, not precisely known, across 16 trials crossing four teaching conditions with two learner priors and two islands
- Teachers adapted to a learner's background knowledge when it was explicitly given: in the one-shot non-sequential conditions there was an interaction between the learner's prior and whether the teacher knew it (b = -0.27, z = -8.05), with teachers underadjusting when the learner had seen too high a proportion and overadjusting when too low, exactly the counteracting pattern the model predicts
- Teachers also adapted to feedback from the learner, adjusting their second lesson after receiving an estimate that revealed the direction of the learner's bias (too-high condition b = 0.04, z = 1.98, p = .048; too-low condition b = -0.11, z = -4.38), whereas without feedback they provided similar information on both lessons
- This is the prediction that distinguishes the hierarchical model from a nonhierarchical one, which would send the same information on both lessons because it does not represent uncertainty about what the learner knows
- Simulations confirmed the magnitude of adjustment is modulated by both the softmax temperature and the strength of the learner's prior, with stronger priors producing larger adjustments
- Teachers uncertain about the learner's prior defaulted to sending the true proportion of 70% rather than precisely marginalizing over possible knowledge levels, which the authors flag as evidence of a more heuristic strategy and as the source of a downstream divergence from the model in the sequential too-low condition

**Effect sizes:**

- b = -0.27, z = -8.05; too-high condition b = 0.04, z = 1.98, p = .048; too-low condition b = -0.11, z = -4.38

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (learner/teacher partner) [social] |
| Source content | action/policy (examples selected by teacher; feedback/estimates from learner) [social] |
| Target type | other (learner/teacher partner) [social] |
| Target content | state (mental state; background knowledge / beliefs) [social] |

## Algorithmic level

**Winning model:** Hierarchical Bayesian model of adaptive teaching: the teacher maintains a distribution over the learner's prior, selects the example set that maximizes the expected posterior belief of a simulated Bayesian learner in the true proportion minus a fixed per-example communication cost, and updates its belief about the learner's prior from the learner's feedback estimate. Participants' behavior is compared to simulated agents from the model (193 agents simulated to match the sample); the cost weight was fixed rather than fitted, and parameter sweeps are reported in the supplement.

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
P_T(\phi  | Y_1, \theta ) \propto  P_L(\theta  | \phi , Y_1) P_T(\phi )
$$

**Social term (LLM generated):**

$$
U(Y_1; \theta *, \phi ) = (1 - w) \cdot  log P_{L0}(\theta * | Y_1, \phi ) - w \cdot  |Y_1|
$$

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

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N=193 adults from the United States recruited via Amazon Mechanical Turk (CloudResearch approved list, approval rating above 95%); no participants excluded; base pay \$5 with up to \$12 performance bonus, roughly 30 minutes. 16 trials per participant (4 teaching conditions x 2 learner priors x 2 island colors), fully randomized, with no end-of-trial feedback.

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

Study ID `a72733d5dd128ea96_s1` · [Open this study on the review website](../index.html#paper/chen2024a)
