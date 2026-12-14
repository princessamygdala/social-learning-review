# Ereira et al. (2018)

**Agent-specific learning signals for self-other distinction during mentalising**

Ereira, S., Dolan, R. J., & Kurth-Nelson, Z. (2018). Agent-specific learning signals for self-other distinction during mentalising. *PLoS Biology*, *16*(4), e2004752. https://doi.org/10.1371/journal.pbio.2004752

2018 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.2004752](https://doi.org/10.1371/journal.pbio.2004752) · [code/repository](https://osf.io/dxzgf/.All)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, MEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The learning signals themselves were tagged by agent, and only when the second belief stream belonged to a person rather than to an arbitrary non-social label. How distinct those neural codes were corresponded to how well participants kept the two belief streams apart behaviorally and to their subclinical symptom load, which places self-other distinction at the level of the update signal rather than in later inference.

**Research question (LLM generated):** Whether prediction errors and beliefs carry information about whose belief they belong to when a person tracks their own and another agent's beliefs at once.

**Study focus (LLM generated):** Mentalizing learning / self-other distinction during belief updating. Investigates how fundamental neural learning signals (prediction errors, beliefs) are selectively attributed to self versus another agent, and whether agent identity is encoded intrinsically in these learning signals.

**Task description:** Participants observed a sequence of Bernoulli outcomes from a drifting probability distribution while inside a MEG scanner. They tracked their own belief about the underlying probability and simultaneously simulated a second participant's belief, who received only partial and sometimes misleading information; on intermittent probe trials, they reported either their own or the other agent's estimated probability.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; sensory Bernoulli outcomes (observations of environment) -- differentiated by trial type (privileged to self, shared, decoy to other) |
| Target (learns about) | Other (another participant's false belief about environment); self (own belief about environment) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (shared learning rate), δ (shared memory decay), τ_s (self-probe temperature), τ_o (other-probe temperature) |
| θ, social parameter | tau_o |
| Y, fit to | choice behavior (continuous probability reports on probe trials) |

## Computational level

**Players:** Single agent (scanned participant), dyadic (another real participant as "manager" whose beliefs are simulated); also a non-social control version replacing the other person with a computer.

**Agent constellation:** Dyadic-observation [medium confidence] (Scanned participant and one other real participant ('manager') separately sample outcomes from the same generative process and the scanned participant simulates the other's belief; the two do not exchange actions or respond to each other live, so this is closest to passive one-other-agent observation rather than interactive exchange. Study also included a non-social control (computer) version not separately listed here.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Belief and knowledge inference; Self-other distinction

**Agent goal:**

- Prediction: Predicting which product the next customer will buy, given the drifting hidden state (weather or advertising bias), both from one's own vantage point and from the manager's.
- Inference: Inferring the manager's current belief about the product probability, given exactly which sales that agent did or did not observe (privileged, shared) and which misleading CCTV information they received (decoy).
- Simulation / planning: Running a second, parallel model of the same environment on the other agent's behalf, i.e. explicitly simulating the manager's prediction errors and beliefs alongside one's own so that both can be reported on probe trials.

**Partner type:** mixed (In the social version the 'manager' was a real other participant who had played that role the previous day and whose saved responses scored the participant's other-trials; participants were walked past that person to confirm they existed. The matched non-social control version replaced the manager with a 'hi-tech cash register' computing its own predictions.)

**Setting:** lab

**Stimuli:** Abstract Bernoulli outcomes (visual images: umbrellas/sun-shades or cherry-cola/diet-cola cans), cue images indicating trial type (privileged/shared/decoy), continuous probability scale for responses.

### Main results and effect sizes

- Model 8 (4-parameter RW with separate PEs for self and other) was the winning model for both SV and NSV (BMS exceedance probability > 0.99)
- Self vs. other agent identity could be decoded from MEG spatial patterns of PE representation ~300 ms post-stimulus in the social version (SVM classification, P < 0.05 FWE-corrected) but not in the non-social version
- Neural self-other distinction (SV - NSV decoding accuracy) correlated with behavioral self-other distinction (leak parameter lambda contrast): Spearman's rho = -0.43, P < 0.01
- Cross-validated linear regression: neural SOD predicted behavioral lambda (median Pearson r = 0.31, P = 0.039)
- Neural self-other distinction correlated with subclinical psychopathological traits (PC1): R = 0.39, P = 0.017; SV alone: R = 0.43, P < 0.01
- Cross-validated prediction of PC1 from neural SOD: median Pearson r = 0.34, P = 0.04
- Temporal correlation between PC1 and signed belief decoding contrast significant at ~110 ms post-stimulus (P < 0.05 FWE)

**Effect sizes:**

- Neural-behavioral correlation: Spearman's rho = -0.43
- Cross-validated neural-behavioral prediction: median r = 0.31
- Neural-psychopathology correlation (SV-NSV): R = 0.39
- Neural-psychopathology correlation (SV only): R = 0.43
- Cross-validated neural-psychopathology prediction: median r = 0.34
- BIC model comparison relative evidence for lambda-containing models: Spearman's rho = 0.32

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | other (another participant / "manager") [social] |
| Target content | state (mental state; belief about environment) [social] |

## Algorithmic level

**Winning model:** RW with 2 separate PE signals (PEs for self, PEo for other); 4 free parameters: 1 shared learning rate (alpha), 1 shared memory decay (delta), 2 temperature parameters (tau_s, tau_o). Model 8 in their model space.  Formula: - B(t) = B(t-1) + alpha * PEs(t) + delta * (0.5 - B(t-1)) - Bfb(t) = Bfb(t-1) + alpha * PEo(t) + delta * (0.5 - Bfb(t-1)) - PEs(t) = Outcome(t) - B(t-1) [on privileged/shared trials; 0 on decoy] - PEo(t) = Outcome(t) - Bfb(t-1) [on shared/decoy trials; 0 on privileged]

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-agent belief updating)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): shared between self and other update equations; bounded [0, 1]; fitted value ~0.1 (from pilot)
- delta (memory decay): shared; bounded [0, 1]; governs decay of beliefs toward 0.5
- tau_s (temperature, self probes): bounded [0.0001, 0.08]; governs choice stochasticity on self probe trials
- tau_o (temperature, other probes) [S]: bounded [0.0001, 0.08]; governs choice stochasticity on other probe trials
- lambda (leak parameter, in alternative models) [S]: bounded [0, 1]; governs erroneous cross-agent PE updating

**Update rule (LLM generated):**

```text
B(t) = B(t−1) + α·PEs(t) + δ(0.5 − B(t−1)) (Eq 5); Bfb(t) = Bfb(t−1) + α·PEo(t) + δ(0.5 − Bfb(t−1)) (Eq 6); PEs(t) = 0 (Decoy), Outcome(t) − B(t−1) (Otherwise) (Eq 1); PEo(t) = 0 (Privileged), Outcome(t) − Bfb(t−1) (Otherwise) (Eq 2) (Materials and methods 'Computational models of learning', pp. 21-22)
```

**Social term (LLM generated):**

```text
Bfb(t) = Bfb(t−1) + α·PEo(t) + δ(0.5 − Bfb(t−1)) (Eq 6) with PEo(t) = Outcome(t) − Bfb(t−1) on shared and decoy trials (Eq 2): 'PEo was a simulation of the other agent's PE, for updating the beliefs of other in the SV' (Results, p. 5); winning model 8 has shared α and δ and separate τ_s, τ_o
```

**Social parameter(s):** lambda (leak parameter) [S] -- indexes the degree to which prediction errors are erroneously attributed to the wrong agent's belief, capturing failure in self-other distinction. tau_o [S] -- temperature specific to other-perspective probe responses.

**Social parameter, fitted value:** tau_o

### Model comparison

- Model 1: Group A, averaging (last probe), 1 param (tau)
- Model 2: Group A, averaging (last 10 trials), 1 param (tau)
- Model 3: Group B, RW basic, 2 params (alpha shared, tau shared)
- Model 4: Group B, RW + decay, 3 params (alpha shared, tau shared, delta shared)
- Model 5: Group B, RW + decay, 4 params (2 alpha, tau shared, delta shared)
- Model 6: Group B, RW + decay, 5 params (2 alpha, 2 tau, delta shared)
- Model 7: Group B, RW + decay, 6 params (2 alpha, 2 tau, 2 delta)

**Comparison metric:** BIC (mean across subjects); also random-effects Bayesian model selection (exceedance probability > 0.99); also between-game parameter consistency (Spearman rank correlation of parameter estimates between SV and NSV).

**Fitting method:** individual-level-fit (MLE via fmincon, minimum 20 random restarts per model per subject)

**Fitted data:** choice behavior (continuous probability reports on probe trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (MEG study -- mass-univariate regression of PE magnitude against ERF; multivariate SVM classification/decoding of agent identity from spatial patterns)

**Analysis type:** N/A (MEG, no structural neuroimaging; sensor-space analysis only)

**Contrasts:**

- |PEs| regressed against ERF on privileged + shared trials (SV and NSV separately)
- |PEo| regressed against ERF on decoy + shared trials (SV and NSV separately)
- SVM decoding of agent identity (self vs. other) from PE pseudotrials, signed belief pseudotrials, unsigned belief pseudotrials
- SV vs. NSV contrast in classification accuracy
- Neural SOD (SV - NSV) correlated with behavioral lambda (SV - NSV)
- Neural SOD (SV - NSV) correlated with PC1 psychopathological traits

**Key regions:** AI, parietal

### Peak coordinates (MNI)

unavailable -- MEG sensor-space analysis only; no MNI/Talairach coordinates reported

## Study methodology, limitations and future directions

**Study design:** experiment (social vs non-social task version (SV/NSV) and self vs other belief-attribution probe trials)

**Field of study:** Neuroscience

**Method:** MEG (magnetoencephalography) + behavioral

**Population:** healthy adults (18–42)

**Sample size:** N = 38 (21 female; 3 excluded from original 41 due to head movement and technical faults); mean age 26.6 (SD 6.9); ages 18-42; healthy adults

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The belief-update leak lambda (SV minus NSV contrast) correlated across subjects with neural decoding of agent identity and with subclinical psychopathology; the social context (SV) increased the neural self-other distinction relative to the nonsocial version.)

**Code / repository:** [https://osf.io/dxzgf/.All](https://osf.io/dxzgf/.All)

**Limitations (from the paper):**

- Anatomical inferences are limited for data acquired in sensor space"
- "the heterogeneity would suggest a diversity of cortical regions encoding PEs"
- "our findings do not rule out a possibility that the brain uses additional mechanisms to distinguish self from other, for instance, with an explicit encoding of agent identity that is separate from low-level learning signals"
- differences between SV and NSV "do not necessarily mean that subjects were not engaging in social computations in the NSV"
- "it will be important in future work to clarify why this long latency separation occurs in a nonsocial context

**Future directions (from the paper):**

- It will be important in future work to clarify why this long latency separation occurs in a nonsocial context.
- If self-other distinction is a special case of a domain-general computation, future work should seek to understand why this computation is executed differently in social and nonsocial contexts.
- Our findings do not rule out a possibility that the brain uses additional mechanisms to distinguish self from other, for instance with an explicit encoding of agent identity that is separate from low-level learning signals.
- Here we present the foundations for a model of Theory of Mind that specifically addresses computations that contribute to a self-other distinction, of interest as a potential neurocomputational psychiatric biomarker.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | shared |

## Task figure

![Task figure](../task_figures/aa65ca8c435e94942.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa65ca8c435e94942_s1` · [Open this study on the review website](../index.html#paper/ereira2018a)
