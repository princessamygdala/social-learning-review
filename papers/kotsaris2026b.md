# Kotsaris et al. (2026), Study 2 of 2

**Emotional egocentricity bias is modulated by implicit expectations of interpersonal emotional contingencies and perceptual noise**

Kotsaris, V., Bolis, D., & Azevedo, R. T. (2026). Emotional egocentricity bias is modulated by implicit expectations of interpersonal emotional contingencies and perceptual noise. Cognition, 271, 106475. https://doi.org/10.1016/j.cognition.2026.106475

2026 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2026.106475](https://doi.org/10.1016/j.cognition.2026.106475)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](kotsaris2026a.md) · Study 2

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the behavioural and computational effects of implicitly learned interpersonal emotional contingencies on the emotional egocentricity bias generalize to a laboratory setting, and how trial-wise autonomic arousal covaries with that learning.

**Study focus (LLM generated):** Emotional egocentricity bias (EEB) and implicit learning of interpersonal emotional contingencies (IEC): how trial-by-trial learning of the probability that another person's facial expression is emotionally congruent with one's own induced affective state, together with perceptual noise, modulates the projection of one's own emotion onto ambiguous faces (Study 2: laboratory replication with ECG to relate cardiac arousal to IEC learning)

**Task description:** On each of 240 trials the participant first bet on a simplified roulette game (colour or odd/even) and saw a win (+3 points) or loss (-2 points), which served as an implicit emotion induction, and 3 s later categorized a briefly presented (500 ms) ambiguous happy/sad morphed face as happy or sad without feedback; points fed a raffle for a 20 GBP voucher. Across six 40-trial blocks (neutral, congruent, incongruent, neutral, incongruent, congruent) the probability that the face's dominant emotion matched the roulette outcome was 50%, 70% or 30%, and half the faces in each block were pixelated (high noise); the two tasks were presented as unrelated. Study 2 was run in the laboratory (MATLAB/Psychtoolbox) with ECG and skin conductance recorded.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self (own roulette win/loss, induced affect) jointly with other (emotion of a photographed face): the trial-wise congruency between own outcome and the other's expression |
| Target (learns about) | self-other emotional contingency: the probability that another person's expressed emotion is congruent with one's own emotional state, and the volatility of that contingency; used to infer the emotion of ambiguous faces |
| f, model | hierarchical Gaussian filter |
| θ, parameters | omega2, omega3, ζ |
| θ, social parameter | omega2, omega3 |
| Y, fit to | choice behavior (binary happy/sad categorizations of ambiguous faces, coded as congruent/incongruent responses relative to the roulette outcome) |

## Computational level

**Players:** Single agent (participant), non-interactive targets (10 photographed actors, 5 female and 5 male, whose ambiguous happy/sad expressions are categorized; no partner, no interaction)

**Agent constellation:** Individual

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Uncertainty and change; Emotion inference; Self-other distinction; Uncertainty and change

**Agent goal:**

- Prediction: Predicting, before each face, whether the other's expressed emotion will be congruent with the participant's own roulette-induced state (HGF level-2 belief in the probability of congruency, updated by precision-weighted prediction errors)
- Inference: Inferring whether an ambiguous morphed face is happy or sad (emotional state attribution combining sensory evidence with the learned congruency expectation), and inferring the volatility of the self-other congruency contingency (HGF level 3)

**Partner type:** none (No social counterpart: the 'others' are greyscale photographs of 10 actors from the FACES database morphed into ambiguous happy/sad expressions; the roulette game is played against the computer with a fixed 50% win rate)

**Setting:** lab

**Stimuli:** greyscale happy-sad morphed face photographs (FACES database; individually calibrated 60/40 morphs biased toward happy or sad; low vs pixelated high-noise versions; 40 stimuli), roulette game display with win/loss feedback (points for a raffle)

### Main results and effect sizes

- Replication of the behavioral pattern: Trial congruency (eta2p = 0.25; more errors on incongruent trials) and Noise (eta2p = 0.41; higher accuracy under high noise) main effects; Block main effect approached significance (eta2p = 0.01 as printed).
- Trial x Block interaction (eta2p = 0.32): congruent > incongruent accuracy in the expected-congruency block (d = 0.98) and in the neutral block (d = 0.52), no difference in the expected-incongruency block (d = 0.04), indicating implicit learning of the contingencies reduced the egocentric bias when incongruency was expected.
- Block x Noise interaction (reported with eta2p = 0.26): accuracy increased with noise only in the expected-congruency block (d = 0.76); no noise effect in the other two blocks.
- Three-way interaction (eta2p = 0.28 as printed): accuracy on incongruent trials in the congruent block was lower under low noise (d = -1.77); all other noise comparisons non-significant.
- Model comparison: HGF3 again beat HGF2, RW and RW0 (expected posterior probability 0.64, exceedance probability 0.96); the posterior-belief response model beat the prior-belief model (expected posterior probability 0.85 vs 0.15, exceedance probability 1.00).
- Autonomic coupling: mixed models with heart-rate acceleration (HRA) after the roulette outcome as DV showed that the trial-wise level-2 learning rate negatively predicted HRA (beta = -0.014), i.e., lower arousal accompanied faster updating of the congruency belief; the level-3 learning rate was not significant (beta = -0.042). Level-3 belief (mu3, perceived volatility) negatively predicted HRA (beta = -0.03); effects held when trial-wise RTs were added as covariates.
- Individual differences in the arousal-learning coupling: participants' LR2-HRA regression coefficients were predicted by MAIA Body Listening (beta = 0.769; Trust beta = 0.435, close to significance) and LR3-HRA coefficients by Body Listening (beta = 13.56); other MAIA subscales, TAS-20 and EQ were non-significant.
- Pooled trait regressions (N = 88): as in Study 1 row; the authors describe trait-parameter associations as anecdotal (BF10 0.34-1.32) and exploratory.

**Effect sizes:**

- Study 2 ANOVA on accuracy: omnibus/three-way F(2,86) = 19.672, eta2p = 0.281 (the same values are printed for both); Trial eta2p = 0.245; Noise eta2p = 0.405; Block eta2p = 0.010 (approached significance); Trial x Block eta2p = 0.321; Block x Noise eta2p = 0.259 (printed with Study 1 dfs F(2,84) = 14.767, possibly a copy error). Congruent vs incongruent trials: congruent block d = 0.982; neutral block d = 0.518; incongruent block d = 0.039. Noise effect in congruent block d = 0.762. Low vs high noise, congruent-block incongruent trials d = -1.77 (t = -6.63, identical t to Study 1). BMS: HGF3 expected posterior probability = 0.64, exceedance probability = 0.96; posterior-belief response model expected posterior probability = 0.85 (prior model 0.15), exceedance probability = 1.00. HRA mixed models (unstandardized betas): LR2 beta = -0.014 (t = -2.330); LR3 beta = -0.042 (t = -1.393, n.s.); mu3 beta = -0.03 (t = -2.09). Trait predictors of arousal-learning coupling: Body Listening -> LR2 coefficient beta = 0.769 (t = 2.425); Trust beta = 0.435 (t = 2.026, p = .052); Body Listening -> LR3 coefficient beta = 13.56 (t = 2.59). Pooled trait regressions (N = 88): R2 = .11-.21; Not-Distracting -> omega2 beta = 0.74, BF10 = 0.34; Noticing -> omega3 beta = 0.06, BF10 = 1.34; Emotional Awareness -> zeta beta = 0.45, BF10 = 0.66.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own roulette outcome, non-social) combined with other (a photographed actor's facial expression, social); the model input u(k) is the binary congruency between the two (1 = win/happy or loss/sad, 0 = win/sad or loss/happy) [joint, self + other] |
| Source content | outcome (own win/loss, non-social) + stimulus (other's happy/sad facial expression, social) [joint] |
| Target type | self-other relation (contingency between own affective state and another person's expressed emotion; the 'other' is a set of static face photographs, not an interacting agent) [social] |
| Target content | state (probability of self-other emotional congruency, x2; and its volatility, x3), used to infer the other's emotional state on the current trial [social] |

## Algorithmic level

**Winning model:** HGF3 + posterior-belief unit-square sigmoid response model: 3-level binary HGF with perceptual uncertainty (tapas_hgf_binary_pu). x1 ~ Bernoulli(s(x2)); x2(k) ~ N(x2(k-1), exp(kappa*x3(k) + omega2)), kappa = 1 fixed; x3(k) ~ N(x3(k-1), exp(omega3)); belief update delta-mu_i proportional to (pi-hat_(i-1) / pi_i) * delta_(i-1); response p(y = congruent) = mu1^zeta / (mu1^zeta + (1 - mu1)^zeta) with mu1 the posterior level-1 belief. Free parameters: omega2, omega3, zeta (alpha fixed). Mean fitted values not reported in the main text.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (3-level binary HGF with perceptual uncertainty; hierarchical Bayesian)

**Class:** precision-weighted prediction error belief updating about a self-other emotional contingency and its volatility (volatility-sensitive learning); belief-to-choice mapping via a sigmoid response model

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Perceptual model (HGF3, tapas_hgf_binary_pu): omega2 [S] tonic log-volatility of the belief about self-other emotional congruency (how easily the IEC can change); omega3 [S] meta-volatility of the social environment (rate of updating of the volatility estimate); kappa fixed at 1; alpha (perceptual noise variance on the binary input) fixed; priors on initial states not reported in main text. Response model (unit-square sigmoid on posterior mu1): zeta, decision noise / inverse exploration (higher = more deterministic). Derived trial-wise quantities: LR2, LR3 (precision-weighted learning rates), mu2, mu3 belief trajectories, delta-LR2 (change in level-2 learning rate). Mean fitted parameter values are NOT reported in the main text (supplement not accessible).

**Update rule (LLM generated):**

```text
Methods, 'HGF - model-based analysis': state evolution 'x₂ᵏ ~ N(x₂ᵏ⁻¹, exp(κx₃ + ω₂))' and 'x₃ᵏ ~ N(x₃ᵏ⁻¹, exp(ω₃))', with 'p(x₁|x₂) = Bernoulli (x1; s(x₂)), where s(x) is a sigmoid function s(x) = 1/(1 + exp(-x))'. Update: 'Δμi(k) = μi(k) − μi(k−1) ∝ (π̂i−1(k) / πi(k)) δi−1(k)' ['the resulting update equations have the following form describing how beliefs (posterior means) at each level of the hierarchy (i) are proportional to the prediction error (δi-1) and to a precision ratio'; equation printed as a two-line display in the flattened text, transcribed here]. Second level: 'μ2(k) = μ2(k-1) – σ2(k)δ2(k), with σ2(k) = 1/(1/ σ̂2(k) + σ̂1(k))'. Response model: the paper does NOT print its equation, only 'two response models based on the unit-square sigmoid family, differing in whether they received posterior or predicted beliefs as input' (Methods, 'Model comparison'); the winning one takes the posterior belief μ1 as input, i.e. the standard TAPAS unit-square sigmoid p(y) = μ^ζ / (μ^ζ + (1 − μ)^ζ) with decision noise ζ.
```

**Social term (LLM generated):**

```text
'x₂ᵏ ~ N(x₂ᵏ⁻¹, exp(κx₃ + ω₂))' (Methods, 'HGF - model-based analysis'): 'The second level (x₂) represents the inferred probability of seeing a facial expression congruent with the outcome of the game'; 'Parameter ω2 is the tonic volatility of level 2 and represents participants' belief on how easily the IEC [interpersonal emotional contingency] can change. Lastly, ω3 captures the belief about the social environment's volatility, or meta-volatility'. No parameter contrasts social with non-social input; the whole hierarchy is about the self-other emotional contingency.
```

**Social parameter(s):** omega2 (tonic volatility of the belief about interpersonal emotional congruency) and omega3 (meta-volatility of the socio-emotional contingency); these are the free perceptual parameters governing how fast the belief about self-other emotional congruency is updated. The winning response model's input (posterior belief about congruency, mu1) is also social in content. No parameter explicitly contrasts social vs non-social sources.

**Social parameter, fitted value:** omega2, omega3

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW0 (zero-learning control; learning rate fixed at 0) + unit-square sigmoid response model (prior beliefs as input) | Rescorla-Wagner (no learning) | 1 | random-effects BMS on log model evidence (expected posterior probability, exceedance probability) |
| RW (Rescorla-Wagner, fixed learning rate alpha) + unit-square sigmoid response model (prior beliefs) | Rescorla-Wagner | 2 | random-effects BMS on log model evidence |
| HGF2 (two-level binary HGF, no volatility level; kappa fixed at 0) + unit-square sigmoid response model (prior beliefs) | Hierarchical Gaussian Filter (2-level) | 2 | random-effects BMS on log model evidence |
| HGF3 (three-level binary HGF with perceptual uncertainty, tapas_hgf_binary_pu; kappa fixed at 1) + unit-square sigmoid response model (prior beliefs, mu-hat1) | Hierarchical Gaussian Filter (3-level) | 3 | random-effects BMS on log model evidence |
| HGF3 + unit-square sigmoid response model with posterior beliefs (mu1) as input (WINNING) | Hierarchical Gaussian Filter (3-level) | 3 | random-effects BMS on log model evidence (second step, response models compared conditional on HGF3) |

**Comparison metric:** Random-effects Bayesian model selection (spm_bms, SPM) on participants' log model evidence (LME): expected posterior probability and exceedance probability. Two-step procedure: (1) four perceptual/learning models (RW0, RW, HGF2, HGF3) with the default unit-square sigmoid response model; (2) the winning HGF3 combined with response models using prior (mu-hat1) vs posterior (mu1) beliefs as input.

**Fitting method:** individual-level-fit (maximum-a-posteriori estimates per participant via the TAPAS HGF toolbox v2.1, tapas_hgf_binary_pu, quasi-Newton optimization of the log-joint posterior)

**Fitted data:** choice behavior (binary happy/sad categorizations of ambiguous faces, coded as congruent/incongruent responses relative to the roulette outcome)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural + psychophysiology (ECG heart-rate acceleration; skin conductance recorded but not analyzed), laboratory

**Population:** healthy adults (University of Kent research participation scheme, predominantly female young adults) (18-38 years (median 19))

**Sample size:** N = 44 (34 female; aged 18-34, median 19); ANOVA degrees of freedom (F(2,86), F(1,43)) consistent with n = 44; pooled trait regressions N = 88 across Studies 1 and 2. Skin conductance not analyzed because of poor data quality in several participants. No formal power analysis (sample size based on Lawson et al., 2017).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- the current study focused on a relatively controlled environment with experimentally induced interpersonal contingencies
- real-world social interactions involve richer, reciprocal cues and multiple overlapping goals
- while our study revealed sensitivity to environmental volatility, we did not explicitly manipulate volatility conditions
- the roulette game may have elicited only moderate emotional engagement: post-task ratings were, on average, around the midpoint of the scale and we did not collect trial-by-trial emotion ratings
- our findings are best interpreted as showing that relatively subtle affective states are sufficient to modulate interpersonal contingency learning rather than as evidence for effects induced by strongly felt emotions
- another important modification could be differentiating the facial expression stimuli used for shaping IEC and emotion categorization
- using ambiguous facial expressions balanced at a 50/50 mixture could provide greater precision in assessing EEB
- it is possible that some participants became aware of the link between their emotional states and the categorization task
- since our design is correlational, it does not allow us to determine whether changes in arousal causally alter learning rates, whether learning dynamics drive autonomic responses, or whether both are jointly influenced by a third process such as outcome surprise or engagement
- trait-parameter effects were modest in size, not robust enough to survive correction for multiple comparisons, with Bayes factors suggesting only anecdotal evidence
- parameter-recovery analyses suggested very good recoverability for omega2 and zeta but only moderate recovery for omega3, implying that null or weak associations with omega3 may partly reflect noisier parameter estimates
- we regard these patterns related to individual differences as preliminary and hypothesis-generating

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: partly |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description (MEDIUM: the source is a conjunction of a non-social self outcome and a social face stimulus, coded as joint; the target is coded as social state, but the 'other' is static photographs); eligibility_flag (MEDIUM: social-context criterion is a judgment call); all_models_tested n_params (MEDIUM: free-parameter counts inferred from Table 1 plus one response parameter zeta; the paper does not state total counts and priors/fixed values for alpha and initial states are only in the inaccessible supplement); model_params (MEDIUM: which parameters were fixed vs free beyond omega2, omega3, zeta is taken from Table 1 and the text; alpha is described as 'a fixed parameter' but its value is not given); sample_size (LOW: recruited N, ANOVA df and pooled N disagree; no exclusions reported); effect_size (MEDIUM: several statistics appear duplicated across studies, so the Study 2 Block x Noise, three-way interaction and low-noise t values may be copy errors); wc_rule5 (MEDIUM: Partial rests on a statement about the inaccessible supplement S8); wc_rule10 (MEDIUM: OSF availability asserted without a link); population_age_range (HIGH for range and median; means/SDs not reported); method (HIGH for ECG; SCR recorded but not analyzed); main_result Study 2 ANOVA statistics (LOW where values duplicate Study 1 or the omnibus test)

---

Study ID `4aff8a50602846308_s2` · [Open this study on the review website](../index.html#paper/kotsaris2026b)
