# Becker et al. (2019)

**Reward prediction error signaling during reinforcement learning in social anxiety disorder is altered by social observation**

Becker, M. P. I., Voegler, R., Peterburs, J., Hofmann, D., Bellebaum, C., & Straube, T. (2019). Reward prediction error signaling during reinforcement learning in social anxiety disorder is altered by social observation. *bioRxiv*. https://doi.org/10.1101/821512

2019 · preprint · [DOI: 10.1101/821512](https://doi.org/10.1101/821512)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preprint, fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Overall learning accuracy was unaffected by group or by observation, but under scrutiny people with social anxiety carried less of what they learned from negative feedback, and prediction error coupling between striatum and dorsomedial prefrontal cortex was altered in that condition. Social context appears to modulate ordinary reward learning circuitry rather than recruiting a separate social system.

**Research question (LLM generated):** Whether being observed alters reinforcement learning and its prediction error signals in social anxiety disorder.

**Study focus (LLM generated):** Social observation effects on reinforcement learning in social anxiety disorder; how social scrutiny alters prediction error signaling during probabilistic feedback learning

**Task description:** Participants completed a probabilistic feedback-learning task (adapted from Frank et al., 2004) in which they chose between pairs of Japanese Hiragana characters and received monetary win/loss feedback (20 Eurocent). They completed the task under two conditions: social observation (video camera with evaluator watching) and a non-social control condition.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic monetary feedback (win/loss outcomes on chosen stimulus) |
| Target (learns about) | World; stimulus-reward contingencies (which Hiragana character in a pair is more likely to yield a win) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_(i\|o) for i = AB, CD, EF x o = observation, control (6); β_(i\|o) for i = AB, CD, EF x o = observation, control (6) |
| θ, social parameter | MEDIUM |
| Y, fit to | Choice behavior<br>- Confidence: HIGH |

## Computational level

**Players:** Single agent (participant), no interactive partner; observer is passive (does not provide feedback or interact)
- Format: "Single agent (participant), passive observer (evaluator via video camera)"

**Agent constellation:** Individual [medium confidence] (Participant performs a nonsocial probabilistic feedback-learning task (choosing between symbol pairs for monetary reward) either alone or while being passively watched via video camera by an evaluator. The observer never acts, gives feedback, or is a source/target of learning content — this is a social-observation/scrutiny manipulation on an individual learning task, not a dyad with a responsive social partner, so Individual is the closest fit despite the social framing.)

**Topic (LLM generated):** Modulators and contexts of learning; Social presence and audience

**Agent goal:**

- Prediction: Predicting which Hiragana character of a pair is more likely to yield a monetary win, with expectations updated by reward prediction errors.
- Action / policy: Choosing one of the two Hiragana characters presented on each trial (AB, CD, EF pairs).

**Partner type:** human (An observer who, participants were told, watched the video feed from a camera mounted on the head coil and critically evaluated their performance; the observer never interacted with or gave feedback to the participant.)

**Setting:** lab

**Stimuli:** Japanese Hiragana character pairs (AB, CD, EF), symbolic feedback (triangle/circle for win/loss), monetary outcomes (±20 Eurocent)

**Keywords:** feedback learning, functional magnetic resonance imaging (fMRI), reward prediction error (RPE), observation, social anxiety disorder

### Main results and effect sizes

- Main Results:
- No group differences in overall learning accuracy (all F < 2.046)
- Significant 3-way interaction of feedback valence x group x condition on transfer of learning (F[1.00, 46.00] = 6.456, p < .05): HC learned better from negative feedback under observation; SAD showed reduced learning from negative feedback under observation
- Learning rates in the observation condition predicted LSAS social anxiety severity (beta = -.257, p < .05), but learning rates in the control condition did not (beta = -.064, p = .67)
- RPE-related activation in DMPFC (Area 9) was elevated in SAD relative to HC, especially under observation (peak: -4, 32, 36; FWE-corrected)
- Lentiform nucleus showed stronger RPE coupling in SAD than HC (peak: 12, 8, -2; FWE-corrected)
- VS showed interaction of RPE and group (peak: -10, 9, -2; FWE-corrected)
- DCM: RPE-modulated connectivity from VS to Area 9 was most pronounced in SAD under observation (Log Bayes Factor = 7.75 favoring RPE magnitude model over valence-only model)
- SAD reported more subjective discomfort about negative feedback under observation (M = 5.88 vs 4.38) and higher arousal (M = 5.08 vs 3.67)

**Effect sizes:**

- MEDIUM — key neural effect sizes (Cohen's d, eta-squared) not reported; only significance maps and F-statistics for behavioral analyses

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (probabilistic monetary feedback — win/loss) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus (stimulus-reward contingencies for Japanese Hiragana character pairs) [non-social] |

## Algorithmic level

**Winning model:** Q-learning (single learning rate alpha per pair per condition; 1 inverse temperature beta per condition) - Formula: Q_chosen(t+1) = Q_chosen(t) + alpha * PE(t), where PE(t) = R(t) - Q_chosen(t); choice via softmax with inverse temperature beta

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- cannot_find — mean fitted learning rates and inverse temperatures not reported

**Update rule (LLM generated):**

```text
Q_{chosen|o}(t + 1) = Q_{chosen|o}(t) + α_{i|o} * PE_{i|o}(t), where PE_{i|o}(t) = R_{chosen|o}(t) − Q_{chosen|o}(t) [Methods, 'Computational model of probabilistic learning', p. 9 of the manuscript]; softmax choice with inverse temperature β_{i|o}
```

**Social term (LLM generated):**

```text
α_{i|o} 'represents the learning rate of the respective pair i given the observation condition o' with o ∈ {observation, control} [Methods, 'Computational model of probabilistic learning']; the social manipulation (being observed) enters only through condition-specific α and β
```

**Social parameter(s):** MEDIUM — learning rate under observation not explicitly labeled as social parameter by authors

**Social parameter, fitted value:** MEDIUM

### Model comparison

- Only one computational model described — a standard Q-learning algorithm (Daw, 2009). No formal model comparison among alternative RL models reported.
- [{"name": "Q-learning", "family": "Q-learning/Rescorla-Wagner", "n_params": "alpha per pair per condition + beta per condition (up to 8 total: 6 alpha + 2 beta)", "metric": "N/A — no model comparison"}]

**Comparison metric:** N/A — no formal comparison among alternative computational models. DCM model comparison used Log Bayes Factor (LBF = 7.75) for RPE-modulated vs. valence-only connectivity models.

**Fitting method:** MEDIUM — fitting procedure not explicitly described (assumed MLE via softmax likelihood)

**Fitted data:** Choice behavior
- Confidence: HIGH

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) + DCM
- GLM with RPE as parametric modulator on feedback events; DCM with PEB for effective connectivity

**Analysis type:** ROI (masks from Brainnetome Atlas and Reinforcement Learning Atlas with FWER-correction via PALM permutation testing with TFCE)
- Confidence: HIGH

**Contrasts:**

- Main effect of RPE (parametric modulator) across groups and conditions → RL network (NAcc, putamen, GP, vmPFC, amygdala, lateral OFC)
- RPE x Group (SAD > HC) → DMPFC Area 9 (peak: -4, 32, 36)
- RPE x Group → lentiform nucleus/ventral pallidum (peak: 12, 8, -2)
- RPE x Group → VS (peak: -10, 9, -2)
- RPE x Observation x Group → Area 9 of DMPFC (SAD showed stronger RPE coupling under observation)
- DCM: RPE-modulated effective connectivity VS → Area 9, observation x group interaction

**Key regions:** mPFC, dmPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| DMPFC Area 9 | -4 | 32 | 36 |
| Lentiform nucleus/ventral pallidum | 12 | 8 | -2 |
| Ventral striatum | -10 | 9 | -2 |

## Study methodology, limitations and future directions

**Study design:** mixed (social observation (evaluative camera) vs non-social control condition, within-subject; crossed with clinical group (social anxiety disorder vs healthy controls))

**Field of study:** Neuroscience

**Method:** fMRI
- Confidence: HIGH

**Population:** clinical (M=25.42)

**Sample size:** N = 48 (24 SAD, 24 HC); SAD: mean age 25.42 +/- 2.78, 14 females; HC: mean age 24.46 +/- 4.17, 16 females. Groups matched on age, gender, education.

**Publication type:** preprint

**Preregistered:** Not reported
- Confidence: HIGH

**Role of modeling:** outcome / biomarker (Q-learning learning rates were fit separately per condition; observation-condition learning rates negatively predicted social-anxiety severity and RPE coupling to DMPFC/VS differed by group under observation, i.e. parameters/RPE served as outcomes contrasting group and condition.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The first limitation is the number of 24 participants in each group"
- "the SAD group comprised two subjects currently treated with antidepressive medication (SSRI) as well as six subjects who received psychotherapy"
- authors note it is "not entirely clear if this might influence brain activation related to RL" though medication effects were not statistically significant
- power calculations based on published studies suggest N=24 per group is sufficient.

**Future directions (from the paper):**

- The combination of observation manipulation by camera and computational modeling might offer a new approach for theranostics, which uses the decoupling of PEs and DMPFC activation under observation as a marker for therapeutic progress.
- This finding may contribute to the refinement of diagnostic criteria and differential diagnosis in anxiety disorders and might lead to a deeper understanding of the biological roots of dysfunctional expectations.
- The first limitation is the number of 24 participants in each group, implying that future studies should confirm these RPE/DMPFC effects in larger clinical samples.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | dedicated |

---

Study ID `a0cdccddf2144a383_s1` · [Open this study on the review website](../index.html#paper/becker2019a)
