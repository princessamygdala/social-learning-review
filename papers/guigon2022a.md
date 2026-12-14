# Guigon (2022)

**Neurocognitive mechanisms underlying transmission of uncertain information in humans**

Guigon, V. (2022). *Neurocognitive mechanisms underlying transmission of uncertain information in humans* [Doctoral dissertation, Université Claude Bernard Lyon 1]. HAL theses. https://theses.hal.science/tel-04817845v1

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Senders combined their own confidence that an item was true with a learned estimate of what recipients generally want and with cues about the recipient's affiliation, and a cue about the recipient shifted weight away from the content itself. These two streams were represented separately, with truth-related belief in ventromedial prefrontal and striatal regions and recipient-related belief in temporoparietal junction, and were brought together in lateral frontopolar cortex, which suggests that deciding what to pass on involves an explicit integration of what one knows with a model of the audience.

**Research question (LLM generated):** How people decide whether someone else wants to receive corrective information, and how beliefs about the content and beliefs about the recipient are combined.

**Study focus (LLM generated):** Learning and inferring others' preferences for information: senders update beliefs trial-by-trial about a pool of receivers' willingness to receive extra (debunking) information about true/fake news, integrating own truthfulness confidence, learned receiver-pool base rates and social distance

**Task description:** Participants (senders) in the fMRI scanner viewed true or false news items and rated their truthfulness confidence, then decided whether to send extra information to a receiver drawn from a pool of 20 receivers from a prior behavioral experiment. Senders were rewarded for matching the receiver's previously recorded choice to accept or refuse extra information. In the Control condition, no information about receivers was provided; in the Cue condition, participants were shown the social distance between the receiver and a political organization congruent with the news topic.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (receiver); receiver's binary choice (accept/refuse extra information) revealed via feedback |
| Target (learns about) | Other (receiver); receiver's preference for information, inferred via beliefs about information truthfulness and receiver's social distance to relevant organizations |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | a_truth, b_truth (theta_truth hyperparameters), η (discount rate on theta_learning), a, b, c (theta_distance hyperparameters, Cue condition only), a_bias, b_bias (theta_bias), plus weights on theta_truth, theta_learning and theta_distance |
| θ, social parameter | Alpha and Beta hyperparameters for theta_distance |
| Y, fit to | choice behavior (binary send/not-send decisions) |

## Computational level

**Players:** Single agent (participant as sender), multi-target (20 receivers from prior experiment; drawn one per trial)

**Agent constellation:** Dyadic-interactive [medium confidence] (This corresponds to Chapter II of a 3-chapter dissertation (the only study listed in the manifest). Participant (sender) decides on each trial whether to send information to a receiver randomly drawn from a pool of 20 (non-live, pre-recorded from a prior experiment), and the model explicitly involves inferring a simulated population-level preference across receivers -- fits Group (multi-partner exposure without an explicit network/graph structure) rather than Dyadic-observation, since the target varies across a population rather than being one fixed partner.)

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Social exchange; Preference learning; Belief and knowledge inference; Source credibility and expertise; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Predicting whether the particular receiver drawn on this trial chose to accept or refuse extra information about the news item.
- Inference: Inferring the receiver's preference for information from the cue about her social distance to a topic-congruent organization, plus inferring the base rate of preference for information across the 20-receiver population.
- Evaluation: Evaluating one's own confidence in the truthfulness of each news headline before deciding whether to send debunking information.
- Action / policy: Selecting whether to send or withhold the extra information so as to match the receiver's choice and secure the joint reward.

**Partner type:** human (Receivers were 20 real participants from a preceding behavioral experiment whose recorded accept/refuse choices served as feedback; one receiver drawn per trial.)

**Setting:** lab

**Stimuli:** Brief news items (true and false, 140 characters max), covering ecology, social justice, and democracy topics; social distance cues (0-100 scale) to political organizations

### Main results and effect sizes

- Winning Bayesian model outperformed all alternatives (PEP = .99)
- Average classification accuracy: .64 (Control), .71 (Cue condition)
- Send probability decreased by 22.7% per SD increase in confidence (OR = .723, 95% CI [.634, .824])
- Send probability decreased by 44.2% per SD increase in social distance cue (OR = .558, 95% CI [.485, .641])
- When judging news as fake with low confidence, participants were more likely to send extra info (OR = 3.27 for fake vs. OR = 1.78 for true)
- In Cue condition, weight on distance parameter increased ~3-fold (from 5.49 to 16.95), while truthfulness weight decreased (from 4.63 to 2.77)
- Female subjects had higher send probability than males (OR = 1.55, 95% CI [1.18, 2.03])
- Beliefs about truthfulness probability correlated with increased BOLD in vmPFC, striatum, dlPFC
- Beliefs about receiver's social distance correlated with increased BOLD in bilateral TPJ
- Integration of self-oriented and other-oriented beliefs associated with right frontopolar cortex (rFPC)

**Effect sizes:**

- Confidence on send probability: OR = .723, 95% CI [.634, .824]
- Social distance on send probability: OR = .558, 95% CI [.485, .641]
- Mode of theta_truth on send (Control): OR = 3.22, 95% CI [2.37, 4.38]
- Mode of theta_distance on send (Control): OR = 6.53, 95% CI [4.27, 10]
- Mode of theta_distance on send (Cue): OR = 4.29, 95% CI [1.66, 11.08]
- WTP to receive vs. not receive: Cohen's d = 0.39
- Learning rate decrease Control vs. Cue: eta = .72 vs .67, p = .016

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (receiver from prior experiment) [social] |
| Source content | action/policy (receiver's choice to accept or refuse extra information) [social] |
| Target type | other (receiver) [social] |
| Target content | state (mental state; preferences for information) [social] |

## Algorithmic level

**Winning model:** Bayesian belief updating with 4 Beta distributions: theta_truth (truthfulness estimation), theta_learning (population action history tracking), theta_distance (social distance cue), theta_bias (prior bias); each weighted by contribution to final probability; discount rate eta on learning

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / social inference

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Alpha and Beta hyperparameters for theta_truth (truthfulness prior): quadratic function of confidence; a_t, b_t [S -- encodes belief about receiver's preference given truthfulness]
- Alpha and Beta hyperparameters for theta_learning (population tracking): dynamically updated with receiver action history; discount rate eta (sigmoid-constrained in [0,1])
- Alpha and Beta hyperparameters for theta_distance [S]: linear function of cue value (social distance); a, b, c parameters
- Alpha and Beta hyperparameters for theta_bias [S]: constant terms representing prior belief about receiver's reception probability
- Fitted values: Control condition means: theta_truth = .48, theta_learning = .50, theta_distance = .43; weights: theta_truth = 4.63, theta_learning = 1.86, theta_distance = 5.49; eta = .72
- Cue condition means: theta_learning = .52, theta_distance = .32; weights: theta_truth = 2.77, theta_learning = 1.48, theta_distance = 16.95; eta = .67

**Update rule (LLM generated):**

```text
Chapter II, section II.7.4 'Bayesian models', Equations 9 (thesis p. 89): θ_learning ~ Beta(α_2, β_2); α_{2, t} = η ∗ α_{2, t−1} + action_receiver; β_{2, t} = η ∗ β_{2, t−1} + (1 − action_receiver); η = 1/(1 + e^{−x}) ['In the case the receiver chose at the previous round to receive, α is increased by 1. In the alternate, β is increased by 1. A discount rate η is added as a sigmoid so it is constrained in the interval [0,1]']; Equations 7: θ ~ Beta(α, β), P(x | α, β) ∝ x^{α−1}(1 − x)^{β−1}
```

**Social term (LLM generated):**

```text
Equations 10 (thesis p. 89-90), the social-distance cue: θ_distance ~ Beta(α_3, β_3); α_{3, t} = a(1 − cue) + b; β_{3, t} = a·cue + c ['The Cue beta distribution expresses the probability of the Receiver choosing an action a given their distance to the organization']; Equations 11: θ_bias ~ Beta(α_4, β_4), α_{4, t} = a, β_{4, t} = b (prior belief about receivers' reception probability); Equations 8: θ_truth ~ Beta(α_truth, β_truth) with α_truth = a(1 − p_truth²) + b(1 − p_truth), β_truth = a p_truth² + b p_truth; the four beta distributions are combined by weights ((α + β)/2 per distribution, section 'Model analysis') into the probability that the receiver accepts the information
```

**Social parameter(s):** theta_distance [S] -- belief about receiver's preference for information based on receiver's social distance to organizations congruent with news content; theta_bias [S] -- prior belief about receiver's general reception probability

**Social parameter, fitted value:** Alpha and Beta hyperparameters for theta_distance

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random Biased (RB) | Heuristic | 2 | Free energy (BMS) |
| Win-Stay/Lose-Switch (WSLS) | Heuristic | 1 | Free energy (BMS) |
| RL Utility (U_RL) | Rescorla-Wagner | 2 | Free energy (BMS) |
| Truthfulness Utility (U_truth) | Utility | 3 | Free energy (BMS) |
| RL + Truthfulness Utility (U_RL_truth) | Utility + RL | 4 | Free energy (BMS) |
| Full Utility (U_full) | Utility + RL | 6 | Free energy (BMS) |
| Bayesian no-RL (Bayes_noRL) | Bayesian | not specified | Free energy (BMS) |
| Bayesian full (Bayes) | Bayesian | not specified | Free energy (BMS) |

**Comparison metric:** Bayesian Model Selection (BMS) with Free Energy via VBA toolbox; Protected Exceedance Probability (PEP = .99)

**Fitting method:** individual-level-fit (VBA toolbox, variational Bayesian analysis, random effects)

**Fitted data:** choice behavior (binary send/not-send decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from Bayesian model: mode and variance of Beta distributions as parametric modulators)

**Analysis type:** whole-brain

**Contrasts:**

- Increasing confidence modulating send > not-send decisions (Control): vmPFC, striatum, midbrain, dlPFC
- Increasing social distance modulating send > not-send decisions (Cue): DMPFC, STS
- Decreasing mode of theta_truth during not-send decisions (Control): striatum, vmPFC, dlPFC
- Decreasing mode of theta_distance during not-send decisions (Cue): bilateral TPJ
- Mode of theta (integrated) at sending decision (both conditions): right frontopolar cortex

**Key regions:** striatum, vmPFC, mPFC, dmPFC, dlPFC, TPJ, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, striatum, dmPFC, vmPFC, STS, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Midbrain | 6 | 27 | -6 |
| Striatum (L/R) | -12 | 15 | -3 |
| DLPFC (L) | -42 | 42 | 15 |
| DLPFC (R) | 39 | 36 | 12 |
| VMPFC | -9 | 39 | 0 |
| DMPFC | -15 | 48 | 36 |
| STS (L) | -51 | -9 | -6 |
| STS (L) | -42 | 33 | -12 |
| STS (L) | -51 | -42 | -6 |
| STS (L) | -39 | -57 | 18 |
| STS (R) | 54 | 3 | -15 |
| STS (R) | 63 | -15 | -12 |
| Striatum (L) | -9 | 15 | -6 |
| VMPFC | -3 | 30 | -9 |
| DLPFC (R) | 39 | 36 | 12 |
| TPJ (L) | -39 | -69 | 18 |
| TPJ (R) | 45 | -63 | 15 |
| VLPFC/rFPC (R) | 24 | 51 | 0 |

## Study methodology, limitations and future directions

**Study design:** experiment (within-subject fMRI tasks manipulating news truthfulness/uncertainty and receivers' information preferences (modified coordination game))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–35)

**Sample size:** N=32 (from original 35; 3 excluded; F=16; mean age 24.64 ± 4.02, range 18-35). Receivers: pool of 20 from prior behavioral study.

**Publication type:** thesis

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived inference signals (e.g., inferred receiver preferences, information value) varied with the manipulated conditions and were entered as parametric regressors in model-based fMRI to identify neural correlates (LFPC), rather than being experimentally set.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The models of preference inference that we have tested do not represent the full range of existing models in theory of mind that offer alternative solutions to the inference problem" (from General Conclusion)
- fixed block order (Control then Cue) is acknowledged implicitly
- participants may not have estimated similarity between receivers and themselves but used social distance directly

**Future directions (from the paper):**

- Introducing ego-relevant news in our task would be an interesting extension to measure to what extent the role of confidence in the demand for additional information would be weighted differently, as a result of possible motivated reasoning.
- The role of the cognitive thinking style and in particular, the attitudes toward cognitive effort, should be investigated together with the degree of information content precision.
- The models of preference inference that we have tested do not represent the full range of existing models in theory of mind that offer alternative solutions to the inference problem.
- The incentive structure can be modified to study dishonest misinformation behavior
- the nature of the incentives can also be modified to apply our models to information whose utility may be instrumental to the receivers.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `winning_model` n_params: MEDIUM -- exact number of free parameters for Bayesian full model not explicitly stated; hyperparameters across 4 Beta distributions + discount rate, but total count unclear
- `eligibility_flag`: MEDIUM -- borderline on temporal learning criterion given theta_learning's minimal contribution
- Some fMRI coordinates: MEDIUM -- several clusters do not survive FWE cluster correction

---

Study ID `a595d96a627a0d6c7_s1` · [Open this study on the review website](../index.html#paper/guigon2022a)
