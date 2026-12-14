# Rhoads et al. (2025), Study 1 of 2

**Neurocomputational basis of learning when choices simultaneously affect both oneself and others**

Rhoads, S. A., Gan, L., Berluti, K., O'Connell, K., Cutler, J., Lockwood, P. L., & Marsh, A. A. (2025). Neurocomputational basis of learning when choices simultaneously affect both oneself and others. *Nature Communications*, *16*, 9350. https://doi.org/10.1038/s41467-025-64424-9

2025 · peer-reviewed journal · [DOI: 10.1038/s41467-025-64424-9](https://doi.org/10.1038/s41467-025-64424-9) · [code/repository](https://github.com/shawnrhoads/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](rhoads2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, fMRI · neural, Healthy adults, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Rather than tracking two separate values, participants maintained one integrated value per option and updated it with distinct prediction errors for each recipient and each valence, with learning tilted toward their own outcomes and toward good news. Overlapping striatal and subgenual cingulate signals that differentiated recipient support a single valuation system that discounts others, and callous traits were associated with discounting them further.

**Research question (LLM generated):** How people learn when a single choice produces outcomes for themselves and for another person at the same time.

**Study focus (LLM generated):** Learning when choices simultaneously affect oneself and another person: self-benefiting bias in learning rates and its neural basis (four-option task)

**Task description:** On each trial participants chose among four fractal images, each associated with independent probability distributions of gain, loss or null outcomes for themselves and for an unseen study partner, so that options were mutually beneficial, instrumentally harmful, altruistic or mutually costly. Feedback on each trial displayed the outcome for either 'YOU' or 'PARTNER', and points were converted to real money for both parties.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint outcomes for self and other (monetary gain/loss); Source: self + other (joint) |
| Target (learns about) | Which actions to select to optimize outcomes for self and other; Target: self + other (joint) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+_self, α−_self, α+_other, α−_other, β |
| θ, social parameter | α+_self |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (anonymous study partner). Format: "Single agent (participant), dyadic (anonymous stranger partner)

**Agent constellation:** Dyadic-interactive [medium confidence] (Same structural caveat as Sul et al./Feng et al.: the anonymous study partner is a passive party whose gain/loss/null outcome is jointly determined by the participant's choice; partner never acts within the task and there is no reciprocation, so Dyadic-observation (one other agent, no live exchange) is the closest fit among the controlled categories.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Antisocial and exploitative learning; Harm and harm avoidance; Self-other distinction

**Agent goal:**

- Prediction: Predicting whether the selected fractal will yield a gain, a loss or no change for oneself and for the partner, generating target-specific and valence-specific prediction errors.
- Evaluation: Maintaining and asymmetrically updating a single integrated expected value per fractal that combines self- and other-relevant outcomes, weighted by four learning rates for self/other x positive/negative prediction errors.
- Action / policy: Choosing which of the four fractals to select on each trial, i.e. acquiring a prosocial, selfish, altruistic or mutually costly action preference.

**Partner type:** human (A real study partner: behavior-only participants were told their choices affected an unseen participant in a separate study; neuroimaging participants were briefly introduced in person to a female partner (the same partner for all participants) before scanning, and points were converted to real money for both parties.)

**Setting:** lab

**Stimuli:** Abstract fractal images, monetary outcomes (gain/loss/null for self and other)

### Main results and effect sizes

- The four-option task (n = 89; 62 behavior-only and 27 scanned) presented four fractal stimuli whose gain, loss and no-change probabilities were set independently for the participant and a partner, so that every choice was simultaneously mutually beneficial, instrumentally harmful, altruistic or mutually costly, with one of the two outcomes randomly hidden on each trial
- Choices were self-benefiting on average: participants chose the mutually beneficial option on 45.4% of trials and the instrumentally harmful option on 29.1%, ahead of the altruistic (13.5%) and mutually costly (10.9%) options
- Bayesian model comparison across ten preregistered models selected a value-integration account with a single expected value per choice updated by four learning rates crossing target (self, other) with prediction-error valence, beating six models that maintained separate expected values for self and other, and this held on log model evidence, integrated BIC, pseudo-R2 and protected exceedance probability, with confirmed model identifiability and parameter recovery
- The learning rates were asymmetric: self-relevant rates exceeded other-relevant ones (coefficient = 0.82, SE = 0.17, Z = 4.96, 95% CI [.50, 1.15]) and positive prediction errors were weighted more than negative (coefficient = 0.35, SE = 0.17, Z = 2.09, p = 0.036), with no valence by target interaction here (p = 0.36)
- Higher trait psychopathy predicted lower learning rates specifically for other-relevant information (Target x Psychopathy coefficient = 1.418, SE = 0.530, Z = 2.675, p = 0.007), driven by the meanness facet (coefficient = 1.054, SE = 0.426, Z = 2.476, p = 0.013), while prosocial trait measures such as empathy and social value orientation showed no relationships with learning rates
- In the scanned subsample, expected value of the chosen option was encoded in bilateral medial prefrontal cortex, anterolateral temporal cortex and posterior cingulate, and prediction errors in medial prefrontal cortex, subgenual anterior cingulate and ventral striatum
- Different regions carried the four types of value update: self-relevant positive updates in bilateral ventral striatum (Z = 3.59 left, 3.63 right), subgenual and pregenual anterior cingulate and amygdala; self-relevant negative updates inversely in bilateral anterior insula (Z = -2.92 left, -2.40 right); other-relevant positive updates in bilateral subgenual (Z = 2.92, 3.20) and pregenual anterior cingulate and right ventral striatum; and other-relevant negative updates in right subgenual anterior cingulate (Z = 2.08, p = 0.013)
- Exploratory analysis found left ventral striatal encoding of other-relevant positive value updates was inversely related to trait psychopathy (rho = -0.41, p = 0.034), but this did not survive FDR correction

**Effect sizes:**

- coefficient = 0.82, SE = 0.17, Z = 4.96, 95% CI [.50, 1.15]; coefficient = 0.35, SE = 0.17, Z = 2.09, p = 0.036; Target x Psychopathy coefficient = 1.418, SE = 0.530, Z = 2.675, p = 0.007; coefficient = 1.054, SE = 0.426, Z = 2.476, p = 0.013; Z = 3.59 left, 3.63 right; Z = -2.92 left, -2.40 right; Z = 2.92, 3.20; Z = 2.08, p = 0.013; rho = -0.41, p = 0.034

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary gain/loss for self) [non-social] |
| Target type | self [non-social] |
| Target content | action/policy (which option to choose to maximize own outcomes) [non-social] |

## Algorithmic level

**Winning model:** Model 4, 1Q-4alpha-1beta value integration: a single expected value per option updated by prediction errors weighted by four asymmetric learning rates (alpha+_self, alpha-_self, alpha+_other, alpha-_other) plus one inverse temperature beta. Wins across log model evidence, integrated BIC, pseudo-R^2 and protected exceedance probability against 10 models (6 two-Q value-simulation models, 4 one-Q value-integration models) plus 8 further outcome-sensitivity control models; identifiability and parameter recovery verified.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (asymmetric value integration)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+_self [S]: learning rate for self-relevant positive PEs. Four-option M = 0.31, SD = 0.21; Two-option M = 0.38, SD = 0.22
- α-_self [S]: learning rate for self-relevant negative PEs. Four-option M = 0.27, SD = 0.25; Two-option M = 0.21, SD = 0.28
- α+_other [S]: learning rate for other-relevant positive PEs. Four-option M = 0.21, SD = 0.24; Two-option M = 0.14, SD = 0.16
- α-_other [S]: learning rate for other-relevant negative PEs. Four-option M = 0.22, SD = 0.26; Two-option M = 0.06, SD = 0.16
- β: inverse temperature (value not reported as mean in accessible text)

**Update rule (LLM generated):**

$$
Q^k_{t+1} = Q^k_t + \alpha *_i \cdot  \delta _t
$$

**Social term (LLM generated):**

```text
α*_i = α+_other if i = other, δ ≥ 0; α−_other if i = other, δ < 0 (Eq. 3): other-relevant outcomes update the single integrated expected value through their own learning rates
```

**Social parameter(s):** α+_other (learning rate for other-relevant positive prediction errors) and α-_other (learning rate for other-relevant negative prediction errors) -- these quantify sensitivity to how choices unexpectedly help or harm another person. Lower values in individuals with higher trait psychopathy/meanness.

**Social parameter, fitted value:** α+_self = 0.31 (SD = 0.21)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (1Q-1alpha-1beta) | Rescorla-Wagner | 2 | iBIC, LME, pseudo-R2, pxp |
| Model 2 (1Q-2alpha_valence-1beta) | Rescorla-Wagner | 3 | iBIC, LME, pseudo-R2, pxp |
| Model 3 (1Q-2alpha_target-1beta) | Rescorla-Wagner | 3 | iBIC, LME, pseudo-R2, pxp |
| Model 4 (1Q-4alpha_target, valence-1beta) [WINNER] | Rescorla-Wagner | 5 | iBIC, LME, pseudo-R2, pxp |
| Model 5 (2Q-1alpha-1beta) | Rescorla-Wagner (value simulation) | 2 | iBIC, LME, pseudo-R2, pxp |
| Model 6 (2Q-2alpha_target-1beta) | Rescorla-Wagner (value simulation) | 3 | iBIC, LME, pseudo-R2, pxp |
| Model 7 (2Q-1alpha-2beta_target) | Rescorla-Wagner (value simulation) | 3 | iBIC, LME, pseudo-R2, pxp |
| Model 8 (2Q-2alpha_target-2beta_target) | Rescorla-Wagner (value simulation) | 4 | iBIC, LME, pseudo-R2, pxp |
| Model 9 (2Q-4alpha_target, valence-1beta) | Rescorla-Wagner (value simulation) | 5 | iBIC, LME, pseudo-R2, pxp |
| Model 10 (2Q-4alpha_target, valence-2beta_target) | Rescorla-Wagner (value simulation) | 6 | iBIC, LME, pseudo-R2, pxp |
| Model 11 (1Q-1alpha-1beta-1theta) | Rescorla-Wagner + outcome sensitivity | 3 | iBIC, LME, pseudo-R2 |
| Model 12 (1Q-2alpha_target-1beta-1theta) | Rescorla-Wagner + outcome sensitivity | 4 | iBIC, LME, pseudo-R2 |
| Model 13 (1Q-2alpha_valence-1beta-1theta) | Rescorla-Wagner + outcome sensitivity | 4 | iBIC, LME, pseudo-R2 |
| Model 14 (1Q-4alpha_valence, target-1beta-1theta) | Rescorla-Wagner + outcome sensitivity | 6 | iBIC, LME, pseudo-R2 |
| Model 15 (1Q-1alpha-1beta-2theta) | Rescorla-Wagner + outcome sensitivity | 4 | iBIC, LME, pseudo-R2 |
| Model 16 (1Q-2alpha_target-1beta-2theta) | Rescorla-Wagner + outcome sensitivity | 5 | iBIC, LME, pseudo-R2 |
| Model 17 (1Q-2alpha_valence-1beta-2theta) | Rescorla-Wagner + outcome sensitivity | 5 | iBIC, LME, pseudo-R2 |
| Model 18 (1Q-4alpha_valence, target-1beta-2theta) | Rescorla-Wagner + outcome sensitivity | 7 | iBIC, LME, pseudo-R2 |

**Comparison metric:** Log model evidence (LME; Laplace approximation), integrated Bayesian Information Criterion (iBIC), pseudo-R2, protected exceedance probability (pxp) via random-effects Bayesian model selection with family-level inference

**Fitting method:** individual-level-fit (iterative MAP with expectation maximization)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- GLM with parametric modulators of expected value at decision phase and prediction errors at outcome phase; additional GLMs with parametric modulators for asymmetric value updates (Q_t + alpha * delta_t) by PE type; whole-brain permutation tests (FWER p < .001) + ROI analyses with non-parametric sign-flipping (10,000 permutations, FDR q < .05)

**Analysis type:** both (whole-brain FWER-corrected + ROI with FDR correction)

**Contrasts:**

- Expected value of chosen option (parametric modulator at decision phase): positive and negative encoding
- Prediction error (parametric modulator at outcome phase): positive and negative encoding
- Asymmetric value update by PE type (self+, self-, other+, other-): ROI analyses in VS, sgACC, AI, amygdala, pgACC

**Key regions:** mPFC, ACC, sgACC, PCC, insula, AI, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, dlPFC, vmPFC, insula, TPJ, PCC/precuneus, ACC, striatum, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| L Superior Medial Gyrus | -10 | 63 | 15 |
| L Superior Frontal Gyrus | -10 | 57 | 42 |
| L Mid Orbital Gyrus | -7 | 54 | -4 |
| L Medial Temporal Pole | -49 | 12 | -34 |
| R Insula | 39 | 9 | 12 |
| R Temporal Pole | 57 | 9 | -1 |
| R Medial Temporal Pole | 57 | 6 | -25 |
| L Middle Temporal Gyrus | -64 | -7 | -19 |
| R Rolandic Operculum | 57 | -34 | 27 |
| L PCC | -16 | -52 | 36 |
| R Middle Orbital Gyrus | 24 | 51 | -19 |
| R IFG (p. Orbitalis) | 39 | 24 | -1 |
| L IFG (p. Triangularis) | -46 | 21 | 27 |
| L Superior Medial Gyrus | -7 | 18 | 45 |
| L Insula | -31 | 18 | 3 |
| R ACC | 6 | 12 | 27 |
| R Caudate Nucleus | 12 | 6 | 9 |
| L Caudate Nucleus | -13 | 3 | 12 |
| R Middle Frontal Gyrus | 30 | -1 | 60 |
| L Precentral Gyrus | -31 | -4 | 54 |
| R Brainstem | 9 | -16 | -13 |
| R Thalamus | 18 | -19 | 6 |
| L Thalamus | -10 | -19 | 12 |
| L Hippocampus | -22 | -28 | -4 |
| R PCC | 6 | -34 | 27 |
| R Inferior Parietal Lobule | 51 | -46 | 51 |
| R Precuneus | 3 | -61 | 51 |
| L Inferior Parietal Lobule | -28 | -67 | 45 |
| R Cerebellum (VIII) | 36 | -70 | -52 |
| L Cerebellum (VII) | -37 | -73 | -55 |
| R Cerebellum (VI) | 9 | -76 | -22 |
| L Cerebellum (VIII) | -13 | -76 | -52 |
| R Rectal Gyrus | 6 | 51 | -13 |
| L Superior Frontal Gyrus | -19 | 36 | 45 |
| L Rectal Gyrus | -10 | 33 | -16 |
| L Olfactory cortex | -4 | 12 | -10 |
| L Angular Gyrus | -46 | -79 | 33 |
| R Insula | 36 | 21 | 6 |
| R MCC | 12 | 18 | 39 |
| R Posterior-Medial Frontal | 6 | 9 | 72 |
| L Fusiform Gyrus | -40 | -61 | -13 |
| L Calcarine Gyrus | -19 | -70 | 9 |
| L Mid Orbital Gyrus | -7 | 57 | -4 |
| R Mid Orbital Gyrus | 12 | 45 | -7 |
| L Mid Orbital Gyrus | -10 | 36 | -7 |
| R Superior Temporal Gyrus | 57 | -31 | 18 |
| R brainstem (Supplementary Table S7, Z = -3.793) | 6 | -31 | -16 |

## Study methodology, limitations and future directions

**Study design:** mixed (within-task outcome target (self vs other) and valence (positive vs negative) across social-outcome contexts (mutually beneficial, instrumentally harmful, altruistic, mutually costly); crossed with trait psychopathy/empathy)

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI (Study 2 neuroimaging subsample), behavioral (Study 1 behavior-only), online behavioral (Study 3 two-option task)

**Population:** healthy adults (18–29)

**Sample size:** N = 89 analyzed across two matched, independent samples pooled for behavior and modeling: behavior-only N = 62 (18-29 years, M = 21.31, SD = 2.45, 59.7% female; 1 excluded per pre-registered criteria) and neuroimaging N = 27 (19-29 years, M = 21.96, SD = 3.02, 48.1% female), the latter meeting a real female confederate partner before scanning. 3 blocks x 60 trials = 180 trials.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (two pre-registrations on OSF: https://osf.io/zt269/)

**Role of modeling:** mediator / correlate (Learning rates were higher for self- than other-relevant outcomes and for positive than negative prediction errors; higher trait psychopathy was associated with lower other-relevant learning rates.)

**Code / repository:** [https://github.com/shawnrhoads/](https://github.com/shawnrhoads/)

**Limitations (from the paper):**

- Future work should investigate the computations required for multi-outcome social learning in other contexts unrelated to monetary outcomes"
- "An important next step will be to examine the interaction between learning behavior and various social preferences (e.g., inequity aversion)"
- "An important next step will be to test how our findings would generalize to situations where all target-relevant outcomes are observable"
- neuroimaging sample is small
- relationship between trait psychopathy and neural encoding of other-relevant positive PEs in left VS did not survive multiple comparison correction
- the task always embedded decisions in a social context (all choices carried joint social consequences), limiting ability to fully isolate social vs. non-social components
- different results might be found with physical harm (e.g., electric shock) rather than financial risk.

**Future directions (from the paper):**

- An important next step will be to test how our findings would generalize to situations where all target-relevant outcomes are observable
- future experimental designs in which some trials occlude all information or present all information are needed to further disentangle the role of subgenual anterior cingulate prediction error signaling in multi-outcome social learning.
- Future work should investigate the computations required for multi-outcome social learning in other contexts unrelated to monetary outcomes, such as tasks in which participants or others are at risk of physical harm rather than financial risk.
- An important next step will be to examine the interaction between learning behavior and various social preferences (e.g., inequity aversion), considering how asymmetries in social utility affect learning for other people.
- Future work will be needed to assess whether the amygdala response related to the value update is due to the valence or magnitude of the prediction error.
- Ventral striatal activation tracking other-relevant reward prediction errors is blunted among individuals with high trait psychopathy, but further work will be needed to corroborate this possibility.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- β (inverse temperature) mean fitted value: MEDIUM -- mean values for learning rates reported in supplement but β mean not explicitly listed in accessible text
- wc_8 (posterior predictive check): MEDIUM -- parameter-behavior correlations reported but no formal posterior predictive check described

## Task figure

![Task figure](../task_figures/a119de5d9eabacce5.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a119de5d9eabacce5_s1` · [Open this study on the review website](../index.html#paper/rhoads2025a)
