# Atlas et al. (2016)

**Instructed knowledge shapes feedback-driven aversive learning in striatum and orbitofrontal cortex, but not the amygdala**

Atlas, L. Y., Doll, B. B., Li, J., Daw, N. D., & Phelps, E. A. (2016). Instructed knowledge shapes feedback-driven aversive learning in striatum and orbitofrontal cortex, but not the amygdala. *eLife*, *5*, e15192. https://doi.org/10.7554/eLife.15192

2016 · peer-reviewed journal · [DOI: 10.7554/eLife.15192](https://doi.org/10.7554/eLife.15192)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Verbal instruction and direct experience are not integrated everywhere. Striatal and ventromedial prefrontal value signals were revised as soon as participants were told about a reversal, while the amygdala continued to follow reinforcement history. Socially transmitted knowledge updates some learning systems and bypasses others, which helps explain why knowing a threat is gone does not abolish the reaction to it.

**Research question (LLM generated):** Whether being told about a change in contingencies revises feedback-driven aversive learning throughout the brain or only in part of it.

**Study focus (LLM generated):** Learning from instructions / instructed aversive learning; how socially-conveyed verbal instructions modulate feedback-driven fear conditioning and reversal learning

**Task description:** Participants performed Pavlovian fear conditioning with serial reversals (3 reversals, 4 blocks of 20 trials). One image (CS+) was paired with mild electric shock at 30% reinforcement rate; the Instructed Group was informed about initial contingencies and told when reversals occurred, while the Uninstructed Group learned from reinforcement alone.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (experimenter); verbal instructions about contingencies and reversals. World; aversive reinforcement (electric shock). |
| Target (learns about) | World; cue-outcome contingency (which face predicts shock). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, ρ |
| θ, social parameter | ρ |
| Y, fit to | skin conductance responses (SCR) |

## Computational level

**Players:** Multi-agent (experimenter provides instructions), single agent (participant) with between-groups design (Instructed Group n=30, 20 learners; Uninstructed Group n=40, 20 learners)

**Agent constellation:** Individual [medium confidence] (Participants perform Pavlovian fear conditioning with serial reversals alone; the Instructed Group additionally receives verbal instructions about contingencies/reversals from the experimenter, but this is a one-way informational input rather than a live interactive social partner or target within the task itself, so coded as Individual with socially-conveyed instruction as a manipulated factor (flagged per spec's note on automated/non-interactive 'social agent' sources).)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Learning strategies, modalities and selection; Instruction and teaching; Social threat and fear; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting whether the currently presented image (CS+ vs CS-) will be followed by shock, expressed as expected value trajectories fitted to skin conductance responses.
- Rule acquisition: Acquiring and revising the current cue-shock contingency rule (which of the two images is the CS+) across three serial reversals, either from verbal instruction or from reinforcement history alone.

**Partner type:** human (Experimenter-provided instructions about contingencies and reversals delivered on screen; no interacting partner within the task itself.)

**Setting:** lab

**Stimuli:** Angry male faces (Ekman set), mild electric shock (US), verbal/text instructions about contingencies

### Main results and effect sizes

- Both groups showed differential SCRs that reversed with contingency changes (CS+ > CS-; β = 0.04, t = 5.82, p < 0.0001)
- Differential responses were larger in the Instructed Group than Uninstructed Group (β = 0.03, t = 3.98, p = 0.0002)
- Instructions immediately updated SCR before reinforcement (β = 0.04, t(19) = 3.50, p = 0.0024)
- Instructed reversal parameter ρ = 0.943 in Instructed Group vs. ρ = 0.0 in Uninstructed Group; group difference t(38) = 6.53, p < 0.0001
- Amygdala tracked feedback-driven EV in both groups (bilateral: t(1,19) = 4.21, p = 0.0005) but did NOT update with instructions
- Striatum and VMPFC/OFC tracked instruction-based EV in the Instructed Group
- DLPFC showed greater activation in Instructed Group; DLPFC response to instructions correlated with instructed reversals in putamen and VMPFC/OFC

**Effect sizes:**

- SCR differential responding: β = 0.04, t = 5.82
- Group difference in SCR: β = 0.03, t = 3.98
- Instructed reversal on SCR: β = 0.04, t(19) = 3.50
- ρ group difference: t(38) = 6.53
- Amygdala feedback-driven EV (bilateral): t(1,19) = 4.21
- ROI Region effect (Uninstructed): F(2,40) = 5.13
- ROI Region effect (Instructed): F(2,40) = 6.49
- VMPFC/OFC instruction-based EV: t(1,19) = -2.61
- Feedback vs. instruction EV Region effect: F(2,40) = 3.76
- Amygdala feedback > instruction: t(1,19) = 2.57
- VMPFC/OFC instructed reversal: t(1,19) = -4.82

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (experimenter) [social] |
| Source content | action/policy (verbal instructions about contingencies and reversals) [social] |
| Target type | world [non-social] |
| Target content | state (cue-outcome contingency; which stimulus predicts shock) [non-social] |

## Algorithmic level

**Winning model:** Modified Rescorla-Wagner with instructed reversal parameter (α, ρ; 2 free params). V_{n+1}(x) = V_n(x) + α·δ_n; upon instruction: V_{n+1}(x_a) = ρ·V_n(x_b) + (1-ρ)·V_n(x_a)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): Instructed Group across-subjects = 0.061; Uninstructed Group across-subjects = 0.042; Instructed within-subjects M = 0.07 (SD = 0.09); Uninstructed within-subjects M = 0.11 (SD = 0.22)
- ρ (instructed reversal parameter) [S]: Instructed Group across-subjects = 0.943; Uninstructed Group across-subjects = 0.0; Instructed within-subjects M = 0.69 (SD = 0.32); Uninstructed within-subjects M = 0.10 (SD = 0.25)

**Update rule (LLM generated):**

```text
Eqs. (1)-(2), Materials and methods 'Feedback-driven learning model' (eLife 5:e15192, p. 20): V_{n+1}(x_n) = V_n(x_n) + α δ_n (1); δ_n = r_n − V_n(x_n) (2) ['where r = 1 for shock, r = 0 for no shock, n denotes the current trial, and δ = prediction error (PE), and V = EV'; V_0 = 0.5]
```

**Social term (LLM generated):**

```text
Eqs. (3)-(4), 'Instruction-based learning model' (p. 21): at the time of instructions, V_{n+1}(x_a) = ρ · V_n(x_b) + (1 − ρ) · V_n(x_a) (3); V_{n+1}(x_b) = ρ · V_n(x_a) + (1 − ρ) · V_n(x_b) (4) ['Thus if ρ = 0, each cue retains its value, whereas if ρ = 1, cue x_a acquires the value of cue x_b']
```

**Social parameter(s):** ρ (instructed reversal parameter): determines the extent to which expected value reverses upon verbal instruction delivery. ρ = 1 means EVs of two CSs swap completely; ρ = 0 means no effect of instructions (pure experiential model).

**Social parameter, fitted value:** ρ = 0.69 (SD = 0.32)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard Rescorla-Wagner (feedback-driven) | Rescorla-Wagner | 1 | Deviance (sum of squared errors) |
| Modified Rescorla-Wagner with instructed reversal parameter ρ | Rescorla-Wagner | 2 | Deviance (sum of squared errors) |

**Comparison metric:** Deviance (sum of squared errors from mixed-effects linear regression)

**Fitting method:** group-level-fit (across-subjects mixed effects analysis with fixed learning parameters, varying slopes) AND individual-level-fit (within-subjects analysis for each participant separately). Maximum likelihood estimation via Matlab's fminsearch.

**Fitted data:** skin conductance responses (SCR)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) AND univariate GLM (task-based event-related GLM for instructed reversal analysis)

**Analysis type:** both (ROI-based analyses using a priori amygdala, striatum, VMPFC/OFC ROIs; AND whole-brain voxel-wise FDR-corrected analyses)

**Contrasts:**

- Feedback-driven EV parametric modulator at CS onset (Uninstructed Group)
- Instruction-based EV parametric modulator at CS onset (Instructed Group)
- Direct comparison: feedback-driven EV vs. instruction-based EV within Instructed Group
- CS x Phase interaction (pre- vs. post-instruction reversal)
- Main effect of CS without interaction (previous CS+ > previous CS-)
- Between-groups contrast across all CS trials (Instructed > Uninstructed)
- Brain-behavior correlation: ρ parameter with instructed reversal neural effect
- DLPFC instruction response correlated with instructed reversal effect

**Key regions:** VS, caudate, putamen, striatum, vmPFC, mPFC, dlPFC, OFC, dACC, ACC, insula, amygdala, MFG, thalamus

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, striatum, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left DLPFC (middle frontal gyrus) | -43 | 43 | 21 |
| Right putamen (DLPFC correlation) | 24 | 8 | 11 |
| VMPFC/mOFC (DLPFC correlation) | -5 | 40 | -17 |
| VMPFC/OFC ROI (functionally defined from shock deactivation) | -6 | 38 | -16 |

## Study methodology, limitations and future directions

**Study design:** experiment (verbal instruction about contingencies/reversals (Instructed vs Uninstructed group) in Pavlovian fear conditioning with serial reversals)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=22.1)

**Sample size:** N = 68 total (46 female; mean age = 22.1, SE = 0.42); Instructed Group n = 30 (20 learners), Uninstructed Group n = 40 (20 learners, 2 excluded from original 40, leaving 38). Primary analyses restricted to 20 learners per group (n = 40 total for main analyses).

**Publication type:** peer-reviewed journal

**Preregistered:** No / Not reported

**Role of modeling:** outcome / biomarker (The instructed-reversal parameter r differed between the Instructed and Uninstructed groups, capturing that expected value/SCR reversed almost entirely in response to instructions in the Instructed group but only through experienced reinforcement in the Uninstructed group.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge that much of the activity in amygdala and striatum may reflect associability and PE rather than EV, and these signals are confounded in the current design due to algebraic collinearity
- the current task cannot fully distinguish EV, PE, and associability signals in amygdala and striatum
- it is unclear whether instruction-based effects are uniquely human or have parallels in other species
- the study used language-based instructions and it is unknown whether non-verbal instruction would produce similar effects
- minimizing dropout in OFC/VMPFC reduced parietal cortex coverage
- the study did not use a full 2x2 design (instructed vs. uninstructed x initial learning vs. reversals)
- pupillometry data were corrupted for most participants and could not be analyzed

**Future directions (from the paper):**

- A key next step is to find out whether this distinction between the two types of learning signals (those that can be updated by instructions and those that cannot) is specific to humans.
- While the current study relied upon language, there are other methods that could be used to explore this issue in animals.
- Knowing that the human brain has a specialized threat detection system that is less sensitive to instructions could help us to understand and treat anxiety disorders, and Atlas et al. hope to test this possibility directly in the future.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- `eligibility_flag`: MEDIUM — instructions are socially conveyed but learning target is non-social; borderline social learning
- `coordinates_peak`: MEDIUM — only 4 peak coordinates reported in main text; full tables are in online figure supplements (source data) hosted at eLife, not in a downloadable supplement PDF
- `model_comparison_metric`: LOW — deviance reported but no formal model comparison (BIC/AIC/BMS)
- `model_mb_mf`: MEDIUM — classified as MF with instruction override; the ρ parameter could be viewed as a model-based component but the authors frame it as a modification of MF RW
- `wc_guidelines` Rule 7: MEDIUM — models were compared via deviance but without formal information criterion

## Task figure

![Task figure](../task_figures/a5b2c0aa182d22e77.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a5b2c0aa182d22e77_s1` · [Open this study on the review website](../index.html#paper/atlas2016a)
