# Diaconescu et al. (2017), Study 1 of 2

**Hierarchical prediction errors in midbrain and septum during social learning**

Diaconescu, A. O., Mathys, C., Weber, L. A. E., Kasper, L., Mauer, J., & Stephan, K. E. (2017). Hierarchical prediction errors in midbrain and septum during social learning. *Social Cognitive and Affective Neuroscience, 12*(4), 618–634. https://doi.org/10.1093/scan/nsw171

2017 · peer-reviewed journal · [DOI: 10.1093/scan/nsw171](https://doi.org/10.1093/scan/nsw171)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](diaconescu2017b.md)

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Tracking an adviser whose interests shift recruited two levels of error signal: one about whether the current advice was valid, in dopaminergic midbrain and cortex, and a slower one about how changeable the adviser is, in the septum. Learning about another's intentions appears to use the same hierarchical inference architecture proposed for nonsocial uncertainty, with genetic variation in dopamine function affecting the lower level.

**Research question (LLM generated):** Whether learning about an adviser's intentions relies on hierarchically organized, precision-weighted prediction errors, and where those errors are represented.

**Study focus (LLM generated):** Hierarchical precision-weighted prediction errors about adviser fidelity and adviser volatility during learning from advice, localized in midbrain and septum

**Task description:** Male volunteers played a binary lottery game in the scanner, predicting which of two colors would win to maximize reward, aided by a pie chart giving the non-social outcome probability. On every trial they also received advice from a pre-recorded video adviser whose own payoff depended on the player's cumulative score falling in defined ranges, so the adviser's incentive to help or mislead shifted across the game and players had to track the adviser's changing intentions. Saliva was collected for COMT and tyrosine hydroxylase genotyping.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); advice accuracy/validity signals |
| Target (learns about) | Other (adviser); trustworthiness/fidelity and volatility of intentions |
| f, model | hierarchical Gaussian filter |
| θ, parameters | κ (coupling), ω (tonic log-volatility), ϑ (meta-volatility), ζ (social weighting) |
| θ, social parameter | ζ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (pre-recorded adviser with changing intentions); N=82 total across two studies (N=35 study 1, N=47 study 2)

**Agent constellation:** Dyadic-observation (Participants view pre-recorded video clips of a single adviser giving advice; the adviser's (edited, fixed) advice-giving behavior does not respond live to the participant's choices, so this is single-other passive observation rather than live dyadic exchange, despite the game being originally interactive when the videos were recorded.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Trust and trustworthiness; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which color (blue or green) will win the binary lottery on each trial, and predicting whether the adviser's current recommendation will be accurate.
- Inference: Inferring the adviser's time-varying intention to help or mislead (adviser fidelity) and the volatility of that intention, from the sequence of advice accuracy outcomes.
- Action / policy: Deciding which color to bet on, i.e. whether and how far to follow the advice given the integration of the adviser's recommendation with the pie-chart probability.

**Partner type:** human (Real human advisers: advice videos were recorded from actual participants who had played the adviser role in Diaconescu et al. (2014) and who genuinely intended to help or mislead (verified by debriefing). The design is explicitly described as deception-free; one of three advisers was randomly assigned per participant.)

**Setting:** lab

**Stimuli:** Pie charts (binary lottery probabilities), pre-recorded video clips of adviser giving advice, binary feedback (correct/incorrect prediction)

**Keywords:** hierarchical prediction errors, theory of mind, Bayesian inference, fMRI, dopamine, COMT

### Main results and effect sizes

- Main Results:
- Performance accuracy 68 +/- 4%
- Greater reliance on advice for ambiguous 55:45 than 75:25 cues: t(34) = 22.38
- Three-level HGF with Integrated response model won (protected exceedance probability 0.9226)
- MAP estimates: kappa = 0.41 +/- 0.09, omega = -1.47 +/- 1.13, theta = 0.38 +/- 0.11, social weighting zeta = 0.40 +/- 0.10
- Model parameters jointly predicted accuracy R-squared = 28.36%, F = 4.09; social weighting alone R-squared = 17.67%, F = 7.08
- Low-level precision-weighted PE about advice validity in left caudate, right ACC, bilateral anterior insula, right dmPFC and dlPFC
- High-level precision-weighted PE about adviser volatility in right dorsal middle cingulate, positively correlated with left septum
- COMT Val-to-Met polymorphism modulated the low-level PE in the LEFT VENTRAL striatum

**Effect sizes:**

- Performance accuracy 68 +/- 4%
- Greater reliance on advice for ambiguous 55:45 than 75:25 cues: t(34) = 22.38
- Three-level HGF with Integrated response model won (protected exceedance probability 0.9226)
- MAP estimates: kappa = 0.41 +/- 0.09, omega = -1.47 +/- 1.13, theta = 0.38 +/- 0.11, social weighting zeta = 0.40 +/- 0.10
- Model parameters jointly predicted accuracy R-squared = 28.36%, F = 4.09; social weighting alone R-squared = 17.67%, F = 7.08
- Low-level precision-weighted PE about advice validity in left caudate, right ACC, bilateral anterior insula, right dmPFC and dlPFC
- High-level precision-weighted PE about adviser volatility in right dorsal middle cingulate, positively correlated with left septum
- COMT Val-to-Met polymorphism modulated the low-level PE in the LEFT VENTRAL striatum

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (advice accuracy/validity) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; trustworthiness/fidelity and volatility of intentions) [social] |

## Algorithmic level

**Winning model:** Three-level HGF with integrated response model (M1): κ coupling, ω tonic log-volatility, ϑ meta-volatility, ζ social weighting parameter, sigmoid response function with volatility-dependent decision noise

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Prediction error learning / hierarchical belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- κ (kappa): coupling between levels 2 and 3; mean = 0.41 (study 1), 0.52 (study 2)
- ω (omega): tonic log-volatility of adviser fidelity; mean = -1.47 (study 1), -2.80 (study 2)
- ϑ (theta): meta-volatility, evolution rate of x₃; mean = 0.38 (study 1), 0.43 (study 2)
- ζ (zeta) [S]: social weighting parameter, balances social advice vs. non-social cue; mean = 0.40 (study 1), 0.45 (study 2)

**Update rule (LLM generated):**

$$
\Delta \mu _i^(k) \propto  \psi _i^(k) \delta _{i-1}^(k)
$$

**Social term (LLM generated):**

$$
b^(k) = \zeta  \mu _1^(k) + (1 - \zeta ) c^(k)
$$

**Social parameter(s):** ζ (zeta) — weight assigned to social information (advice) relative to non-social cue (pie chart) when integrating information sources for decision-making. Higher ζ = greater reliance on social advice.

**Social parameter, fitted value:** ζ = 0.40

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1: HGF + Volatility + Integrated | HGF (3-level) | 4 | BMS protected exceedance probability |
| M2: HGF + Volatility + Advice only | HGF (3-level) | 3 | BMS protected exceedance probability |
| M3: HGF + Volatility + Cue only | HGF (3-level) | 3 | BMS protected exceedance probability |
| M4: HGF + Decision noise + Integrated | HGF (3-level) | 4 | BMS protected exceedance probability |
| M5: HGF + Decision noise + Advice only | HGF (3-level) | 3 | BMS protected exceedance probability |
| M6: HGF + Decision noise + Cue only | HGF (3-level) | 3 | BMS protected exceedance probability |
| M7: No-volatility HGF + Volatility resp + Integrated | HGF (2-level, no volatility) | 3 | BMS protected exceedance probability |
| M8: No-volatility HGF + Volatility resp + Advice only | HGF (2-level, no volatility) | 2 | BMS protected exceedance probability |
| M9: No-volatility HGF + Volatility resp + Cue only | HGF (2-level, no volatility) | 2 | BMS protected exceedance probability |
| M10: RW + Decision noise + Integrated | Rescorla-Wagner | 3 | BMS protected exceedance probability |
| M11: RW + Decision noise + Advice only | Rescorla-Wagner | 2 | BMS protected exceedance probability |
| M12: RW + Decision noise + Cue only | Rescorla-Wagner | 2 | BMS protected exceedance probability |

**Comparison metric:** Random effects Bayesian model selection (BMS) with protected exceedance probabilities; family-level inference

**Fitting method:** individual-level-fit (MAP estimation using HGF toolbox v3.0, TAPAS)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from HGF computational trajectories)

**Analysis type:** both (whole-brain FWE-corrected + ROI with anatomical masks for VTA/SN and basal forebrain/septum)

**Contrasts:**

- Negative ε₂ (low-level signed precision-weighted PE about advice validity): trials when adviser more misleading than predicted → VTA/SN, ACC, bilateral insula, dmPFC, dlPFC, TPJ, caudate
- Positive ε₂: trials when adviser more helpful than predicted → precuneus, TPJ (anterior), fusiform gyrus
- Positive ε₃ (high-level signed precision-weighted PE about adviser volatility) → septum, dorsal middle cingulate / dACC
- Negative ε₃ → middle cingulate sulcus, paracentral lobule
- Adviser fidelity (μ̂₂) during decision × follow advice → fusiform gyrus, middle cingulate
- Adviser fidelity (μ̂₂) during decision × go against advice → left anterior insula, right TPJ, bilateral paracingulate cortex, bilateral dmPFC, right caudate
- COMT Met/Met > Val/Val × ε₂ → ventral/dorsal striatum

**Key regions:** VS, caudate, striatum, mPFC, dmPFC, dlPFC, ACC, TPJ, insula, AI, midbrain, VTA

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, dmPFC, insula, dlPFC, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| VTA/SN R | 12 | -18 | -11 |
| ACC R | 4 | 36 | 30 |
| dmPFC L | -8 | 26 | 54 |
| insula R | 34 | 18 | -2 |
| insula L | -30 | 27 | 0 |
| superior frontal L | -21 | 38 | 33 |
| dlPFC L | -38 | 21 | 8 |
| dlPFC R | 44 | 15 | 7 |

## Study methodology, limitations and future directions

**Study design:** experiment (adviser's time-varying intentions / advice validity and volatility; social advice vs non-social pie-chart cue)

**Field of study:** Neuroscience

**Method:** fMRI (two separate studies), genetics (COMT and TH SNP genotyping)

**Population:** healthy adults (19–30)

**Sample size:** N = 35 healthy male volunteers (from a pool of 82 healthy male adults aged 19-30, M_age 25 +/- 3.4, all right-handed). Philips Achieva 3T, 8-channel head coil.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (model-based fMRI: low-level PE correlated with dopaminergic midbrain and ToM regions, high-level PE with cholinergic septum; COMT Met/Val genotype (group) modulated ventral-striatum PE responses; social weighting f predicted task performance)

**Code / repository:** not reported

**Limitations (from the paper):**

- fMRI does not permit concluding with certainty that PE activations of midbrain and basal forebrain truly reflect activity of dopaminergic and cholinergic neurons respectively, as these regions also contain glutamatergic and GABAergic neurons
- experimental design did not emphasize the recursive nature of social inference which is an important component of theory of mind — paradigm limited to level 1 theory of mind inference
- pre-recorded advice may limit social cognition
- conclusions restricted to a particular level of social inference and do not cover the full spectrum of theory of mind
- differences in input structure and scanner hardware between the two studies may explain some discrepancies in high-level PE representations across studies

**Future directions (from the paper):**

- These regions also contain glutamatergic and GABAergic neurons, and future pharmacological and other interventional studies will need to establish a firm link between our computational markers and neuromodulatory transmitters.
- Once the relevance of our putative DA/ACh markers for social inference has been causally established using pharmacological studies in healthy volunteers, we intend to extend this computational framework to studies of patients exhibiting salient deficiencies in social learning, including schizophrenia and autism.
- This model-based characterization may serve as a benchmark for future studies on mechanisms of maladaptive theory of mind functions, which may be differentially impaired in psychiatric disorders such as schizophrenia, borderline personality disorder or autism spectrum disorder.
- Our experimental design did not emphasize the recursive nature of social inference, restricting conclusions to level-1 theory of mind and not covering the full spectrum of theory of mind, which future designs should address.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — most neural effects reported as t-scores; no standardized effect sizes (Cohen's d) for neural contrasts
- wc_guidelines rule 3: MEDIUM — simulations used for optimizing stimulus input in study 2, but no formal model simulation/recovery analysis
- wc_guidelines rule 8: MEDIUM — performance prediction analysis but no formal posterior predictive check
- ecological_validity: MEDIUM — deception-free but non-interactive

## Task figure

![Task figure](../task_figures/a1b6b5214ee0f278c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a1b6b5214ee0f278c_s1` · [Open this study on the review website](../index.html#paper/diaconescu2017a)
