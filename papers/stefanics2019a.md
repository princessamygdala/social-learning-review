# Stefanics et al. (2019)

**Feature-specific prediction errors for visual mismatch**

Stefanics, G., Stephan, K. E., & Heinzle, J. (2019). Feature-specific prediction errors for visual mismatch. *NeuroImage*, *196*, 142–151. https://doi.org/10.1016/j.neuroimage.2019.04.020

2019 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2019.04.020](https://doi.org/10.1016/j.neuroimage.2019.04.020)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: fMRI / eye tracking · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Prediction errors were computed feature by feature and without attention, with violations of expected expression engaging different regions than violations of expected color. Emotional expression is predicted by the same hierarchical machinery as any other statistical regularity, which places at least this aspect of social perception within general perceptual inference.

**Research question (LLM generated):** Whether the brain forms separate predictions for different features of the same face, including emotional expression, when attention is directed elsewhere.

**Study focus (LLM generated):** Perceptual prediction error learning — feature-specific precision-weighted prediction errors (pwPEs) for color and emotional expression of faces in a roving visual mismatch paradigm. The study tests whether identical stimuli elicit distinct pwPEs when different feature-specific predictions (color vs. emotion) are violated, even without attention.

**Task description:** Participants viewed sequences of face stimuli (varying in color: red/green and emotion: happy/fearful) presented in peripheral quadrants while performing an unrelated central fixation cross change-detection task. Face stimuli followed a roving standard paradigm where each stimulus type repeated 5–9 times before transitioning to another type.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; statistical regularities in stimulus sequences (color and emotion of face stimuli) |
| Target (learns about) | World; predicted probability of stimulus features (color, emotional expression) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | none fitted (2-level HGF run with Bayes-optimal parameter values; separate HGFs for color and emotion) |
| Y, fit to | The HGF was not fitted to behavioral data. Model-derived trajectories (pwPE, predictions) were used as parametric regressors in a GLM fitted to BOLD (neural activity). |

## Computational level

**Players:** Single agent (participant), no social interaction partner. Faces are stimuli, not interactive agents.

**Agent constellation:** Individual (Participants passively view a roving sequence of face images (varying in color and emotion) while performing an unrelated central fixation change-detection task; faces are static stimuli manipulated by the experimenters, not agents that act or respond, so there is no live social partner or target despite the emotionally expressive face content.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social stimuli as reinforcers [medium confidence]

**Agent goal:**

- Prediction: Predicting the color and, separately, the emotional expression of the next face panel from the recent stimulus sequence, formalized as feature-specific precision-weighted prediction errors and prediction trajectories from a Bayes-optimal Hierarchical Gaussian Filter observer.

**Partner type:** none (Face photographs from the Radboud Faces Database used as passive stimuli; no counterpart, no interaction, no agent whose states are tracked.)

**Setting:** lab

**Stimuli:** Colored face photographs (Radboud Faces Database) — red or green tinted, happy or fearful expressions; fixation cross change-detection task at center.

**Keywords:** Predictive coding, Precision weighted prediction error, Color perception, Emotion recognition, Perception, Perceptual inference

### Main results and effect sizes

- Color pwPE activations in bilateral fusiform gyrus (L fusiform peak: −30, −58, −14; 326 voxels; R fusiform peak: 32, −46, −20; 212 voxels) — whole-brain FWE-corrected p < 0.05 at cluster level
- Emotion pwPE activations in bilateral cerebellum, cuneus, lingual gyrus, precuneus, thalamus, R supramarginal gyrus, R posterior medial frontal cortex (largest cluster: R cuneus peak 10, −88, 26; 1417 voxels)
- Emotion predictions activated bilateral fusiform gyri and R superior/middle temporal gyrus
- No significant interaction between color and emotion pwPEs
- Change detection (CD) regressors failed to produce significant group-level results for emotion, while HGF-based pwPE regressors did — suggesting pwPE model captures more consistent cross-subject representations

**Effect sizes:**

- No standardized effect sizes reported; only cluster statistics (flagged in concerns)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | stimulus [non-social] |
| Target type | world [non-social] |
| Target content | state (world state) [non-social] |

## Algorithmic level

**Winning model:** Hierarchical Gaussian Filter (HGF), 2-level, simulated as ideal Bayes-optimal observer (parameters not individually fitted — fixed to Bayes-optimal values per Mathys et al., 2011). Two separate HGFs for color and emotion features.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Prediction error learning / perceptual inference

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Bayes-optimal fixed values, not individually fitted — exact parameter values not reported in paper

**Update rule (LLM generated):**

```text
Eq. (1), Methods 2.7 'Computational modeling' (NeuroImage 196:144): μ_2^(k) − μ_2^(k−1) ∝ ε_2^(k) ['The posterior mean μ_2^(k) of state x_2 at trial k changes its value according to a precision-weighted PE ε_2^(k), where the precision-weighting changes trial by trial and can be regarded as dynamic learning rate']; contrasted with Eq. (2): prediction(k) = prediction(k−1) + learning rate × PE
```

**Social parameter(s):** None — no social parameters exist in this model (HIGH confidence this is correct)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF-based pwPE/prediction model | Hierarchical Gaussian Filter | Bayes-optimal (not individually fitted) | group-level GLM significance |
| Change Detection (CD) model | Categorical stick function | 0 (binary change indicator) | group-level GLM significance |

**Comparison metric:** No formal metric used

**Fitting method:** params-calculated-independently (Bayes-optimal observer simulation, not fitted to individual behavioral data)

**Fitted data:** The HGF was not fitted to behavioral data. Model-derived trajectories (pwPE, predictions) were used as parametric regressors in a GLM fitted to BOLD (neural activity).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — HGF-derived pwPE and prediction trajectories used as parametric modulators in GLM

**Analysis type:** whole-brain

**Contrasts:**

- Color pwPE: F-test for correlation of BOLD with color pwPE regressor → bilateral fusiform gyrus
- Emotion pwPE: F-test for correlation of BOLD with emotion pwPE regressor → bilateral cerebellum, cuneus, lingual gyrus, precuneus, thalamus, R supramarginal gyrus, R posterior medial frontal cortex
- Emotion prediction: F-test for correlation of BOLD with emotion |μ₂| regressor → bilateral fusiform gyrus, R superior/middle temporal gyrus
- Color prediction: No significant activations
- Color × Emotion pwPE interaction: No significant activations

**Key regions:** precuneus, FFA, cerebellum, thalamus, SMA

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, PCC/precuneus, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| L Fusiform Gyrus (FG3) | −30 | −58 | −14 |
| R Fusiform Gyrus (FG3) | 32 | −46 | −20 |
| R Cuneus (V3d) | 10 | −88 | 26 |
| L Cerebellum Crus 1 | −40 | −50 | −32 |
| R Supramarginal Gyrus (PF/IPL) | 58 | −38 | 26 |
| R/L Precuneus (Area 5M) | 2 | −50 | 58 |
| L Precuneus | −2 | −54 | 54 |
| R Cerebellum VI | 34 | −46 | −30 |
| R Cerebellum Crus 1 | 34 | −80 | −28 |
| L Thalamus | −2 | −4 | 8 |
| R Thalamus | 8 | −22 | 10 |
| R Supplementary Motor Cortex | 6 | 2 | 58 |
| Cerebellar Vermis | 4 | −36 | 2 |
| R Lingual Gyrus | 14 | −48 | −6 |
| R Fusiform Gyrus (V4v) | 24 | −64 | −10 |
| L Fusiform Gyrus (FG1) | −24 | −62 | −14 |
| R Superior Temporal Gyrus | 54 | −44 | 18 |

## Study methodology, limitations and future directions

**Study design:** experiment (unexpected changes in color vs emotional expression of faces (multi-feature roving oddball))

**Field of study:** Neuroscience

**Method:** fMRI (with eye-tracking)

**Population:** healthy adults (M=23.06)

**Sample size:** N = 35 (from initial N = 39; 1 excluded for incomplete data, 3 lost partial data during transfer); mean age = 23.06 years, SD = 3.02 years, 15 females. All right-handed, healthy, normal/corrected vision.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived color pwPE correlated with fusiform BOLD, whereas emotion pwPE correlated with cerebellar-thalamo-cortical BOLD, localizing feature-specific prediction errors.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The method (fMRI) does not allow direct statements about neuronal implementation (e.g., neuronal fatigue, suppressive effects, network effects)
- based on current analysis it is not possible to reject some form of adaptation as a potential mechanism as opposed to hierarchical Bayesian inference
- the study only considered interaction between color and emotion PEs at the GLM level, not at the level of the HGF perceptual model
- investigating interactions at the HGF level would require establishing a novel HGF that incorporates interactions between hidden beliefs

**Future directions (from the paper):**

- use effective connectivity models for pwPE signaling in cortical networks
- establish novel HGF incorporating interactions between hidden beliefs
- distinguish hierarchical Bayesian inference from adaptation/fatigue account

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source+target |
| Neural | shared |

---

Study ID `a6546b339f2c30246_s1` · [Open this study on the review website](../index.html#paper/stefanics2019a)
