# Rhoads et al. (2025), Study 2 of 2

**Neurocomputational basis of learning when choices simultaneously affect both oneself and others**

Rhoads, S. A., Gan, L., Berluti, K., O'Connell, K., Cutler, J., Lockwood, P. L., & Marsh, A. A. (2025). Neurocomputational basis of learning when choices simultaneously affect both oneself and others. *Nature Communications*, *16*, 9350. https://doi.org/10.1038/s41467-025-64424-9

2025 · peer-reviewed journal · [DOI: 10.1038/s41467-025-64424-9](https://doi.org/10.1038/s41467-025-64424-9) · [code/repository](https://github.com/shawnrhoads/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](rhoads2025a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, fMRI · neural, Healthy adults, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same integrated valuation model won and the same tilt toward self-relevant learning and toward positive outcomes appeared in the simpler online version, so the original pattern was not an artifact of a demanding four-option task. The association between reduced learning on another's behalf and callous traits also held.

**Research question (LLM generated):** Whether the integrated-value account and the bias toward one's own outcomes survive when the same task is simplified to two options and run online.

**Study focus (LLM generated):** Learning when choices simultaneously affect oneself and another person, with reduced task complexity (two-option task): self-benefiting and valence-dependent biases and their relation to trait psychopathy

**Task description:** Participants chose between two fractal images per trial, drawn pairwise from the same four option types (mutually beneficial, instrumentally harmful, altruistic, mutually costly), each with independent gain/loss/null probability distributions for self and for an unseen study partner, with trial-wise feedback for either self or partner. The design resembles a classic two-armed bandit and was run online to confirm that the four-option findings were not due to task complexity.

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

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Antisocial and exploitative learning; Harm and harm avoidance; Self-other distinction

**Agent goal:**

- Prediction: Predicting whether the chosen fractal will produce a gain, loss or null outcome for the self and for the partner, yielding four types of prediction error.
- Evaluation: Updating one integrated expected value per option from self-positive, self-negative, other-positive and other-negative prediction errors weighted by four separate learning rates.
- Action / policy: Choosing between the two offered fractals on each trial, revealing acquired preferences for instrumentally harmful versus mutually beneficial or altruistic options.

**Partner type:** human (Participants were told their choices affected an unseen participant taking part in a separate study whom they would not meet; points were converted to real money for that partner.)

**Setting:** online

**Stimuli:** Abstract fractal images, monetary outcomes (gain/loss/null for self and other)

### Main results and effect sizes

- The two-option task (n = 119 of 130 recruited) reduced task complexity by presenting only two of the same four option types on each trial, in six blocks of 40 trials so that every pairwise combination appeared, making each block a classic two-armed bandit while preserving the dual-outcome structure
- Choice frequencies shifted with the pairwise structure: the instrumentally harmful option was chosen on 66.1% of trials where it appeared and the mutually beneficial option on 63.3%, against 35.6% for the altruistic and 35.1% for the mutually costly options
- The same value-integration model won by every model comparison metric, so the finding that people maintain one integrated expected value rather than separate self and other value systems does not depend on the number of options available
- The learning-rate asymmetries were larger and sharper here: self-relevant rates exceeded other-relevant ones (coefficient = 2.09, SE = 0.17, Z = 12.46) and positive prediction errors outweighed negative ones (coefficient = 2.48, SE = .17, Z = 14.78), and a valence by target interaction emerged that was absent in the four-option task (coefficient = -0.60, SE = 0.24, Z = -2.50, p = 0.012), such that participants learned most from self-relevant positive prediction errors and least from other-relevant negative ones
- Trait psychopathy interacted with both valence (coefficient = 1.245, SE = 0.330, Z = 3.774) and target relevance (coefficient = 1.553, SE = 0.330, Z = 4.708), with psychopathy most strongly associated with poorer learning following unexpected harm to someone else, and the meanness facet again carrying the target-relevance effect (coefficient = 1.087, SE = 0.204, Z = 5.322)
- As in the four-option task there was no interaction between target relevance and social value orientation, so the relationship is specific to antisocial rather than prosocial traits
- The authors read the pattern across both tasks as a computational phenotype for instrumental aggression: blunted learning from unexpected harm to others alongside preserved learning about outcomes for oneself

**Effect sizes:**

- coefficient = 2.09, SE = 0.17, Z = 12.46; coefficient = 2.48, SE = .17, Z = 14.78; coefficient = -0.60, SE = 0.24, Z = -2.50, p = 0.012; coefficient = 1.245, SE = 0.330, Z = 3.774; coefficient = 1.553, SE = 0.330, Z = 4.708; coefficient = 1.087, SE = 0.204, Z = 5.322

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary gain/loss for self) [non-social] |
| Target type | self [non-social] |
| Target content | action/policy (which option to choose to maximize own outcomes) [non-social] |

## Algorithmic level

**Winning model:** Same winning model as the four-option task: Model 4, 1Q-4alpha-1beta value integration (single integrated expected value; alpha+_self, alpha-_self, alpha+_other, alpha-_other, beta), best across log model evidence, integrated BIC, pseudo-R^2 and protected exceedance probability. All 10 models were pre-registered for this version (the four-option pre-registration had specified fewer).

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
α*_i = α+_other if i = other, δ ≥ 0; α−_other if i = other, δ < 0 (Eq. 3)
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

**Key regions:** Expected value in bilateral mPFC, anterolateral temporal cortex, PCC. Prediction errors in mPFC/sgACC/VS (positive), SMA/insula/MCC (negative). Self-relevant positive PE value update in bilateral VS, sgACC, amygdala, pgACC. Self-relevant negative PE value update (inverse) in bilateral anterior insula. Other-relevant positive PE value update in bilateral sgACC, pgACC, right VS. Other-relevant negative PE value update in right sgACC.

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

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI / online / behavioral

**Population:** healthy adults (18–29)

**Sample size:** N = 119 analyzed (130 recruited; 11 excluded for selecting the mutually costly option most frequently); 18-31 years, M = 22.04, SD = 2.85, 42.9% female; recruited via the Georgetown University Research Volunteer Program and run online via Pavlovia. 6 blocks x 40 trials = 240 trials. Sample matched to the four-option sample on sex and age; no participant overlap indicated.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (two pre-registrations on OSF: https://osf.io/zt269/)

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

None recorded.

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

Study ID `a119de5d9eabacce5_s2` · [Open this study on the review website](../index.html#paper/rhoads2025b)
