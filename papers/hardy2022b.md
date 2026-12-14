# Hardy et al. (2022), Study 2 of 2

**Overcoming individual limitations through distributed computation: Rational information accumulation in multigenerational populations**

Hardy, M. D., Krafft, P. M., Thompson, B., & Griffiths, T. L. (2022). Overcoming individual limitations through distributed computation: Rational information accumulation in multigenerational populations. *Topics in Cognitive Science*, *14*(3), 550--573. https://doi.org/10.1111/tops.12596

2022 · peer-reviewed journal · [DOI: 10.1111/tops.12596](https://doi.org/10.1111/tops.12596) · [code/repository](https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](hardy2022a.md) · Study 2

Tags: preregistered, code available, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Accumulation still occurred and improved with larger populations and better evidence, but when individual evidence was strong, plain copying outperformed the probabilistic sampling account. The advantage of preserving uncertainty during transmission is conditional on evidence being weak, so no single transmission rule is best across environments.

**Research question (LLM generated):** Whether the same accumulation across generations occurs when the only information available comes from another person rather than from independent evidence.

**Study focus (LLM generated):** Population-level rational information accumulation via social sampling in a less idealized multigenerational network (spaceship design, all-social feedback)

**Task description:** Participants designed spaceships by selecting parts from 8 options, then observed flight outcomes. Each participant viewed one randomly sampled previous-generation participant's design and its flight outcomes before making their own choices. Participants were organized into 10 generations across 5 conditions varying population size, evidence amount, and evidence strength.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (previous-generation participant's spaceship design and flight outcomes). Source: other. |
| Target (learns about) | World; quality of spaceship parts (good vs. bad). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none (θ, J, N set by condition) |
| θ, social parameter | All decisions are social in Experiment 2 |
| Y, fit to | choice behavior (part selection decisions / popularity proportions) |

## Computational level

**Players:** Multi-agent (multigenerational network); 10 generations per network; 5 conditions with varying generation sizes (5 or 20 participants); 8 total networks across conditions (N=1000 total).

**Agent constellation:** Cascade (Same multigenerational design as Study 1 (spaceship-design task instead of gemstone classification): each participant views one randomly sampled previous-generation participant's design/outcome before choosing, propagated across 10 sequential generations -- fits Cascade for the same reasons as Study 1.)

**Topic (LLM generated):** Groups, identity and social structure; Norms, conformity and collective influence; Learning strategies, modalities and selection; Cultural transmission; Social transmission and cascades; Individual versus social learning trade-off; Observational learning

**Agent goal:**

- Inference: Inferring which of eight spaceship parts are good (rarely fail) versus bad (often fail), from a sampled predecessor's design and the observed part failures on its flights.
- Action / policy: Selecting which subset of the eight available parts to include in one's own spaceship design, that is whether to copy the predecessor's design or deviate from it.

**Partner type:** human (One randomly sampled member of the previous generation, seen only through their spaceship design and the flight outcomes of that design; no resampling permitted.)

**Setting:** online

**Stimuli:** Spaceship part icons (8 binary choices per trial), flight success/failure feedback (visual indicators).

**Keywords:** Bayesian inference, Cultural evolution, Collective intelligence, Distributed computation, Group rationality, Social learning

### Main results and effect sizes

- Main Results:
- Total evidence significantly predictive of popularity controlling for most recent evidence (t(2270) = 2.44)
- Correlation between popularity and total evidence varied by condition: C1 r = 0.43, C2 r = 0.39, C3 r = 0.65, C4 r = 0.29, C5 r = 0.16 (all p < .001)
- Bayesian social sampling model achieved lowest MSE in 4 of 5 conditions
- In Condition 3 (high evidence strength), naive copying outperformed social sampling models (naive copying MSE = 0.0371; Bayesian social sampling MSE = 0.1188)
- Information accumulation was stronger in larger populations with more evidence

**Effect sizes:**

- Main Results:
- Total evidence significantly predictive of popularity controlling for most recent evidence (t(2270) = 2.44)
- Correlation between popularity and total evidence varied by condition: C1 r = 0.43, C2 r = 0.39, C3 r = 0.65, C4 r = 0.29, C5 r = 0.16 (all p < .001)
- Bayesian social sampling model achieved lowest MSE in 4 of 5 conditions
- In Condition 3 (high evidence strength), naive copying outperformed social sampling models (naive copying MSE = 0.0371; Bayesian social sampling MSE = 0.1188)
- Information accumulation was stronger in larger populations with more evidence

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (previous-generation participant) [social] |
| Source content | action/policy (spaceship design choices) + outcome (flight success/failure feedback on their design) [social] |
| Target type | world [non-social] |
| Target content | state (which spaceship parts are good vs. bad) [non-social] |

## Algorithmic level

**Winning model:** Social sampling (Bayesian); p(x_i = 1 | y) = Bayesian posterior over part quality given accumulated evidence; no free parameters. Won in 4/5 conditions.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (distributed inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\theta$: probability of success for good parts / failure for bad parts (set to 0.6 in Conditions 1, 2, 4, 5; set to 0.8 in Condition 3; not fitted)
- J: number of flights (evidence amount; 4 in Conditions 1, 3, 4; 1 in Conditions 2, 5; set by design)
- N: generation size (20 in Conditions 1-3; 5 in Conditions 4-5; set by design)
- All decisions treated as social (proportion of asocial learners set to 0)
- No free parameters fitted.

**Update rule (LLM generated):**

$$
p_{i,t+1} = P(x_i = 1 | y_{i,\cdot ,\leq t})
$$

**Social term (LLM generated):**

```text
'an individual a first chooses a member of the population a′ to learn from uniformly at random. The learner a then accepts or rejects their companion's decision d_{a′, i, t−1} with probability proportional to (θ_{i, d_{a′, i, t−1}})^{S_it} (1 − θ_{i, d_{a′, i, t−1}})^{J − S_it}, the likelihood of the evidence that a observes at time t based on the beliefs of a′' (Section 2.1)
```

**Social parameter(s):** All decisions are social in Experiment 2 (participants always observed a previous-generation design). No separate social parameter estimated.

**Social parameter, fitted value:** All decisions are social in Experiment 2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Naive copying | social copying | 0 | MSE |
| Social sampling (probability matching) | Bayesian belief updating (social sampling) | 0 | MSE |
| Social sampling (Bayesian) | Bayesian belief updating (social sampling) | 0 | MSE |

**Comparison metric:** Mean Squared Error (MSE) comparing predicted vs. observed popularity at each generation, separately for each condition.

**Fitting method:** simulate-and-compare (model predictions compared to observed popularity; no parameter fitting)

**Fitted data:** choice behavior (part selection decisions / popularity proportions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | not scored |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (multigenerational network transmission structure; population size, evidence amount, and evidence strength (Exp 2 conditions))

**Field of study:** Anthropology / Cultural evolution

**Method:** behavioral (online, Amazon Mechanical Turk)

**Population:** healthy adults

**Sample size:** N=1000 (across 5 conditions, 8 networks total, 10 generations each); Amazon Mechanical Turk; US-based.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Experiment 1 preregistered; Experiment 2 adjustments noted)

**Role of modeling:** characterization (Social-sampling model fit and the popularity-total-evidence correlation varied with condition, with stronger information accumulation under larger generations and stronger evidence.)

**Code / repository:** [https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation](https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation)

**Limitations (from the paper):**

- Same as Study 1 (general discussion covers both experiments): "We tested our model on a simple binary-choice decision-making task where the transmission structure was explicitly designed to match our model assumptions"
- "These simplifications limit our ability to draw general conclusions about information accumulation in natural populations"
- "People's sampling, and exploration strategies may depend on the task and are likely considerably more complex in naturalistic domains and networks"
- "People may not always transmit their true beliefs.

**Future directions (from the paper):**

- Integrating our model and findings with other frameworks for studying bounded rationality, such as models that utilize quantum probability theory, should be addressed in future work.
- Testing our model and quantifying knowledge accumulation in more naturalistic domains is an exciting challenge for future work.
- Individuals could be given greater control over which (if any) beliefs to transmit or sample from others.
- Models of learning in structured representational domains, such as language of thought models or posterior sampling in general Markov decision processes, could also be extended to the population setting.
- People may not always transmit their true beliefs
- instead, they may give noisy, incomplete, or misleading accounts of their opinions and decisions to others.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model (MEDIUM): Bayesian social sampling won 4/5 conditions but lost to naive copying in the high-evidence-strength condition. The "winning" designation is context-dependent.
- eligibility_flag (MEDIUM): Same as Study 1.
- model_params (MEDIUM): All parameters set by experimental design, none fitted.

## Task figure

![Task figure](../task_figures/a684568d126a9a533.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a684568d126a9a533_s2` · [Open this study on the review website](../index.html#paper/hardy2022b)
