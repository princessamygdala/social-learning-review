# Zhang et al. (2025)

**Aberrant predictive learning along the positive schizotypy–autistic traits continuum: Evidence from ambiguous social information processing**

Zhang, Z.-H., Hu, K.-X., Shi, Y.-C., & Zhou, H.-Y. (2025). Aberrant predictive learning along the positive schizotypy–autistic traits continuum: Evidence from ambiguous social information processing. *Asian Journal of Psychiatry, 111*, 104666. https://doi.org/10.1016/j.ajp.2025.104666

2025 · peer-reviewed journal · [DOI: 10.1016/j.ajp.2025.104666](https://doi.org/10.1016/j.ajp.2025.104666)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People readily learn gaze-emotion contingencies and let the resulting expectations color how they read ambiguous faces. Positive schizotypy was associated with slower belief updating and greater assumed volatility of the environment, whereas autistic traits showed almost no relation to the model parameters, so the two dimensions are not mirror images at the level of social predictive learning.

**Research question (LLM generated):** Whether positive schizotypy and autistic traits are associated with distinct alterations in learning to predict emotions from other people's gaze.

**Study focus (LLM generated):** Social predictive learning; associative learning of gaze-emotion contingencies along the autism-schizophrenia continuum

**Task description:** Participants view a gaze direction cue (left or right), predict whether the upcoming emotional face will be positive or negative, then judge the valence of the presented face (happy, angry, or ambiguous surprised). Cue-outcome associations reverse unpredictably across blocks, requiring learning and updating of predictions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's gaze direction (social cue predicting emotional valence) |
| Target (learns about) | Emotional valence of others' facial expressions |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω2, ω3, Π_a, Π_m, Π_p, σ2(0) (initial variance level 2), σ3(0) (initial variance level 3) |
| θ, social parameter | $\Pi_a$ |
| Y, fit to | Choice behavior (prediction responses and perceptual judgment responses) |

## Computational level

**Players:** Single agent (participant), no interactive partner

**Agent constellation:** Individual (A single generic gaze-cue-to-facial-expression association is learned across trials (adapted social cue-outcome associative learning task); there is no live partner and no set of distinct individual social targets tracked separately (unlike, e.g., Frey 2019's multi-face design).)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Emotion inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting, from the gaze direction cue, whether the upcoming face will be positive or negative, across unsignalled reversals of the cue-emotion mapping.
- Inference: Attributing an emotional state (positive versus negative) to an ambiguous surprised face, where the judgment must be resolved by the learned prior rather than by the sensory evidence.

**Partner type:** none (No social counterpart. Neutral and emotional face photographs of Chinese college students serve as stimuli only; there is no partner who acts or receives outcomes.)

**Setting:** lab

**Stimuli:** Neutral face gaze direction cues (left/right), emotional faces (happy, angry, surprised) from Tsinghua Facial Expression Database; Chinese young adult faces

**Keywords:** Predictive Coding, Positive Schizotypal Traits, Autistic Traits, Associative Learning, Social Information

### Main results and effect sizes

- Participants learned cue-outcome associations above chance (prediction accuracy M = .733 vs. 0.5; t(120) = 22.043, p < .001)
- Prediction accuracy improved from first to last 10 trials within subblocks (F(1,119) = 112.171, p < .001, $\eta^2$ = .483)
- Ambiguous face judgments biased by expectations (t(120) = 7.467, p < .001)
- CAPE positive frequency negatively correlated with $\omega_2$ (belief update rate) (r = -.207, p = .023)
- SPQ positive correlated with $\Pi_m$ (sensory memory precision) (r = .235, p = .010) and $\Pi_p$ (priming precision) (r = .191, p = .036)
- PC2 (ASD-SSD oppositional dimension) correlated with $\Pi_m$ (r = .237, p = .009) and $\Pi_p$ (r = .220, p = .015)
- CAPE positive frequency correlated with $\mu_3$ (environmental volatility) (r = .196, p = .031) and $\Pi_m$ (r = .188, p = .038)
- No significant associations between autistic traits (AQ) and computational model parameters (except AQ Attention Switching with negative bias shift, r = .213, p = .019)
- Expected emotions identified more accurately than unexpected (M = .973 vs. .951; t(120) = 5.156, p < .001)

**Effect sizes:**

- Participants learned cue-outcome associations above chance (prediction accuracy M = .733 vs. 0.5; t(120) = 22.043, p < .001)
- Prediction accuracy improved from first to last 10 trials within subblocks (F(1,119) = 112.171, p < .001, $\eta^2$ = .483)
- Ambiguous face judgments biased by expectations (t(120) = 7.467, p < .001)
- CAPE positive frequency negatively correlated with $\omega_2$ (belief update rate) (r = -.207, p = .023)
- SPQ positive correlated with $\Pi_m$ (sensory memory precision) (r = .235, p = .010) and $\Pi_p$ (priming precision) (r = .191, p = .036)
- PC2 (ASD-SSD oppositional dimension) correlated with $\Pi_m$ (r = .237, p = .009) and $\Pi_p$ (r = .220, p = .015)
- CAPE positive frequency correlated with $\mu_3$ (environmental volatility) (r = .196, p = .031) and $\Pi_m$ (r = .188, p = .038)
- No significant associations between autistic traits (AQ) and computational model parameters (except AQ Attention Switching with negative bias shift, r = .213, p = .019)
- Expected emotions identified more accurately than unexpected (M = .973 vs. .951; t(120) = 5.156, p < .001)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (face displaying gaze direction) [social] |
| Source content | stimulus (gaze direction as predictive cue) [social] |
| Target type | other (face) [social] |
| Target content | state (emotional valence of facial expression) [social] |

## Algorithmic level

**Winning model:** HGF (3-level) + APM perceptual model (associative learning + priming + sensory memory); Model 8 (APM). Parameters: $\omega_2$ (second-level learning rate, M = -0.480, SD = 2.254), $\omega_3$ (third-level learning rate, M = -6.610, SD = 0.702), $\Pi_a$ (associative learning precision, M = 1.127, SD = 0.423) [S], $\Pi_m$ (sensory memory precision, M = 1.053, SD = 0.790), $\Pi_p$ (priming precision, M = 0.271, SD = 0.105), $\kappa_2$ (coupling strength, fixed = 1.0), $\zeta$ (inverse decision parameter, fixed = 1.0)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating / predictive coding

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\omega_2$: Second-level learning rate (speed of belief updating about cue-outcome association) — M = -0.480, SD = 2.254
- $\omega_3$: Third-level meta-volatility learning rate — M = -6.610, SD = 0.702
- $\kappa_2$: Coupling strength between levels 2 and 3 (fixed = 1.0)
- $\Pi_a$ [S]: Precision of associative learning expectations on emotional perception — M = 1.127, SD = 0.423
- $\Pi_m$: Sensory memory precision — M = 1.053, SD = 0.790
- $\Pi_p$: Priming precision — M = 0.271, SD = 0.105
- $\Pi_s$: Disambiguation (sensory) precision (fixed = 1.50)
- $\zeta$: Inverse decision parameter (fixed = 1.0)
- $\mu_2$: Posterior mean 2nd level — M = -0.020, SD = 0.062
- $\mu_3$: Posterior mean 3rd level — M = -0.284, SD = 0.474

**Social parameter(s):** $\Pi_a$ — precision of associative learning expectations, reflecting the weight of learned social cue-outcome associations (gaze-emotion) on perception of ambiguous social stimuli. Also $\omega_2$ — belief update rate for the social cue-emotion association.

**Social parameter, fitted value:** $\Pi_a$ = 1.127 (SD = 0.423)

### Model comparison

- 1. Null (no perceptual influences) — family: HGF — n_params: contingency params only — metric: BIC + BMS
- 2. Model M (sensory memory) — family: HGF — BIC: 73387.60
- 3. Model P (priming) — family: HGF — BIC: 73340.09
- 4. Model MP (sensory memory + priming) — family: HGF — BIC: 70521.47
- 5. Model A (associative learning) — family: HGF — BIC: 65078.88
- 6. Model AM (associative learning + sensory memory) — family: HGF — BIC: 62220.13
- 7. Model AP (associative learning + priming) — family: HGF — BIC: 65289.28
- 8. Model APM (associative learning + priming + sensory memory) — family: HGF — BIC: 62587.31

**Comparison metric:** Random-effects Bayesian Model Selection (BMS; exceedance probability); group-level BIC

**Fitting method:** Individual-level fit (HGF fitted per participant using TAPAS toolbox)

**Fitted data:** Choice behavior (prediction responses and perceptual judgment responses)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral (online/lab, E-Prime 3.0)

**Population:** undergraduates (17–25)

**Sample size:** N = 121 (from initial 137; 16 excluded for careless responding); 43 males, 78 females; ages 17-25 (M = 20.59, SD = 1.96); healthy Chinese university students

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Trait scores (measured, not manipulated) correlated with model parameters: higher positive schizotypal traits were associated with lower ω2 and higher Πm/Πp (greater reliance on priors and previous experience); autistic traits showed few reliable associations.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Homogeneous non-clinical sample limits generalizability to other age groups, clinical status, or cultural backgrounds
- ecological validity limited as task too simplified to simulate real social interactions
- no neuroimaging to examine brain-level processes despite hypothesized opposing neural patterns in ASD vs. SSD traits

**Future directions (from the paper):**

- Future studies should consider introducing more naturalistic social interaction paradigms, such as real-life interaction tasks, virtual reality technology, or behavioral observations in natural settings, to better explore how individuals learn to predict and adjust priors in complex social contexts.
- Future studies should integrate neuroimaging methods such as functional magnetic resonance imaging (fMRI) or event-related potentials (ERPs) to further investigate the potential neural mechanisms involved in social information processing for individuals with subclinical traits.
- The homogeneity of our non-clinical sample limits the generalizability of the findings to individuals of other age groups, clinical status or cultural backgrounds.
- Future interventions could consider focusing on enhancing cognitive flexibility and modifying prior beliefs.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- WC Rule 3 (simulate): LOW confidence -- no simulation described; could be in original Weilnhammer (2018) pipeline but not mentioned here
- WC Rule 8 (validate): MEDIUM -- behavioral correlations provide indirect validation but no formal posterior predictive check
- Effect sizes for trait-parameter correlations are all small (r ~ .19-.24): MEDIUM confidence these are robust

## Task figure

![Task figure](../task_figures/af12ee4644ba6ae69.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `af12ee4644ba6ae69_s1` · [Open this study on the review website](../index.html#paper/zhang2025c)
