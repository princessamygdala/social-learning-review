# Teoh et al. (2026), Study 1 of 2

**Affective valence as a computational signal for learning value**

Teoh, Y. Y., Reisman, S., Heffner, J., & FeldmanHall, O. (2026). Affective valence as a computational signal for learning value. Communications Psychology. https://doi.org/10.1038/s44271-026-00458-z

2026 · peer-reviewed journal (accepted, unedited Article in Press version; volume, issue and article number not yet assigned) · [DOI: 10.1038/s44271-026-00458-z](https://doi.org/10.1038/s44271-026-00458-z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](teoh2026b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether trial-by-trial affective valence acts merely as a parallel signal for choice or instead enters the updating of value during learning, and whether its contribution is specific to learning about a social partner rather than a matched non-social lottery.

**Study focus (LLM generated):** trust learning; the role of self-reported affective valence as a learning signal that updates the value of trusting a partner, compared with a matched non-social lottery

**Task description:** Participants played 50 rounds of a Trust Game as Investor with one anonymous partner (a pre-coded algorithm presented as a prior participant), each round predicting the partner's return and mood, choosing how much of a \$1 endowment to send (quadrupled), and then seeing the amount returned alongside a happy or sad photograph of the partner. After each outcome they rated how they felt on a two-dimensional affect grid; return rates drifted with switch points every 10 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (trustee): monetary return on investment and happy/sad expression; self: own trial-by-trial affective valence |
| Target (learns about) | other (trustee): reciprocation rate / expected return on trusting |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, beta3, V0, beta1, a5, a_step, σ (Trust Game parameter set) |
| Y, fit to | choice behavior (investment amount, 10 ordinal options) AND self-report ratings (explicit predictions of return on investment, 101 ordinal options) fitted jointly; trial-by-trial self-reported valence enters the model as an observed input |

## Computational level

**Players:** Single agent (participant as Investor), dyadic (one anonymous trustee, pre-programmed)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Self in the social world; Uncertainty and change; Trust and trustworthiness; Reciprocity; Own affective state; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting how much of the quadrupled investment the partner will return and whether the partner will be happy on this round (explicit trial-by-trial predictions modeled as read-outs of V_t).
- Evaluation: Evaluating the value of investing in the partner, updated from the monetary return prediction error and, in the winning affect-update model, from the participant's own reported valence on the previous outcome.

**Partner type:** artificial (One anonymous Trustee presented, with a cover story, as a prior participant whose weekly ratings were replayed; in reality a pre-coded algorithm; participants were debriefed about the deception.)

**Setting:** lab

**Stimuli:** photographs of white male faces (VISGRAF IMPA-FACE3D database) with neutral, happy and sad expressions; monetary outcomes (proportion of quadrupled investment returned); affect grid; prediction sliders

### Main results and effect sizes

- Monetary gains felt more pleasant and losses less pleasant with a human partner than with a matched shape (domain x outcome interaction beta = 0.263, semi-partial R2 = 0.005; simple slopes human 1.389, shape 1.125)
- Partner emotional expressions influenced valence more than matched shape colors (domain x cue beta = 0.306, semi-partial R2 = 0.007; happy minus sad beta = 0.412 vs yellow minus blue 0.106) and arousal (beta = 0.167, semi-partial R2 = 0.003)
- Valence on trial t-1 predicted investment on trial t beyond reward and cue (beta = 0.025, semi-partial R2 = 0.012); arousal did not (beta = -0.005); no domain difference (beta = -0.001); including affect improved the regression (delta AIC = -80.197)
- Valence predicted explicit return predictions beyond reward (valence beta = 0.033, semi-partial R2 = 0.020; reward beta = 0.104, semi-partial R2 = 0.032), more strongly in the Trust Game than the Lottery Task (interaction beta = 0.022, semi-partial R2 = 0.002)
- The affect-driven update RL model beat classic RL and the affect-driven choice model (mean participant w(WAIC) = 0.651, pxp > .999, group w(WAIC) > .999); Trust Game alone w(WAIC) = 0.55, pxp > .999 (Supplementary Fig S5)
- Posterior predictive correlations in the Trust Game for the affect-update model: choice r = 0.465 [0.393, 0.538], predictions r = 0.473 [0.401, 0.545] (classic RL 0.359 / 0.373; affect-choice 0.447 / 0.358)
- Fitted Trust Game parameters: alpha = 0.156, beta3 = 0.069, V0 = 1.186, beta1 = 3.295; no parameter differed between Trust Game and Lottery Task (all 95% HDIs include 0)
- Five-model comparison including valence-prediction-error variants still favored the experienced-valence update model (w(WAIC) = 0.469, pxp = .993)
- Including valence reduced the effect of monetary outcome on choice (b = -0.030 in the social task) and of partner emotion on trust (b = -0.012), consistent with partial mediation

**Effect sizes:**

- semi-partial R2 and standardized beta from mixed-effects models (valence on choice semi-partial R2 = 0.012; valence on predictions 0.020; domain x valence on predictions 0.002; domain x cue on valence 0.007); model weights w(WAIC) = 0.651 (mean participant level), pxp > .999; posterior predictive Pearson r = 0.465 (choice) and 0.473 (predictions); sensitivity power 0.998 for semi-partial R2 = 0.01

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous trustee, actually a pre-coded algorithm); plus self (own affective valence rating after each outcome enters the value update) [social] |
| Source content | outcomes (proportion of the quadrupled investment returned, drifting reward rate) and state (partner's happy/sad expression, probabilistically yoked to the outcome and not informative beyond it); (non-social): state (own core-affect valence) [social] |
| Target type | other (the trustee) [social] |
| Target content | action/policy (the trustee's reciprocation rate, represented as the expected return V on investment) [social] |

## Algorithmic level

**Winning model:** Affect-driven update RL: RW value update with additive valence term (alpha, beta3), ordered-logistic choice (beta1, a5, a_step), ordered-logistic prediction read-out (sigma), prior V0; 7 parameters per task. Affect-driven update RL: V(t+1) = V(t) + alpha * (R(t) - V(t)) + beta3 * valence(t); choice(t) ~ beta1 * V(t) passed through an ordered logistic function over the 10 investment options with thresholds a_i = a5 + (i - 5) * a_step; explicit return predictions modeled as a noisy read-out of V(t) via an ordered logistic function over 101 options with precision sigma; V0 is a free prior expectation. Fitted to choices and predictions jointly, with separate parameter sets for the Trust Game and the Lottery Task.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule) reinforcement learning with ordered logistic observation functions

**Class:** prediction error learning with an additional endogenous affective learning signal (valence added to the value update); value-based choice

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Affect-driven update model, Trust Game parameters (group mean [95% HDI]; group SD shared across tasks; Table 2): alpha (learning rate) = 0.156 [0.039, 0.273], SD 0.393; beta3 (valence-driven update) = 0.069 [0.047, 0.091], SD 0.090; V0 (prior expected return) = 1.186 [1.036, 1.343], SD 0.513; beta1 (effect of value on choice) = 3.295 [2.842, 3.753], SD 1.855; a5 (median choice threshold) = -0.531 [-0.869, -0.203], SD 1.369; a_step (threshold spacing) = 0.569 [0.423, 0.707], SD 0.432; sigma (prediction precision) = 3.283 [3.015, 3.560], SD 1.118. beta3 is the affect parameter; no parameter is social per se, but all Trust Game parameters are estimated for a social partner and differ from the Lottery Task set only in the source of outcomes. Priors: Supplementary Table 1 (alpha TN(0.5,0.5,0, inf); beta1, a5, beta2 N(0,5); a_step, sigma HN(5); V0 TN(1,1,0,2); beta3 N(0,0.5)).

**Update rule (LLM generated):**

```text
Methods, 'Computational Models', Equations (1)-(3): 'Model_classic RL = { Choice_t ~ β1 × V_t; V_{t+1} = V_t + α × (R_t − V_t) }' (1); 'Model_affect choice = { Choice_t ~ β1 × V_t + β2 × valence_{t−1}; V_{t+1} = V_t + α × (R_t − V_t) }' (2); 'Model_affect update = { Choice_t ~ β1 × V_t; V_{t+1} = V_t + α × (R_t − V_t) + β3 × valence_t }' (3, the WINNING model). 'In the affect-driven choice model (Eq. 2), affective responses to outcomes directly bias subsequent choice, acting independently of value, V. In contrast, in the affect-driven updating model (Eq. 3), affective responses instead influence subsequent choice through its effects on value, V.' The choice function is an ordered logistic regression over the ten investment options with median threshold a5 and spacing a_step (Eqs. 4-6), and explicit return predictions are a noisy ordered-logistic read-out of V with precision σ (Eq. 7).
```

**Social term (LLM generated):**

```text
No term is specifically social: the same model with the same parameterization is fitted separately to the social Trust Game and the non-social Lottery Task, and the social-vs-non-social comparison is made between the two fitted parameter sets. The affect parameter β3 (Trust Game group mean 0.069 [0.047, 0.091]; Lottery Task 0.048) differs between tasks by 0.021 [-0.010, 0.053], which is not credibly different from zero. V0 (Trust Game 1.186 [1.036, 1.343]) is the prior expectation about the partner's return.
```

**Social parameter(s):** None is uniquely social. beta3 (valence-driven update; Trust Game mean 0.069 [0.047, 0.091]) is the affect parameter and is estimated separately for the social Trust Game and the non-social Lottery Task (0.048); the Trust Game minus Lottery Task difference (0.021 [-0.010, 0.053]) is not credibly different from zero.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Classic RL (Model_classic RL, Eq. 1) | Rescorla-Wagner delta rule with ordered-logistic choice and prediction read-out | 6 per task (alpha, beta1, a5, a_step, sigma, V0); 12 total across Trust Game and Lottery Task | WAIC (participant-level WAIC weights, protected exceedance probability, group-level WAIC weight) |
| Affect-driven choice (Model_affect choice, Eq. 2) | Rescorla-Wagner delta rule plus additive valence(t-1) bias in the choice function | 7 per task (adds beta2); 14 total | WAIC / pxp |
| Affect-driven update (Model_affect update, Eq. 3) - WINNING | Rescorla-Wagner delta rule plus additive valence(t) term in the value update | 7 per task (adds beta3); 14 total | WAIC / pxp |
| ValencePE-driven update (Supplementary Note S7; valence replaced by valence prediction error) | Rescorla-Wagner delta rule plus additive valence-PE term in the value update | 7 per task (not stated explicitly; inferred from the structure) | WAIC / pxp (five-model comparison) |
| ValencePE-driven choice (Supplementary Note S7) | Rescorla-Wagner delta rule plus additive valence-PE bias in the choice function | 7 per task (not stated explicitly; inferred from the structure) | WAIC / pxp (five-model comparison) |

**Comparison metric:** WAIC (1,000 posterior draws per participant) transformed into participant-level Watanabe-Akaike weights, protected exceedance probability (pxp), and group-level WAIC weight from summed WAIC; pxp > .95 threshold justified by a model-confusion analysis (Supplementary Fig S4)

**Fitting method:** individual-level-fit within a hierarchical Bayesian model (Differential Evolution MCMC; participant parameters drawn from population hyperparameters; 3k chains, 50,000 post-burn-in samples thinned by 10; burn-in 150,000-200,000; convergence max R-hat < 1.01; posterior means taken as best-fit values)

**Fitted data:** choice behavior (investment amount, 10 ordinal options) AND self-report ratings (explicit predictions of return on investment, 101 ordinal options) fitted jointly; trial-by-trial self-reported valence enters the model as an observed input

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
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

**Method:** behavioural (laboratory implied, not stated; JsPsych)

**Population:** healthy adults (Brown University community sample) (mean 23.49 years (SD 5.81); range not reported)

**Sample size:** N = 75 analyzed (98 recruited; 5 excluded for failed attention checks, 18 for lack of engagement); 32 male, 34 female, 4 other; mean age 23.49 years (SD 5.81); 5 participants' demographics not recorded; same sample completes the Lottery Task

**Publication type:** peer-reviewed journal (accepted, unedited Article in Press version; volume, issue and article number not yet assigned)

**Preregistered:** No (stated: 'Neither experiment was preregistered')

**Code / repository:** not reported

**Limitations (from the paper):**

- One limitation of the current work derives from its reliance on eliciting repeated (trial-by-trial) affective self-reports from participants
- some work suggests that repeatedly eliciting these reports may diminish its coherence with subjective experience
- precise characterization of causality with regards to affective computations remain elusive given the difficulty of directly and specifically manipulating affect
- An additional limitation comes in the form of the models selected. To perform a controlled test of our hypotheses regarding the primary computational role of affect, we restricted the set of candidate models to the simplest instantiations of two classes of models: affect-driven updating or choice models
- we cannot rule out the possibility that affect also exerts a secondary biasing effect on choices directly
- the broader quandary about whether affect is even separable from value at both a theoretical and methodological level
- our findings cannot rule out the possibility that people simultaneously construct and maintain an alternative representation of subjective decision-outcomes (e.g., affective forecasts) driven by affective prediction errors
- Although the absolute fit across models leaves room for improvement, formal model comparisons confirm these qualitative patterns

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- method (lab vs online not stated for Experiment 1; MEDIUM); learning_mode_description target content (the paper's V is the 'predicted rate of return', i.e. the partner's reciprocation behavior operationalized as a monetary outcome; coded as action/policy with outcomes noted; MEDIUM); n_params for the valencePE models (inferred; MEDIUM); wc_rule3 (Partial: post-fit simulations only; MEDIUM); publication_type (in-press unedited manuscript; volume/pages unavailable; HIGH that it is peer reviewed); social_param (no parameter is uniquely social; beta3 carries the affect signal and is estimated separately for the social task; MEDIUM); population_age_range (mean and SD only; LOW for range).

---

Study ID `0d734aa2b51d5ffc5_s1` · [Open this study on the review website](../index.html#paper/teoh2026a)
