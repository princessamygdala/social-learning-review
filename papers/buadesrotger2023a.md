# Buades-Rotger et al. (2023)

**Aggressive and psychopathic traits are linked to the acquisition of stable but imprecise hostile expectations**

Buades-Rotger, M., Smeijers, D., Gallardo-Pujol, D., Kramer, U. M., & Brazil, I. A. (2023). Aggressive and psychopathic traits are linked to the acquisition of stable but imprecise hostile expectations. *Translational Psychiatry*, *13*, 197. https://doi.org/10.1038/s41398-023-02497-0

2023 · peer-reviewed journal · [DOI: 10.1038/s41398-023-02497-0](https://doi.org/10.1038/s41398-023-02497-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Hostile expectations can be described as ordinary belief updating about another person's behavior, and both aggression and psychopathy were associated with a coherent profile of higher expected hostility, more uncertainty and larger prediction errors, but only when the environment carried threat. The link between antagonistic traits and hostile attribution is therefore conditional on context rather than a standing bias.

**Research question (LLM generated):** Whether aggressive and psychopathic traits relate to how people learn to expect hostility from others.

**Study focus (LLM generated):** Hostile expectation learning -- how individuals acquire hostile expectations about others' behavior through reinforcement learning, and how aggressive and psychopathic traits relate to specific computational components of this learning process.

**Task description:** Participants completed an online Go-NoGo shooting task where they viewed one of two opponents and had to predict whether the opponent would draw a gun or phone, choosing to shoot or withhold accordingly; gun probability (0.8 or 0.2) switched across blocks, and environmental threat was manipulated by including point-loss penalties in high-threat blocks.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (opponent); hostile vs. non-hostile action outcomes (gun/phone) |
| Target (learns about) | other (opponent); probability of hostile behavior / hostile intent |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω, μ, σ, ε, ζ |
| θ, social parameter | mu |
| Y, fit to | choice behavior (shoot/withhold binary decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (2 opponents; 1 policeman background)

**Agent constellation:** Dyadic-interactive (The 'opponents' encountered in the Go-NoGo shooting task are static scripted stimuli (pre-set gun/phone draw probabilities) rather than live responsive agents; socially-framed threat content but no live social partner in the task.)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Intention and goal inference; Belief and knowledge inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether the man facing the participant will draw a gun or a phone on this trial, given which of the two opponents is present.
- Inference: Inferring each opponent's hostile disposition (probability of hostile behavior) and how volatile that disposition is, formalized as hierarchically updated beliefs about hostility with strength, accuracy and volatility parameters.
- Action / policy: Deciding within one second whether to shoot or withhold the weapon, with an exploration-readiness parameter governing the mapping from hostile belief to response.

**Partner type:** artificial (Two scripted virtual opponents in a Go/NoGo shooting task, each with a gun probability of 0.8 or 0.2 that flipped across blocks, plus a policeman figure in the background.)

**Setting:** online

**Stimuli:** Male avatar opponents, gun/phone outcomes, binary feedback (shot by opponent or policeman for wrong responses), point-loss threat cue

### Main results and effect sizes

- Main Results:
- Shoot decisions higher under high vs. low gun probability x high threat (F(1,268) = 10.94, p < .001, BF > 100; interaction)
- 2-level HGF best-fitting model; simulated-observed shoot correlation (r = 0.879)
- Parameter recovery: mean trajectory correlations r = 0.896 (mu), r = 0.997 (sigma), r = 0.933 (epsilon)
- High threat increased volatility omega (t(240) = 6.49, BF > 100), mean belief mu (t(240) = 6.49, BF > 100), uncertainty sigma (t(240) = 6.55, BF > 100), prediction error epsilon (t(240) = 12.25, BF > 100)
- SEM aggression model (high threat): omega (B = -0.240, p = .014), mu (B = 0.723, p = .001), sigma (B = 0.446, p < .001), epsilon (B = 0.777, p = .001); model fit: chi-sq(17) = 11.846, p = .809, CFI = 1, RMSEA < .001, SRMR = .024, PPP = .720
- SEM psychopathy model (high threat): omega (B = -0.235, p = .044), mu (B = 0.633, p = .010), sigma (B = 0.393, p = .007), epsilon (B = 0.571, p = .036); model fit: chi-sq(17) = 16.157, p = .513, CFI = 1, RMSEA < .001, SRMR = .024, PPP = .546
- No significant associations in low threat blocks for either aggression or psychopathy models
- Latent HEX factor correlated with aggression (r = 0.201, BF = 7.72) and psychopathy (r = 0.178, BF = 3.25)

**Effect sizes:**

- Main Results:
- Shoot decisions higher under high vs. low gun probability x high threat (F(1,268) = 10.94, p < .001, BF > 100; interaction)
- 2-level HGF best-fitting model; simulated-observed shoot correlation (r = 0.879)
- Parameter recovery: mean trajectory correlations r = 0.896 (mu), r = 0.997 (sigma), r = 0.933 (epsilon)
- High threat increased volatility omega (t(240) = 6.49, BF > 100), mean belief mu (t(240) = 6.49, BF > 100), uncertainty sigma (t(240) = 6.55, BF > 100), prediction error epsilon (t(240) = 12.25, BF > 100)
- SEM aggression model (high threat): omega (B = -0.240, p = .014), mu (B = 0.723, p = .001), sigma (B = 0.446, p < .001), epsilon (B = 0.777, p = .001); model fit: chi-sq(17) = 11.846, p = .809, CFI = 1, RMSEA < .001, SRMR = .024, PPP = .720
- SEM psychopathy model (high threat): omega (B = -0.235, p = .044), mu (B = 0.633, p = .010), sigma (B = 0.393, p = .007), epsilon (B = 0.571, p = .036); model fit: chi-sq(17) = 16.157, p = .513, CFI = 1, RMSEA < .001, SRMR = .024, PPP = .546
- No significant associations in low threat blocks for either aggression or psychopathy models
- Latent HEX factor correlated with aggression (r = 0.201, BF = 7.72) and psychopathy (r = 0.178, BF = 3.25)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (opponent/stranger) [social] |
| Source content | action/policy (drawing gun vs. phone) [social] |
| Target type | other (opponent/stranger) [social] |
| Target content | state (mental state; hostile intent / threat level) [social] |

## Algorithmic level

**Winning model:** 2-level Hierarchical Gaussian Filter (HGF) for binary outcomes (5 free parameters: omega, mu, sigma, epsilon, zeta)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating / prediction error learning

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega (volatility): speed of belief updates as changes occur [S - social context: beliefs about hostile opponent behavior]. Mean fitted value not reported as single number (differs by condition; high threat: -8.28 women, -8.30 men approx.)
- mu (mean belief): average expected likelihood of hostile outcomes [S]. Mean approx. 0.028-0.034
- sigma (uncertainty): accuracy/inaccuracy surrounding the belief [S]. Mean approx. 0.036-0.037
- epsilon (precision-weighted prediction error): discrepancy between expected and actual outcome [S]. Mean approx. -0.00032 to -0.00037
- zeta (exploration readiness): propensity to switch responses/deviate from current belief level. Mean approx. 8.97-9.27

**Update rule (LLM generated):**

```text
x_2^t ~ N(x_2^{t−1}, exp(ω)); μ_1^t = 1 if u = gun, 0 if u = phone; μ_2^t = μ_2^{t−1} + ε^t, with ε^t = (1/π_2^t) δ^t, π_2^t = π̂_2^t + 1/π̂_1^t, where μ̂_1^t := s(μ_2^{t−1}), δ^t := μ_1^t − μ̂_1^t, π̂_1^t := 1 / (μ̂_1^t (1 − μ̂_1^t)), π̂_2^t := 1 / (σ + e^ω) (Methods, 'Computational modelling', pp. 4-5)
```

**Social term (LLM generated):**

```text
No separate social term: the input u is the opponent's action, μ_1^t = 1 if u = gun, 0 if u = phone (Methods, p. 4); 'Higher values of μ thus reflect a stronger belief that the next outcome will be a gun'
```

**Social parameter(s):** All primary parameters (omega, mu, sigma, epsilon) are social in context -- they capture beliefs about an opponent's hostile behavior. No parameter explicitly separates social from non-social learning.

**Social parameter, fitted value:** mu

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner | Rescorla-Wagner | not specified (fewer than HGF) | BMS exceedance probability |
| K1 Sutton model | Sutton K1 | not specified | BMS exceedance probability |
| Kalman Filter | Kalman Filter | not specified | BMS exceedance probability |
| 3-level HGF | Hierarchical Gaussian Filter | more than 2-level HGF | BMS exceedance probability |
| 2-level HGF (WINNER) | Hierarchical Gaussian Filter | 5 | BMS exceedance probability |

**Comparison metric:** Bayesian Model Selection (BMS exceedance probability), as implemented in SPM12

**Fitting method:** individual-level-fit (Variational Bayes via HGF toolbox/TAPAS, with default priors; winning model refit with wider priors from Brazil et al. 2017)

**Fitted data:** choice behavior (shoot/withhold binary decisions)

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

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (environmental threat (high vs low) within-subjects in a shooting / hostile-expectation task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** clinical

**Sample size:** N = 256 (questionnaire data; 69% women, age = 23.39 +/- 7.23); N = 269 for HEX task after excluding >25% missing trials; N = 241 after excluding computational outliers (+/- 2 SD); N = 188 for SEM analyses (complete HGF + self-report data)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (High threat raised mean hostile belief mu, uncertainty sigma, and prediction error epsilon; aggressive and psychopathic traits correlated with lower volatility omega and higher mu, sigma, and epsilon (stronger, less accurate, more stable hostile beliefs).)

**Code / repository:** not reported

**Limitations (from the paper):**

- The generalizability of our findings is nonetheless curtailed by the use of a predominantly female community sample, which is not readily comparable to clinical or forensic populations, and of self-reports, which are notoriously affected by social desirability"
- "our behavioural measures may also suffer from a lack of ecological validity"
- "the HIBT paradigm, as its superimposed face images are less realistic than morphed expressions"
- "the HIBT does not allow to disentangle bias from accuracy"
- "we used a cross-sectional design and thus it is unclear how HEX are maintained across the lifespan

**Future directions (from the paper):**

- Future studies should test whether HEX acquisition also generalizes to other cognitive functions, such as memory (preferential encoding and retrieval of hostile information) or perception in other sensory modalities.
- To that end, experimental designs could be optimized so that tasks are more readily comparable to each other, for instance by employing the same stimuli to measure different cognitive processes.
- Our findings tentatively suggest that reinforcement learning tasks using more explicit hostile cues might prove useful in the assessment and treatment of both aggressiveness and psychopathic traits.
- It should be determined whether the computational mechanisms outlined here can also aid the prediction of overt antisocial behavior in applied settings using more extensive multi-method assessments, such as interviews or reports from close others.
- Longitudinal and developmental studies are required to characterize the long-term evolution of cognitive hostility biases and how it is shaped by certain life events such as exposure to violence.
- The generalizability of our findings is nonetheless curtailed by the use of a predominantly female community sample, which is not readily comparable to clinical or forensic populations.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested n_params: MEDIUM confidence -- exact number of free parameters for RW, K1, Kalman Filter, and 3-level HGF not explicitly reported; paper notes HGF family had more parameters than other models
- model_params fitted values: MEDIUM -- mean values reported only by gender in supplement Table S2, not as overall sample means
- social_param: MEDIUM -- all parameters operate in a social task context but none is explicitly labeled "social" by the authors

## Task figure

![Task figure](../task_figures/afb81d7b37c8d463a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afb81d7b37c8d463a_s1` · [Open this study on the review website](../index.html#paper/buadesrotger2023a)
