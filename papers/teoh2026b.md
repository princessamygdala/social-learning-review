# Teoh et al. (2026), Study 2 of 2

**Affective valence as a computational signal for learning value**

Teoh, Y. Y., Reisman, S., Heffner, J., & FeldmanHall, O. (2026). Affective valence as a computational signal for learning value. Communications Psychology. https://doi.org/10.1038/s44271-026-00458-z

2026 · peer-reviewed journal (accepted, unedited Article in Press version; volume, issue and article number not yet assigned) · [DOI: 10.1038/s44271-026-00458-z](https://doi.org/10.1038/s44271-026-00458-z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](teoh2026a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether affect's contribution to value updating is robust when the cue-outcome structure is made more complex and less stable, so that a partner's emotional expression rather than monetary reward alone predicts the outcome.

**Study focus (LLM generated):** trust learning under increased uncertainty: replication of Experiment 1 with partners whose emotional expressions predict reward and differ in stability; affective valence as a value-updating signal

**Task description:** Participants played 30 rounds of the Trust Game with each of two anonymous partners (pre-coded algorithms) whose happy or sad expression predicted whether they returned about double the investment or nothing; one partner's emotion was stable across trials (90% stay) and the other's unstable (50% stay). Each round participants predicted return and mood, invested \$0.10-\$1.00, saw the return and expression, and rated their affect on the grid (10 s for choices, 3 s for ratings).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (trustee): monetary return and happy/sad expression (predictive of reward, stable or unstable); self: own trial-by-trial affective valence |
| Target (learns about) | other (trustee): reciprocation / expected return and emotional-state dynamics |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, beta3, V0, beta1, a5, a_step, σ (Trust Game parameter set) |
| Y, fit to | choice behavior (investment amount, 10 ordinal options) AND self-report ratings (explicit predictions of return on investment, 101 ordinal options) fitted jointly; trial-by-trial self-reported valence enters the model as an observed input |

## Computational level

**Players:** Single agent (participant as Investor), multi-target (2 pre-programmed trustees in separate blocks: stable, unstable)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Self in the social world; Uncertainty and change; Trust and trustworthiness; Reciprocity; Emotion inference; Own affective state; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting the partner's return and whether the partner will be happy on the next round, where the emotion now predicts reward and its persistence differs between the stable and unstable partner.
- Inference: Inferring each partner's current emotional state and how likely it is to persist (stable versus unstable partner) as the latent state that predicts reward.
- Evaluation: Evaluating the value of investing in each partner, updated from monetary outcomes and the participant's own reported affective valence.

**Partner type:** artificial (Two anonymous pre-coded partners (stable and unstable emotional dynamics); unlike Experiments 1 and 2, participants were not explicitly told the partners were real prior participants.)

**Setting:** online

**Stimuli:** photographs of white male faces (VISGRAF IMPA-FACE3D database) with neutral, happy and sad expressions; monetary outcomes (proportion of quadrupled investment returned); affect grid; prediction sliders

### Main results and effect sizes

- Valence was again more sensitive to partner expressions than to shape colors (cue x domain beta = 0.259, semi-partial R2 = 0.006), under both stable and unstable partners
- Unlike Experiment 1, valence responded similarly to gains and losses across domains (reward x domain beta = 0.019, semi-partial R2 = 0.000)
- Valence on trial t-1 predicted investment on trial t (beta = 0.030, semi-partial R2 = 0.023), more strongly in the Trust Game than the Lottery Task (interaction beta = 0.018, semi-partial R2 = 0.002); valence predicted trust with unstable partners (beta = 0.040) but not gambling on unstable lotteries (beta = 0.014)
- Valence predicted return predictions (beta = 0.027, semi-partial R2 = 0.019) with no evidence of domain or stability modulation
- Partner instability lowered earnings (b = -0.711, semi-partial R2 = 0.032) with no domain difference
- The affect-driven update model was the best of the three RL models but did not cross the pxp threshold (mean w(WAIC) = 0.523; pxp = 0.916; group w(WAIC) > .999); the authors treat this as preliminary support because the models were not designed for the latent-state structure of this task

**Effect sizes:**

- semi-partial R2 and beta from mixed-effects models (valence on choice semi-partial R2 = 0.023; valence x domain on choice 0.002; valence on predictions 0.019; cue x domain on valence 0.006; instability on earnings 0.032); w(WAIC) = 0.523, pxp = 0.916; sensitivity power 0.925 for the valence main effect, 0.711 for its domain interaction, 0.316 for three-way interactions

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two trustees, stable and unstable, pre-coded algorithms); plus self (own affective valence rating) [social] |
| Source content | outcomes (about 2x return on gain trials, about 0x on loss trials) and state (happy/sad expression, now predictive of reward at 80% and switching with P(stay) = 90% or 50%); (non-social): state (own core-affect valence) [social] |
| Target type | other (the trustee) [social] |
| Target content | action/policy (the trustee's reciprocation, represented as expected return V) and state (the trustee's emotional state transitions, which now predict reward) [social] |

## Algorithmic level

**Winning model:** Affect-driven update RL: RW value update with additive valence term (alpha, beta3), ordered-logistic choice (beta1, a5, a_step), ordered-logistic prediction read-out (sigma), prior V0; 7 parameters per task. Affect-driven update RL: V(t+1) = V(t) + alpha * (R(t) - V(t)) + beta3 * valence(t); choice(t) ~ beta1 * V(t) passed through an ordered logistic function over the 10 investment options with thresholds a_i = a5 + (i - 5) * a_step; explicit return predictions modeled as a noisy read-out of V(t) via an ordered logistic function over 101 options with precision sigma; V0 is a free prior expectation. Fitted to choices and predictions jointly, with separate parameter sets for the Trust Game and the Lottery Task.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule) reinforcement learning with ordered logistic observation functions

**Class:** prediction error learning with an additional endogenous affective learning signal (valence added to the value update); value-based choice

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Same parameterization as Experiment 1 (alpha, beta1, a5, a_step, sigma, V0 per task in classic RL; plus beta2 or beta3 in the affect models; task-specific sets for Trust Game and Lottery Task). Fitted parameter values for the replication are NOT reported in the main text or supplement (only the model comparison, Supplementary Fig S7).

**Update rule (LLM generated):**

```text
Methods, 'Computational Models', Equations (1)-(3): 'Model_classic RL = { Choice_t ~ β1 × V_t; V_{t+1} = V_t + α × (R_t − V_t) }' (1); 'Model_affect choice = { Choice_t ~ β1 × V_t + β2 × valence_{t−1}; V_{t+1} = V_t + α × (R_t − V_t) }' (2); 'Model_affect update = { Choice_t ~ β1 × V_t; V_{t+1} = V_t + α × (R_t − V_t) + β3 × valence_t }' (3, the WINNING model). 'In the affect-driven choice model (Eq. 2), affective responses to outcomes directly bias subsequent choice, acting independently of value, V. In contrast, in the affect-driven updating model (Eq. 3), affective responses instead influence subsequent choice through its effects on value, V.' The choice function is an ordered logistic regression over the ten investment options with median threshold a5 and spacing a_step (Eqs. 4-6), and explicit return predictions are a noisy ordered-logistic read-out of V with precision σ (Eq. 7).
```

**Social term (LLM generated):**

```text
No term is specifically social; as in Experiment 1 the same model is fitted separately to the Trust Game and the Lottery Task. Fitted parameter values for this replication are not reported in the main text or the supplement (only the model comparison, Supplementary Fig. S7).
```

**Social parameter(s):** None uniquely social; beta3 (valence-driven update) is the affect parameter, estimated separately for the Trust Game. Its fitted value in the replication is not reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Classic RL (Model_classic RL, Eq. 1) | Rescorla-Wagner delta rule with ordered-logistic choice and prediction read-out | 6 per task (alpha, beta1, a5, a_step, sigma, V0); 12 total across Trust Game and Lottery Task | WAIC (participant-level WAIC weights, protected exceedance probability, group-level WAIC weight) |
| Affect-driven choice (Model_affect choice, Eq. 2) | Rescorla-Wagner delta rule plus additive valence(t-1) bias in the choice function | 7 per task (adds beta2); 14 total | WAIC / pxp |
| Affect-driven update (Model_affect update, Eq. 3) - WINNING | Rescorla-Wagner delta rule plus additive valence(t) term in the value update | 7 per task (adds beta3); 14 total | WAIC / pxp |
| ValencePE-driven update (Supplementary Note S7; valence replaced by valence prediction error) | Rescorla-Wagner delta rule plus additive valence-PE term in the value update | 7 per task (not stated explicitly; inferred from the structure) | WAIC / pxp (five-model comparison) |
| ValencePE-driven choice (Supplementary Note S7) | Rescorla-Wagner delta rule plus additive valence-PE bias in the choice function | 7 per task (not stated explicitly; inferred from the structure) | WAIC / pxp (five-model comparison) |

**Comparison metric:** WAIC-derived participant-level weights, protected exceedance probability and group-level WAIC weight, as in Experiment 1; pxp = 0.916 did not cross the .95 threshold

**Fitting method:** individual-level-fit within a hierarchical Bayesian model (Differential Evolution MCMC; participant parameters drawn from population hyperparameters; 3k chains, 50,000 post-burn-in samples thinned by 10; burn-in 150,000-200,000; convergence max R-hat < 1.01; posterior means taken as best-fit values)

**Fitted data:** choice behavior (investment amount, 10 ordinal options) AND self-report ratings (explicit predictions of return on investment, 101 ordinal options) fitted jointly; trial-by-trial self-reported valence enters the model as an observed input

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | No |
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

**Method:** behavioural, online (Prolific)

**Population:** healthy adults (Prolific, US-based, 18-45 inclusion) (mean 39.87 years (SD 10.69); stated inclusion 18-45)

**Sample size:** N = 55 analyzed (105 recruited on Prolific; 1 withdrew, 4 wrong completion codes, 2 failed attention checks, 47 lack of engagement); 27 male, 28 female; mean age 39.87 years (SD 10.69), inclusion 18-45; same sample completes the Lottery Task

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
- a post-hoc sensitivity analyses revealed insufficient power (1-b = 0.316) for our sample to detect three-way interactions
- these models are not designed to capture behavior in the uncertain learning environment of this Supplemental Experiment
- the increased time pressure on responses might have also contributed to the increased rate of null responding and greater exclusion rates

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

- wc_rule5 and wc_rule6 Partial: parameter and model recovery were performed for the same three models but only under Experiment 1's task structure, not under this study's (MEDIUM); wc_rule9 No because no fitted parameters are reported or analyzed for this study (HIGH); model_params values unavailable (HIGH that they are absent); population_age_range (mean 39.87, SD 10.69 vs stated 18-45 inclusion; LOW); learning mode target content includes state (emotion dynamics) because the supplement says participants 'must learn about two latent states' (MEDIUM); eligibility note on deception (the supplement says participants were not told partners were prior participants; MEDIUM).

---

Study ID `0d734aa2b51d5ffc5_s4` · [Open this study on the review website](../index.html#paper/teoh2026b)
