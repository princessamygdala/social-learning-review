# Huang et al. (2025)

**Neurocomputational mechanisms of social presence effects on instrumental learning**

Huang, C., Su, Y., Yang, B., Liu, Z., Liu, C., Zhang, L., Li, L., Zhou, R., Luo, Y.-J., & Feng, C. (2025). Neurocomputational mechanisms of social presence effects on instrumental learning. *Communications Biology*, 8, 1656. https://doi.org/10.1038/s42003-025-09043-2

2025 · peer-reviewed journal · [DOI: 10.1038/s42003-025-09043-2](https://doi.org/10.1038/s42003-025-09043-2) · [code/repository](https://github.com/Bonnie-bing/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, EEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** An observer improved learning only where feedback was reliable, and modeling located the change in two specific components, less forgetting of what had been learned and a stronger tendency to repeat previous choices, rather than in sensitivity to reward itself. Social presence acts on the maintenance and stabilization of learned information, which helps when the environment is informative and offers no benefit when feedback is noisy.

**Research question (LLM generated):** How being watched by another person changes the component processes of trial-and-error learning.

**Study focus (LLM generated):** Social facilitation/inhibition of instrumental learning; how social presence (evaluative observation) modulates distinct cognitive components of reinforcement learning including performance monitoring, choice perseverance, and working memory.

**Task description:** Participants performed a two-choice probabilistic learning task in which they learned associations between pictures and correct button presses (left or right) through trial-and-error feedback, under three feedback validity conditions (100%, 80%, 52%). They completed the task either alone or while being observed by a confederate seated behind them.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic binary feedback on button press correctness |
| Target (learns about) | World; correct stimulus-response (picture-button press) mappings |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α0_pos, α0_neg, θ_100%, θ_80%, θ_50%, f, α_CK, τ_CK |
| θ, social parameter | tau_CK |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), between-subjects social context manipulation (observed by 1 confederate vs. alone)

**Agent constellation:** Dyadic-observation [medium confidence] (A confederate was physically present as a passive, non-interacting observer in the 'social presence' condition but did not participate in, respond to, or serve as a learning target within the stimulus-response-feedback loop, which is purely individual (picture-button learning). Flagged as a boundary case since a live other is physically present in the room though not part of the learning content itself; no category in the spec explicitly covers a passive live audience.)

**Topic (LLM generated):** Modulators and contexts of learning; Social presence and audience

**Agent goal:**

- Prediction: Predicting which button press (left or right) will produce positive feedback for each of the 36 pictured stimuli under 100%, 80% and 52% feedback validity.
- Evaluation: Updating stimulus-response values from feedback with asymmetric learning rates for positive and negative outcomes (alpha_0_pos > alpha_0_neg) plus a forgetting process f applied to unchosen values.
- Action / policy: Selecting the left or right response, including a tendency to repeat previous choices irrespective of outcome captured by the choice-kernel parameters alpha_CK and tau_CK.

**Partner type:** human (A human confederate, introduced as another participant who had arrived early, sat behind the participant and watched their performance; no verbal or nonverbal interaction was permitted.)

**Setting:** lab

**Stimuli:** Standardized object pictures (from Snodgrass & Vanderwart set; clothes, vehicles, furniture, etc.), binary feedback (checkmark = positive, cross = negative)

### Main results and effect sizes

- Social presence improved learning accuracy specifically in the high-validity condition during late learning stage (odds ratio = 2.18, z = 3.15)
- Social presence increased win-stay behavior in high-validity condition (odds ratio = 2.04, z = 3.32)
- Social presence increased lose-switch behavior in high-validity condition (odds ratio = 1.60, z = 2.95)
- Social presence was associated with enhanced CRN amplitudes in late vs. early stage under high validity (interaction: F(1,36) = 9.29, eta_p^2 = 0.21)
- Social presence reduced theta power in high-validity condition (audience: M = -0.30 vs. alone: M = 0.07; interaction social context x validity: F(1.97, 82.54) = 3.23, eta_p^2 = 0.071)
- Computational modeling: social presence reduced forgetfulness parameter f (95% HDI of difference: [-0.41, -0.01])
- Computational modeling: social presence increased choice perseverance parameter tau_CK (95% HDI of difference: [0.29, 1.33])
- Forgetfulness (f) negatively correlated with accuracy in high- (r = -0.793, q(FDR) < 0.001) and medium-validity (r = -0.751, q(FDR) < 0.001) conditions
- Choice perseverance (tau_CK) positively associated with accuracy in high- (r = 0.463, q(FDR) = 0.007) and medium-validity (r = 0.411, q(FDR) = 0.021) conditions

**Effect sizes:**

- Accuracy (social context x validity x stage): chi-squared(2) = 8.84
- High-validity late stage accuracy audience vs. alone: odds ratio = 2.18
- Win-stay high-validity audience vs. alone: odds ratio = 2.04
- Lose-switch high-validity audience vs. alone: odds ratio = 1.60
- CRN learning stage main effect: eta_p^2 = 0.14
- CRN social context x stage interaction: eta_p^2 = 0.14; in high-validity: eta_p^2 = 0.21
- ERN learning stage main effect: eta_p^2 = 0.35
- ERN validity main effect: eta_p^2 = 0.31
- FRN validity main effect: eta_p^2 = 0.12
- Theta power validity main effect: eta_p^2 = 0.14
- Theta power social context x validity interaction: eta_p^2 = 0.071
- Forgetfulness-accuracy correlation (high validity): r = -0.793
- tau_CK-accuracy correlation (high validity): r = 0.463

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (probabilistic positive/negative feedback on button press) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus-action mapping (which button press is correct for each picture stimulus) [non-social] |

## Algorithmic level

**Winning model:** M7g: RP + RLF + CK with validity-dependent learning rate decay (alpha_0_pos, alpha_0_neg, theta_100%, theta_80%, theta_50%, f, alpha_CK, tau_CK); 8 free parameters

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning (with working memory decay and choice perseverance components)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_0_pos: initial learning rate for positive feedback (0 <= alpha_0_pos <= 1); audience 95% HDI [0.32, 0.76], alone [0.20, 0.57]
- alpha_0_neg: initial learning rate for negative feedback (0 <= alpha_0_neg <= 1); audience 95% HDI [0.15, 0.40], alone [0.08, 0.31]
- theta_100%: learning rate decay for high-validity condition (0 <= theta <= 5); audience [0.02, 0.45], alone [0.06, 0.47]
- theta_80%: learning rate decay for medium-validity condition; audience [0.12, 0.50], alone [0.00, 0.21]
- theta_50%: learning rate decay for low-validity condition; audience [0.006, 0.44], alone [0.02, 0.39]
- f: forgetting parameter (0 <= f <= 1); audience [0.10, 0.29], alone [0.23, 0.58]; **between-context difference 95% HDI [-0.41, -0.01] (significant)**
- alpha_CK: choice kernel learning rate (0 <= alpha_CK <= 1); audience [0.10, 0.18], alone [0.08, 0.21]
- tau_CK: sensitivity to CK value differences (0 <= tau_CK <= 10); audience [2.00, 2.63], alone [1.13, 1.93]; **between-context difference 95% HDI [0.29, 1.33] (significant)** [S]

**Update rule (LLM generated):**

```text
Methods 'Model-based analysis' (pp. 13–14): RP update Eq. (4): V_{c, t} = V_{c, t−1} + α_pos · (R_{t−1} − V_{c, t−1}), if R_{t−1} > 0; V_{c, t} = V_{c, t−1} + α_neg · (R_{t−1} − V_{c, t−1}), if R_{t−1} < 0; forgetting Eqs. (5)–(6): V_t(L) = V_{t−1}(L) · (1 − f)^{delay_{t−1}}, V_t(R) = V_{t−1}(R) · (1 − f)^{delay_{t−1}}; choice kernel Eqs. (7)–(8): CK_{c, t} = CK_{c, t−1} + α_CK · (1 − CK_{c, t−1}), CK_{uc, t} = CK_{uc, t−1} + α_CK · (0 − CK_{uc, t−1}); learning-rate decay Eq. (10): α_t = α_0 e^{−θ·t/10}; choice Eq. (3): P_t(L) = 1 / (1 + e^{−τ·(V_t(L) − V_t(R))}) (with the CK analogue Eq. 9 using τ_CK)
```

**Social parameter(s):** tau_CK (choice kernel sensitivity/choice perseverance) and f (forgetfulness) -- these parameters significantly differed between social presence and alone conditions. tau_CK [S] was higher under social observation, indicating greater reliance on choice history. f was lower under social observation, indicating reduced forgetting of learned values (enhanced working memory). Neither parameter is inherently social in the model; they become social parameters by virtue of being modulated by social context.

**Social parameter, fitted value:** tau_CK (range 2.00–2.63)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 (RW) | Rescorla-Wagner | 2 | LOOIC |
| M2 (RP) | Reward-Punishment | 3 | LOOIC |
| M3 (RLF) | Forgetful RL | 3 | LOOIC |
| M4 (CK) | Choice Kernel | 3 | LOOIC |
| M5 (RP+RLF) | Hybrid RP+RLF | 4 | LOOIC |
| M6 (RP+CK) | Hybrid RP+CK | 4 | LOOIC |
| M7 (RP+RLF+CK) | Hybrid RP+RLF+CK | 5 | LOOIC |
| M7b (M7 + validity-mod alpha) | Hybrid RP+RLF+CK | 11 | LOOIC |
| M7c (M7 + validity-mod tau) | Hybrid RP+RLF+CK | 8 | LOOIC |
| M7d (M7 + validity-mod f) | Hybrid RP+RLF+CK | 8 | LOOIC |
| M7e (M7 + validity-mod alpha_CK) | Hybrid RP+RLF+CK | 8 | LOOIC |
| M7f (M7 + validity-mod tau_CK) | Hybrid RP+RLF+CK | 8 | LOOIC |
| M7g (M7 + validity-mod theta) | Hybrid RP+RLF+CK | 8 | LOOIC |

**Comparison metric:** LOOIC (leave-one-out information criterion)

**Fitting method:** individual-level-fit (hierarchical Bayesian analysis with MCMC; group-level priors constraining individual parameters)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (EEG study)

**Analysis type:** N/A (EEG, not neuroimaging; scalp-level ERP and time-frequency analyses)

**Contrasts:**

- CRN: correct-response negativity at FCz (-50 to 50 ms), social context x learning stage interaction (high-validity: audience late > early, eta_p^2 = 0.21)
- ERN: error-related negativity at FCz (-50 to 50 ms), learning stage main effect (late > early, eta_p^2 = 0.35), validity main effect (high and medium > low, eta_p^2 = 0.31)
- FRN: feedback-related negativity at FCz (peak-to-peak 150-350 ms), validity main effect (low > high, eta_p^2 = 0.12)
- Theta power: 4-7 Hz at FCz (100-300 ms post-feedback), social context x validity interaction (audience < alone in high-validity, eta_p^2 = 0.071)

**Key regions:** Fronto-central scalp region (FCz electrode) for all ERP components (CRN, ERN, FRN) and theta oscillatory activity. Social presence enhanced CRN in late learning stage (high validity), and reduced theta power in high-validity condition, consistent with shift from external feedback processing to internal performance monitoring.

### Peak coordinates (MNI)

N/A -- EEG study, no MNI/Talairach coordinates applicable. Scalp electrode: FCz.

## Study methodology, limitations and future directions

**Study design:** experiment (social presence (audience/observation vs alone) crossed with feedback validity)

**Field of study:** Neuroscience

**Method:** EEG / behavioral / computational modeling

**Population:** healthy adults (M=22.91)

**Sample size:** N = 47 (23 alone context [11 males], 24 audience context [12 males]); mean age = 22.91 years (SD = 2.01). Note: various exclusions for specific analyses -- 7 participants excluded from RT and CRN/ERN analyses due to technical issues; 4 additional excluded from CRN/ERN for insufficient trials; 4 excluded from FRN for insufficient trials.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted parameters were compared between audience and alone contexts: choice perseverance (τ_CK) was higher and forgetting (f) lower under social observation, indicating enhanced choice perseverance and working memory with social presence.)

**Code / repository:** [https://github.com/Bonnie-bing/](https://github.com/Bonnie-bing/)

**Limitations (from the paper):**

- Sample size was relatively small for a between-subjects design
- replication in larger samples is necessary
- a programming issue caused a subset of trials for one stimulus to deviate from intended feedback contingencies during the late learning stage
- computational modeling focused solely on choice behavior rather than jointly incorporating choice, reaction time, and EEG data
- the study examined evaluative presence rather than mere physical presence, and these may exert qualitatively distinct influences on behavior and neurocognitive processes
- individual differences in social anxiety were not assessed or controlled for
- both contextual and individual variability may elicit distinct motivational states in response to social presence

**Future directions (from the paper):**

- Replication in larger samples is therefore necessary to assess the robustness and generalizability of the current findings.
- Future work should employ more integrative modeling frameworks that jointly incorporate choice, reaction time, and EEG data to more fully characterize the underlying cognitive processes and their neural correlates.
- Recent research suggests that evaluative and physical presence may exert qualitatively distinct influences, underscoring the need for future studies to directly compare these social contexts in human instrumental learning paradigms.
- Incorporating standardized assessments of social anxiety in future research would help clarify whether, and to what extent, these individual differences modulate the impact of social presence.
- These results underscore the context-dependent utility of choice perseverance and highlight the need for future research to determine whether individuals can strategically override this heuristic in dynamically changing environments.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; source+target+context |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM confidence -- borderline case; social presence modulates non-social learning rather than constituting social learning per se
- learning_mode: MEDIUM confidence -- classified as non-social learning moderated by social context; could be argued that the social observation context makes this "learning in a social context"
- model_mb_mf: HIGH confidence -- clearly model-free RL
- social_param: MEDIUM confidence -- tau_CK and f are not inherently social parameters; they are standard RL parameters that differ across social context conditions

## Task figure

![Task figure](../task_figures/a3bad33b1442f406f.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3bad33b1442f406f_s1` · [Open this study on the review website](../index.html#paper/huang2025a)
