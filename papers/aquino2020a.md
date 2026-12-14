# Aquino et al. (2020)

**Value-related neuronal responses in the human amygdala during observational learning**

Aquino, T. G., Minxha, J., Dunne, S., Ross, I. B., Mamelak, A. N., Rutishauser, U., & O'Doherty, J. P. (2020). Value-related neuronal responses in the human amygdala during observational learning. *The Journal of Neuroscience*, *40*(24), 4761–4772. https://doi.org/10.1523/JNEUROSCI.2897-19.2020

2020 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.2897-19.2020](https://doi.org/10.1523/JNEUROSCI.2897-19.2020)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Values learned by observation are represented in the amygdala much as directly experienced values are, but by largely separate groups of neurons: the code learned in one condition did not transfer to the other. Observational and experiential value appear to be maintained in parallel at this level rather than converging on a single representation, even though choices were about equally accurate in the two cases.

**Research question (LLM generated):** Whether neurons in the human amygdala encode reinforcement learning variables when value is acquired by watching another person rather than through direct experience.

**Study focus (LLM generated):** Observational learning — investigating whether human amygdala neurons encode reinforcement learning variables (expected values, outcomes, prediction errors) during learning through observation of another agent's experiences.

**Task description:** Neurosurgical patients performed a multi-armed bandit task with 288 trials across interleaved experiential and observational blocks; in observational blocks, participants watched a pre-recorded video of another person experiencing outcomes from bandits (whose rewards were not added to the participant's total), then made binary choices between bandits to test learned values.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (observed agent); reward outcomes experienced by observed agent on bandits |
| Target (learns about) | World; expected value of stimuli (bandits) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (single learning rate for experiential and observational trials), β (inverse temperature) |
| Y, fit to | choice behavior (binary choices in free-choice trials) |

## Computational level

**Players:** Single agent (neurosurgical patient), single observed target (pre-recorded video of another person)

**Agent constellation:** Dyadic-observation (Neurosurgical patients passively watch a pre-recorded video of one other person experiencing bandit outcomes (rewards not credited to the patient), with no live exchange back to that observed person, before making their own binary choices -- canonical passive single-demonstrator observational learning.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning

**Agent goal:**

- Prediction: Learning the expected value of each colored bandit from reward prediction errors, whether the outcome was self-experienced or observed, including inferred contingency reversals at the session midpoint.
- Evaluation: Representing expected values for self and for the other agent's bandits (separate learning rates in the winning split model) and tracking received outcome values.
- Action / policy: Choosing between the two bandits of the current block on 24 binary choice trials per block, with no outcome feedback, to test what had been learned.

**Partner type:** human (A pre-recorded video of the back of the head of one real person (always the same individual) watching a bandit play out; the observed player's points were explicitly not added to the patient's total.)

**Setting:** lab

**Stimuli:** Colored one-armed bandits (slot machines), point outcomes drawn from normal distributions (truncated at -50 and 150), pre-recorded video of another player's head watching bandit outcomes

**Keywords:** decision making, human electrophysiology, intracranial recordings, observational learning, reinforcement learning, social cognition

### Main results and effect sizes

- Counterfactual RL model with single learning rate best explained behavior (protected exceedance probability = 99.9% over split-LR counterfactual model)
- No significant difference between experiential and observational choice accuracy (p = 0.66, two-sample t-test; overall proportion correct = 0.776 +/- 0.038)
- 9.4% of amygdala neurons sensitive to experiential EV (p < 0.006, permutation test)
- 8.9% of amygdala neurons sensitive to observational EV (p < 0.002, permutation test)
- 10.8% of amygdala neurons sensitive to experiential outcomes (p < 0.002, permutation test)
- Trial type (experiential vs. observational) decoded from amygdala population at 86.1% accuracy (p < 0.002)
- Experiential EV decoded at 36.4% (p < 0.002); observational EV decoding not significant (p < 0.08)
- Experiential outcome decoded at 39.3% (p < 0.002); observational outcome decoded at 33.1% (p < 0.026)
- Cross-condition generalization decoding failed in both directions, and Pearson correlations between experiential and observational sensitivities were non-significant (EV: r = 0.10, p = 0.14; outcome: r = 0.02, p = 0.77), suggesting distinct neuronal populations for observational vs. experiential value coding

**Effect sizes:**

- Experiential EV unit proportion: 9.4% (19/202 neurons)
- Observational EV unit proportion: 8.9% (18/202 neurons)
- Experiential outcome unit proportion: 10.8% (22/202 neurons)
- Observational outcome unit proportion: 4.9% (10/202 neurons)
- Trial type decoding accuracy: 86.1%
- Experiential EV decoding accuracy: 36.4%
- Observational outcome decoding accuracy: 33.1%
- EV cross-condition sensitivity correlation: r = 0.10
- Outcome cross-condition sensitivity correlation: r = 0.02

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent in pre-recorded video) [social] |
| Source content | outcome (reward points received by observed agent) [non-social] |
| Target type | world (stimulus/bandit reward value) [non-social] |
| Target content | stimulus (expected value of bandits/stimuli) [non-social] |

## Algorithmic level

**Winning model:** RL counterfactual (single $\alpha$, 1 $\beta$): both played and unplayed bandits updated on each trial in opposite directions. $V_{chosen}^{t+1} = V_{chosen}^t + \alpha \delta_t$; $V_{unchosen}^{t+1} = V_{unchosen}^t - \alpha \delta_t$; $\delta_t = R_t - V_i^t$

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (counterfactual)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha$ (learning rate, single for experiential and observational): mean = 0.31 +/- 0.06, constrained (0, 1)
- $\beta$ (softmax inverse temperature): mean = 0.17 +/- 0.35, constrained (0, 10)

**Update rule (LLM generated):**

$$
V_{chosen}^(t+1) = V_{chosen}^t + \alpha \delta _t
$$

**Social parameter(s):** None — the winning model uses a single learning rate for both experiential and observational trials; no separate social parameter. The model comparison explicitly showed the single-LR counterfactual model outperformed the split-LR version (99.9% protected exceedance probability), suggesting no distinct social learning rate is needed.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL (no split) | Rescorla-Wagner | 2 | Protected exceedance probability (HBI) |
| RL (split) | Rescorla-Wagner | 3 | Protected exceedance probability (HBI) |
| RL (counterfactual) | Rescorla-Wagner (counterfactual) | 2 | Protected exceedance probability (HBI) |
| HMM | Hidden Markov Model | 3 | Protected exceedance probability (HBI) |

**Comparison metric:** Protected exceedance probability via Hierarchical Bayesian Inference (HBI; Piray et al., 2019), which simultaneously performs hierarchical model fitting and model comparison, accounting for the possibility that none of the compared models is supported by the data.

**Fitting method:** individual-level-fit (hierarchical Bayesian inference framework providing individualized model parameters for each subject)

**Fitted data:** choice behavior (binary choices in free-choice trials)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (single-neuron electrophysiology, not fMRI)

**Analysis type:** N/A (single-neuron electrophysiology, not neuroimaging)

**Contrasts:**

- Single-neuron encoding: Kruskal-Wallis test of spike counts binned in time windows vs. quantiles of EV, outcome, RPE, and trial type
- Population decoding: Maximum Pearson correlation classifier on pseudopopulation of 202 amygdala neurons, decoding EV (pre-outcome), outcome (post-outcome), RPE (post-outcome), and trial type (whole trial)
- Cross-condition generalization: Train decoder on experiential, test on observational (and vice versa) for EV and outcome

**Key regions:** AI, amygdala

### Peak coordinates (MNI)

unavailable — single-neuron recordings from amygdala via implanted depth electrodes; electrode locations registered to CIT168 template brain in MNI152 coordinates, but no peak MNI coordinates reported for specific effects. Subnuclei breakdown: 117 units in basolateral (BL), 39 in corticomedial (CM), 46 in remaining nuclei.

## Study methodology, limitations and future directions

**Study design:** experiment (within-task trial type: experiential vs observational learning blocks (multi-armed bandit) with contingency reversals)

**Field of study:** Neuroscience

**Method:** Single-neuron electrophysiology (intracranial recordings from amygdala via hybrid depth electrodes)

**Population:** clinical

**Sample size:** N = 12 patients (4 female), neurosurgical epilepsy patients with depth electrodes; 4 patients performed 2 sessions, others 1 session; 14 analyzed sessions (1 pilot excluded, 1 discarded for technical error); 202 single units isolated from amygdala (135 right, 67 left)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (EV and RPE from the winning counterfactual RL model were used as regressors for amygdala single-neuron encoding/decoding, compared across experiential vs observational trials.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Our design does not control for the social versus non-social learning component of OL"
- "One important caveat is that proportions of sensitive amygdala neurons for value related variables have been lower in the present study than in the monkey literature"
- "Unlike in animal studies, our participants performed the task for ~1 h with no training, whereas training in animals is typically weeks to even months"
- "Our recording electrodes were chronically implanted and could not be moved to search for responsive neurons"
- blocked design could partially explain trial type discrimination
- the study did not assess whether OL signals are specific to observing a human agent

**Future directions (from the paper):**

- An important direction for future studies would be to compare and contrast neuronal effects in the amygdala during OL when the agent is human or a computer, since our design does not control for the social versus non-social learning component.
- An issue that requires further investigation is whether neurons encode experiential and observational expected value signals independently of the identity of the presented stimulus.
- This does not preclude the existence of a distinct population of amygdala neurons, not found by this study, which encodes both experiential and observational values, as reported elsewhere.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak: LOW — electrodes registered to MNI152 via CIT168 template, but no specific MNI coordinates reported for effects; only subnuclei breakdown provided
- social_param: MEDIUM — no social parameter in winning model; this is a substantive finding (single LR outperforms split LR) rather than missing data
- ecological_validity: MEDIUM — inferred from task design description
- $\beta$ parameter mean (0.17 +/- 0.35): MEDIUM — the large SE relative to mean suggests high variability; the low value suggests near-random choice behavior in some participants

## Task figure

![Task figure](../task_figures/ad1a881a7ce1349fe.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ad1a881a7ce1349fe_s1` · [Open this study on the review website](../index.html#paper/aquino2020a)
