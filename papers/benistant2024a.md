# Benistant et al. (2024)

**Dynamic valuation bias explains social influence on cheating behavior**

Benistant, J., Guigon, V., Nicolas, A., Derrington, E., & Dreher, J.-C. (2024). Dynamic valuation bias explains social influence on cheating behavior. *bioRxiv*. https://doi.org/10.1101/2024.05.21.594859

2024 · preprint · [DOI: 10.1101/2024.05.21.594859](https://doi.org/10.1101/2024.05.21.594859)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preprint, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Exposure to a dishonest group raised cheating, while a comparably honest group did not lower it, and the effect operated by shifting the value assigned to the dishonest option in lateral prefrontal cortex in proportion to each person's conformity, with beliefs about others' cheating tracked in temporoparietal regions. Learning what other people do adjusts the subjective worth of dishonesty rather than simply making a norm salient, and the adjustment is asymmetric in the permissive direction.

**Research question (LLM generated):** How observing that others cheat changes a person's own willingness to cheat.

**Study focus (LLM generated):** Social influence on cheating behavior / moral contagion -- how learning about others' dishonesty dynamically biases one's own valuation of cheating.

**Task description:** Participants played a cheating game with Solo trials (choose to report an honest or dishonest die outcome for varying payoffs) and Predict trials (predict whether a simulated group member cheated), across three blocks: a baseline block (Solo only) and two blocks interleaving Solo and Predict trials with either a dishonest (88% cheating) or honest (22% cheating) simulated group.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group); feedback on others' cheating choices in Predict trials |
| Target (learns about) | Others' dishonesty preferences (moral preferences of group members); dynamic bias on own cheating valuation |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | α (money sensitivity), δ (fixed moral cost), γ_Dishonest, γ_Honest (conformity per group condition); BPL-Self learning parameters fitted in a separate step |
| θ, social parameter | gamma |
| Y, fit to | Choice behavior (cheating decisions in Solo trials + predictions in Predict trials) |

## Computational level

**Players:** Single agent (participant), multi-target (simulated group of 10 others; 2 groups: dishonest and honest)

**Agent constellation:** Group (Predict trials expose participants to a simulated group's cheating norm (a fixed group of 10 previously recorded others, framed as a dishonest [88% cheating] or honest [22% cheating] group); multiple others are treated as an aggregate group with no network/hierarchy structure.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Norms, conformity and collective influence; Mentalizing and social inference; Moral learning; Antisocial and exploitative learning; Self-other distinction; Norm learning; Conformity and majority influence; Preference learning

**Agent goal:**

- Prediction: Predicting, on each Predict trial, whether the randomly drawn group member reported their die roll honestly or dishonestly given the payoffs on offer.
- Inference: Inferring the group's moral preferences, i.e. the posterior distributions over their gain-sensitivity alpha and fixed moral cost delta, updated by prediction errors after feedback.
- Evaluation: Valuing the dishonest versus honest die report as payoff minus a fixed moral cost, dynamically biased by the currently inferred probability that others would have cheated (conformity parameter gamma).

**Partner type:** artificial (The pool of ten 'other individuals who completed the task previously' was computer simulated with controlled cheating rates; participants believed they were predicting real people's past decisions (one participant who disbelieved this was excluded).)

**Setting:** lab

**Stimuli:** Die roll outcomes, monetary payoffs (EUR 0-10), binary choice (honest vs. dishonest report), prediction feedback

**Keywords:** social influence, computational model, lPFC, neuroeconomics

### Main results and effect sizes

- Cheating increased significantly in Dishonest Group vs. Baseline (margins contrast = 0.148 +/- 0.037, p < 0.001)
- Cheating increased in Dishonest Group vs. Honest Group (margins contrast = 0.101 +/- 0.027, p = 0.001)
- No significant difference Honest Group vs. Baseline (margins = 0.047 +/- 0.025, p = 0.170)
- VB-Dynamic model won model selection (pEP = 0.672)
- Conformity parameter gamma significantly higher in Dishonest vs. Honest Group (rank sum test, p < 0.001)
- Own preference parameter alpha: mean = 0.192 +/- 0.022 (p < 0.001); delta: mean = -0.684 +/- 0.178 (p = 0.001)
- lPFC: dynamic valuation bias x conformity gamma, T = 5.32 (peak: -39, 27, 9)
- pSTS-TPJ: prediction of others' cheating, T = 4.39 (peak: 54, 0, -9) and T = 6.81 (peak: -36, -24, 48 - left motor cortex cluster)
- dACC: negative correlation with relative choice value, T = 4.12 (peak: 18, 27, 48)
- Ventral striatum: prediction error, T = 5.93 (peak: -12, 3, -12)

**Effect sizes:**

- MEDIUM confidence -- only marginal effects and T-values reported; no standardized behavioral effect sizes

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group of 10 simulated individuals) [social] |
| Source content | action/policy (others' cheating choices and feedback on those choices) [social] |
| Target type | other (group members' preferences) [social] |
| Target content | state (mental state; moral preferences / dishonesty tendency) [social] |

## Algorithmic level

**Winning model:** VB-Dynamic: DeltaDV(cheat) = alpha(pi_Cheat - pi_Honest) + delta + gamma * P(Cheat)_t^O, where P(Cheat)_t^O is inferred from BPL-Self model. Parameters: alpha (money sensitivity), delta (fixed moral cost), gamma (conformity, per group condition [S]), plus BPL learning parameters (mu_alpha^o, mu_delta^o, sigma^o, beta).

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning (Bayesian preference learning) + social influence (valuation bias)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- MEDIUM confidence -- exact number of free parameters in the full VB-Dynamic model is not explicitly totaled; inferred from equations

**Update rule (LLM generated):**

```text
Methods 'Learning models', Eq. (3) (bioRxiv p. 18): p(Θ^(o) | a_t) ∝ p(a_t | Θ^(o)) p(Θ^(o) | a_{t−1}), 'Where p(Θ^(o)|a_t) is the participant's posterior belief about the other's preference at the end of trial t'; prior p(Θ^(o)) = N(μ_0^(o), σ_0^(o)); implemented with a variational-Laplace scheme, p(Θ^(o)|a_t) ≈ N(μ^(o), σ^(o)); Θ^(o) = others' utility parameters (α^o, δ^o) in ΔDV(cheat) = α(π_Cheat − π_Honest) + δ (Eq. 1)
```

**Social term (LLM generated):**

```text
Methods 'Social influence models', Eqs. (7)–(8) (p. 20): ΔDV_Influenced(cheat) = α(π_Cheat − π_Honest) + δ + γ P(Cheat/Honest)^o_t, with P(Cheat)_t = α^o_t(π_Cheat − π_Honest) + δ^o_t and P(Honest) = 1 − P(Cheat), 'P(Cheat/Honest)^o_t being the dynamic valuation bias ... the probability that others cheated (were honest) in the participant's position'; γ = conformity, fitted per group condition
```

**Social parameter(s):** gamma -- degree of conformity to others' cheating behavior; modulates dynamic valuation bias by scaling the inferred probability that others would cheat [S]

**Social parameter, fitted value:** gamma

### Model comparison

- 1. **PS-Fixed** (Fixed Preference Shift): preferences alpha, delta differ per condition. Family: utility function. n_params: 6 (alpha_B, alpha_D, alpha_H, delta_B, delta_D, delta_H) + learning params. Metric: pEP (BMS).
- 2. **VB-Fixed** (Fixed Valuation Bias): fixed bias theta per group condition added to DV. Family: utility function. n_params: 2 (alpha, delta) + 2 (theta_D, theta_H) + learning params. Metric: pEP.
- 3. **PS-Dynamic** (Dynamic Preference Shift): weighted average of own and learned others' preferences via omega_A, omega_D per condition. Family: Bayesian + utility. n_params: alpha, delta + 4 omega params + learning params. Metric: pEP.
- 4. **VB-Dynamic** (Dynamic Valuation Bias
- WINNER): alpha, delta + gamma per condition * learned P(Cheat). Family: Bayesian + utility. n_params: alpha, delta + 2 gamma + learning params. Metric: pEP.
- Additionally, in preliminary steps:
- 2 utility functions tested (Fixed cost vs. Variable cost, plus mixed variants) -- Fixed cost won (pEP = 0.999)
- 6 BPL learning models tested (3 prior types x 2 utility functions) -- BPL-Self with Fixed cost won (pEP = 0.907)

**Comparison metric:** Protected Exceedance Probability (pEP) from random-effects Bayesian Model Selection (BMS), using free energy as lower bound of model evidence (VBA toolbox)

**Fitting method:** Individual-level fit (parameters estimated per participant)

**Fitted data:** Choice behavior (cheating decisions in Solo trials + predictions in Predict trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from computational model)

**Analysis type:** Whole-brain (p < 0.05 FWE cluster-corrected, initial threshold p < 0.001 uncorrected)

**Contrasts:**

- GLM1: Dynamic valuation bias (learned P(others cheat)) at Solo trial choice stage, modulated by gamma at 2nd level -- lPFC negatively correlated with gamma in Dishonest condition (T = 5.32)
- GLM2: Learned probability others cheated at Predict prediction stage -- bilateral pSTS-TPJ positively (T = 4.39)
- GLM2: Relative chosen value DV(Chosen) - DV(Unchosen) in Solo trials -- dACC negatively (T = 4.12)
- GLM2: Prediction error at Predict feedback stage -- bilateral ventral striatum positively (T = 5.93)

**Key regions:** VS, striatum, dACC, ACC, TPJ, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, vmPFC, dmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left lPFC | -39 | 27 | 9 |
| Right STS | 54 | 0 | -9 |
| Left motor cortex | -36 | -24 | 48 |
| Cerebellum | 30 | -45 | -33 |
| Cuneus | 12 | -78 | 24 |
| dACC | 18 | 27 | 48 |
| Ventral striatum | -12 | 3 | -12 |
| Left motor cortex | -30 | -18 | 51 |
| dACC | 0 | 33 | 39 |
| Right angular | 30 | -54 | 42 |

## Study methodology, limitations and future directions

**Study design:** experiment (social norm context (dishonest vs honest simulated group) across interleaved blocks)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 32 recruited; N = 31 analyzed (1 excluded for always cheating + disbelief); N = 28 for model-based analyses and fMRI (3 additional excluded for always cheating or always honest in Baseline). Mean age = 22.87 years (SD = 0.58), 14 males.

**Publication type:** preprint

**Preregistered:** LOW confidence -- not mentioned in paper

**Role of modeling:** mediator / correlate (The winning dynamic valuation-bias model's conformity parameter γ was significantly higher in the Dishonest than Honest group condition and tracked (mediated) the condition-driven increase in cheating; lPFC activity for the bias signal scaled with individual γ.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Participants learned quickly (accurate after ~10 trials), limiting the dynamic range of the learning manipulation
- "fixed" models were not tested with more volatile or uncertain social environments which would induce slower learning
- the asymmetry of social influence (dishonest > honest contagion) could not be explained by different levels of social proximity as group members were anonymous.

**Future directions (from the paper):**

- One natural extension of our work would be to test a more volatile or uncertain social environment as this would induce a slower learning pace.
- Our findings have implications for developing new computational theories of social influence that could be useful in many different contexts.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

---

Study ID `a3e50173a79c7cd03_s1` · [Open this study on the review website](../index.html#paper/benistant2024a)
