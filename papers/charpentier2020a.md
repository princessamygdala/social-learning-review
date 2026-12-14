# Charpentier et al. (2020), Study 1 of 2

**A neuro-computational account of arbitration between choice imitation and goal emulation during human observational learning**

Charpentier, C. J., Iigaya, K., & O'Doherty, J. P. (2020). A neuro-computational account of arbitration between choice imitation and goal emulation during human observational learning. *Neuron*, *106*(4), 687–699.

2020 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2020.02.028](https://doi.org/10.1016/j.neuron.2020.02.028) · [code/repository](https://github.com/JoramSoch/MACS)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](charpentier2020b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Observational learning draws on two distinct strategies whose relative use is arbitrated by how reliable the inferential strategy currently is, with environmental volatility and uncertainty shifting the balance. Temporoparietal and lateral prefrontal regions tracked that reliability, indicating arbitration is implemented much as it is for other competing learning systems.

**Research question (LLM generated):** How people decide whether to copy an observed agent's action or to infer the goal behind it.

**Study focus (LLM generated):** Arbitration between choice imitation and goal emulation during observational learning: the initial fMRI sample from which the model, ROIs and analysis pipeline were derived

**Task description:** During fMRI participants tried to win a valuable token by choosing between slot machines that delivered one of three colored tokens with different probabilities; only one token was valuable at a time and it switched repeatedly. On two-thirds of trials they watched a fully informed agent choose a machine and obtain a token; on the remaining trials they chose between two machines themselves for real money. Blocks crossed volatility of the valuable token with uncertainty in the token-color distribution.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | β_em, β_im, δ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single social source (demonstrator — pre-recorded, described as performing optimally with full information)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Observational learning; Imitation; Emulation; Strategy arbitration and selection; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which slot machine the demonstrator will select next, tracked by the imitation system's action values and action prediction errors.
- Inference: Inferring which of the three tokens (red, green, blue) is currently valuable, i.e. the demonstrator's current goal, from the demonstrator's observed choices and the visible token probability distributions.
- Evaluation: Computing the expected value of each available slot machine by combining inferred token values with the machine's color proportions (emulation), and the imitation action values, then the chosen action value.
- Action / policy: Selecting the left or right available slot machine on play trials, and selecting which strategy (imitation vs emulation) controls that choice via the arbitration weight omega.

**Partner type:** artificial (The observed 'other agent' was presented via pre-recorded video and its choices were experimenter-determined (fully informed, performing 100% optimally); participants were told the agent had full information but the paper never states that a real person generated the choice sequence.)

**Setting:** lab

**Stimuli:** Slot machines with colored token probability distributions (green, red, blue); video of demonstrator's choices; token outcomes

### Main results and effect sizes

- Main Results:
- Both strategies predicted choice: imitation beta = 0.865 +/- 0.80 (t(29) = 5.94); emulation beta = 1.174 +/- 1.00 (t(29) = 6.42)
- Arbitration weight higher on volatile/low-uncertainty than stable/high-uncertainty trials (0.604 vs 0.474; t(29) = 15.22); volatility F(1,29) = 61.2; uncertainty F(1,29) = 267.3
- Pre-registered arbitration model won (out-of-sample accuracy 76.5%, group iBIC 2296); exploratory 1-step imitation model best overall (iBIC 2236)
- Reliability-difference signal in dmPFC (t(29) = 2.37), left TPJ (t(29) = 2.10), right TPJ (t(29) = 2.56), right vlPFC (t(29) = 2.86)
- Chosen-machine expected value positive in mOFC (t(29) = 2.16) and negative in preSMA (t(29) = -2.74)
- Emulation update (KL divergence) in dmPFC (t(29) = 2.84), preSMA (t(29) = 3.62), dorsal striatum (t(29) = 1.99)
- Imitation reliability in mOFC (t(29) = 3.67)

**Effect sizes:**

- Both strategies predicted choice: imitation beta = 0.865 +/- 0.80 (t(29) = 5.94); emulation beta = 1.174 +/- 1.00 (t(29) = 6.42)
- Arbitration weight higher on volatile/low-uncertainty than stable/high-uncertainty trials (0.604 vs 0.474; t(29) = 15.22); volatility F(1,29) = 61.2; uncertainty F(1,29) = 267.3
- Pre-registered arbitration model won (out-of-sample accuracy 76.5%, group iBIC 2296); exploratory 1-step imitation model best overall (iBIC 2236)
- Reliability-difference signal in dmPFC (t(29) = 2.37), left TPJ (t(29) = 2.10), right TPJ (t(29) = 2.56), right vlPFC (t(29) = 2.86)
- Chosen-machine expected value positive in mOFC (t(29) = 2.16) and negative in preSMA (t(29) = -2.74)
- Emulation update (KL divergence) in dmPFC (t(29) = 2.84), preSMA (t(29) = 3.62), dorsal striatum (t(29) = 1.99)
- Imitation reliability in mOFC (t(29) = 3.67)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (choices) + outcomes (token obtained) [social] |
| Target type | world (stimulus reward values) [non-social] |
| Target content | action/policy (which slot machine to choose) + outcome (which token is valuable) [non-social] |

## Algorithmic level

**Winning model:** Model 10 — Arbitration between approximate Bayesian emulation and 1-step imitation. Parameters: β_EM, β_IM, δ. 3 free parameters. Arbitration driven solely by emulation reliability (R^EM).

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Observational learning; arbitration between imitation and emulation strategies

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Update rule (LLM generated):**

```text
Emulation (approximate Bayesian): V_g(t) = V_g^prior(t) × P_{PA|g}(t) (Equation 1), 'where P_{PA|g}(t) is the probability of observing the partner's action given that green is the valuable token on trial t'; V_g^prior(t) = λ × V_g(t−1) + (1 − λ) × (V_r(t−1) + V_b(t−1))/2 (Equation 2, λ = 0.99); AV_i^EM(t) = p_g × V_g(t) + p_r × V_r(t) + p_b × V_b(t) (Equation 3). Imitation (Model 10, 1-step): P_left^IM(t) = 1/(1 + e^{−β_IM (AV_{L>R}(t))}), AV_{L>R}(t) = 1 if left action was last chosen by partner, −1 if right, 0 if none. Arbitration: P_left(t) = ω(t)·P_left^EM(t) + (1 − ω(t))·P_left^IM(t) (Equation 15), with ω 'calculated as a soft-max function of the emulation reliability, with the addition of a bias parameter δ' (Model 10, Exploratory Arbitration Model) [STAR Methods, 'Computational models of behavior', Neuron 106, e2-e4]
```

**Social term (LLM generated):**

```text
The partner's action is the only input: V_g(t) = V_g^prior(t) × P_{PA|g}(t) (Equation 1, likelihood of the partner's action given each goal) and AV_{L>R}(t) = ±1 according to the partner's last choice (Model 10 imitation); emulation reliability R^EM(t) = 1 − (entropy(t) − min(entropy))/(max(entropy) − min(entropy)) (Equation 11) drives arbitration [STAR Methods e3-e4]
```

**Comparison metric:** Out-of-sample predictive accuracy (5-fold cross-validation) + group-level integrated Bayesian information criteria (iBIC) via hierarchical Bayesian random effects (EM with Laplace approximation)

**Fitting method:** Individual-level fit (MLE via fminunc) + hierarchical Bayesian group-level

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) + Bayesian model selection between GLMs

**Analysis type:** Both (pre-registered ROI + whole-brain with cluster-level FWE correction)

**Contrasts:**

- Emulation reliability (arbitration signal): bilateral TPJ, right vlPFC, ACC, bilateral insula (conjunction)
- Emulation update (token KL divergence at feedback): dmPFC, pre-SMA, dorsal striatum, bilateral anterior insula, bilateral IFG
- Imitation update (action change at feedback): pre-SMA, bilateral IPL, left dlPFC
- Chosen value at play: mOFC (+), pre-SMA (−)
- Reliability difference (EM − IM): dmPFC, left TPJ, ACC, right anterior insula, right IFG

**Key regions:** dStr, striatum, mPFC, dmPFC, OFC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, insula, vmPFC, dlPFC, TPJ, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left TPJ/pSTS | −54 | −53 | 22 |
| Right TPJ/pSTS | 58 | −58 | 20 |
| R anterior insula | 43 | 17 | −12 |
| mOFC/vmPFC/ACC | 3 | 37 | −7 |
| R inferior parietal/angular gyrus | 48 | −46 | 58 |
| R dlPFC | 30 | 24 | 41 |
| R TPJ | 48 | −49 | 36 |
| pre-SMA/dmPFC | −5 | 24 | 53 |
| L dlPFC | −43 | 19 | 41 |
| precuneus | 3 | −61 | 18 |
| L thalamus | −15 | −29 | 11 |
| L TPJ | −48 | −59 | 36 |
| Bilateral IPL/angular/TPJ/precuneus | 38 | −49 | 46 |
| R dlPFC/IFG/OFC/vlPFC | 28 | 9 | 61 |
| L dlPFC/IFG/OFC/vlPFC | −20 | −4 | 63 |
| dmPFC/pre-SMA/dACC | −8 | 29 | 41 |
| L anterior insula | −33 | 14 | −10 |
| R IFG/precentral | 35 | 9 | 33 |
| R anterior insula | 40 | 19 | −2 |
| pre-SMA/dACC | −8 | 19 | 46 |
| L IFG/precentral | −48 | 7 | 26 |
| R supramarginal/IPL | 53 | −39 | 46 |
| R anterior insula | 40 | 17 | −12 |
| R IFG | 45 | 4 | 21 |
| ACC/dmPFC | 13 | 44 | 26 |
| R angular gyrus | 40 | −74 | 48 |
| ACC | 0 | 39 | 3 |
| R vlPFC/insula | 53 | 32 | 1 |
| L pSTS/TPJ | −58 | −54 | 13 |
| dACC | 5 | 17 | 31 |
| L anterior insula | −35 | 17 | −7 |
| R anterior insula | 35 | 19 | −10 |
| R IFG | 43 | 9 | 26 |
| L IFG | −40 | 7 | 28 |
| R caudate/thalamus | 8 | −1 | 8 |
| SMA/pre-SMA | 5 | 22 | 48 |
| R TPJ/pSTS | 55 | −44 | 23 |
| SMA/pre-SMA | −5 | 4 | 66 |
| L IPL | −38 | −54 | 41 |
| R IPL | 50 | −39 | 48 |
| L dlPFC | −45 | 32 | 31 |
| L anterior insula | −35 | 22 | −10 |

## Study methodology, limitations and future directions

**Study design:** experiment (2x2 within-task manipulation of environmental volatility (switch frequency of valuable token) and outcome uncertainty (token color distribution) in an observational-learning task)

**Field of study:** Neuroscience

**Method:** fMRI (two independent studies; Study 2 was a pre-registered replication of Study 1)

**Population:** healthy adults (M=31.67)

**Sample size:** N = 30 healthy participants (12 female, 18 male; M_age 31.67 +/- 4.94), scanned November 2017 to January 2018. No exclusions reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial** — Study 2 was a pre-registered replication of Study 1. The computational models, model-fitting procedures, fMRI pipeline, and fMRI statistical models were pre-registered before Study 2 data collection (https://osf.io/37xyq). Study 1 was not pre-registered. The winning exploratory Model 10 was not pre-registered.

**Role of modeling:** target (The arbitration weight (probability of emulating over imitating) was designed to shift with the manipulation and did: higher in volatile/low-uncertainty than stable/high-uncertainty trials, with main effects of both volatility and uncertainty.)

**Code / repository:** [https://github.com/JoramSoch/MACS](https://github.com/JoramSoch/MACS)

**Limitations (from the paper):**

- Future optimizations of the task design could make the two strategies more distinguishable by increasing the proportion of trials in which behavior is consistent with one strategy but not the other
- The imitation framework is applied to decision-making and does not address the operationalization of imitation in which specific motor actions are reproduced
- Emulation in this task involves inferring which of three possible goals is pursued — other implementations focus on different types of social inference (inverse RL, trust learning, recursive belief inference)
- Open questions remain about how specific implementations of imitation or emulation differ mechanistically, how adaptable the arbitration framework is, and whether it can be generalized to complex real-world learning situations
- Functional connectivity analyses needed to understand how arbitration is implemented at the network level
- Brain stimulation methods needed to establish causal effects

**Future directions (from the paper):**

- We note that future optimizations of the task design could make the two strategies more distinguishable by increasing the proportion of trials in which behavior is consistent with one strategy but not the other.
- Functional connectivity analyses may add insight into how the arbitration process is implemented at the network level, and brain stimulation methods could help establish causal effects on behavioral markers of emulation and imitation.
- An interesting question is whether the addition of outcome information, enabling vicarious RL, would shift the balance between other strategies.
- Several open questions remain for future work: How do specific implementations of imitation or emulation differ mechanistically? How adaptable is the proposed arbitration framework to these various operationalizations? Can it be generalized to explain complex, real-world learning situations?

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: not coded; context: none |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Task figure

![Task figure](../task_figures/a0f2e0862f7be225c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0f2e0862f7be225c_s1` · [Open this study on the review website](../index.html#paper/charpentier2020a)
