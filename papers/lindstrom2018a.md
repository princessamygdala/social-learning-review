# Haaker & Olsson (2018)

**A common neural network differentially mediates direct and social fear learning**

Lindström, B., Haaker, J., & Olsson, A. (2018). A common neural network differentially mediates direct and social fear learning. *NeuroImage*, *167*, 121--129. https://doi.org/10.1016/j.neuroimage.2017.11.039

2018 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2017.11.039](https://doi.org/10.1016/j.neuroimage.2017.11.039)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Direct and observed threat learning proceeded at the same rate, were captured by the same learning model with matching parameters, and engaged a common amygdala, insula, and cingulate network. The difference was in how that network was driven: information about the aversive event entered through the amygdala when experienced directly and through the anterior insula when observed, so social threat learning routes through an empathic entry point into an otherwise shared system.

**Research question (LLM generated):** Whether learning to fear something by watching it happen to another person uses the same neural mechanism as learning it through one's own aversive experience.

**Study focus (LLM generated):** Social fear learning / observational fear conditioning -- comparing direct (Pavlovian) and social (observational) fear learning within the same participants, examining shared and unique neural and computational mechanisms.

**Task description:** Participants underwent two counterbalanced fear learning phases (direct and social). In the direct phase, one colored square (CS+) was paired with electric shock (50% reinforcement) with contingency reversal after 24 trials. In the social phase, participants watched videos of a demonstrator viewing colored squares, where the CS+ was followed by the demonstrator receiving a shock (50% reinforcement, with reversal). Participants reported US expectancy (yes/no) at each CS onset.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed aversive outcome (shock to demonstrator) |
| Target (learns about) | World; CS-US contingency / threat value of conditioned stimuli |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | λ (associability sensitivity), β (softmax temperature) |
| Y, fit to | Choice behavior (binary shock expectancy ratings) |

## Computational level

**Players:** Single agent (participant), single target (male demonstrator in video)

**Agent constellation:** Dyadic-observation (In the social fear-learning phase, the participant passively watches pre-recorded videos of a single male demonstrator viewing colored squares and reacting to shocks; the demonstrator does not respond to or interact with the participant, fitting Dyadic-observation. (The direct/Pavlovian phase within the same study is non-social/individual, but the manifest study_id covers the paper's overall social-learning comparison, for which the demonstrator-observation phase is the socially defining feature.))

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Social threat and fear; Observational learning

**Agent goal:**

- Prediction: Predicting on each CS presentation whether an electric shock will follow, either to oneself (direct phase) or to the demonstrator (social phase), reported as a yes/no US-expectancy button press.
- Evaluation: Assigning and updating aversive value to the two colored squares across an unsignalled contingency reversal, with a hybrid Rescorla-Wagner/Pearce-Hall associability term gating how fast that value changes.

**Partner type:** human (A male demonstrator filmed receiving electric shocks (visible electrode, arm twitch, blink); presented as a real person on video, not an animation or algorithm.)

**Setting:** lab

**Stimuli:** Colored squares (CS), electric shock (direct US), videos of demonstrator receiving shock (social US), binary yes/no expectancy ratings

**Keywords:** Fear conditioning, Social learning, fMRI, DCM, Amygdala, Associability

### Main results and effect sizes

- Robust fear learning across both phases (main effect of CS: chi-squared(1) = 26.8, p < 0.00001); no difference between direct and social phases (phase main effect: p = 0.6; CS x phase interaction: p = 0.75)
- Hybrid model fit shock expectancy well (Wilcoxon V = 225, p < 0.0001); fit did not differ between phases (V = 205, p = 0.74)
- Model parameters (tau and beta) did not differ between phases (tau: V = 190, p = 0.99; beta: V = 193, p = 0.67)
- Conjunction CS+>CS-: left amygdala overlap (p(SVC) = 0.04, t = 2.8)
- Conjunction US>noUS: bilateral amygdala (left: p(SVC) < 0.001, t = 5.35; right: p(SVC) < 0.001, t = 7.43), bilateral AI (left: p(SVC) < 0.001, t = 6.58; right: p(SVC) < 0.001, t = 5.67), dorsal ACC (p(WB-FWE) < 0.001, t = 7.95)
- Conjunction associability: right AI (p(SVC) = 0.009, t = 4.25)
- Amygdala associability in direct phase only (left: p(SVC) < 0.001, t = 5.78; right: p(SVC) = 0.001, t = 4.78)
- Social phase: AI-TPJ connectivity stronger than direct (p(unc) < 0.001, t = 4.39)
- DCM: Direct phase -- amygdala as US input (xp = best); associability gates amygdala-to-ACC (model 8, xp = 0.65). Social phase -- AI as US input; associability gates AI-to-amygdala and amygdala-to-ACC (model 10, xp = 0.42)
- Empathy ratings positively linked to AI activity during social US (largest p(SVC) = 0.008, smallest t = 4.67)

**Effect sizes:**

- No Cohen's d, r-squared, or eta-squared reported. Effect sizes are t-values and exceedance probabilities from DCM comparison. No standardized effect sizes provided for behavioral results beyond chi-squared and Wilcoxon V statistics.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | outcome (observed shock / aversive US) [social] |
| Target type | world (CS-US contingency) [non-social] |
| Target content | stimulus (conditioned stimulus threat value) [non-social] |

## Algorithmic level

**Winning model:** Hybrid Rescorla-Wagner/Pearce-Hall model (2 free params: lambda [associability sensitivity], beta [softmax temperature])

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with dynamic associability (attention-gated learning rate)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- lambda (0 <= lambda <= 1): free parameter determining sensitivity of stimulus-specific associability alpha to absolute prediction error on previous trial. Mean fitted value not explicitly reported in accessible text (values used for fMRI regressors were group averages but specific numbers not stated in extracted text).
- beta (0 < beta <= 1): softmax temperature parameter. Mean fitted value not explicitly reported.
- Q values initialized to 0.5; associability initialized to 0.5.

**Update rule (LLM generated):**

```text
Supplement 'Estimation of the Hybrid model', Eqs. [2]-[4] (equations are Word OMML objects, read from the .docx): Q_i(t+1) = Q_i(t) + α_i(t) δ(t) [2]; δ(t) = R(t) − Q_i(t) [3]; α_i(t) = λ|δ(t−1)| + (1 − λ) α_i(t−1) [4] ['λ (0 ≤ λ ≤ 1) is a free parameter that determines the sensitivity of the stimulus specific associability, α_i to the absolute prediction error on the previous trial'; Q and α initialized to 0.5]; response: P(Y_est) = e^{Q_i(t)/β} / Σ_{j=1}^{2} e^{Q_j(t)/β} [5]
```

**Social parameter(s):** No explicitly social parameter in the learning model. The same model with the same parameters was fit separately to direct and social phases. The social distinction emerges at the neural level (DCM), not at the computational model level.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid RW-PH model (softmax) | Hybrid RW/PH | 2 | AIC |
| Hybrid RW-PH model (logistic) | Hybrid RW/PH | 2 | AIC |

**Comparison metric:** AIC (for learning model); Bayesian random effects model comparison with exceedance probabilities (for DCM)

**Fitting method:** Individual-level fit (MLE per subject, BFGS optimization). For fMRI parametric regressors, group-average parameters were used to generate trial-by-trial regressors.

**Fitted data:** Choice behavior (binary shock expectancy ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from hybrid model: associability and prediction error as parametric modulators of US onset), PPI (generalized PPI for connectivity), DCM (dynamic causal modeling for effective connectivity)

**Analysis type:** Both (ROI with SVC for amygdala and AI a priori regions; whole-brain corrected for ACC and other regions; exploratory whole-brain at p < 0.001 uncorrected)

**Contrasts:**

- CS+ > CS- conjunction (direct AND social): left amygdala
- US > no US conjunction (direct AND social): bilateral amygdala, bilateral AI, dorsal ACC
- Associability conjunction (direct AND social): right AI
- Associability direct only: bilateral amygdala
- Social > Direct US connectivity (gPPI from AI): right TPJ
- DCM: US input and associability gating models

**Key regions:** ACC, TPJ, insula, AI, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** amygdala, insula, ACC, STS, TPJ, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left amygdala | -20 | -2 | -14 |
| Left amygdala | -20 | -2 | -16 |
| Right amygdala | 28 | 2 | -18 |
| Left AI | -36 | 14 | -12 |
| Right AI | 32 | 24 | -2 |
| Dorsal ACC | 0 | 28 | 24 |
| Right AI | 36 | 16 | -10 |
| Left amygdala | -24 | 0 | -16 |
| Right amygdala | 18 | -2 | -14 |
| Left amygdala | -20 | -6 | -14 |
| Right amygdala | 30 | -2 | -18 |
| Left AI | -42 | -8 | 6 |
| Right AI | 42 | -8 | -6 |
| Right TPJ | 56 | -56 | 38 |
| Temporal Inferior gyrus L | -48 | -50 | 6 |
| Temporal Pole Mid R | 62 | -36 | 24 |
| Hippocampus L | -42 | 22 | -10 |
| Anterior Cingulate R | 0 | 28 | 24 |
| Caudate R | 4 | -20 | -2 |
| Temporal gyrus Mid R | 66 | -42 | 20 |
| OFC post R | 36 | 16 | -10 |
| Frontal Inf Tri R | 58 | 14 | 20 |

## Study methodology, limitations and future directions

**Study design:** experiment (direct (Pavlovian) vs social (observational) fear-learning phase, with CS-US contingency reversal)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=22.8)

**Sample size:** N = 27 (28 recruited, 1 excluded for aborting experiment; 15 female; mean age = 22.8, SD = 3.33); all underwent both direct and social phases (within-subjects)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Parameters tau and beta did not differ between direct and social phases; the associability signal correlated with amygdala (direct) and anterior insula (both) and gated network connectivity differently by modality in DCM.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the study focused on three ROIs based on prior literature and found no additional social-specific regions, but other regions may contribute
- overlapping macrolevel BOLD activations do not necessarily imply overlap in neuronal populations or mechanisms
- the within-subjects design (experiencing both phases) may have enhanced similarity between direct and social learning relative to what would be found between subjects
- perceived self-relevance of the social phase (risk of getting shocked oneself) might inflate overlap
- DCM provides schematic rather than definitive account of information flow.

**Future directions (from the paper):**

- Comparison with a between subjects design could address this possibility, although such designs might be problematic for other reasons.
- Whether the amygdala and insular cortex subserve similar roles in social fear learning is presently unknown.
- These findings may provide important insights into the learning mechanisms underlying the etiology of a variety of common psychological dysfunctions, such as phobias, post-traumatic stress syndrome, and other anxiety-related disorders.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM -- lambda and beta described but mean fitted values not explicitly reported in text
- effect_size: LOW -- no standardized effect sizes (d, r, eta-squared) reported for behavioral comparisons; only chi-squared, Wilcoxon V, and t-values from fMRI
- social_param: HIGH -- confirmed no social-specific parameter in the model

## Task figure

![Task figure](../task_figures/a661fc88f8387f952.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a661fc88f8387f952_s1` · [Open this study on the review website](../index.html#paper/lindstrom2018a)
