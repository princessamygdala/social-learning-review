# Frey & McCabe (2020)

**Effects of serotonin and dopamine depletion on neural prediction computations during social learning**

Frey, A.-L., & McCabe, C. (2020). Effects of serotonin and dopamine depletion on neural prediction computations during social learning. *Neuropsychopharmacology*, *45*(8), 1431–1437. https://doi.org/10.1038/s41386-020-0678-z

2020 · peer-reviewed journal · [DOI: 10.1038/s41386-020-0678-z](https://doi.org/10.1038/s41386-020-0678-z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Tags: fMRI · neural, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Reducing serotonin impaired learning to predict positive social outcomes and disrupted the cortical signals carrying those predictions, while learning to predict negative social outcomes was unaffected. Social reward learning and social aversion learning have at least partly distinct neurochemical bases, and the disruption fell on prediction signals in cortex rather than on striatal prediction errors.

**Research question (LLM generated):** Whether serotonin and dopamine are required to learn which people will respond to you positively or negatively.

**Study focus (LLM generated):** Social reward learning; social aversion learning; neurotransmitter (5-HT and DA) modulation of social prediction signals

**Task description:** Participants learned probabilistic associations between name cues and emotional facial expressions (happy or fearful vs. neutral) across social reward and social aversion blocks, rating the likelihood of an emotional outcome on each trial before seeing the face.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (strangers); social emotional facial expressions (happy/fearful vs. neutral outcomes) |
| Target (learns about) | Other (stranger name-face identities); name-emotion contingency (probability of emotional expression) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate) and γ (decay) for the social reward block; α and γ for the social aversion block |
| Y, fit to | Choice behavior (likelihood ratings on visual analog scale) |

## Computational level

**Players:** Single agent (participant), multi-target (6 name-face identities; 3 per valence block)

**Agent constellation:** Dyadic-observation (Participants learn probabilistic name-face associations (happy/fearful vs. neutral expressions); no live responding social partner or agent is present in the task, despite the socially-framed reward/aversion content.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Modulators and contexts of learning; Emotion inference; Social affiliation and relational value; Pharmacological intervention [medium confidence]

**Agent goal:**

- Prediction: Predicting on each trial, on a 0-100% visual analogue scale, how likely the cued name is to be followed by a happy (reward block) or fearful (aversion block) rather than neutral face.
- Inference: Inferring which individuals tend to respond to the participant with positive versus threatening emotional expressions.

**Partner type:** artificial (Six name-face identities (three per valence block) whose expressions were scripted at fixed 25/50/75% probabilities; no live or interactive counterpart.)

**Setting:** lab

**Stimuli:** Name cues (modified Scandinavian/Eastern European names), facial expressions (happy, fearful, neutral) from the Pictures of Facial Affect series, visual analog rating scale (0–100%)

### Main results and effect sizes

- 5-HT depletion impaired social reward learning: lower likelihood ratings for 75% trials (p = .010) and higher ratings for 25% trials (p = .002) vs. placebo
- DA depletion led to higher ratings on 25% social reward trials vs. placebo (p = .040)
- Significant group × valence × probability interaction (F(3.84, 109.45) = 3.72, p = .008)
- No group differences in social aversion learning (all F < 2.65)
- 5-HT depletion reduced social reward prediction encoding in dACC/dmPFC, premotor/dlPFC, bilateral temporal lobe/fusiform gyrus, right insula (whole-brain corrected)
- DA depletion reduced social reward prediction encoding in dmPFC/pre-SMA and dACC vs. placebo
- 5-HT depletion reversed prediction signals (tracked neutral rather than happy face predictions)
- No group differences in striatal PE encoding (all F < 0.8)

**Effect sizes:**

- Group × probability (social reward): F(2.73, 77.65) = 4.42, p = .008
- Group × valence × probability: F(3.84, 109.45) = 3.72, p = .008
- 75% social reward, placebo vs. 5-HT: Bonferroni p = .010
- 25% social reward, placebo vs. 5-HT: Bonferroni p = .002
- 25% social reward, placebo vs. DA: Bonferroni p = .040
- Neuroimaging: whole-brain cluster-level FWE corrected (voxelwise p < .005); peak Z scores reported in Table S1 (e.g., dACC Z = 3.67; right insula Z = 3.77; premotor/dlPFC Z = 4.35)
- No formal effect size measures (d, r, η²) reported

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (strangers' faces) [social] |
| Source content | outcome (emotional facial expression — happy or fearful vs. neutral) [social] |
| Target type | other (stranger identity associated with name cue) [social] |
| Target content | stimulus (name-face emotion contingency; probability of emotional expression) [social] |

## Algorithmic level

**Winning model:** Rescorla–Wagner (1 α, 1 γ decay; V(t+1) = V(t) + α·δ, where δ = R(t) − V(t); decay: V(49) = V(49) + γ·(0.5 − V(49)))

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): no significant group differences; no mean fitted values reported (social reward block: H(2) = 1.89, p = .389; social aversion block: H(2) = 0.80, p = .672)
- γ (decay parameter): accounts for forgetting between practice and experimental trials; no significant group differences; no mean fitted values reported (reward: H(2) = 3.37, p = .185; aversion: H(2) = 1.56, p = .459)

**Update rule (LLM generated):**

$$
\delta  = R(t) - V(t); V(t+1) = V(t) + \alpha *\delta ; V(49) = V(49) + \gamma *(0.5 - V(49))
$$

**Social term (LLM generated):**

```text
No separate social term: R(t) is the social outcome (1 for a happy or fearful face, 0 for a neutral face) following a name cue, and V is the prediction of that emotional face outcome, fitted separately for social reward and social aversion blocks (Supplement, 'Computational modeling')
```

**Social parameter(s):** None explicitly designated as a social parameter. The model is a standard RW applied to social outcomes; no parameter specifically captures social content.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner with decay | Rescorla-Wagner | 2 | sum of squared errors (minimized) |

**Comparison metric:** N/A — only one model tested; model fit assessed via mean squared errors (no significant group differences)

**Fitting method:** Individual-level fit (fmincon in MATLAB minimizing sum of squared errors between participant ratings and model predictions). Note: authors state extensive model fitting/comparison was not performed because the main purpose was model-based fMRI analysis, not behavioral parameter inference.

**Fitted data:** Choice behavior (likelihood ratings on visual analog scale)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) + ROI analysis

**Analysis type:** both (whole-brain for prediction encoding contrasts; ROI for striatal PE and sgACC prediction analyses)

**Contrasts:**

- Social reward prediction encoding: Placebo > 5-HT depletion (dACC, dmPFC, premotor/dlPFC, bilateral temporal lobe/fusiform, right insula)
- Social reward prediction encoding: Placebo > DA depletion (pre-SMA/dmPFC, dACC)
- Social aversion prediction encoding: 5-HT depletion > Placebo (right thalamus)
- Social aversion prediction encoding: 5-HT depletion > DA depletion (precentral gyrus)
- PE encoding (ROI): inverse predictions and outcome values at striatal ROIs — no group differences
- Prediction value ROI at sgACC — no group differences
- Happy vs. neutral faces
- fearful vs. neutral faces
- social aversion vs. social reward cues (supplementary)
- 5-HT depletion showed reduced vmPFC response to fearful vs. neutral faces vs. placebo (Table S4)

**Key regions:** mPFC, dmPFC, dlPFC, dACC, ACC, insula, FFA

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, ACC, dmPFC, STS, insula, PCC/precuneus, striatum, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Premotor/BA 6 extending to dlPFC/BA 8 | -26 | 6 | 48 |
| Dorsal ACC | 8 | 20 | 30 |
| Dorsomedial PFC | -8 | 48 | 34 |
| Left Superior Temporal Lobe | -44 | -44 | 16 |
| Right Lingual/Fusiform Gyrus | 22 | -72 | -2 |
| Right Superior Temporal Lobe | 58 | -36 | 14 |
| Right Insula | 34 | -20 | 14 |
| Left Fusiform Gyrus | -32 | -66 | -12 |
| Pre-SMA/Dorsomedial PFC | -10 | 10 | 60 |
| Dorsal ACC | 8 | 22 | 26 |
| Right Thalamus | 28 | -30 | 8 |
| Precentral Gyrus | 22 | -8 | 52 |
| Left Superior Temporal Lobe | -44 | -44 | 14 |
| Cerebellum/Fusiform Gyrus | -8 | -56 | -12 |
| Right Middle Temporal Lobe | 68 | -46 | 8 |
| Precuneus | 6 | -62 | 54 |
| Left striatum | -10 | 8 | -6 |
| Right striatum | 10 | 8 | -10 |
| ROI 1 | 4 | 34 | -6 |
| ROI 2 | -6 | 28 | -20 |

## Study methodology, limitations and future directions

**Study design:** experiment (acute dietary amino-acid depletion of serotonin (5-HT) or dopamine (DA) vs placebo, plus social reward/aversion learning blocks)

**Intervention:** acute tryptophan (5-HT) or tyrosine/phenylalanine (DA) dietary depletion, double-blind between-groups

**Field of study:** Pharmacology, Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–45)

**Sample size:** N = 70 (5-HT depletion: N = 24; DA depletion: N = 24; placebo: N = 22); ages 18–45; predominantly female (56/70 female). Behavioral outliers removed: N = 3 (5-HT), N = 3 (placebo), N = 4 (DA).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (No significant group differences emerged in fitted learning rate or decay parameters, but model-derived reward-prediction values entered as fMRI regressors showed reduced/reversed neural encoding in 5-HT (and, less extensively, DA) depleted groups vs placebo.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The current interpretation of reversed prediction signals is speculative and alternative explanations exist
- 5-HT depletion may have led to reduced DA activity in frontal cortex through 5-HT/DA interactions, so decreased DA rather than 5-HT functioning may have played a role in PFC effects
- DA depletion had a less extensive effect which may suggest either that DA is less crucially involved in social learning or that the stimuli used (happy faces of strangers) were not rewarding enough to elicit a robust DA response
- future studies using more rewarding social stimuli (such as pictures of friends) are needed

**Future directions (from the paper):**

- Future studies using different, more rewarding social stimuli (such as pictures of friends) are needed to distinguish between these possibilities.
- It would be of interest for future studies to examine whether serotonergic antidepressants alleviate social learning impairments in depressed individuals.
- This interpretation is, of course, speculative and more direct assessments of this hypothesized effect, and the role of the different brain regions, are needed.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — no formal effect size measures (d, r², η²) reported; only F-statistics, p-values, and Z-scores available
- social_param: MEDIUM — no parameter explicitly designated as "social"; the standard RW model is applied to social stimuli but contains no social-specific parameter
- model_params (mean fitted values): LOW — mean fitted α and γ values are not reported; only group-comparison test statistics provided
- winning_model: HIGH — formula clearly stated in supplement
- coordinates_peak: HIGH — comprehensive coordinate tables in supplement Tables S1–S4
- learning_mode: HIGH — directly inferred from task description

## Task figure

![Task figure](../task_figures/ac358235abc2dab17.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac358235abc2dab17_s1` · [Open this study on the review website](../index.html#paper/frey2020a)
