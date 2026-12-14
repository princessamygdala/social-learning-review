# Sevgi et al. (2020)

**Social Bayes: Using Bayesian modeling to study autistic trait-related differences in social cognition**

Sevgi, M., Diaconescu, A. O., Henco, L., Tittgemeyer, M., & Schilbach, L. (2020). Social Bayes: Using Bayesian modeling to study autistic trait-related differences in social cognition. *Biological Psychiatry*, 87(2), 185–193. https://doi.org/10.1016/j.biopsych.2019.09.032

2020 · peer-reviewed journal · [DOI: 10.1016/j.biopsych.2019.09.032](https://doi.org/10.1016/j.biopsych.2019.09.032)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Differences associated with autistic traits appeared as difficulty discounting a social cue once it became unreliable, not as a failure to use social information in the first place. The relevant deficit is in adjusting the weight given to a social source, which reframes reduced social attention as a problem of calibration.

**Research question (LLM generated):** Whether autistic traits relate to how implicit social gaze cues are weighted against direct reward evidence.

**Study focus (LLM generated):** Social cue integration in learning; autistic trait-related differences in integrating implicit social gaze cues into probabilistic reward learning about nonsocial stimuli.

**Task description:** Participants played a probabilistic card game in which they chose between two cards (blue/green) to earn rewards, while a face cue in the center of the screen shifted its gaze toward one of the cards before each choice. Card reward probabilities and gaze accuracy (congruency with winning card) varied independently across stable and volatile phases over 120 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (virtual face gaze direction) + world (card reward outcomes). Source: social (gaze cue) and nonsocial (card feedback). |
| Target (learns about) | World; card reward probabilities and gaze cue reliability/accuracy. Target: nonsocial (card probabilities) and social (gaze accuracy). |
| f, model | hierarchical Gaussian filter |
| θ, parameters | kappa_g, kappa_c, omega_g, omega_c, β, ζ |
| θ, social parameter | ζ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single implicit social cue (virtual face with gaze)

**Agent constellation:** Dyadic-observation [medium confidence] (The only social element is a single virtual face whose gaze direction implicitly cues (with varying accuracy) which card is rewarded; it is a passive, non-interactive social cue rather than a demonstrator performing an action, so this is a borderline call between Individual and Dyadic-observation. Coded as Dyadic-observation because the task is explicitly designed around integrating a single implicit social agent's gaze behavior.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Uncertainty and change; Social cue integration; Source credibility and expertise; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of the two cards (blue or green) is the winning card on the current trial.
- Inference: Inferring the current accuracy of the gaze cue, i.e. how likely the face is to look toward the winning card, and its volatility.

**Partner type:** artificial (A single scripted virtual face whose gaze direction was manipulated according to a fixed probabilistic schedule; participants were told only that the face was there to make the display more interesting.)

**Setting:** lab

**Stimuli:** Two colored cards (blue/green) with reward values (1-9), central face with directional gaze cue, binary feedback (green tick/red cross)

**Keywords:** Autistic traits, Bayesian modeling, Computational psychiatry, Reward-based learning, Social cognition, Social gaze

### Main results and effect sizes

- Main Results:
- Higher AQ scores associated with lower total task scores (r = -.39, 95% CI = -0.68 to -0.13)
- Significant group x condition interaction for card coupling parameter κ_c (F(1,35) = 10.74, p = .0025)
- Low AQ group showed larger κ_c in incongruent vs. congruent first condition (t(16) = -2.55, p = .04 Bonferroni corrected)
- Significant group x condition interaction for belief precision about card probabilities (F(1,35) = 10.82, p = .02)
- AQ scores correlated with taking misleading gaze advice in volatile low-accuracy phase (R² = 22.28%, F(35) = 9.74, p = .0037; r = .52, 95% CI = 0.29 to 0.75)
- Significant group x condition interaction for self-reported reliance on gaze (F(1,35) = 5.89, p = .021)

**Effect sizes:**

- r = -.39 (AQ-task score); R² = 22.28% (AQ-gaze reliance in volatile phase); r = .52 (AQ-misleading gaze following)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (virtual face/gaze agent) [social] |
| Source content | action/policy (gaze direction indicating card) [social] |
| Target type | world [non-social] |
| Target content | state (card reward probabilities) [non-social] |

## Algorithmic level

**Winning model:** 3-level HGF with integrated response model (M5); parallel HGF for card and gaze with precision-weighted integration; parameters: κ_g, κ_c, ω_g, ω_c, β, ζ

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Bayesian belief updating (precision-weighted prediction error learning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- κ_g: coupling between levels 2 and 3 for gaze (phasic learning rate component for gaze); prior mean = 0.50 (logit space), prior variance = 1
- κ_c: coupling between levels 2 and 3 for card (phasic learning rate component for card) [S — modulated by social context]; prior mean = 0.50 (logit space), prior variance = 1
- ω_g: meta-volatility for gaze (tonic volatility); prior mean = 0.56 (logit space), prior variance = 1
- ω_c: meta-volatility for card (tonic volatility); prior mean = 0.56 (logit space), prior variance = 1
- β: inverse decision temperature; prior mean = 48 (log space), prior variance = 2⁵
- ζ: weight on precision of inferred gaze accuracy / social cue bias [S]; prior mean = 1 (log space), prior variance = 2⁵  Note: Mean fitted values not reported in main text. Supplement not accessible.

**Update rule (LLM generated):**

```text
Methods 'Computational Modeling' (Biol Psychiatry 87:185-193, p. 188): two parallel 3-level HGFs for gaze and card; 'the belief at each level is updated by the precision-weighted PE' with precisions Eq. (1): π_{2, g}^(t) = π̂_{2, g}^(t) + μ̂_{1, g}^(k)(1 − μ̂_{1, g}^(k)), π_{2, c}^(t) = π̂_{2, c}^(t) + μ̂_{1, c}^(k)(1 − μ̂_{1, c}^(k)); Eq. (2): π̂_{2, g}^(t) = 1/(1/π_{2, g}^(t−1) + exp(κ_g μ_{3, g}^(t−1))), π̂_{2, c}^(t) = 1/(1/π_{2, c}^(t−1) + exp(κ_c μ_{3, c}^(t−1))); Eq. (5): μ̂_{1, g}^(t) = s(μ_{2, g}^(t−1)) = 1/(1 + exp(−μ_{2, g}^(t−1))); Eq. (6): π̂_{1, g}^(t) = 1/(μ̂_{1, g}^(t)(1 − μ̂_{1, g}^(t))), π̂_{1, c}^(t) = 1/(μ̃_{1, c}^(t)(1 − μ̃_{1, c}^(t))). The mean-update equations themselves (μ_2, μ_3) are not written out; the paper refers to Mathys et al. (2011) and Diaconescu et al. (2014)
```

**Social term (LLM generated):**

```text
Eqs. (3)-(4), 'Precision Weighted Response Model' (p. 188): w_g^(t) = ζ π̂_{1, g}^(t) / (ζ π̂_{1, g}^(t) + π̂_{1, c}^(t)), w_c^(t) = π̂_{1, c}^(t) / (ζ π̂_{1, g}^(t) + π̂_{1, c}^(t)) (3); b^(t) = w_g^(t) μ̂_{1, g}^(t) + w_c^(t) μ̃_{1, c}^(t) (4) ['Response model parameter ζ is the weight on the precision of inferred gaze accuracy or the additional bias toward the social cue']
```

**Social parameter(s):** ζ (zeta) — weight on the precision of inferred gaze accuracy; controls the additional bias toward the social cue in the response model, determining how much social information (gaze) influences the combined belief used for card choice. κ_c is also socially relevant as it reflects how the social gaze schedule modulates learning about card probabilities.

**Social parameter, fitted value:** ζ = 1

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Normative HGF + CardOnly | HGF | 1 | log model evidence (via variational Bayes) |
| Normative HGF + Integrated | HGF | 2 | log model evidence |
| 3-level HGF + CardOnly | HGF | 5 | log model evidence |
| M5: 3-level HGF + Integrated (WINNING) | HGF | 6 | log model evidence |

**Comparison metric:** Log model evidence (via variational Bayes inversion of the HGF). Specific comparison statistics (e.g., BMS exceedance probability) are in the Supplement (not accessible).

**Fitting method:** individual-level-fit (maximum a posteriori estimation via variational Bayes inversion)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (20–37)

**Sample size:** N = 36 (18 high AQ, 18 low AQ; 19 men, 17 women; age range 20-37 years, mean age 26.25 years); prescreened based on AQ scores up to 25; median split at AQ = 15.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Autistic-trait (AQ) scores, measured as a continuous individual difference, correlated with model parameters: higher AQ was linked to a failure to adapt belief precision and reduced weighting of the social cue when inferring the nonsocial cue.)

**Code / repository:** not reported

**Limitations (from the paper):**

- We cannot rule out intact precision-weighted PE processing in patients with autism, as our sample comprised healthy subjects"
- "One can speculate that in a patient sample, impaired inference about the social cue in addition to the reduced integration of social information could be observed"
- "Future research should include testing patients with a formal diagnosis of autism to explore whether the observed differences hold across the entire autistic spectrum"
- the paradigm could be used with neuroimaging to investigate neural underpinnings.

**Future directions (from the paper):**

- Future research should include testing patients with a formal diagnosis of autism to explore whether the observed differences hold across the entire autistic spectrum.
- The experimental paradigm introduced here and our analysis approach could be used together with neuroimaging to investigate which activity and connectivity profiles in brain regions relevant for social cognition underlie the observed autistic trait-related behavioral differences.
- One can speculate that in a patient sample, impaired inference about the social cue in addition to the reduced integration of social information could be observed.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM confidence — full model space is described in the Supplement (not accessible); reconstructed from Table 2 and text references
- model_comparison_metric: MEDIUM confidence — log model evidence inferred from HGF/variational Bayes framework; specific metric name not stated in main text
- model_params (fitted values): LOW confidence — mean fitted values not reported in main text
- wc_guidelines rules 3, 5, 6, 8: MEDIUM confidence — these may be reported in the Supplement which was not accessible

## Task figure

![Task figure](../task_figures/a5c364d5139293d80.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a5c364d5139293d80_s1` · [Open this study on the review website](../index.html#paper/sevgi2020a)
