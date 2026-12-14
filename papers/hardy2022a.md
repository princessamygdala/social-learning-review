# Hardy et al. (2022), Study 1 of 2

**Overcoming individual limitations through distributed computation: Rational information accumulation in multigenerational populations**

Hardy, M. D., Krafft, P. M., Thompson, B., & Griffiths, T. L. (2022). Overcoming individual limitations through distributed computation: Rational information accumulation in multigenerational populations. *Topics in Cognitive Science*, *14*(3), 550--573. https://doi.org/10.1111/tops.12596

2022 · peer-reviewed journal · [DOI: 10.1111/tops.12596](https://doi.org/10.1111/tops.12596) · [code/repository](https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](hardy2022b.md)

Tags: preregistered, code available, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Transmission that preserves uncertainty, rather than deterministically imitating the most popular option, allows a population to pool evidence that no member could gather alone. Faithful copying is not the transmission rule that maximizes collective accuracy, which reframes noisy imitation as functional rather than as a limitation of individuals.

**Research question (LLM generated):** Whether a population can accumulate evidence across generations when each individual sees only a small sample and the choices of a single predecessor.

**Study focus (LLM generated):** Population-level rational information accumulation via Bayesian social sampling in multigenerational networks (gemstone categorization)

**Task description:** Participants classified gemstones across 8 binary categories based on stochastic lab test evidence and the classification decisions of a randomly sampled participant from the previous generation. Participants were organized into 10 generations of 20 in multigenerational networks, with each generation's decisions propagated forward.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (previous-generation participant's categorization decisions) + world (stochastic lab test evidence). Source: other + world. |
| Target (learns about) | World; true gemstone classification categories. |
| f, model | evolutionary or cultural transmission model |
| θ, parameters | none (θ_i1 = 0.6 and θ_i0 = 0.3 fixed by design) |
| θ, social parameter | Proportion of social sampling |
| Y, fit to | choice behavior (categorization decisions / popularity proportions) |

## Computational level

**Players:** Multi-agent (multigenerational network); 10 generations of 20 participants each; 3 independent networks (N=600 total across Study 1).

**Agent constellation:** Cascade (Authors describe this as a 'multigenerational network, ' but structurally each participant observes only the classification decision of one randomly sampled predecessor from the immediately prior generation, propagated forward in a fixed sequential order across 10 generations -- a chain/cascade of transmission rather than a graph with explicitly specified peer connections, so coded as Cascade.)

**Topic (LLM generated):** Groups, identity and social structure; Norms, conformity and collective influence; Advice, instruction and communicated information; Learning strategies, modalities and selection; Cultural transmission; Social transmission and cascades; Social cue integration; Individual versus social learning trade-off; Observational learning; Active versus passive learning

**Agent goal:**

- Inference: Inferring which of eight binary gemstone classifications are true, by combining four stochastic lab-test results with the final classification decisions of a sampled predecessor.
- Action / policy: Deciding whether and how often to draw an additional sample of a predecessor's classifications from the previous generation (resampling was unlimited and self-paced).

**Partner type:** human (One (or more, if the participant chose to resample) randomly drawn member of the immediately preceding generation of the same network; contact is one-way and anonymous.)

**Setting:** online

**Stimuli:** Cartoon gemstones, nonsense word labels (8 binary classifications), stochastic positive/negative lab test results.

**Keywords:** Bayesian inference, Cultural evolution, Collective intelligence, Distributed computation, Group rationality, Social learning

### Main results and effect sizes

- Main Results:
- Strong correlation between popularity of gem classification and total accumulated evidence (r(430) = 0.60)
- Strong correlation between popularity and most recent evidence (r(430) = 0.88)
- Total evidence significantly predictive of popularity controlling for most recent evidence (t(424) = 4.54)
- Probability matching social sampling model achieved lowest MSE (MSE = 0.0181), closely followed by Bayesian social sampling model (MSE = 0.0182)
- Both social sampling models outperformed all three asocial models and naive copying

**Effect sizes:**

- Main Results:
- Strong correlation between popularity of gem classification and total accumulated evidence (r(430) = 0.60)
- Strong correlation between popularity and most recent evidence (r(430) = 0.88)
- Total evidence significantly predictive of popularity controlling for most recent evidence (t(424) = 4.54)
- Probability matching social sampling model achieved lowest MSE (MSE = 0.0181), closely followed by Bayesian social sampling model (MSE = 0.0182)
- Both social sampling models outperformed all three asocial models and naive copying

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (previous-generation participant) [social] |
| Source content | action/policy (categorization decisions) [social] |
| Target type | world [non-social] |
| Target content | state (true gemstone classifications) [non-social] |

## Algorithmic level

**Winning model:** Social sampling (probability matching variant); p_it+1 = mixture of social sampling from previous generation and individual probability matching on lab evidence; no free parameters.

**Family:** evolutionary or cultural transmission model

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (distributed inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\theta_{i1}$: probability of positive evidence given true classification (set to 0.6, not fitted)
- $\theta_{i0}$: probability of positive evidence given false classification (set to 0.3, not fitted)
- Proportion of social decision-makers: estimated as 0.19 (proportion of trials where participants resampled; not fitted but empirically estimated)
- No free parameters were fitted; all models are parameter-free.

**Social term (LLM generated):**

```text
'In the probability matching social sampling model, individuals accept candidate hypotheses with probability equal to the fraction of most recent positive evidence' (Experiment 1, Results, 'Comparing models of individual behavior'; formal definition is in the Supplementary Electronic Material, which is not in the papers folder)
```

**Social parameter(s):** Proportion of social sampling (estimated at ~19% of trials where participants chose to resample from the previous generation). This is not a fitted parameter but an empirically estimated mixture weight.

**Social parameter, fitted value:** Proportion of social sampling

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Non-social probability matching | probability matching | 0 | MSE |
| Non-social Bayesian probability matching | Bayesian belief updating | 0 | MSE |
| Non-social utility maximizing | utility/value function | 0 | MSE |
| Naive copying | social copying | 0 | MSE |
| Social sampling (probability matching) | Bayesian belief updating (social sampling) | 0 | MSE |
| Social sampling (Bayesian) | Bayesian belief updating (social sampling) | 0 | MSE |

**Comparison metric:** Mean Squared Error (MSE) comparing predicted vs. observed popularity at each generation.

**Fitting method:** simulate-and-compare (model predictions compared to observed popularity; no parameter fitting)

**Fitted data:** choice behavior (categorization decisions / popularity proportions)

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
| 9. Analyze the winning model | Partial |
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

**Sample size:** N=600 (3 networks x 10 generations x 20 participants); Amazon Mechanical Turk; US-based; approval rating >= 95.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (preregistration at https://osf.io/7qx8e/)

**Role of modeling:** characterization (Social-sampling model fit and the popularity-total-evidence correlation varied with condition, with stronger information accumulation under larger generations and stronger evidence.)

**Code / repository:** [https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation](https://github.com/pkrafft/Overcoming-individual-limitations-through-distributed-computation)

**Limitations (from the paper):**

- We tested our model on a simple binary-choice decision-making task where the transmission structure was explicitly designed to match our model assumptions"
- "These simplifications limit our ability to draw general conclusions about information accumulation in natural populations"
- "While enforcing uniform sampling of the previous generation gave us tight control over the transmission dynamics, people's sampling, and exploration strategies may depend on the task and are likely considerably more complex in naturalistic domains and networks"
- "People may not always transmit their true beliefs -- instead, they may give noisy, incomplete, or misleading accounts of their opinions and decisions to others.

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

- winning_model (MEDIUM): The probability matching social sampling model technically had the lowest MSE (0.0181 vs. 0.0182 for Bayesian), but the difference is negligible. Authors discuss both interchangeably.
- model_params (MEDIUM): No free parameters fitted; $\theta$ values were set by experimental design, not estimated from data.
- eligibility_flag (MEDIUM): Social context is the transmission structure, not the learning target. Learning content is non-social (gem categories).
- social_param (MEDIUM): The 19% social sampling proportion is empirically estimated, not a fitted model parameter.
- Supplement ("SEM") referenced for mathematical proofs but not accessible as a separate file.

## Task figure

![Task figure](../task_figures/a684568d126a9a533.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a684568d126a9a533_s1` · [Open this study on the review website](../index.html#paper/hardy2022a)
