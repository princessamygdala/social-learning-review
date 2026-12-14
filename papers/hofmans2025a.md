# Hofmans & Bos (2025)

**Neural correlates of Bayesian social belief updating in the medial prefrontal cortex**

Hofmans, L., & van den Bos, W. (2025). Neural correlates of Bayesian social belief updating in the medial prefrontal cortex. *Cerebral Cortex*, *35*(8), bhaf251. https://doi.org/10.1093/cercor/bhaf251

2025 · peer-reviewed journal · [DOI: 10.1093/cercor/bhaf251](https://doi.org/10.1093/cercor/bhaf251) · [code/repository](https://osf.io/scywf/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People combine their own and others' evidence in a broadly Bayesian way, treating a confident peer as though that peer had seen more data, but with a persistent tilt toward their own information. Peer confidence mattered most when participants were themselves uncertain, so social influence is regulated by the relative reliability of the two sources rather than applied uniformly.

**Research question (LLM generated):** Whether how far people revise an estimate toward a peer depends jointly on their own certainty and on the confidence the peer expresses.

**Study focus (LLM generated):** How own certainty and peer confidence jointly determine how much social information is incorporated when revising an estimate, and which Bayesian model captures that combination

**Task description:** In an online mushroom estimation game participants estimated the percentage of blue mushrooms in a forest after sampling either 45 (certain) or 5 (uncertain) mushrooms. After a first estimate they saw a peer's confidence rating and then the peer's estimate, and could submit a revised estimate. Peer estimates came from real prior participants and sat 15-18 percentage points from the participant's first estimate; no feedback was given.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own perceptual sample) and other (peer's estimate and confidence); source: self + other |
| Target (learns about) | World; true proportion of blue mushrooms in the forest |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | alpha_uncertain, alpha_certain, theta_IC, theta_slope, β |
| θ, social parameter | theta_IC |
| Y, fit to | choice behavior (second estimate E2) |

## Computational level

**Players:** Single agent (participant), single social source (peer whose prior estimates and confidence ratings were collected from real previous participants)

**Agent constellation:** Dyadic-observation (Participant views a single peer's pre-recorded estimate and confidence rating (sourced from a prior participant's data, not a live partner) with no reciprocal exchange back to the peer.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Social cue integration; Source credibility and expertise; Individual versus social learning trade-off; Uncertainty and change; Confidence and information weighting

**Agent goal:**

- Inference: Inferring the true percentage of blue mushrooms in the forest by combining the participant's own sampled evidence with the peer's estimate, precision-weighted by own certainty and the peer's reported confidence.

**Partner type:** human (Peer estimates and confidence ratings were taken from real previous participants who had played the same game; the peer estimate presented was selected to lie 15-18 percentage points from the participant's own first estimate.)

**Setting:** online

**Stimuli:** Mushroom fields (5 or 45 mushrooms per field, blue/red), peer estimate (numeric), peer confidence rating (low/medium/high), slider response

**Keywords:** Bayesian decision-making, computational modeling, neuroimaging, social learning, uncertainty

### Main results and effect sizes

- Main Results:
- Mean social information use = 0.34
- Lower in the certain than uncertain condition (b = -0.05) and increasing with peer confidence (b = 0.09)
- Own certainty x peer confidence interaction (b = -0.02): peer confidence mattered more when participants were uncertain
- Winning model M3d (dual alpha for own certainty, theta intercept and slope for peer confidence, peer-confidence-dependent stay bias) had the lowest BIC
- Participants amplified model-based certainty more when uncertain (median alpha = 28) than certain (median alpha = 4)
- Participants behaved as if the peer had seen 72, 115 and 150 mushrooms for low, medium and high peer confidence
- Parameter recovery for M3d: all r >= 0.62

**Effect sizes:**

- Mean social information use = 0.34
- Lower in the certain than uncertain condition (b = -0.05) and increasing with peer confidence (b = 0.09)
- Own certainty x peer confidence interaction (b = -0.02): peer confidence mattered more when participants were uncertain
- Winning model M3d (dual alpha for own certainty, theta intercept and slope for peer confidence, peer-confidence-dependent stay bias) had the lowest BIC
- Participants amplified model-based certainty more when uncertain (median alpha = 28) than certain (median alpha = 4)
- Participants behaved as if the peer had seen 72, 115 and 150 mushrooms for low, medium and high peer confidence
- Parameter recovery for M3d: all r >= 0.62

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (peer) [social] |
| Source content | action/policy (peer's estimate and confidence report) [social] |
| Target type | world [non-social] |
| Target content | state (true percentage of blue mushrooms in the forest) [non-social] |

## Algorithmic level

**Winning model:** Bayesian beta-distribution model with dual alpha (alpha_uncertain, alpha_certain), linear theta modulation (theta_IC, theta_slope), and stay bias beta exponentially modulated by peer confidence (M3d; 5 params)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / precision weighting

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha_uncertain [S partially]: modulates perceived number of mushrooms in uncertain condition; Exp 1 median = 28, Exp 2 median = 29
- alpha_certain [S partially]: modulates perceived number of mushrooms in certain condition; Exp 1 median = 4, Exp 2 median = 6
- theta_IC [S]: intercept for peer confidence modulation of peer estimate weight; contributes to perceived number of mushrooms seen by peer
- theta_slope [S]: slope for linear modulation of peer estimate weight by peer confidence level
- beta [S]: stay bias parameter, exponentially modulated by peer confidence (stay_bias = beta^confidence_peer); captures tendency to ignore peer information  Note: Exact median values for theta_IC, theta_slope, and beta not directly reported in main text as single numbers; graphical representation in Fig 3C-D. From text: Exp 1 peer seen mushrooms: 72, 115, 150; Exp 2: 55, 149, 241-- these are derived from theta_IC and theta_slope.

**Update rule (LLM generated):**

```text
Methods 'Computational modeling' (Cereb Cortex 35(8): bhaf251): beta-binomial updating; Eq. (2): E1blue = 1 + (E1/100) × N, E1red = 1 + (1 − E1/100) × N [N = number of mushrooms seen, scaled by Eq. (7): N_perceived = N × α_uncertain (uncertain condition) or N × α_certain (certain condition)]; Eq. (3): Pblue = (P/100) × Npeer, Pred = (1 − P/100) × Npeer; Eq. (4): E2blue = E1blue + Pblue, E2red = E1red + Pred; Eq. (5): f(x; E2blue, E2red) = x^{E2blue − 1} (1 − x)^{E2red − 1} / B(E2blue, E2red), 0 ≤ x ≤ 1 (posterior beta PDF over the second estimate)
```

**Social term (LLM generated):**

```text
Eq. (9), Methods 'Model family 2: Individual modulation of the weight of the peer estimate': Npeer = θ_IC + θ_slope × (confidence_peer − 1) ['the weight of the peer estimate increased as the peer reported to be more confident'; confidence level 1 = low, 2 = medium, 3 = high]; Eq. (11), 'Model family 3: Stay bias', winning M3d: stay bias = β^{confidence_peer}; 'the PDF was then multiplied by (1 − stay bias)'
```

**Social parameter(s):** theta_IC and theta_slope (jointly determine weight given to peer's estimate as a function of peer confidence); beta (stay bias exponentially modulated by peer confidence -- determines whether peer information is integrated at all)

**Social parameter, fitted value:** theta_IC = 72

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M0 | Bayesian beta | 0 | BIC |
| M1a | Bayesian beta | 1 | BIC |
| M1b | Bayesian beta | 2 | BIC |
| M2a | Bayesian beta | 3 | BIC |
| M2b | Bayesian beta | 4 | BIC |
| M2c | Bayesian beta | 5 | BIC |
| M3a | Bayesian beta + stay bias | 5 | BIC |
| M3b | Bayesian beta + stay bias | 6 | BIC |
| M3c | Bayesian beta + stay bias | 5 | BIC |
| M3d | Bayesian beta + stay bias | 5 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion), summed across participants

**Fitting method:** individual-level-fit (grid search + maximum likelihood estimation using L-BFGS-B algorithm, per participant)

**Fitted data:** choice behavior (second estimate E2)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- GLMs with model-based own certainty and model-based peer confidence as parametric modulators; additional GLM with KL divergence as parametric modulator; supplemental GLM with model-free condition regressors; exploratory PPI-like connectivity analysis

**Analysis type:** both (whole-brain analysis within a predefined mask covering frontal lobes, insula, TPJ, and striatum, with cluster-level FWE correction; supplementary whole-brain results also reported; exploratory ROI-based connectivity analysis)

**Contrasts:**

- Model-based own certainty (parametric modulator at E1 onset, first 500 ms): positive effect (certain > uncertain) and negative effect (uncertain > certain)
- Model-based peer confidence (parametric modulator at social information onset, 4000 ms): positive effect
- KL divergence (parametric modulator at social information onset): positive effect
- Supplemental: model-free own certainty (certain vs. uncertain conditions)
- model-free peer confidence (parametric by confidence level)
- Exploratory connectivity: seed (uncertainty-related mPFC) x KL divergence interaction on peer-confidence-related mPFC ROIs -- null result

**Key regions:** caudate, mPFC, dlPFC, ACC, insula, AI

### Peak coordinates (MNI)

unavailable — not in main text or supplement. VERIFIED during the 2026-09 pass: the main text cites Table S3 for its cluster results, but the supplement supplied with this paper (both the .docx and its .txt conversion) contains only Table S1 (parameter recovery) and Table S2 (parameter correlations). No S3-S5 exists in the files available, so no coordinate table was withheld by a conversion failure; it is absent from the materials themselves.

## Study methodology, limitations and future directions

**Study design:** experiment (own certainty (amount of information seen before first estimate) x peer confidence (low/medium/high))

**Field of study:** Neuroscience

**Method:** fMRI (Experiment 2); behavioral/online (Experiment 1)

**Population:** healthy adults (18–45)

**Sample size:** N = 101 analyzed (50 women; M_age 24.0, SD 5.7, range 18-45) of 137 recruited via Prolific (135 completed; 34 excluded: 19 who did not understand the task, 15 with zero social information use on >70% of trials). Ethics 2021-DP-13538.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The Bayesian model was fit with condition-specific parameters (dual alpha for certain vs uncertain and peer-confidence-dependent theta) and the resulting model-based own-certainty and peer-confidence estimates were used as fMRI regressors; parameters describe how belief updating varied with the two manipulations.)

**Code / repository:** [https://osf.io/scywf/](https://osf.io/scywf/)

**Limitations (from the paper):**

- Our current design makes it challenging to definitively tease apart the separate neural correlates of peer confidence and belief updating, as participants most likely start the integration of the personal and peer information immediately upon seeing the peer information"
- "Another limitation lies in the way information was presented across own certainty conditions... This creates a potential confound between inferential certainty and perceptual certainty"
- "The ecological validity of our task design... the social component was somewhat constrained, with participants receiving explicit confidence reports, rather than engaging in interactive social exchanges or interpreting implicit social cues"
- "Our modeling approach was limited to a Bayesian framework... we did not directly compare Bayesian models to alternative model families, such as sequential sampling models"
- "Our study design (e.g., trial number, sample size) was suboptimal to detect subtle trial-by-trial changes in connectivity

**Future directions (from the paper):**

- Future work using for example representational similarity analyses could prove useful to distinguish between these possibilities.
- To ameliorate this, one could reverse the order of the first-hand experience and the peer information in half of the trials, such that both pieces of information are isolated at the first timepoint.
- The social component was somewhat constrained, with participants receiving explicit confidence reports, rather than engaging in interactive social exchanges or interpreting implicit social cues such as in real-world settings.
- This creates a potential confound between inferential certainty and perceptual certainty ... that could have influenced the neural signals, which future designs should disentangle.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak: LOW confidence -- Tables S3-S5 referenced in text but could not be extracted from .docx supplement. The .txt extraction of the supplement only captured Tables S1-S2 and figure captions.
- model_params (exact median values for theta_IC, theta_slope, beta): MEDIUM confidence -- derived from text description of "as if" mushroom counts but exact parameter medians not tabulated in main text.
- analysis_type: MEDIUM confidence -- described as whole-brain within a restricted mask (frontal lobe, insula, TPJ, striatum), which is an intermediate between whole-brain and ROI.
- eligibility_flag: HIGH confidence -- clearly meets all criteria.
- social degree of task: MEDIUM confidence -- task uses real peer data but no interactive component; no TPJ/dmPFC activation for peer confidence.

---

Study ID `a53ac421a426041d2_s1` · [Open this study on the review website](../index.html#paper/hofmans2025a)
