# Schultner et al. (2025), Study 1 of 6

**Feature-based reward learning shapes human social learning strategies**

Schultner, D., Molleman, L., & Lindström, B. (2025). Feature-based reward learning shapes human social learning strategies. *Nature Human Behaviour*, *9*, 2183–2198. https://doi.org/10.1038/s41562-025-02269-4

2025 · peer-reviewed journal · [DOI: 10.1038/s41562-025-02269-4](https://doi.org/10.1038/s41562-025-02269-4) · [code/repository](https://osf.io/jry9x/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](schultner2025b.md) · [Study 3](schultner2025c.md) · [Study 4](schultner2025d.md) · [Study 5](schultner2025e.md) · [Study 6](schultner2025f.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Whether people followed the majority when facing entirely new options depended on whether following the majority had paid off during training, with those who had learned it was misleading avoiding it. Copying the majority behaves like a learned weight on a predictive cue rather than a built-in social strategy.

**Research question (LLM generated):** Whether the tendency to copy the majority is itself acquired from whether majority information has previously predicted reward.

**Study focus (LLM generated):** Feature-based reward learning of a majority-copying (choice-frequency) social learning strategy

**Task description:** Participants completed 50 learning trials choosing between two color-cued options with fixed reward probabilities (P(reward|X)=0.8, P(reward|Y)=0.2) while a social feature - the choices of 100 ostensible previous demonstrators - was displayed alongside the options, either aligned with reward (congruent) or misaligned (incongruent). A 10-trial test phase then presented two novel options of equal reward probability (P=0.5) with the same social feature distribution, measuring transfer of the learned social feature weight.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own binary reward outcomes experienced after choosing among options presented with social features (others' choices or payoffs) |
| Target (learns about) | Others (group of demonstrators); the predictive value of social features (others' choices, payoffs) for own rewards — i.e., learning which social features reliably predict reward |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (softmax temperature), P (prior weight on the social feature) |
| θ, social parameter | P |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (100 computer-simulated demonstrators)

**Agent constellation:** Group (Participants observed aggregate crowd-level social features (majority choice frequencies or average payoffs of ~100 ostensible prior participants/demonstrators) alongside bandit options, i.e. crowd feedback rather than a single partner, a network structure, or a sequential cascade.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Copy strategies; Individual versus social learning trade-off; Conformity and majority influence

**Agent goal:**

- Prediction: Predicting which of two color-cued options will deliver reward, and whether the displayed social feature (the proportion of 100 demonstrators choosing each option) predicts one's own reward.
- Evaluation: Assigning a learned weight (value) to the social feature 'others' choices' and to the non-social color feature on the basis of experienced binary rewards (SFL model weight w_others).
- Action / policy: Choosing which option to select on each learning and test trial, i.e. whether to follow or avoid the majority-chosen option when facing two novel equal-value options.

**Partner type:** artificial (The 100 'demonstrators' whose choices were displayed were described as past participants but were in fact computer controlled and programmed to select each option with fixed probabilities; participants were debriefed about this at the end.)

**Setting:** online

**Stimuli:** Colored squares (non-social features), bar charts showing others' choices or others' payoffs (social features), binary reward feedback

### Main results and effect sizes

- Participants (n = 285) learned to select the optimal option in both conditions during the learning phase (last 10 trials, test against 0.5: congruent beta = 3.94, s.e. = 0.27, z = 14.71; incongruent beta = 3.23, s.e. = 0.20, z = 15.76)
- On the first trial of the test phase, with novel options, social learning differed sharply by condition (between-condition difference in copying the majority-aligned option: beta = -3.33, s.e. = 0.37, z = -8.89, 95% CI [-3.92, -2.61])
- Congruent participants copied the majority (beta = 2.45, s.e. = 0.33, z = 7.42) while incongruent participants copied the minority (beta = -0.87, s.e. = 0.178, z = -4.86)
- 92% of congruent participants followed the majority on the first test trial, against 30% of incongruent participants

**Effect sizes:**

- last 10 trials, test against 0.5: congruent beta = 3.94, s.e. = 0.27, z = 14.71; incongruent beta = 3.23, s.e. = 0.20, z = 15.76; between-condition difference in copying the majority-aligned option: beta = -3.33, s.e. = 0.37, z = -8.89, 95% CI [-3.92, -2.61]; beta = 2.45, s.e. = 0.33, z = 7.42; beta = -0.87, s.e. = 0.178, z = -4.86

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary reward feedback) [non-social] |
| Target type | other (group of demonstrators) [social] |
| Target content | action/policy (others' choices) and outcome (others' payoffs) as predictive features [social] |

## Algorithmic level

**Winning model:** SFL + prior: Q-learning with linear function approximation, Q(s, a) = w'x(a), w_{t+1} = w_t + alpha(R_t - Q(s, a))x(a_t), softmax with beta, plus a free initial social-feature weight P; 3 free parameters (alpha, beta, P). Highest protected exceedance probability vs fixed-heuristics (decision-biasing) and value-shaping models (Supplementary Fig. S5).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning (feature-based reinforcement learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) [0 ≤ α ≤ 1]: governs weight update magnitude
- β (softmax temperature) [β > 0]: governs exploration vs. exploitation
- P (prior weight) [S]: initial value of social feature weight w_others; captures pre-experimental bias toward social information
- w_others [S] (learned, not free): weight of social feature (others' choices), learned through experience
- w_payoff [S] (learned, not free): weight of social feature (others' payoffs), learned through experience
- w_colour (learned, not free): weight of non-social feature  Fitted parameter values (from Supplementary Table S1, Experiment 1 median): Not directly available in extracted text; paper states parameters were estimated via MLE individually per participant and median values from Exp 1 used for out-of-sample predictions. Simulation parameters for ABM: α = 0.2, β = 0.1. A priori simulation ranges: α = U(0.001, 0.4), β = U(0.0001, 0.2), P = U(0, 0.2).

**Update rule (LLM generated):**

```text
w_{t+1} = w_t + α(R_t − Q(s, a)) x(a_t) [Eq. 3, Methods 'SFL model'; w, x are vectors; R = reward, α = learning rate, x(a_t) = features of the chosen action]; Q(a = hunt rabbit) = s_rabbit w_rabbit + s_others w_others [Eq. 1, Results, 'where s indicates the feature values (for example, s = 0.8 if 80% of others in the social environment hunt rabbit) and w indicates the weights']; P(s, a_i) = e^{Q(s, a_i)/β} / Σ_{j=1}^{k} e^{Q(s, a_j)/β} [Eq. 2]
```

**Social term (LLM generated):**

```text
s_others w_others in Q(a) = s_rabbit w_rabbit + s_others w_others [Eq. 1]: the social feature (proportion of others choosing the action) enters value through a learned weight w_others, updated by the same rule as non-social weights (Eq. 3); SFL + prior: 'the initial value of the social feature weight was estimated as a free parameter, P' [Methods]
```

**Social parameter(s):** P (prior weight) [S] — initial value of social feature weight, capturing pre-experimental bias toward social information; w_others [S] — learned weight of others' choices feature; w_payoff [S] — learned weight of others' payoffs feature. These social parameters are not structurally distinct from non-social weights; they emerge from the same learning mechanism applied to social features.

**Social parameter, fitted value:** P

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SFL | Rescorla-Wagner with linear function approximation | 2 | AIC / protected exceedance probability |
| SFL + prior | Rescorla-Wagner with linear function approximation | 3 | AIC / protected exceedance probability |
| SFL (separate α) | Rescorla-Wagner with linear function approximation | 3 | AIC / protected exceedance probability |
| Fixed Heuristics (decision biasing) | Q-learning + fixed social weight | 4 | AIC / protected exceedance probability |
| Value Shaping | Q-learning + social pseudo-reward | 3 | AIC / protected exceedance probability |
| Value Shaping + prior | Q-learning + social pseudo-reward | 4 | AIC / protected exceedance probability |

**Comparison metric:** AIC (individual-level), with Bayesian random-effects model comparison (protected exceedance probability). Out-of-sample prediction using generalization criterion method (log-likelihood from Exp 1 parameters applied to Exps 2–6).

**Fitting method:** individual-level-fit (maximum likelihood estimation with 20 random starting points per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (congruent vs incongruent conditions (whether a social feature, e.g. others' choices or payoffs, was reward-predictive) across six between-subject experiments)

**Field of study:** Anthropology / Cultural evolution

**Method:** behavioral / online

**Population:** healthy adults (M=33.8 (SD=11.96))

**Sample size:** n = 285 (Prolific; female = 135, male = 130, other = 5; M_age = 28, SD = 9.4). Pre-registered (aspredicted H9P_YLD); no participants excluded.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Experiments 1–4 and 6 pre-registered at AsPredicted; Experiment 5 not pre-registered)

**Role of modeling:** characterization (The Social Feature Learning (feature-based RL) model was contrasted against fixed-heuristics and value-shaping accounts and best explained behavior; the learned social-feature weight w_others reflected the congruent/incongruent manipulation (positive->copy majority, negative->copy minority) and predicted individual susceptibility to social influence, but the model's main role was to characterize/unify social learning strategies.)

**Code / repository:** [https://osf.io/jry9x/](https://osf.io/jry9x/)

**Limitations (from the paper):**

- The SFL model focuses on observable social cues and does not address inferential forms of social learning important for teaching
- simple linear feature representations were used rather than multidimensional or abstract features
- experiments used simplified computerized tasks rather than naturalistic data
- agent-based simulations did not cover the entire mosaic of social learning strategies
- the model does not address scenarios with delayed rewards (though could be extended with temporal-difference learning)
- confirmatory developmental evidence would require intensive longitudinal studies of children's everyday social-reward environments

**Future directions (from the paper):**

- Although this allowed us to design highly controlled settings, future research should further test the SFL model using non-experimental naturalistic data.
- The model does not directly address inferential forms of social learning, which are important for teaching
- augmenting the SFL model with approaches such as inverse reinforcement learning could help address this limitation.
- It is possible to enhance the SFL model by incorporating more sophisticated feature representations (for example, with deep neural networks) and asymmetric weight updating.
- Future research could extend the SFL model to investigate how other important strategies, including preferences for familiar, prestigious or dominant others, can emerge through learning.
- One interesting direction would be to explore the implications of individuals being able to explicitly represent feature weights and communicate them to others, allowing for the 'social learning of social learning'.
- The SFL model can naturally be extended to scenarios with delayed rewards: employing a temporal-difference updating rule would allow social feature learning even when rewards are delayed by sequences of actions or by the passing of time.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params fitted values: MEDIUM — exact fitted parameter values per experiment referenced as being in Supplementary Table S1 but specific numbers not fully extractable from the .txt conversion of the supplement (table rendered as image). The simulation parameters (α = 0.2, β = 0.1) and a priori ranges are reported.
- effect_size format: MEDIUM — paper reports unstandardized logistic regression coefficients (β) and Wilcoxon W statistics rather than Cohen's d or r; these are the primary effect sizes reported.

---

Study ID `a2f1bdf3bb71d19ad_s1` · [Open this study on the review website](../index.html#paper/schultner2025a)
