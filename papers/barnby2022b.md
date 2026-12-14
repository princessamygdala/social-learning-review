# Barnby et al. (2022), Study 2 of 2

**The computational relationship between reinforcement learning, social inference, and paranoia**

Barnby, J. M., Mehta, M. A., & Moutoussis, M. (2022). The computational relationship between reinforcement learning, social inference, and paranoia. *PLoS Computational Biology*, *18*(7), e1010326. https://doi.org/10.1371/journal.pcbi.1010326

2022 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1010326](https://doi.org/10.1371/journal.pcbi.1010326)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](barnby2022a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Paranoia was also associated with noisier, less consistent choice after nonsocial reversals, and that choice stochasticity related to the strength of harmful-intent priors in the social task. Part of what looks distinctively social may rest on a domain-general difference in how reliably decisions follow from learned value.

**Research question (LLM generated):** Whether the same individuals show altered learning in a nonsocial reversal task, and whether those parameters connect to their social attributions.

**Study focus (LLM generated):** Non-social probabilistic reversal learning and its parameter-level relationship to paranoia and to social attribution

**Task description:** Participants chose among three symbols over 60 trials, each yielding +10 or -5 points with high (80%), even (50%) or low (20%) probability of reward, having been told contingencies could change at any time. After trial 30 the contingencies rotated (low becomes high, high becomes even, even becomes low), and participants explicitly reported which symbol they believed was best at the midpoint and at the end.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Non-social task: world; reward outcome on chosen card. Social task: other (partner); partner's sharing/allocation decisions. |
| Target (learns about) | Non-social task: world; card reward contingencies. Social task: other (partner); partner's harmful intent and self-interest attributions (mental states/traits). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | τ, λ, S, φ, ηpr |
| θ, social parameter | pHI₀ |
| Y, fit to | choice behavior (non-social task); self-report ratings (harmful intent and self-interest attribution ratings on 0–100 scales; social task) |

## Computational level

**Players:** Single agent (participant), single target (computer-programmed partner in Dictator Game; no social agent in reversal learning task). N=693.

**Agent constellation:** Individual

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of three symbols currently has the highest probability (80% vs 50% vs 20%) of yielding +10 points, including after the contingencies rotate at trial 30.
- Action / policy: Selecting which symbol to choose on each of 60 trials to maximize points, and deciding whether to switch after wins and losses.

**Partner type:** none (No social counterpart: participants chose among three abstract symbols with programmed reward probabilities.)

**Setting:** online

**Stimuli:** Abstract card symbols with probabilistic reward/loss outcomes (+10 or -5 points); avatars representing Dictator partner, monetary allocation decisions (split vs. keep 10 points), 0–100 rating scales for harmful intent and self-interest attributions.

### Main results and effect sizes

- The non-social probabilistic reversal learning task (N = 692, the same participants) presented three symbols over 60 trials returning +10 or -5 points with 80%, 50% and 20% probabilities that fully rotated after trial 30, with no social agent involved
- Using a larger sample than previous work and adjusting for fluid intelligence, the authors found no increase in win-switch or lose-stay rates across all trials in more paranoid participants; increased win-switching and suboptimal choices appeared only after the reversal, which they read as directed exploration when the environment changes rather than globally noisier behavior
- Model comparison across Q-learning variants selected a modified Pearce-Hall model including a reset-at-reversal parameter, with good parameter recovery and simulated data closely matching the observed data
- Before adjustment, paranoia was associated with a reduced learning rate (b = -0.09, 95% CI [-0.16, -0.01]) and increased decision temperature (b = 0.17, [0.09, 0.24]); after controlling for cognitive ability, age and sex only decision temperature survived (b = 0.13, [0.05, 0.20]), and it persisted when the model fit itself was included as a regressor (b = 0.11, [0.04, 0.19])
- Paranoia was not associated with larger average absolute prediction errors (b = 0.10, [-0.002, 0.19]) but did interact with the reversal, with smaller absolute prediction errors after it in the more paranoid (b = -0.25, [-0.37, -0.12])
- Linking the two tasks, non-social decision temperature was associated with the social task's strength of priors over harmful intent (b = 0.17, [0.09, 0.24], surviving controls at b = 0.10, [0.02, 0.18]) and with harmful-intent attributions (rho = 0.12 unadjusted) but not with self-interest parameters, and permutation tests confirmed only the harmful-intent prior, policy uncertainty and paranoia itself correlated with decision temperature beyond chance
- The authors caution that the two tasks require different models and content, so behavior cannot be compared directly across them, and note that raised non-social decision temperature in paranoia may itself reflect second-order social uncertainty about the experimenters rather than a genuinely non-social process

**Effect sizes:**

- b = -0.09, 95% CI [-0.16, -0.01]; b = 0.17, [0.09, 0.24]; b = 0.13, [0.05, 0.20]; b = 0.11, [0.04, 0.19]; b = 0.10, [-0.002, 0.19]; b = -0.25, [-0.37, -0.12]; b = 0.17, [0.09, 0.24], surviving controls at b = 0.10, [0.02, 0.18]; rho = 0.12 unadjusted

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (partner/dictator) [social] |
| Source content | action/policy (sharing decisions) [social] |
| Target type | other (partner/dictator) [social] |
| Target content | state (mental state; harmful intent and self-interest attributions) [social] |

## Algorithmic level

**Winning model:** Modified Pearce-Hall model with a 'reset-at-reversal' parameter (parameters: decision temperature tau, learning rate lambda, salience S, memory decay phi, reset-at-reversal eta_pr), softmax choice rule; selected from 8 Q-learning/associative variants by AICc, with full parameter recovery and simulated data closely matching observed data.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** - Non-social: Prediction error learning (reinforcement learning)
- Social: Belief updating (Bayesian social inference)

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Non-social winning model:
- τ (decision temperature; inverse temperature in Softmax) — higher = noisier choices
- λ (learning rate) — single learning rate across task
- S (salience; Pearce-Hall weighting of absolute prediction error)
- φ (memory decay; decay of unchosen option values toward mean)
- ηpr (reset-at-reversal; degree Q-values reset toward mean at reversal point)
- Social winning model:
- pHI₀ [S] (strength of prior over harmful intent)
- uHI₀ [S] (uncertainty of prior over harmful intent)
- pSI₀ [S] (strength of prior over self-interest)
- uSI₀ [S] (uncertainty of prior over self-interest)
- uπ [S] (uncertainty over partner's policy; how consistently partner actions map to true intentions)
- w₀ [S] (policy-map intercept)
- wHI [S] (sensitivity to update harmful intent attributions from partner behavior)
- wSI [S] (sensitivity to update self-interest attributions from partner behavior)
- ηdg [S] (reset-at-reversal; degree beliefs reset toward prior after contingency change)

**Update rule (LLM generated):**

$$
Q^t_\hat{c} = Q^{t-1}_\hat{c} + \lambda  \cdot  (r_t - Q^{t-1}_\hat{c})
$$

**Social parameter(s):** - pHI₀: Strength of prior belief about partner's harmful intent — higher values mean stronger initial expectations of harm - uπ: Uncertainty over partner's behavioral policy — captures how consistently partner's actions reflect their true intentions - wSI: Sensitivity to explain behavioral changes through self-interest attributions — higher values mean more likely to attribute partner behavior change to self-interest rather than harmful intent - wHI: Sensitivity to update harmful intent attributions following partner's behavioral changes

**Social parameter, fitted value:** pHI₀

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning (core 3-param) | Q-learning | 3 | BIC/AIC |
| Q-learning + Pearce-Hall salience | Q-learning + Pearce-Hall | 3 | BIC/AIC |
| Q-learning + memory decay | Q-learning | 4 | BIC/AIC |
| Q-learning + lapse rate | Q-learning | 4 | BIC/AIC |
| Modified Pearce-Hall + reset-at-reversal (WINNING) | Q-learning + Pearce-Hall | 5 | BIC/AIC |
| Q-learning + dual learning rate | Q-learning | 4 | BIC/AIC |
| Win-Stay Lose-Switch | WSLS | 2 | BIC/AIC |
| Pure Pearce-Hall | Pearce-Hall | 3 | BIC/AIC |
| No-η Bayes-Belief | Bayesian belief updating | 7 | BIC/AIC/CBM exceedance probability |
| 1-η Bayes-Belief (WINNING) | Bayesian belief updating | 9 | BIC/AIC/CBM exceedance probability |
| 2-η Bayes-Belief | Bayesian belief updating | 10 | BIC/AIC/CBM exceedance probability |
| Associative social models (multiple variants) | Rescorla-Wagner / associative | varies | BIC/AIC |

**Comparison metric:** BIC, AIC (non-social task: MAP estimation with model comparison); Concurrent Bayesian Modeling (CBM; Piray et al., 2019) with exceedance probabilities and protected exceedance probabilities (social task). AICc with multi-model averaging for regression analyses.

**Fitting method:** individual-level-fit (MAP estimation with weak regularizing priors; simulated annealing followed by gradient descent for non-social; CBM hierarchical Bayesian for social)

**Fitted data:** choice behavior (non-social task); self-report ratings (harmful intent and self-interest attribution ratings on 0–100 scales; social task)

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

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults (18–65)

**Sample size:** N=692 analyzed (same Prolific sample as _s1; 66% female, ages 18-65). SHARES PARTICIPANTS with the social Dictator-game row (_s1); do not add the two Ns together.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/57p5e.pdf for non-social task; https://aspredicted.org/ds9bf.pdf for social task; deviations noted)

**Code / repository:** not reported

**Limitations (from the paper):**

- While the similarity of constructs across different, ecologically valid tasks is a strength of our study, it also means we cannot directly compare behaviour in one task to another as they require different models/task content"
- "we use a non-clinical population, and it is unclear whether the parameter estimates derived from our models in those with higher pre-existing paranoia would exist in clinical populations"
- "we did not use varying volatility in our non-social task, keeping the same probabilistic environment with a single reversal. It may be that our single reversal meant participants had less time to build up expectations of contingency changes, despite not being told when the reversal might occur

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM — exact parameter counts for some social associative model variants not fully enumerated in main text (details in S1 Text supplement which was not separately accessible as a standalone file)
- model_params fitted values: MEDIUM — mean fitted parameter values not reported as a table for individual parameters; only regression estimates of associations with paranoia are provided. Some simulation parameter values reported in S11 Fig caption (e.g., for low paranoia: w₀ = -0.935, wHI = 0.102, wSI = 0.129; for high paranoia: w₀ = -1.174, wHI = 0.121, wSI = 0.158)

## Task figure

![Task figure](../task_figures/afd606b4dc8edcad1.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afd606b4dc8edcad1_s2` · [Open this study on the review website](../index.html#paper/barnby2022b)
