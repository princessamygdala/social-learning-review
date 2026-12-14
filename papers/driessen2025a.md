# Driessen et al. (2025)

**Dissecting how psychopathic traits are linked to learning in different contexts: A multilevel computational and electrophysiological approach**

Driessen, J. M. A., Diaconescu, A. O., Atanassova, D. V., Buitelaar, J. K., Kessels, R. P. C., Glennon, J. C., & Brazil, I. A. (2025). Dissecting how psychopathic traits are linked to learning in different contexts: A multilevel computational and electrophysiological approach. *Cognitive, Affective, & Behavioral Neuroscience, 25*, 1543–1562.

2025 · peer-reviewed journal · [DOI: 10.3758/s13415-025-01295-z](https://doi.org/10.3758/s13415-025-01295-z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), EEG · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants leaned on advice heavily and let volatility influence their social learning less than their nonsocial learning, and higher antisocial traits went with even less adjustment to social volatility together with reduced midfrontal theta. The effect of psychopathic traits appears at the level of how readily beliefs about a person are allowed to change, not in learning ability generally.

**Research question (LLM generated):** Whether psychopathic traits change how people track the shifting reliability of an adviser as distinct from the shifting reliability of the world.

**Study focus (LLM generated):** Social learning from advice; learning to track volatility of social (advisor trustworthiness) and nonsocial (card-outcome contingencies) information, and how psychopathic traits modulate these processes.

**Task description:** Participants predicted the outcome of a binary card draw (blue vs. green) while receiving advice from a video-recorded advisor and observing their own reward history. Both the advisor's trustworthiness and the card-color probabilities varied across stable and volatile phases. Participants also wagered points reflecting confidence.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (advisor's advice — social) and world (card-color outcome history — nonsocial) |
| Target (learns about) | Other (advisor's trustworthiness) and world (card-color reward probabilities and their volatility) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | kappa_a, kappa_c, theta_a, theta_c, ζ, β |
| θ, social parameter | kappa_a |
| Y, fit to | choice behavior (card choice + wager magnitude) |

## Computational level

**Players:** Single agent (participant), single social target (1 advisor via pre-recorded video)

**Agent constellation:** Dyadic-observation (Single pre-recorded video advisor recommends a card each trial; advice is pre-programmed to vary in trustworthiness/volatility and does not respond to the participant's choices — no live exchange back.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Source credibility and expertise; Social cue integration; Uncertainty and change; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting whether the blue or the green card will be drawn on each trial, from the advisor's recommendation and from the participant's own recent outcome history.
- Inference: Inferring the advisor's trustworthiness (whether the current advice is intended to help or mislead) and the volatility of that trustworthiness, probed by periodic helpful/misleading/neutral ratings.
- Action / policy: Choosing a card and then wagering one to ten points on that prediction, the wager expressing confidence and determining payment.

**Partner type:** human (Advice was delivered by pre-recorded video clips of one real male advisor filmed in earlier deception-free face-to-face sessions (Diaconescu et al., 2017), who was monetarily incentivized to give helpful or misleading advice in different phases; no live interaction occurred in the present study.)

**Setting:** lab

**Stimuli:** Binary card choices (blue/green), pre-recorded video clips of advisor holding up a card, monetary reward feedback (points), wager scale (1-10)

**Keywords:** Psychopathy, Associative learning, Social learning, Computational modelling, Theta power

### Main results and effect sizes

- Main Results:
- Performance accuracy higher in stable vs. volatile social phases (d = 1.21, 95% CI [0.93, 1.48])
- Phase x source interaction on accuracy (eta-p-squared = 0.309, 95% CI [0.15, 0.44])
- Advice taken more in stable vs. volatile social phases (d = 0.654, 95% CI [0.42, 0.89])
- Coupling parameter kappa higher for nonsocial than social info (eta-p-squared = 0.335, 95% CI [0.18, 0.47])
- Social bias parameter zeta significantly > 0 indicating preference for social info (d = 0.779, 95% CI [0.54, 1.01])
- Antisocial traits negatively correlated with social kappa (rho = -0.235, 95% CI [-0.43, -0.02])
- SRP total negatively correlated with volatile social accuracy (rho = -0.235, 95% CI [-0.43, -0.03])
- SRP total negatively correlated with midfrontal theta power (rho = -0.385, 95% CI [-0.56, -0.15])
- Meta-volatility parameter theta_a (social) positively correlated with theta power (rho = 0.221, 95% CI [<0.001, 0.40])
- Theta power higher for incorrect vs. correct trials (d = -0.717, 95% CI [-0.96, -0.47])

**Effect sizes:**

- Main Results:
- Performance accuracy higher in stable vs. volatile social phases (d = 1.21, 95% CI [0.93, 1.48])
- Phase x source interaction on accuracy (eta-p-squared = 0.309, 95% CI [0.15, 0.44])
- Advice taken more in stable vs. volatile social phases (d = 0.654, 95% CI [0.42, 0.89])
- Coupling parameter kappa higher for nonsocial than social info (eta-p-squared = 0.335, 95% CI [0.18, 0.47])
- Social bias parameter zeta significantly > 0 indicating preference for social info (d = 0.779, 95% CI [0.54, 1.01])
- Antisocial traits negatively correlated with social kappa (rho = -0.235, 95% CI [-0.43, -0.02])
- SRP total negatively correlated with volatile social accuracy (rho = -0.235, 95% CI [-0.43, -0.03])
- SRP total negatively correlated with midfrontal theta power (rho = -0.385, 95% CI [-0.56, -0.15])
- Meta-volatility parameter theta_a (social) positively correlated with theta power (rho = 0.221, 95% CI [<0.001, 0.40])
- Theta power higher for incorrect vs. correct trials (d = -0.717, 95% CI [-0.96, -0.47])

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (advisor) [social] |
| Source content | action/policy (advice recommendation) [social] |
| Target type | other (advisor) [social] |
| Target content | state (mental state; trustworthiness/fidelity) [social] |

## Algorithmic level

**Winning model:** 3-level HGF (kappa_a, kappa_c, theta_a, theta_c, zeta, beta)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical prediction error learning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- kappa_a [S]: coupling between 2nd and 3rd hierarchy levels for social (advisor) information; mean fitted = 0.46
- kappa_c: coupling between 2nd and 3rd hierarchy levels for nonsocial (card) information; mean fitted = 0.62
- theta_a [S]: meta-volatility (variance of volatility) for social information
- theta_c: meta-volatility for nonsocial information
- zeta [S]: social bias parameter; weight of social vs. nonsocial source (prior mean = 1; zeta > 1 = bias toward advice)
- beta: inverse decision temperature (belief-to-response mapping; set to vary but not analyzed)

**Social parameter(s):** zeta — weight of social relative to nonsocial information source; kappa_a — coupling strength for social information hierarchy (reduced with increasing antisocial traits)

**Social parameter, fitted value:** kappa_a = 0.46

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner | Rescorla-Wagner | not specified | BIC = 8792.53, LME = -4386.34 |
| Kalman Filter | Kalman Filter | not specified | excluded — posteriors centered on priors for all subjects |
| 2-level HGF | Hierarchical Gaussian Filter | not specified (fewer than 3L) | BIC = 914.48, LME = -449.47 |
| 3-level HGF | Hierarchical Gaussian Filter | 6 | BIC = 917.11, LME = -450.84 |

**Comparison metric:** BIC, Log Model Evidence (LME), Bayesian Model Selection (BMS)

**Fitting method:** individual-level-fit (HGF toolbox; model inversion per participant)

**Fitted data:** choice behavior (card choice + wager magnitude)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (EEG time-frequency analysis, not fMRI)

**Analysis type:** N/A (EEG, not neuroimaging; electrode-level analysis at Fz, FCz, Cz)

**Contrasts:**

- Midfrontal theta (4-8 Hz, 100-400 ms post-feedback) across stable vs. volatile phases and social vs. nonsocial sources
- Theta power: incorrect vs. correct trials (d = -0.717)

**Key regions:** AI

### Peak coordinates (MNI)

N/A — EEG study with scalp electrodes (Fz, FCz, Cz), no MNI coordinates

## Study methodology, limitations and future directions

**Study design:** experiment (within-task volatility phases (stable vs volatile) and information source (social advice vs nonsocial outcome history) in the Wager task, with EEG; psychopathic-trait level as an oversampled individual-difference dimension)

**Field of study:** Neuroscience

**Method:** EEG (behavioral + electrophysiological)

**Population:** clinical (18–35)

**Sample size:** N = 86 (36 males; ages 18-35, M = 24.1, SD = 2.8); N = 80 for EEG analyses (6 excluded for electrode distortions). Community sample oversampled from extremes of SRP-SF distribution (selected from N = 1,519 screening database).

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "The study was not preregistered.")

**Role of modeling:** mediator / correlate (HGF parameters were correlated with psychopathic traits; the social-information coupling parameter kappa_a decreased with antisocial traits (reduced tracking of advisor-trustworthiness volatility), whereas the social-bias parameter zeta was unrelated to traits.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Community sample, unclear generalizability to clinical/forensic populations
- fixed trial order with stable social info first may have inflated social preference
- task design may reflect primary vs. secondary information processing rather than specifically social vs. nonsocial
- planned comparisons without correction for multiple comparisons, with Bayesian analyses not always converging — findings should be considered exploratory.

**Future directions (from the paper):**

- We emphasize that these findings should be interpreted as exploratory. Future research is needed to replicate and validate these results.
- It is yet unclear how findings from a community sample translate to clinical or forensic populations... we encourage replications of this experiment with clinical and offender samples.
- This underscores the need for future studies to use well-controlled task designs that can more precisely disentangle these different learning processes (primary versus secondary, social versus individual).
- The latter finding provides evidence supporting the involvement of theta activity in the implementation of adaptive control during associative learning... Future studies including community samples are needed to examine this effect in more detail.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+target+context |
| Neural | shared |

## Fields flagged low or medium confidence

- n_params for RW and 2-level HGF: not explicitly stated (MEDIUM confidence based on model descriptions)
- Model selection: 3-level HGF chosen despite marginally worse BIC than 2-level HGF — justified by theoretical hypotheses (HIGH confidence this is accurately reported)
- Mean fitted values for theta_a, theta_c, zeta, beta: not reported in main text or supplement (MEDIUM)

## Task figure

![Task figure](../task_figures/a0c0a3b5b57e95b71.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0c0a3b5b57e95b71_s1` · [Open this study on the review website](../index.html#paper/driessen2025a)
