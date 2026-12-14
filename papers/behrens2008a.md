# Behrens et al. (2008)

**Associative learning of social value**

Behrens, T. E. J., Hunt, L. T., Woolrich, M. W., & Rushworth, M. F. S. (2008). Associative learning of social value. *Nature*, *456*(7219), 245–249. https://doi.org/10.1038/nature07538

2008 · peer-reviewed journal · [DOI: 10.1038/nature07538](https://doi.org/10.1038/nature07538)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Advice reliability was tracked by a learning process running in parallel to reward learning, with its own prediction error in mentalizing regions and its own volatility signal in a distinct part of anterior cingulate cortex, the two being combined at the moment of choice in ventromedial prefrontal cortex. Social information is learned associatively yet held as a separate stream with its own estimate of how fast the world is changing.

**Research question (LLM generated):** Whether the reliability of another person's advice is learned by the same associative mechanism used for reward.

**Study focus (LLM generated):** Trust learning / social information valuation — learning the reliability of a social partner's advice via associative (reinforcement learning) mechanisms, in parallel with reward-based learning.

**Task description:** Participants chose between two options (blue/green) to accumulate points while undergoing fMRI. On each trial, they received advice from a supposed human confederate (actually computer-controlled) and then observed the outcome, allowing them to independently track the probability of the correct action and the trustworthiness of the confederate's advice, which changed in volatility over time.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate advice accuracy) and world (reward outcome on chosen option) |
| Target (learns about) | Other (confederate trustworthiness) and world (probability of correct action) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ω_outcome (weight on reward-history probability), ω_confederate (weight on confederate-advice probability) |
| θ, social parameter | ω_confederate [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (confederate advisor)

**Agent constellation:** Dyadic-interactive (Participant repeatedly interacts with a single confederate who actively provides advice each trial (advice fidelity independently volatile over time), and the participant learns both the correct action and the confederate's trustworthiness from this iterated exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Trust and trustworthiness; Uncertainty and change; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting the correct option (blue or green) and, separately, whether the confederate's advice on this trial will be correct or a lie.
- Inference: Inferring the confederate's current trustworthiness (fidelity) and the volatility of both the confederate and the action-outcome contingency.
- Action / policy: Choosing blue or green by combining the trial's reward magnitudes, the learned outcome probability and the learned probability that the advice is correct.

**Partner type:** artificial (Advice was attributed to a human confederate but was computer-generated, with the fidelity of the advice following an experimenter-controlled schedule that changed in volatility over the session.)

**Setting:** lab

**Stimuli:** Blue/green rectangles with point values (1–100), confederate advice (correct/incorrect), binary outcome feedback

### Main results and effect sizes

- Main Results:
- Logistic regression: subjects significantly used reward magnitude difference (RMD), RL outcome probability (RLO), and RL confederate probability (RLC) to guide choices; no significant effect of blind following (BFC) or previous-trial confederate strategy (CPT) (no effect sizes reported beyond significance)
- Social prediction error encoded in dmPFC (peak Z = 4.73), right MTG (peak Z = 3.81), right STS/TPJ (peak Z = 4.23)
- Reward prediction error encoded in ventral striatum (peak Z = 5.33), vmPFC (peak Z = 4.98)
- Double dissociation in ACC: ACCs encodes reward volatility, ACCg encodes confederate advice volatility
- Three-way interaction (area x volatility type x social weight): F(1,20) = 7.145, p = 0.015
- Three-way interaction (area x volatility type x experiential weight): F(1,20) = 5.379, p = 0.031
- ACCs volatility signal correlated with outcome weighting in behavior (R = 0.7163, p < 0.0001)
- ACCg volatility signal correlated with confederate weighting in behavior (R = 0.7252, p < 0.0001)
- VMPFC combined both sources of information during decision: outcome-based probability correlation with ACCs volatility (R = 0.7113, p < 0.0002); confederate-based probability correlation with ACCg volatility (R = 0.6119, p < 0.002)

**Effect sizes:**

- Main Results:
- Logistic regression: subjects significantly used reward magnitude difference (RMD), RL outcome probability (RLO), and RL confederate probability (RLC) to guide choices; no significant effect of blind following (BFC) or previous-trial confederate strategy (CPT) (no effect sizes reported beyond significance)
- Social prediction error encoded in dmPFC (peak Z = 4.73), right MTG (peak Z = 3.81), right STS/TPJ (peak Z = 4.23)
- Reward prediction error encoded in ventral striatum (peak Z = 5.33), vmPFC (peak Z = 4.98)
- Double dissociation in ACC: ACCs encodes reward volatility, ACCg encodes confederate advice volatility
- Three-way interaction (area x volatility type x social weight): F(1,20) = 7.145, p = 0.015
- Three-way interaction (area x volatility type x experiential weight): F(1,20) = 5.379, p = 0.031
- ACCs volatility signal correlated with outcome weighting in behavior (R = 0.7163, p < 0.0001)
- ACCg volatility signal correlated with confederate weighting in behavior (R = 0.7252, p < 0.0001)
- VMPFC combined both sources of information during decision: outcome-based probability correlation with ACCs volatility (R = 0.7113, p < 0.0002); confederate-based probability correlation with ACCg volatility (R = 0.6119, p < 0.002)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (confederate) [social] |
| Source content | action/policy (advice accuracy — correct vs. incorrect) [social] |
| Target type | other (confederate) [social] |
| Target content | state (mental state; trustworthiness/fidelity) [social] |

## Algorithmic level

**Winning model:** Bayesian RL (volatility-tracking; separate probability streams for reward and confederate fidelity; 2 free weighting parameters: ω_outcome, ω_confederate)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ω_outcome: weighting parameter for reward history information [S: No] — controls how strongly outcome-based probability influences behavior (fitted per subject via Bayesian estimation)
- ω_confederate: weighting parameter for confederate advice information [S: Yes] — controls how strongly social probability influences behavior (fitted per subject via Bayesian estimation)
- r (reward): tracked probability of correct action given outcome history (not a free parameter — computed by model)
- r (confederate): tracked probability of correct confederate advice (not a free parameter — computed by model)
- v (reward volatility): estimated rate of change of reward probability (not free — computed by model)
- v (confederate volatility): estimated rate of change of confederate fidelity (not free — computed by model)  Note: Mean fitted values for ω parameters not reported.

**Social term (LLM generated):**

```text
p_o = p_r p_c / (p_r p_c + (1 − p_r)(1 − p_c)) ('Subjects should then combine these probabilities into an overall probability (p_o) according to Bayes' rule', where p_c is 'the probability of the next outcome given the current confederate advice and the history of confederate truths'); each source weighted by p = 1 / (1 + exp(−γ (p_opt − 0.5))) with separate γ_r for reward information and γ_c for confederate information; V_o = p_o R; P(C = Green) = 1 / (1 + exp(−β (V_green − V_blue))) (Supplementary Information, 'BOLD responses to volatility and expected value of chosen action reflect the degree to which subjects weigh each source of information', pp. 19-20)
```

**Social parameter(s):** ω_confederate [S] — weighting parameter determining how much the confederate's advice probability influences behavior relative to other information sources.

**Social parameter, fitted value:** ω_confederate [S]

### Model comparison

- Only one computational model is reported (the Bayesian RL model from Behrens et al., 2007, extended to social domain). Logistic regression was used for behavioral validation but is not a competing computational model per se.
- [{"name": "Bayesian RL (volatility-tracking)", "family": "Bayesian belief updating", "n_params": 2, "metric": "N/A (single model)"}]

**Comparison metric:** N/A — single model tested; logistic regression used for behavioral validation.

**Fitting method:** individual-level-fit (Bayesian estimation using direct numerical integration, per subject)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — GLM with model-derived prediction errors and volatility as parametric modulators

**Analysis type:** both (whole-brain for prediction error contrasts; ROI for ACC volatility and VMPFC expected value analyses)

**Contrasts:**

- Social prediction error > baseline at outcome (dmPFC, right MTG, right STS/TPJ)
- Reward prediction error > baseline at outcome (ventral striatum, vmPFC, ACCs)
- Confederate advice volatility > baseline at outcome (ACCg)
- Reward history volatility > baseline at outcome (ACCs)
- Combined expected value at decision (VMPFC)

**Key regions:** VS, striatum, vmPFC, mPFC, dmPFC, ACC, TPJ, STS

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, TPJ, striatum, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left Cerebellum | -26 | -72 | -36 |
| dmPFC | 2 | 54 | 16 |
| dmPFC | -8 | 44 | 38 |
| Right Cerebellum | 32 | -60 | -48 |
| Right MTG | 54 | -30 | -16 |
| Right STS/TPJ | 54 | -48 | 30 |
| Ventral Striatum | 8 | 14 | -10 |
| Extra-striate cortex | 52 | -68 | -14 |
| Precentral gyrus | 34 | -14 | 48 |
| vmPFC | 2 | 52 | -8 |
| Posterior Cingulate sulcus | 6 | -28 | 48 |
| Extra-striate cortex | 44 | -34 | 56 |
| Striate cortex | -6 | -80 | -16 |
| Dorsal parietal cortex | 16 | -76 | 56 |
| Left cerebellum | -20 | -66 | -48 |
| Right cerebellum | 14 | -48 | -54 |
| Right posterior cingulate cortex (confederate-based probability) | 12 | -20 | 50 |

## Study methodology, limitations and future directions

**Study design:** experiment (volatility of reward vs confederate (social) information manipulated independently and continuously across trials)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (20–62)

**Sample size:** N = 24 (14M/10F; mean age 29, SD 11.75 years, range 20–62; 4 left-handed). 1 excluded for head motion, leaving N = 23 for fMRI analyses.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived volatility tracked the experimentally scheduled volatility for each source; individual reliance on reward vs social information correlated with volatility-related BOLD in ACCs vs ACCg, and prediction-error regressors indexed BOLD signals.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge that the wide age range might influence results, and one of the key three-way interaction effects did not survive exclusion of subjects over 30
- authors note the confederate deception design may limit full ecological social interaction.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target+context |
| Neural | dissociated |

## Fields flagged low or medium confidence

- model_params: MEDIUM — ω_outcome and ω_confederate are described but mean fitted values not reported
- winning_model formula: MEDIUM — exact update equations referenced to Behrens et al. (2007) rather than reproduced in full; sigmoidal weighting equations described but with embedded equation objects that did not extract
- effect_size: MEDIUM — most key results reported as correlations (R) and F-statistics; no Cohen's d or standardized betas for behavioral effects

---

Study ID `ab722870328c9d745_s1` · [Open this study on the review website](../index.html#paper/behrens2008a)
