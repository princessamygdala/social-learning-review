# Diaconescu et al. (2020)

**Neural arbitration between social and individual learning systems**

Diaconescu, A. O., Stecy, M., Kasper, L., Burke, C. J., Nagy, Z., Mathys, C., & Tobler, P. N. (2020). Neural arbitration between social and individual learning systems. *eLife*, 9, e54051. https://doi.org/10.7554/eLife.54051

2020 · peer-reviewed journal · [DOI: 10.7554/eLife.54051](https://doi.org/10.7554/eLife.54051) · [code/repository](https://github.com/elifesciences-publi-)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants shifted between the two sources according to their relative precision, with an overall lean toward the advice, and the underlying learning parameters were the same for advice and for cards, so the social and individual streams differed in weighting rather than in mechanism. Arbitration toward one's own evidence engaged lateral prefrontal, supplementary motor, and midbrain regions while arbitration toward the adviser engaged amygdala, ventromedial prefrontal, and temporoparietal regions, indicating that the choice of which source to trust is itself an implemented computation.

**Research question (LLM generated):** How the brain decides whether to rely on an adviser's recommendation or on one's own sampled evidence when both vary in reliability.

**Study focus (LLM generated):** Learning from advice; arbitration between social and individual learning systems under volatility

**Task description:** Participants predicted the outcome of a binary card draw (blue or green) using recommendations from a gender-matched advisor (presented via video) and/or self-sampled card outcomes. They wagered 1–10 points on each prediction, with card color probabilities and advisor fidelity varying independently across stable and volatile phases in a 2x2 factorial design over 160 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (advisor's recommendations) and self (individually sampled card outcomes) |
| Target (learns about) | Other (advisor's fidelity/intentions and their volatility); world (card color reward probabilities and their volatility) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | kappa_c, kappa_a, omega_c, omega_a, z (social bias), beta_ch (decision noise), b1, b2, b3, b4, b5, b6 (wager response weights) |
| θ, social parameter | κ_a |
| Y, fit to | choice behavior and wager amount (wagered points as continuous confidence measure) |

## Computational level

**Players:** Single agent (participant), single advisor (pre-recorded video, gender-matched)

**Agent constellation:** Dyadic-observation (Participant receives recommendations from a single gender-matched advisor presented via pre-recorded video; the advisor does not respond live to the participant's choices, so this is passive observation of one social information source alongside self-sampled (non-social) outcomes.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Strategy arbitration and selection; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a blue or a green card will be drawn on each trial, using the advisor's recommendation and/or the self-sampled card color history.
- Inference: Inferring the advisor's underlying intention to be helpful or misleading, and the volatility of that intention, as a hierarchical belief separate from beliefs about card color probability.
- Evaluation: Setting the wager (1-10 points) as an index of decision confidence, which the response model derives from a linear combination of arbitration, informational uncertainty and volatility for each source.
- Action / policy: Arbitrating which information source to act on, formalized as the ratio of the precisions of the predictions afforded by the social and individual learning systems, and mapping the arbitrated belief onto the binary choice.

**Partner type:** human (A gender-matched human advisor shown in pre-recorded videos taken from an earlier genuine face-to-face session; the paradigm is described as deception-free, and the advisor received real monetary incentives to give helpful or misleading advice depending on task phase.)

**Setting:** lab

**Stimuli:** Pre-recorded advisor videos (2s each), binary card color outcomes (blue/green), wager scale (1–10 points), cumulative score feedback

### Main results and effect sizes

- Main Results:
- Participants arbitrated between advice and individual card information based on relative precision; the arbitrated three-level HGF was the winning model (protected exceedance probability f_p = 0.999; Bayes Omnibus Risk = 4.26e-11)
- Social bias parameter z was significantly above zero (t(36) = 5.09, p = 1.07e-05), indicating participants relied more on advisor recommendations than own card sampling
- Learning parameters (κ, ω) did not differ between social and individual information sources and were highly correlated (r₁ = 0.55, p = 0.003 for κ; r₂ = 0.64, p = 0.001 for ω)
- Wager amount explained by belief uncertainty (t(37) = −10.37, p_bonf = 1.0e-11), arbitration (t(37) = 5.16, p_bonf = 5e-05), and estimated advisor volatility (t(37) = −7.41, p_bonf = 4.75e-08)
- Model-predicted wager correlated with actual wager across all conditions (r = 0.62–0.81)
- Advice helpfulness ratings explained by model parameters (R² = 32.2%, F = 2.46, p = 0.04), driven by κ_a (r(37) = 0.47, p = 0.0026)
- Arbitrating in favor of individual information: right DLPFC [36, 46, 30], left SMA/anterior cingulate sulcus [−2, −8, 52], midbrain/SN [−6, −18, −12]
- Arbitrating in favor of social information: right amygdala [18, −10, −16], vmPFC [−2, 46, −10], OFC [26, 34, −10], right anterior TPJ [56, −52, 24], right precuneus [6, −51, 32]
- Dopaminergic midbrain (SN) arbitrated in favor of individual information (ROI analysis, p < 0.05 FWE corrected)

**Effect sizes:**

- Cohen's f ≥ 0.4 for all parameter recovery comparisons
- Wager–model correlations: r = 0.62 (advice stable), r = 0.63 (advice volatile), r = 0.81 (card stable), r = 0.80 (card volatile)
- Advice helpfulness: R² = 32.2%; κ_a: r = 0.47
- Social bias z: t(36) = 5.09

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (advice recommendation about card color) [social] |
| Target type | other (advisor) [social] |
| Target content | state (mental state; advisor's fidelity/intentions and their volatility) [social] |

## Algorithmic level

**Winning model:** Arbitrated three-level HGF (2-branch hierarchical Gaussian filter with 3 levels per branch; 4 perceptual params: κ_a, κ_c, ω_a, ω_c; 1 social bias z; 1 decision noise β_ch; 6 wager response params b₁–b₆)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating / precision-weighted arbitration

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- κ_c (coupling, card): mean = 0.58, SD = 0.17
- κ_a (coupling, advice) [S]: mean = 0.56, SD = 0.28
- ω_c (meta-volatility, card): mean = 0.59, SD = 0.07
- ω_a (meta-volatility, advice) [S]: mean = 0.62, SD = 0.09
- z (social bias) [S]: mean = 1.03, SD = 1.24
- β_ch (decision noise / inverse temperature): mean = 2.25, SD = 0.92
- b₁ (belief uncertainty → wager): mean = −1.59, SD = 0.94
- b₂ (arbitration → wager): mean = 1.42, SD = 1.69
- b₃ (informational uncertainty advice → wager): mean = 0.23, SD = 1.37
- b₄ (informational uncertainty card → wager): mean = 0.63, SD = 1.24
- b₅ (volatility advice → wager): mean = −2.97, SD = 2.47
- b₆ (volatility card → wager): mean = −0.51, SD = 1.83

**Update rule (LLM generated):**

$$
\Delta \mu _i^(k) \propto  (\pi _{i-1}^(k) / \pi _i^(k)) \delta _{i-1}^(k)
$$

**Social term (LLM generated):**

$$
\zeta _{i,a}^(k) = z \pi _{i,a}^(k) / (z \pi _{i,a}^(k) + \pi _{i,c}^(k))
$$

**Social parameter(s):** z (social bias): log-space parameter reflecting degree of reliance on advisor recommendations independent of reliability; significantly positive (mean = 1.03), indicating participants preferentially weighted social over individual information. κ_a (coupling, advice) and ω_a (meta-volatility, advice) govern learning rate sensitivity to advisor volatility.

**Social parameter, fitted value:** κ_a = 0.56 (SD = 0.28)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Arbitrated 3-level HGF | Three-level HGF | 12 | LME / BMS (protected exceedance probability) |
| Advice-only 3-level HGF | Three-level HGF | 11 | LME / BMS |
| Card-only 3-level HGF | Three-level HGF | 11 | LME / BMS |
| Arbitrated Normative HGF | Normative HGF | 10 | LME / BMS |
| Advice-only Normative HGF | Normative HGF | 9 | LME / BMS |
| Card-only Normative HGF | Normative HGF | 9 | LME / BMS |
| Arbitrated 2-level HGF | Two-level HGF (no volatility) | 10 | LME / BMS |
| Advice-only 2-level HGF | Two-level HGF (no volatility) | 9 | LME / BMS |
| Card-only 2-level HGF | Two-level HGF (no volatility) | 9 | LME / BMS |

**Comparison metric:** Log model evidence (LME) with random-effects Bayesian model selection (BMS); protected exceedance probability; Bayes Omnibus Risk

**Fitting method:** individual-level-fit (MAP estimation per participant using HGF toolbox v3.0 / TAPAS)

**Fitted data:** choice behavior and wager amount (wagered points as continuous confidence measure)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from HGF computational trajectories) + univariate GLM (factorial analysis of task phases)

**Analysis type:** both (whole-brain FWE cluster-level corrected + ROI analysis for neuromodulatory nuclei)

**Contrasts:**

- Undirected arbitration (F-test): ζ signal regardless of direction → vmPFC, OFC, frontopolar cortex, VLPFC, midbrain, amygdala, anterior insula, thalamus, cerebellum, occipital regions
- Directed arbitration for individual information (ζ_c, positive t-contrast): → DLPFC, SMA/anterior cingulate sulcus, midbrain (SN)
- Directed arbitration for social information (ζ_a, positive t-contrast): → amygdala, vmPFC, OFC, VLPFC, frontopolar cortex, anterior TPJ, STS, precuneus
- Social weighting vs. non-social weighting: subgenual ACC > for social
- bilateral cerebellum, occipital cortex, anterior cingulate sulcus > for non-social
- Main effect of stability (stable > volatile): supramarginal gyrus, inferior occipital gyri, anterior insula, postcentral/precentral gyri
- Information source × task phase interaction: midbrain, thalamus, OFC, VLPFC, SMA, occipital regions
- Neuromodulatory ROI: SN (dopaminergic) activated by individual arbitration
- PPT/LDT (cholinergic) by advice volatility PE

**Key regions:** vmPFC, mPFC, dlPFC, OFC, ACC, sgACC, TPJ, STS, AI, amygdala, precuneus, midbrain

**Regions, atlas parcels of the reported peaks (LLM generated):** insula, hippocampus, PCC/precuneus, dmPFC, dlPFC, vmPFC, ACC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Midbrain | −6 | −18 | −12 |
| Left thalamus | −12 | −18 | 8 |
| Left anterior insula | −44 | 2 | 0 |
| Right anterior insula | 48 | 6 | −2 |
| Right fusiform gyrus | 28 | −78 | −10 |
| Left fusiform gyrus | −28 | −76 | −10 |
| Right inferior occipital gyrus | 48 | −68 | −10 |
| Left inferior occipital gyrus | −42 | −68 | −4 |
| Right calcarine sulcus | 12 | −86 | 6 |
| Left superior temporal gyrus | −60 | −30 | −2 |
| Right superior temporal sulcus | 52 | −18 | −8 |
| Right amygdala | 18 | −10 | −16 |
| Right precuneus | 4 | −52 | 30 |
| Left dorsomedial PFC | −10 | 44 | 52 |
| Right superior medial PFC | 4 | 56 | 28 |
| Right VLPFC | 50 | 36 | 0 |
| Right frontopolar cortex | 4 | 54 | 30 |
| Right OFC | 26 | 34 | −10 |
| Left vmPFC | −2 | 46 | −10 |
| Right supramarginal gyrus | 54 | −30 | 50 |
| Right cerebellum | 18 | −48 | −18 |
| Left midbrain | −6 | −18 | −10 |
| Left thalamus | −16 | −18 | 8 |
| Right thalamus | 22 | −30 | 4 |
| Left anterior insula | −44 | 2 | 0 |
| Right anterior insula | 36 | 16 | 8 |
| Left SMA/anterior cingulate sulcus | −2 | −8 | 52 |
| Right DLPFC | 36 | 46 | 30 |
| Right middle occipital gyrus | 12 | −86 | 6 |
| Left middle occipital gyrus | −32 | −82 | 16 |
| Right superior occipital gyrus | 28 | −78 | 30 |
| Left superior occipital gyrus | −26 | −82 | 32 |
| Right cerebellum | 18 | −48 | −18 |
| Right precuneus | 6 | −51 | 32 |
| Right amygdala | 18 | −10 | −16 |
| Left anterior cingulate cortex | −2 | 44 | −10 |
| Right vmPFC | 8 | 52 | 14 |
| Right VLPFC | 50 | 36 | 0 |
| Right frontopolar cortex | 4 | 62 | 22 |
| Right OFC | 28 | 26 | −16 |
| Right middle frontal gyrus | 38 | 14 | 28 |
| Left superior temporal gyrus | −60 | −30 | −2 |
| Right superior temporal sulcus | 52 | −18 | −8 |
| Right anterior TPJ | 56 | −52 | 24 |
| Left cerebellum | −24 | −84 | −34 |

## Study methodology, limitations and future directions

**Study design:** experiment (volatility (stability) of social advice vs individually-sampled card information, independently varied in a 2x2 factorial (source x stable/volatile))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=23.6)

**Sample size:** N = 48 recruited (mean age 23.6 ± 1.4, 32 females); N = 38 entered final analysis (mean age 24.2 ± 1.3, 26 females) after excluding 10 (2 pilots, 1 head pain, 1 fell asleep, 6 stimulus malfunction)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The HGF-derived arbitration signal (relative precision) tracked the manipulated volatility of each source and correlated with modality-specific brain activity (dlPFC/midbrain for individual, vmPFC/amygdala for social); participants relied more on advice when the advisor was stable and on own experience when the advisor was volatile.)

**Code / repository:** [https://github.com/elifesciences-publi-](https://github.com/elifesciences-publi-)

**Limitations (from the paper):**

- One limitation of our study is that it did not include reciprocal social interactions, but rather used pre-recorded videos of human partners. ToM processes may be more prominent in interactive paradigms or interactions that involve higher levels of recursive thinking. By extension, our study may have limited generalizability to real-world social interactions"
- "we did not include a non-social control task. Thus, it is unclear how 'social' the presently investigated form of learning about the advisor's fidelity and volatility actually is

**Future directions (from the paper):**

- An intriguing extension of the current study concerns the question of whether arbitration occurs differently in patients with psychiatric and neurodevelopmental disorders involving ToM processes... Future work may test these intriguing possibilities.
- Our study did not include reciprocal social interactions, but rather used pre-recorded videos of human partners. ToM processes may be more prominent in interactive paradigms or interactions that involve higher levels of recursive thinking.
- Whether the process we identified is specifically social in nature or rather reflects learning from an indirect information source needs to be examined in future studies by including an additional control condition.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- n_params in all_models_tested: MEDIUM confidence — exact parameter counts not itemized per model; inferred from which parameters are free vs. fixed across model families
- model_mb_mf: HIGH — classified as Bayesian (not RL)
- ecological_validity: HIGH — limitations explicitly discussed by authors

## Task figure

![Task figure](../task_figures/a7bae18ba1c06d93c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a7bae18ba1c06d93c_s1` · [Open this study on the review website](../index.html#paper/diaconescu2020b)
