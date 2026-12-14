# Vahedi et al. (2025)

**Altered reward processing in obsessive-compulsive disorder: Insights from active and observational learning**

Vahedi, J., Bahic, A., Chaliani, I., Schilbach, L., Ciupka-Schon, B., Bellebaum, C., Pietrowsky, R., & Peterburs, J. (2025). Altered reward processing in obsessive-compulsive disorder: Insights from active and observational learning. *Psychophysiology*, *62*, e70142. https://doi.org/10.1111/psyp.70142

2025 · peer-reviewed journal · [DOI: 10.1111/psyp.70142](https://doi.org/10.1111/psyp.70142)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Tags: EEG · neural, Clinical or lesion, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Patients learned less well and switched choices more in both the active and the observational versions of the task, and their feedback-locked brain response was blunted overall, with the reduction concentrated on positive outcomes during their own choices. The difficulty appears to lie in a general dampening of reward-related feedback evaluation rather than in anything specific to learning from another person, since the observational condition showed no additional deficit and no clear prediction error signal in either group.

**Research question (LLM generated):** Whether obsessive-compulsive disorder involves altered feedback processing when learning from one's own choices, from watching someone else, or both.

**Study focus (LLM generated):** Observational learning; feedback learning; reward processing in OCD

**Task description:** Participants completed active and observational versions of a probabilistic feedback learning task (Frank et al., 2004). In each trial, one of three stimulus pairs (with opposing reward probabilities: 80/20, 70/30, 60/40) was presented; in the active version participants chose a stimulus and received win (+20 points) or loss (-10 points) feedback, while in the observational version they watched a previous participant's yoked choices and outcomes.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own feedback) and other (observed participant's feedback); reward outcome on chosen stimulus |
| Target (learns about) | World; stimulus-reward contingencies (reward probabilities of abstract stimuli) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+, α−, β, ε (CIPC) |
| Y, fit to | choice behavior (choice sequences and reinforcement history; BIC based on NLL predicting choices in test and transfer phases) |

## Computational level

**Players:** Single agent (participant), single observed agent (previous participant, yoked design); three diagnostic groups: OCD (n=27), SAD (n=29), HC (n=27)

**Agent constellation:** Dyadic-observation [medium confidence] (Within-subject design contrasts an active-learning condition (participant chooses stimuli themselves; no social partner, i.e. Individual) with an observational-learning condition (yoked design: participant passively watches a single previous participant's choices and feedback, indicated by a hand cursor, with no reciprocal exchange back to that other participant). Coded as Dyadic-observation to reflect the study's defining social manipulation (the observational arm); the active arm alone would be Individual.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning

**Agent goal:**

- Prediction: Predicting which stimulus of each pair is the more rewarded one, given 80/20, 70/30 and 60/40 reward contingencies, and applying that knowledge in subsequent test blocks.
- Evaluation: Updating stimulus values from win and loss feedback, with the winning models for both active and observational learning including separate learning rates, and trial-wise prediction errors regressed against FRN amplitude.

**Partner type:** human (In the observational version participants watched the choices of a previous (real) participant, indicated by a hand symbol in a yoked design; the observed performance was replayed rather than live.)

**Setting:** lab

**Stimuli:** Modified Japanese characters (abstract), binary feedback (win +20 / loss -10 points)

**Keywords:** agency, FRN/RewP, learning, obsessive–compulsive disorder, performance monitoring, prediction error

### Main results and effect sizes

- OCD patients showed generally impaired task performance across active and observational learning compared to HCs (b = 0.73, 95% CI = 0.15 to 1.31, z = 2.47, p = .014)
- OCD patients showed increased choice shifting (indecisiveness) compared to HCs (b = -0.47, z = -2.48, p = .013)
- FRN amplitudes generally attenuated (more positive) in OCD vs. HCs (b = -2.87, t = -4.60, p = .012)
- Enhanced FRN valence coding (loss-win) for active vs. observational learning in OCD vs. HCs (b = 2.10, t = 2.61, p = .011), driven by more positive FRN for wins in OCD (b = -4.55, t = -3.23, p = .004)
- FRN coded both positive PE (b = 4.33, t = 3.14, p = .003) and negative PE (b = -3.16, t = -3.43, p = .002) during active but not observational learning
- ERN/CRN amplitudes did not differ between OCD and HCs
- Model-based ΔQ predicted ERN amplitudes (b = 0.63, t = 2.22, p = .034)
- Adding SPE as predictor increased variance explained (conditional R^2 from 0.225 to 0.280, ΔBIC = 1520)

**Effect sizes:**

- Task performance OCD vs. HC: b = 0.73 (95% CI = 0.15 to 1.31)
- Choice shifting OCD vs. HC: b = -0.47 (95% CI = -0.85 to -0.10)
- FRN attenuation OCD vs. HC: b = -2.87 (95% CI = -5.11 to -0.64)
- FRN valence coding agency interaction OCD vs. HC: b = 2.10 (95% CI = 0.50 to 3.70)
- FRN win amplitude OCD vs. HC (active): b = -4.55 (95% CI = -7.36 to -1.74)
- Model-based FRN positive PE (active): b = 4.33 (95% CI = 1.17 to 7.50)
- Model-based FRN negative PE (active): b = -3.16 (95% CI = -5.27 to -1.04)
- ΔQ on ERN: b = 0.63 (95% CI = 0.05 to 1.22)

### Source and target

- Learning from own and observed (vicarious) probabilistic feedback about stimulus-reward contingencies

## Algorithmic level

**Winning model:** RL with dual LRs (α+, α−), inverse temperature (β), CIPC parameter (ε); 4 params

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** PE learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+ (positive learning rate): learning rate for positive feedback (win)
- α− (negative learning rate): learning rate for negative feedback (loss)
- β (inverse temperature): governs choice stochasticity via softmax
- ε (CIPC parameter): updates Q-values in absence of external feedback during test trials
- No fitted mean values reported in main text

**Social parameter(s):** None explicitly. The same RL model was fitted separately to active and observational learning data; no social-specific parameter was included within the model itself.

### Model comparison

Details in Supplement (not accessible). The paper states "we fitted different reinforcement learning (RL) models" and that the winning model "outperformed models which assumed static or decaying action values in the absence of feedback." Exact list of competing models not available in main text.

**Comparison metric:** BIC (Bayesian information criterion)

**Fitting method:** individual-level-fit (fitted using fmincon in MATLAB to each participant's choice sequence and reinforcement history)

**Fitted data:** choice behavior (choice sequences and reinforcement history; BIC based on NLL predicting choices in test and transfer phases)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (EEG study; model-based ERP analysis with parametric regressors from RL model)

**Analysis type:** N/A (no neuroimaging; EEG scalp-level analysis only)

**Contrasts:**

- FRN: loss vs. win feedback × agency (active vs. observational) × group (OCD vs. HC vs. SAD)
- FRN model-based: SPE × feedback valence × agency × group
- ERN/CRN: incorrect vs. correct × learning status (pre- vs. post-learning) × group
- ERN/CRN model-based: ΔQ × learning status × group

**Key regions:** AI

### Peak coordinates (MNI)

N/A — EEG study with no source localization; no MNI/Talairach coordinates reported

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** EEG

**Population:** mixed (18–65)

**Sample size:** N = 83 (27 HC, 27 OCD, 29 SAD); ages 18-65; mean age HC = 32.93 (SD = 12.40), OCD = 32.37 (SD = 9.88), SAD = 31.55 (SD = 11.34)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Patients with comorbid disorders were included, which may confound group effects
- most patients were on medication at time of testing
- estimates of trait anxiety were not collected across the whole sample
- subgroup analyses for medication-free patients could not be conducted due to high medication rates
- the observed effects may not be driven solely by OCD or SAD psychopathology
- OCI-R and BDI-II scores were moderately positively correlated making it difficult to disentangle OC- and depression-related contributions

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- all_models_tested: LOW — full list only in supplement, not accessible
- model_params (fitted values): LOW — mean fitted values reportedly in supplement only
- wc_rule3: MEDIUM — simulation mentioned as being in supplement but not verifiable
- wc_rule5: MEDIUM — parameter recovery mentioned as being in supplement but not verifiable
- wc_rule6: MEDIUM — model recovery status unknown, likely in supplement
- wc_rule8: MEDIUM — validation details likely in supplement

## Task figure

![Task figure](../task_figures/a6f1e0378e031c979.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a6f1e0378e031c979_s1` · [Open this study on the review website](../index.html#paper/vahedi2025a)
