# Burke et al. (2010)

**Neural mechanisms of observational learning**

Burke, C. J., Tobler, P. N., Baddeley, M., & Schultz, W. (2010). Neural mechanisms of observational learning. *Proceedings of the National Academy of Sciences, 107*(32), 14431–14436. https://doi.org/10.1073/pnas.1003111107

2010 · peer-reviewed journal · [DOI: 10.1073/pnas.1003111107](https://doi.org/10.1073/pnas.1003111107)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether human observational learning can be explained by two forms of prediction error (observational action prediction errors and observational outcome prediction errors) within a reinforcement learning model, and which brain regions encode these signals.

**Study focus (LLM generated):** Observational learning — dissociating learning from an observed agent's actions (imitation) and from an observed agent's outcomes (vicarious reinforcement), and their distinct neural prediction-error signals

**Task description:** Participants performed a two-armed bandit task with abstract fractals while observing a confederate perform the same task, across six ~10-min fMRI sessions. On each trial an observation stage showed the confederate's choice only, both choice and outcome, or nothing (individual-learning baseline), after which participants made their own choice; stimulus positions varied randomly to prevent motor imitation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate); observed choices and observed outcomes. Self; own reward outcomes. |
| Target (learns about) | World; stimulus-outcome contingencies (which fractal pays) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_i, α_S, κ, β |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (one confederate observed)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Uncertainty and change; Observational learning; Imitation; Individual versus social learning trade-off; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which fractal the other player will choose (the softmax choice probability serves as that prediction, and the action prediction error is the actual choice minus it) and predicting the outcome of one's own chosen fractal.
- Inference: In the action-only condition, inferring the outcome the other player must have received from their choice alone, since their outcome was replaced on screen by a scrambled image.
- Evaluation: Updating the value of each abstract fractal from individual outcome prediction errors and, in the fully observable condition, from signed observational outcome prediction errors based on the reward the other player received.
- Action / policy: Choosing between the two fractals on each trial; the unsigned action prediction error, scaled by an imitation factor, updates the probability of choosing the observed stimulus directly rather than its value.

**Partner type:** artificial (A gender-matched confederate volunteer, previously unknown to the participant, was met in the waiting area and photographed on screen, but the SI states that confederates never actually performed the task and that the behavior the participant believed to be the other player's was computer controlled.)

**Setting:** lab

**Stimuli:** Abstract fractal stimuli; points (gain sessions +10/0; loss sessions 0/-10)

### Main results and effect sizes

- Main Results:
- Accuracy rose monotonically with the amount of observable information (ANOVA F(2,21) = 11.305, P < 0.001); significant at the individual level in 18 of 21 participants
- Full observation (action + outcome) exceeded action-only (P < 0.01) and individual baseline (P < 0.001); action-only exceeded baseline (P < 0.05)
- Imitation was higher when only the confederate's action was observable (66.4% of trials) than when action and outcome were both observable (41.1%; two-tailed t test, P < 0.001)
- Individual outcome prediction error in ventral striatum (9, 9, -12; Z = 5.96, whole-brain corrected), and again during full observation (Z = 5.49, whole-brain corrected)
- Observational ACTION prediction error in dorsolateral prefrontal cortex (48, 30, 27; Z = 4.52, SVC), peaking 3-6 s after the confederate's choice
- Observational OUTCOME prediction error in ventromedial prefrontal cortex (-6, 30, -18; Z = 3.12, SVC), peaking 4-6 s after the confederate's outcome
- Inverse observational outcome signal in ventral striatum (-12, 12, -3; Z = 4.07, SVC), deactivating with positive observational prediction errors
- Reward earned rose and punishment fell monotonically with observable information (P < 0.001)

**Effect sizes:**

- Reported as Z scores, F and t statistics only; no standardized effect sizes (d, eta-squared) given. Regressor time-course fits: action PE R-squared = 0.773; outcome PE R-squared = 0.719.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (confederate); also self (own outcomes) [social] |
| Source content | action/policy (confederate's choice) and outcome (confederate's payoff) [social] |
| Target type | world [non-social] |
| Target content | stimulus-outcome contingency [non-social] |

## Algorithmic level

**Winning model:** Q-learning extended with two observational prediction errors (4 free params: alpha_i individual learning rate, alpha_S observational outcome learning rate [S], kappa imitation factor [S], beta softmax inverse temperature)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning

**Class:** Prediction error learning (individual, vicarious outcome, and action imitation)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_i: individual learning rate on directly experienced outcomes
- alpha_S: observational learning rate on the confederate's outcomes [S]
- kappa: imitation factor scaling the unsigned action prediction error [S]
- beta: softmax inverse temperature Mean fitted values are not reported in the main text or the supplement.

**Update rule (LLM generated):**

```text
δ(t) = r(t) − Q_a(t); Q_a(t+1) = Q_a(t) + α ∗ δ(t) (SI Methods, 'Computational Models', p. 1 of supplement); full observational learning: at the confederate's outcome 'an observational reward prediction error (δS), according to the outcome received by the confederate (rS) minus the Q value associated with that stimulus', multiplied 'by the observational learning rate (αS)' giving an observationally-updated Q value at time t+0.5 (QS); at the participant's outcome δi = r − QS and Q values 'updated according to the standard algorithm by multiplying δi with the individual learning rate (αi)' (SI Methods, 'Full observational learning', prose, no numbered equation)
```

**Social term (LLM generated):**

```text
δS = rS − Q (observational outcome prediction error, prose: 'the outcome received by the confederate (rS) minus the Q value associated with that stimulus', scaled by αS); action imitation: 'the probability of the participant subsequently choosing A is P(a)(t+0.5) = P(a)(t) + κ ∗ δaction', where 'the action prediction error (δaction) is given by the actual choice minus the probability of choice associated with that stimulus from softmax' (SI Methods, 'Action imitation learning')
```

**Social parameter(s):** kappa (imitation factor; degree to which the observed action shifts the participant's own choice probability); alpha_S (observational learning rate on the confederate's outcomes)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard Q-learning (individual outcomes only) | Q-learning | 2 | maximum likelihood |
| Q-learning + action imitation (kappa) | Q-learning | 3 | maximum likelihood |
| Q-learning + observational outcome learning (alpha_S) | Q-learning | 3 | maximum likelihood |
| Full model (alpha_i, alpha_S, kappa, beta) | Q-learning | 4 | maximum likelihood |

**Comparison metric:** None reported (maximum-likelihood fitting only; no BIC/AIC/BMS)

**Fitting method:** individual-level-fit (free parameters adjusted per participant to maximize the likelihood of that participant's choices)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — trial-by-trial individual, observational-action and observational-outcome prediction errors

**Analysis type:** both (whole-brain corrected for the individual outcome PE; small-volume correction for the observational PE effects)

**Contrasts:**

- Individual outcome PE (parametric): ventral striatum, whole-brain corrected
- Observational action PE (parametric, at confederate's choice): dlPFC, SVC frontal lobe
- Observational outcome PE (parametric, at confederate's outcome): vmPFC, SVC
- Inverse observational outcome PE: ventral striatum, SVC

**Key regions:** Individually experienced outcome prediction errors in ventral striatum; observational action prediction errors in dorsolateral prefrontal cortex; observational outcome prediction errors in ventromedial prefrontal cortex, with an inverse signal in ventral striatum.

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, dlPFC, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| ventral striatum (individual outcome PE) | 9 | 9 | -12 |
| dorsolateral prefrontal cortex (observational action PE) | 48 | 30 | 27 |
| ventromedial prefrontal cortex (observational outcome PE) | -6 | 30 | -18 |
| ventral striatum (inverse observational outcome PE) | -12 | 12 | -3 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18-38)

**Sample size:** N = 21 analysed (23 recruited, 2 excluded for excessive head motion); 11 female; mean age 25.3 years, range 18-38

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors note their modelling approach uses slight adaptations to the standard action-value model rather than more sophisticated Bayesian methods
- observational learning cannot be based on directly experienced outcome prediction errors, so the novel prediction error terms are introduced by assumption.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params (MEDIUM — parameter names and roles are stated in the supplement but no fitted values are reported anywhere); all_models_tested (MEDIUM — the model space is described in prose in the supplement, with no comparison table); model_comparison_metric (HIGH confidence that none was reported)

---

Study ID `c866143cbd8e41069_s1` · [Open this study on the review website](../index.html#paper/burke2010a)
