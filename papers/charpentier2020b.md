# Charpentier et al. (2020), Study 2 of 2

**A neuro-computational account of arbitration between choice imitation and goal emulation during human observational learning**

Charpentier, C. J., Iigaya, K., & O'Doherty, J. P. (2020). A neuro-computational account of arbitration between choice imitation and goal emulation during human observational learning. *Neuron*, *106*(4), 687–699.

2020 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2020.02.028](https://doi.org/10.1016/j.neuron.2020.02.028) · [code/repository](https://github.com/JoramSoch/MACS)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](charpentier2020a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The behavioral arbitration effect and the goal-inference signals replicated while the imitation-related neural signals did not, so evidence for a distinct neural representation of copying remains weak. Reporting the failed half of a preregistered replication is what allows the two halves of the account to be evaluated separately.

**Research question (LLM generated):** Whether the behavioral and neural signatures of arbitration between imitation and goal inference replicate in an independent preregistered sample.

**Study focus (LLM generated):** Pre-registered within-paper replication in a new fMRI sample; the sample in which the imitation-related neural signals failed to replicate, motivating the exploratory 1-step imitation model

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

- Prediction: Predicting the demonstrator's next slot-machine choice via imitation action values; the exploratory 1-step imitation model was introduced here because the trial-history imitation signals failed to replicate.
- Inference: Inferring which token is currently valuable (the demonstrator's goal) from observed choices and the visible color probability distributions.
- Evaluation: Computing expected values of the two available slot machines from inferred token values, and the emulation/imitation reliability estimates that weight them.
- Action / policy: Choosing between the two available slot machines on play trials and allocating control between the imitation and emulation strategies.

**Partner type:** artificial (Same pre-recorded, experimenter-scripted demonstrator videos as Study 1; procedure and task were stated to be exactly the same across the two studies.)

**Setting:** lab

**Stimuli:** Slot machines with colored token probability distributions (green, red, blue); video of demonstrator's choices; token outcomes

### Main results and effect sizes

- Main Results:
- Behavioral replication: imitation beta = 0.857 +/- 0.60 (t(29) = 7.78); emulation beta = 0.843 +/- 0.85 (t(29) = 5.42)
- Arbitration weight higher on volatile/low-uncertainty trials (0.550 vs 0.434; t(29) = 10.97); volatility F(1,29) = 47.3; uncertainty F(1,29) = 124.8
- Emulation reliability replicated in left TPJ (t(29) = 1.96) and right vlPFC (t(29) = 2.62) but not right TPJ (t(29) = 0.96)
- Reliability-difference replicated in 2 of 4 Study 1 ROIs: left TPJ (t(29) = 2.63) and dmPFC (t(29) = 2.31)
- Decision value replicated: mOFC positive (t(29) = 2.70), preSMA negative (t(29) = -3.38)
- Emulation update replicated in dmPFC (t(29) = 2.52), preSMA (t(29) = 3.91), dorsal striatum (t(29) = 2.15)
- CHOICE-IMITATION SIGNALS DID NOT REPLICATE: imitation reliability all t(29) < 1.49, imitation action-value difference not significant

**Effect sizes:**

- Behavioral replication: imitation beta = 0.857 +/- 0.60 (t(29) = 7.78); emulation beta = 0.843 +/- 0.85 (t(29) = 5.42)
- Arbitration weight higher on volatile/low-uncertainty trials (0.550 vs 0.434; t(29) = 10.97); volatility F(1,29) = 47.3; uncertainty F(1,29) = 124.8
- Emulation reliability replicated in left TPJ (t(29) = 1.96) and right vlPFC (t(29) = 2.62) but not right TPJ (t(29) = 0.96)
- Reliability-difference replicated in 2 of 4 Study 1 ROIs: left TPJ (t(29) = 2.63) and dmPFC (t(29) = 2.31)
- Decision value replicated: mOFC positive (t(29) = 2.70), preSMA negative (t(29) = -3.38)
- Emulation update replicated in dmPFC (t(29) = 2.52), preSMA (t(29) = 3.91), dorsal striatum (t(29) = 2.15)
- CHOICE-IMITATION SIGNALS DID NOT REPLICATE: imitation reliability all t(29) < 1.49, imitation action-value difference not significant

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

**Key regions:** Emulation reliability tracked in bilateral TPJ and right vlPFC as arbitration signal; emulation learning update (KL divergence) in dmPFC, pre-SMA, dorsal striatum; imitation update (1-step action change) in pre-SMA and bilateral IPL; chosen value in mOFC; arbitration overlaps with vlPFC region also found in MB/MF arbitration (Lee et al., 2014).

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

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=31.67)

**Sample size:** N = 30 analyzed of 33 recruited October 2018 to January 2019 (3 excluded as pre-registered, including 1 for non-responses). 12 female, 18 male; M_age 31.2 +/- 8.15. No age or gender difference from Study 1.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/37xyq; models and analyses pre-registered before Study 2 data collection)

**Code / repository:** [https://github.com/JoramSoch/MACS](https://github.com/JoramSoch/MACS)

**Limitations (from the paper):**

- Future optimizations of the task design could make the two strategies more distinguishable by increasing the proportion of trials in which behavior is consistent with one strategy but not the other
- The imitation framework is applied to decision-making and does not address the operationalization of imitation in which specific motor actions are reproduced
- Emulation in this task involves inferring which of three possible goals is pursued — other implementations focus on different types of social inference (inverse RL, trust learning, recursive belief inference)
- Open questions remain about how specific implementations of imitation or emulation differ mechanistically, how adaptable the arbitration framework is, and whether it can be generalized to complex real-world learning situations
- Functional connectivity analyses needed to understand how arbitration is implemented at the network level
- Brain stimulation methods needed to establish causal effects

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: not coded; context: none |
| Algorithmic | structural; source |
| Neural | dedicated |

## Task figure

![Task figure](../task_figures/a0f2e0862f7be225c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0f2e0862f7be225c_s2` · [Open this study on the review website](../index.html#paper/charpentier2020b)
