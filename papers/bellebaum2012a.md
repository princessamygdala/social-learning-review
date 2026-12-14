# Bellebaum et al. (2012)

**The neural coding of expected and unexpected monetary performance outcomes: Dissociations between active and observational learning**

Bellebaum, C., Jokisch, D., Gizewski, E. R., Forsting, M., & Daum, I. (2012). The neural coding of expected and unexpected monetary performance outcomes: Dissociations between active and observational learning. *Behavioural Brain Research*, *227*(1), 241–251.

2012 · peer-reviewed journal · [DOI: 10.1016/j.bbr.2011.10.042](https://doi.org/10.1016/j.bbr.2011.10.042)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Striatal prediction error signaling was much more restricted when learning by watching than when acting, while hippocampal responses to unexpected outcomes were greater for observers. Learning from observation may lean more on episodic encoding of particular events than on the incremental value updating that acting engages.

**Research question (LLM generated):** Whether prediction errors during learning by observation are represented in the same way as during learning from one's own choices.

**Study focus (LLM generated):** observational learning; active vs. observational reward learning; prediction error coding

**Task description:** Participants (active learners) chose between pairs of abstract symbols and received monetary feedback (+20c, 0c, or -20c), or (observational learners) watched a yoked active learner's choices and outcomes; both groups were tested via active test trials without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (observed person's choices and outcomes) in observational condition; self (own choices and outcomes) in active condition. Source: monetary feedback. |
| Target (learns about) | World; stimulus-reward contingencies (which Hiragana symbol has higher expected value) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), determined separately per stimulus (A, B, C) and per learning block (4 blocks) |
| Y, fit to | choice behavior (test trial accuracy used to anchor subjective values) |

## Computational level

**Players:** Single agent (participant), single target (observed "subject X" — yoked active learner); between-subjects design (15 active, 15 observational)

**Agent constellation:** Dyadic-observation [medium confidence] (Design contrasts an individual active-learning group with an observational-learning group who passively watch one yoked active learner's choices/outcomes with no exchange back; coded by the study's defining social manipulation (observation of one other agent) even though the active-learning arm alone would be Individual.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning

**Agent goal:**

- Prediction: Predicting the monetary outcome (+20c, 0c, -20c) that follows the chosen or observed symbol, yielding the expected/unexpected feedback contrast and the trial-wise prediction error regressor.
- Evaluation: Learning the expected value of each Hiragana symbol within the AB, CD and EF pairs from probabilistic monetary feedback.

**Partner type:** human (Observers watched 'subject X', the recorded choice and outcome sequence of a real active learner to whom they were yoked; the observed person was not physically present.)

**Setting:** lab

**Stimuli:** Abstract Asian symbols (Hiragana characters); monetary outcome feedback (+20 cents, 0 cents, -20 cents)

**Keywords:** Reward, Learning, Observation, Striatum, Prediction error, Orbitofrontal cortex

### Main results and effect sizes

- Unexpected vs. expected reward: right putamen activation stronger in active learners (x=28, y=6, z=4; Z=4.13); left hippocampus enhanced for observational, reduced for active learners (x=-30, y=-26, z=-12; Z=3.95 observational; x=-22, y=-26, z=-18; Z=4.31 active, reversed)
- Between-group: bilateral hippocampus stronger for observational vs. active in unexpected reward (left: Z=4.45; right: Z=3.83)
- PE parametric modulation: right putamen modulated by PE in both groups (conjunction; x=26, y=6, z=-4; Z=3.50, SVC significant); active learners showed widespread bilateral BG + medial OFC; observational learners showed only right putamen
- Active > observational PE: right anterior caudate (x=14, y=18, z=-4; Z=3.48) and bilateral medial OFC (x=6, y=46, z=-14; Z=4.47)
- No region showed stronger PE modulation for observational than active learning

**Effect sizes:**

- Between-group reward putamen: Z=3.13 (p<.005); hippocampus left: Z=4.45; right: Z=3.83; PE conjunction putamen: Z=3.50; active PE caudate: Z=3.48; active PE OFC: Z=4.47; learning ANOVA linear trend: F(1,13)=49.873; group trend: p=.074

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed "subject X" in observational; self in active) [social in observational condition; non-social in active condition] |
| Source content | outcomes (monetary reward: +20 cents, non-reward: 0 cents, punishment: -20 cents) [non-social] |
| Target type | world (stimulus-reward contingencies) [non-social] |
| Target content | stimulus (which abstract symbol yields better monetary outcome) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner: Q(t+1) = Q(t) + α · δ(t), where δ(t) = outcome(t) - Q(t). Individual α fitted per subject per stimulus per block using boundary-value algorithm. Q(1) = 0.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): individually fitted per subject, per stimulus, per block — determined by algorithm matching known subjective values at block start and end from test trial performance. No group-level mean reported.
- Q(t): subjective value, initialized at 0 cents
- δ(t): prediction error = outcome(t) - Q(t)

**Update rule (LLM generated):**

```text
Q(t + 1) = Q(t) + α δ(t), with δ being the PE and α the learning rate; δ(t) = outcome(t) − Q(t) [Section 2.5 fMRI data analysis: 'Q(t + 1) = Q(t) + ˛ı(t), with ı being the PE and ˛ the learning rate ... ı(t) = outcome(t) −Q(t)']
```

**Social parameter(s):** None explicitly. The same RW model was applied identically to both active and observational groups; no social-specific parameter was included.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW with individually fitted learning rate | Rescorla-Wagner | 1 | boundary-value fitting (not formally compared) |

**Comparison metric:** None — only one model was used. No formal model comparison was performed.

**Fitting method:** params-calculated-independently (learning rates determined by boundary-value algorithm matching known subjective values from test trials, not by likelihood-based fitting)

**Fitted data:** choice behavior (test trial accuracy used to anchor subjective values)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** univariate GLM + model-based fMRI (parametric regressors for PE magnitude)

**Analysis type:** both (whole-brain at p<.001 uncorrected + SVC with 10mm sphere VOIs at p<.05 FWE)

**Contrasts:**

- Unexpected > expected reward (active and observational separately, conjunction, between-group)
- Unexpected < expected non-reward (active and observational separately, conjunction, between-group)
- Parametric modulation by PE magnitude (active and observational separately, conjunction, between-group)

**Key regions:** caudate, putamen, striatum, OFC, hippocampus

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, hippocampus, vmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right putamen | 28 | 6 | 4 |
| Left hippocampus (reduced) | -22 | -26 | -18 |
| Medial OFC (medial frontal gyrus, reduced) | -2 | 48 | -14 |
| Medial OFC (orbital gyrus, reduced) | 0 | 44 | -22 |
| ACC (reduced) | -6 | 48 | 12 |
| Left hippocampus | -30 | -26 | -12 |
| Right putamen | 28 | 4 | 4 |
| Left hippocampus/parahippocampal | -24 | -30 | -22 |
| Right hippocampus | 32 | -16 | -14 |
| Right putamen | 28 | -4 | -2 |
| Left hippocampus | -30 | -14 | -24 |
| Medial OFC (medial frontal gyrus) | 6 | 44 | -14 |
| ACC | -8 | 42 | 2 |
| Left putamen | -22 | 10 | 2 |
| Medial OFC (medial frontal gyrus) | 0 | 56 | -18 |
| Medial OFC extending to ACC | 14 | 40 | -6 |
| Right putamen | 24 | 10 | 18 |
| Medial OFC (IFG) | -24 | -30 | -22 |
| Right putamen | 26 | 6 | -4 |
| Medial OFC (medial frontal gyrus) | 6 | 46 | -14 |
| Right putamen | 24 | 14 | -4 |
| Medial OFC (medial frontal gyrus) | 6 | 46 | -14 |
| Medial OFC (rectal gyrus) | 0 | 40 | -22 |
| Right anterior caudate | 14 | 18 | -4 |

## Study methodology, limitations and future directions

**Study design:** experiment (active (own choices) vs observational (observing another's choices and outcomes) feedback learning, between-subjects)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=26.0)

**Sample size:** N=30 (15 active learners: 9 women, mean age 26.0, SD=4.1; 15 observational learners: 10 women, mean age 26.2, SD=4.9)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (trial-wise PE magnitude used as a parametric fMRI modulator; PE-related activation in striatum/anterior caudate and medial OFC was stronger for active than observational learners)

**Code / repository:** not reported

**Limitations (from the paper):**

- Cannot exclude that subjective reward value differed between active and observational learners despite matched instructions
- between-subjects design prevents direct within-subject comparison
- the coding of unexpected vs. expected outcomes relies on 50% probability stimuli which are not truly "unexpected" but rather unpredictable
- visual appearance differences between reward/non-reward stimuli may contribute to PE-related activations in visual cortex
- no clear results obtained for structures specifically recruited during observational learning
- differential hippocampal role requires further exploration.

**Future directions (from the paper):**

- Further research is needed to clarify the exact contribution of the OFC in PE coding in different behavioral contexts.
- A potential differential role of the lateral OFC in active and observational learning from feedback will have to be explored in more detail in future studies.
- The differential role of the hippocampus in active and observational learning will have to be further explored in future studies.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params (MEDIUM): individual learning rates fitted per subject/stimulus/block but no group-level summary statistics reported
- all_models_tested (LOW): only one model; no formal comparison
- effect_size (MEDIUM): Z-scores and F-values reported but few standardized effect sizes (no Cohen's d, r, or η²p for key neural contrasts)
- coordinates_peak (MEDIUM): main text reports key peaks but full tables are in Supplementary Tables S1-S5 which are not accessible

## Task figure

![Task figure](../task_figures/a1d61851931124089.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a1d61851931124089_s1` · [Open this study on the review website](../index.html#paper/bellebaum2012a)
