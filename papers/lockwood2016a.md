# Lockwood et al. (2016)

**Neurocomputational mechanisms of prosocial learning and links to empathy**

Lockwood, P. L., Apps, M. A. J., Valton, V., Viding, E., & Roiser, J. P. (2016). Neurocomputational mechanisms of prosocial learning and links to empathy. *Proceedings of the National Academy of Sciences*, *113*(35), 9763–9768. https://doi.org/10.1073/pnas.1603198113

2016 · peer-reviewed journal (pnas) · [DOI: 10.1073/pnas.1603198113](https://doi.org/10.1073/pnas.1603198113)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People learned more slowly when the beneficiary was someone else, and while a shared ventral striatal prediction error covered all beneficiaries, a subgenual cingulate signal was specific to learning for another and was more selective in people who reported more spontaneous perspective taking. Prosocial learning is reward learning with an added recipient-specific component rather than a wholly separate process.

**Research question (LLM generated):** Whether learning to obtain rewards for another person uses the same machinery as learning for oneself.

**Study focus (LLM generated):** Prosocial learning — how people learn to obtain rewards for others vs. self vs. no one, and links to trait empathy.

**Task description:** Participants chose between two abstract symbols with different reward probabilities (75% vs. 25%) across three conditions — for self, for another participant (prosocial), or for no one (control) — learning stimulus-reward associations through trial-and-error feedback. The task was performed during fMRI with 144 trials (48 per condition, 3 blocks of 16 per condition).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (reward/no reward for chosen symbol). Source: self. |
| Target (learns about) | Other (confederate); which stimulus to choose to maximize reward for another person. Target: other / self / no one (condition-dependent). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self, α_prosocial, α_noone, β_self, β_prosocial, β_noone |
| θ, social parameter | α_prosocial |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (anonymous male confederate believed to be another participant)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant plays for self / a single anonymous confederate (believed to be another real participant) / no one. The confederate is a passive beneficiary who never acts, chooses, or reciprocates during the task -- there is exactly one non-reciprocating social target, which is the closest fit to Dyadic-observation even though the participant is not literally 'observing' the confederate perform an action (rather, producing outcomes for them).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Empathy and vicarious experience

**Agent goal:**

- Prediction: Learning which of two abstract symbols is more likely to be rewarded (75% vs 25%), expressed as trial-by-trial prediction errors for self, other and no-one outcomes.
- Action / policy: Choosing the symbol that maximizes reward for the currently designated beneficiary, with condition-specific learning rates and choice consistency.

**Partner type:** human (An anonymous male confederate whom participants believed to be another real participant receiving the money earned in the prosocial condition.)

**Setting:** lab

**Stimuli:** Abstract symbols (Agathodaimon font letters), binary outcomes (100 points / 0 points), condition labels ("you" / confederate name / "no one")

**Keywords:** reinforcement learning theory, prosocial behavior, empathy, subgenual anterior cingulate cortex

### Main results and effect sizes

- Main Results:
- Main effect of condition on learning rate: F(2,60) = 11.47, p < .001
- Self > prosocial learning rate (d = 0.87, p < .001)
- Self > no one learning rate (d = 0.53, p = .01)
- Prosocial vs. no one learning rate n.s. (d = 0.25, p = .18)
- Main effect of condition on choice variability (β): F(2,60) = 7.87, p < .001
- No one > self choice variability (d = 0.46, p = .017); No one > prosocial (d = 0.58, p = .003); Self vs. prosocial n.s. (d = 0.24, p = .20)
- Online simulation empathy subscale correlated with prosocial–self learning rate difference (r = 0.44, p = .01, 95% CI [0.18, 0.66])
- Online simulation correlated with prosocial–self PE response in sgACC (r = 0.39, p = .03, 95% CI [0.13, 0.60])
- Bayesian model comparison: full RL model > null model (ΔBIC > 600); full > fixed-parameter model (ΔBIC > 10)
- VS coded PEs in all three conditions (conjunction: right VS [10, 15, −9], Z = 4.09, k = 91, p = .006 SVC-FWE; left VS [−12, 10, −11], Z = 3.72, k = 78, p = .023 SVC-FWE)
- sgACC exclusively coded prosocial PEs ([−2, 4, −15], Z = 3.83, k = 148, p = .019 SVC-FWE)
- DLPFC coded self + no one > prosocial PEs (left [−36, 18, 43], Z = 4.47, k = 62, p = .006 SVC-FWE; right [32, 15, 39], Z = 4.36, k = 27, p = .020 SVC-FWE)

**Effect sizes:**

- Main Results:
- Main effect of condition on learning rate: F(2,60) = 11.47, p < .001
- Self > prosocial learning rate (d = 0.87, p < .001)
- Self > no one learning rate (d = 0.53, p = .01)
- Prosocial vs. no one learning rate n.s. (d = 0.25, p = .18)
- Main effect of condition on choice variability (β): F(2,60) = 7.87, p < .001
- No one > self choice variability (d = 0.46, p = .017); No one > prosocial (d = 0.58, p = .003); Self vs. prosocial n.s. (d = 0.24, p = .20)
- Online simulation empathy subscale correlated with prosocial–self learning rate difference (r = 0.44, p = .01, 95% CI [0.18, 0.66])
- Online simulation correlated with prosocial–self PE response in sgACC (r = 0.39, p = .03, 95% CI [0.13, 0.60])
- Bayesian model comparison: full RL model > null model (ΔBIC > 600); full > fixed-parameter model (ΔBIC > 10)
- VS coded PEs in all three conditions (conjunction: right VS [10, 15, −9], Z = 4.09, k = 91, p = .006 SVC-FWE; left VS [−12, 10, −11], Z = 3.72, k = 78, p = .023 SVC-FWE)
- sgACC exclusively coded prosocial PEs ([−2, 4, −15], Z = 3.83, k = 148, p = .019 SVC-FWE)
- DLPFC coded self + no one > prosocial PEs (left [−36, 18, 43], Z = 4.47, k = 62, p = .006 SVC-FWE; right [32, 15, 39], Z = 4.36, k = 27, p = .020 SVC-FWE)

### Source and target

- Source is non-social (self making choices), target is social (other person receiving rewards). Correctly tagged.

## Algorithmic level

**Winning model:** RW with separate α and β per condition (α_self, α_prosocial, α_noone; β_self, β_prosocial, β_noone); 6 free parameters. Q_{t+1}(a) = Q_t(a) + α × [r_t − Q_t(a)]; softmax choice rule with temperature β.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_self [learning rate, self condition]: controls extent value is updated by PE for self trials. Mean fitted value not explicitly reported in text.
- α_prosocial [S] [learning rate, prosocial condition]: learning rate when obtaining rewards for another. Mean ~0.2 (from figure; exact value not stated in text).
- α_noone [learning rate, no one condition]: learning rate for control condition.
- β_self [temperature, self condition]: choice variability for self.
- β_prosocial [S] [temperature, prosocial condition]: choice variability for prosocial.
- β_noone [temperature, no one condition]: choice variability for no one.

**Update rule (LLM generated):**

$$
Q_{t+1}(a) = Q_t(a) + \alpha  \times  [r_t - Q_t(a)]
$$

**Social term (LLM generated):**

```text
No separate equation: 'In the full model, separate α and β parameters were estimated for each of the self, prosocial, and no one conditions' (Methods, p. 9077), i.e. α_prosocial and β_prosocial apply the same delta rule to trials where the reward goes to the other person
```

**Social parameter(s):** α_prosocial — learning rate specific to prosocial condition; captures speed of learning when rewards go to another person. Higher values = faster prosocial learning.

**Social parameter, fitted value:** α_prosocial

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full RL model (separate α, β per condition) | Rescorla-Wagner | 6 | BIC |
| Null model (α = 0, β free) | Random/null | 1 | BIC |
| Fixed RL model (single α, β across conditions) | Rescorla-Wagner | 2 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion); ΔBIC > 10 = decisive evidence.

**Fitting method:** individual-level-fit (MAP — maximum a posteriori; two-stage: MLE then re-estimation with Gaussian priors derived from group MLE distribution)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — PEs from computational model used as parametric modulators at outcome onset; chosen value as parametric modulator at cue onset. ROI-based SVC analysis with anatomically defined masks.

**Analysis type:** both (whole-brain + ROI) — correctly identified.

**Contrasts:**

- Conjunction null: self PE ∩ prosocial PE ∩ no one PE → bilateral VS
- Prosocial PE > self PE + no one PE → sgACC
- Self PE + no one PE > prosocial PE → bilateral DLPFC
- Self PE > prosocial PE + no one PE → no suprathreshold voxels
- No one PE > self PE + prosocial PE → parahippocampal gyrus (uncorrected)
- Prosocial PE > self PE (without control) → sgACC
- Self PE > prosocial PE (without control) → thalamus, MFG, cerebellum
- Correlation: online simulation × (prosocial – self) PE → sgACC (r = .39)

**Key regions:** VS, striatum, dlPFC, ACC, sgACC, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, dlPFC, TPJ, amygdala, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right ventral striatum (caudate) | 10 | 15 | −9 |
| Left ventral striatum (putamen) | −12 | 10 | −11 |
| sgACC/basal forebrain | −2 | 4 | −15 |
| Left DLPFC (MFG) | −36 | 18 | 43 |
| Right DLPFC | 32 | 15 | 39 |
| sgACC/basal forebrain (prosocial > self+noone) | 0 | 6 | −15 |
| Left MFG (self+noone > prosocial) | −36 | 18 | 43 |
| Left IFG | −54 | 39 | −3 |
| Left SMG | −58 | −46 | 33 |
| Left STG | −58 | −28 | −2 |
| Left IPL | −64 | −36 | 39 |
| Left MFG | −50 | 39 | 24 |
| Right SFG | 42 | 39 | 36 |
| Left parahippocampal gyrus (noone > self+prosocial) | −26 | −55 | −8 |
| Right caudate | 10 | 15 | −9 |
| Right putamen | 20 | 9 | −11 |
| Left putamen | −10 | 9 | −11 |
| Left MTG | −40 | −66 | 24 |
| Left MFG | −26 | 20 | 52 |
| Left PCC sulcus | −10 | −42 | 37 |
| Left amygdala | −26 | −4 | −21 |
| Right putamen | 18 | 6 | −8 |
| Left putamen | −12 | 8 | −11 |
| Right caudate | 8 | 12 | −11 |
| Left sgACC/basal forebrain | −6 | 15 | −8 |
| Left DMPFC | −6 | 32 | 46 |
| Right DMPFC | 16 | 64 | 16 |

## Study methodology, limitations and future directions

**Study design:** experiment (Beneficiary condition: self vs prosocial (other) vs no one, within-subject probabilistic RL during fMRI (trait empathy measured))

**Field of study:** Neuroscience

**Method:** fMRI (model-based fMRI with parametric regressors) + behavioral computational modeling

**Population:** healthy adults (19–32)

**Sample size:** N = 31 (34 recruited, 3 excluded: 2 at chance performance, 1 neurological abnormality on MRI); all right-handed healthy males, ages 19–32 (M = 22.7, SD = 3.0). 80% power to detect d = 0.52 at α = .05 two-tailed.

**Publication type:** peer-reviewed journal (pnas)

**Preregistered:** No / Not reported

**Role of modeling:** mediator / correlate (Learning rate was lower in the prosocial than self condition; the prosocial-minus-self learning-rate difference correlated positively with trait empathy, and empathy also predicted sgACC prosocial prediction-error responses.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Given potential gender differences in empathy and prosocial behavior, our sample in this study was composed only of males. Future studies would benefit from also examining prosocial learning in females"
- null finding in anterior insula and dACC may be due to different reference frames (self-action vs. observation) compared to prior empathy studies
- the sgACC region is heterogeneous and future high-resolution fMRI needed to dissociate subregions
- longitudinal developmental and twin studies needed to determine heritability of sgACC prosocial specificity.

**Future directions (from the paper):**

- Further studies could compare tasks that manipulate both the social and the hierarchical context of a learning environment to directly test the parallels between these types of learning.
- Future research should aim to dissociate the functions of the heterogeneous cortical and subcortical structures of the sgACC complex, using high-resolution fMRI.
- Longitudinal developmental investigations, particularly ones able to tease apart genetic and environmental contributions to brain function (e.g., twin studies), would be helpful in determining whether sgACC specificity during prosocial learning reflects an endophenotype for prosocial behavior.
- Future studies would benefit from also examining prosocial learning in females.
- Studies that compare different reference frames in the same paradigm could help shed light on the functional roles of specific brain areas during empathy and prosocial behavior.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM — mean fitted values for α and β not numerically reported in text, only visible in figures
- effect_size for learning rates: HIGH — Cohen's d reported directly
- empathy correlations: HIGH — r values and CIs reported
- coordinates: HIGH — reported in main text and supplement tables

## Task figure

![Task figure](../task_figures/aa1e8872d83056b92.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa1e8872d83056b92_s1` · [Open this study on the review website](../index.html#paper/lockwood2016a)
