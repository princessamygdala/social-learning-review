# Barnby et al. (2020)

**Reduction in social learning and increased policy uncertainty about harmful intent is associated with pre-existing paranoid beliefs: Evidence from modelling a modified serial dictator game**

Barnby, J. M., Bell, V., Mehta, M. A., & Moutoussis, M. (2020). Reduction in social learning and increased policy uncertainty about harmful intent is associated with pre-existing paranoid beliefs: Evidence from modelling a modified serial dictator game. *PLoS Computational Biology*, *16*(10), e1008372. https://doi.org/10.1371/journal.pcbi.1008372

2020 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1008372](https://doi.org/10.1371/journal.pcbi.1008372) · [code/repository](https://osf.io/24urf/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** More paranoid participants held more uncertain beliefs about a partner's intentions at the outset and about how partners behave in general, and higher harmful intent attributions in turn went with updating less from what partners actually did, so paranoia here looks like an imprecise and therefore poorly correctable model of other people. Note that the strength of the initial harmful-intent belief was not itself tested against paranoia in this study, which examined only the uncertainty parameters and the learning rate; the later reversal version of the task did test it and found paranoia associated with a stronger harmful-intent prior as well as with the same partner-policy uncertainty (Barnby et al., 2022), and the strength and the uncertainty of that prior were positively related to each other.

**Research question (LLM generated):** Whether paranoid ideation is associated with the way people infer harmful intent from a partner's behavior in a repeated economic exchange.

**Study focus (LLM generated):** Paranoid belief attribution learning; harmful intent attribution learning; social threat inference under uncertainty

**Task description:** Participants played a modified serial Dictator game as receivers paired with three types of dictators (fair, partially fair, unfair) for 6 rounds each (18 trials total). After each round, participants rated the dictator's harmful intent and self-interest on 1-100 scales.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (dictator partner); partner's economic allocation decisions (take half or all) |
| Target (learns about) | Other (dictator partner); partner's harmful intent and self-interest (mental state attributions) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | pHI0, pSI0 (initial attribution modes), uHI0, uSI0 (initial attribution uncertainties), uP (partner policy uncertainty), η (cross-dictator learning rate) |
| θ, social parameter | eta |
| Y, fit to | choice behavior (trial-by-trial harmful intent and self-interest attribution ratings, ordinal 1-100 scale discretized into 9 bins) |

## Computational level

**Players:** Single agent (participant/receiver), multi-target (3 dictator partners: fair, partially fair, unfair; real humans matched ex-post)

**Agent constellation:** Dyadic-observation [medium confidence] (Participant (receiver) is paired sequentially with 3 different dictator types (fair, partially fair, unfair), 6 rounds each, in a blocked multi-partner design; dictators' decisions were pre-recorded real human choices matched ex-post rather than live, so this is not truly interactive, but the multi-partner-rounds structure is closest to the Group category rather than a single fixed Dyadic-observation partner.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Intention and goal inference; Fairness and inequity

**Agent goal:**

- Prediction: Anticipating whether the current dictator will take half or all of the money on the next trial, through the updated belief about that partner's policy.
- Inference: Inferring the degree to which the dictator is motivated by a desire to reduce the participant's bonus (harmful intent) versus a desire to earn more (self-interest), rated 1-100 after every trial and again per partner block.

**Partner type:** human (Three cartoon-avatar dictators presented as real partners; allocation policies were experimenter-set (fair, partially fair, unfair), with participants' own subsequent dictator choices collected for ex-post matching to real partners.)

**Setting:** online

**Stimuli:** Cartoon avatars with neutral expressions, monetary allocation outcomes (partner takes half or all of 10p endowment), two attribution rating scales (harmful intent, self-interest, 1-100)

### Main results and effect sizes

- Main Results:
- Pre-existing paranoia (GPTS) associated with greater partner policy uncertainty uP (beta = 0.09, 95% CI: 0.08, 0.10)
- Pre-existing paranoia associated with greater initial harmful intent uncertainty uHI0 (beta = 0.04, 95% CI: 0.02, 0.05)
- Pre-existing paranoia associated with greater initial self-interest uncertainty uSI0 (beta = 0.03, 95% CI: 0.01, 0.04)
- Paranoia was not associated with learning rate eta
- Higher harmful intent attributions associated with greater uHI0 (beta = 0.35, 95% CI: 0.31, 0.39), lower learning rates (beta = -0.20, 95% CI: -0.34, -0.07), and greater uP (beta = 0.12, 95% CI: 0.08, 0.16)
- Higher self-interest attributions associated with lower uSI0 (beta = -0.29, 95% CI: -0.31, -0.27) and lower uP (beta = -0.13, 95% CI: -0.16, -0.10)
- Network modeling: paranoia moderated pHI0-eta (more negative) and pHI0-uP (more positive) edges
- Simulated data closely correlated with real data (harmful intent rho = 0.83-0.9; self-interest rho = 0.64-0.7)

**Effect sizes:**

- uP ~ paranoia: beta = 0.09 (95% CI: 0.08, 0.10)
- uHI0 ~ paranoia: beta = 0.04 (95% CI: 0.02, 0.05)
- uSI0 ~ paranoia: beta = 0.03 (95% CI: 0.01, 0.04)
- Simulated HI ~ uHI0: beta = 0.35 (95% CI: 0.31, 0.39)
- Simulated HI ~ eta: beta = -0.20 (95% CI: -0.34, -0.07)
- Simulated HI ~ paranoia: beta = 0.09 (95% CI: 0.05, 0.13)
- Simulated SI ~ uSI0: beta = -0.29 (95% CI: -0.31, -0.27)
- Model fit ~ paranoia: beta = -0.005 (95% CI: -0.007, -0.003); ES = -0.06
- Correlation uHI0 and model-fit: k = -0.52

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (dictator partner) [social] |
| Source content | action/policy (dictator's monetary allocation decisions) [social] |
| Target type | other (dictator partner) [social] |
| Target content | state (mental state; harmful intent and self-interest attributions) [social] |

## Algorithmic level

**Winning model:** Bayesian belief updating model with discretized binomial belief distributions over harmful intent (HI) and self-interest (SI), with partner policy uncertainty. 6 parameters: pHI0, pSI0 (initial attribution modes), uHI0, uSI0 (initial attribution uncertainties), uP (partner policy uncertainty), eta (cross-dictator learning rate). Fitted via MAP estimation with grid-search + gradient ascent.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (social attribution inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- pHI0: initial mode of harmful intent prior distribution (central tendency of HI belief) [S]
- pSI0: initial mode of self-interest prior distribution (central tendency of SI belief) [S]
- uHI0: initial uncertainty (spread) of harmful intent prior distribution [S]
- uSI0: initial uncertainty (spread) of self-interest prior distribution [S]
- uP: partner policy uncertainty -- how informative partner's actions are about their true attributes [S]
- eta (η): learning rate -- how much posterior from previous dictator influences prior for next dictator [S]  Mean fitted values not reported as single means (density distributions shown in Fig 7 but no numeric means provided in text).

**Update rule (LLM generated):**

```text
p_t(HI, SI) = p(r; HI, SI) p_{t−1}(HI, SI) / Σ_{HI', SI'} p(r; HI', SI') p_{t−1}(HI', SI') [Eq. 4, Methods 'Computational modelling']; prior P_k ∝ Bin(k; p, n)^u ≔ NB(k; p, u, n) [Eq. 1]; policy map π_gen(r; HI, SI) = π_gen(r; HI) π_gen(r; SI), π_gen(r; HI) = NB(r; 1 − p_init − dp·HI, u_init − 2dp(HI+1), n_p), π_gen(r; SI) = NB(r; 1 − p_init − dp·SI, u_init − 2dp(SI+1), n_p), dp = (1 − 2p_init)/(n_p − 1), p_init = 0.05, u_init = 2.5, n_p = 9 [Eq. 2]; p(r; SI, HI; u_P) ∝ π_gen(r; SI, HI)^{1/u_P} + ξ [Eq. 3, ξ = 0.02/n^2]
```

**Social term (LLM generated):**

```text
Belief update over the dictator's attributed harmful intent and self-interest: p_t(HI, SI) = p(r; HI, SI) p_{t−1}(HI, SI) / Σ_{HI', SI'} p(r; HI', SI') p_{t−1}(HI', SI') [Eq. 4], with partner-policy uncertainty p(r; SI, HI; u_P) ∝ π_gen(r; SI, HI)^{1/u_P} + ξ [Eq. 3]; between-dictator transfer: 'add a small admixture of the posterior beliefs about the last Dictator to the priors they used for this last dictator, weighing this posterior by an individually fitted learning rate η' (words only, no equation)
```

**Social parameter(s):** All parameters are social: pHI0 and uHI0 govern harmful intent attribution; pSI0 and uSI0 govern self-interest attribution; uP captures uncertainty about how partner attributes map to partner behavior; eta captures cross-partner social learning rate.

**Social parameter, fitted value:** eta

### Model comparison

- [{"name": "Bayesian belief updating (6 params)", "family": "Bayesian belief updating", "n_params": 6, "metric": "log-likelihood / MAP"}]
- Note: Only one computational model was tested. The paper also used information-theoretic model comparison (AICc) for the statistical regression models (not the computational model itself), and network modeling (EBIC for GGM selection).

**Comparison metric:** Log-likelihood (for model fit evaluation); AICc (for statistical regression model comparison with model averaging); EBIC (for network model selection). Note: no formal comparison between alternative computational models was conducted -- only one Bayesian model was tested.

**Fitting method:** individual-level-fit (MAP estimation per participant, grid-search + gradient ascent)

**Fitted data:** choice behavior (trial-by-trial harmful intent and self-interest attribution ratings, ordinal 1-100 scale discretized into 9 bins)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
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

**Study design:** experiment (dictator behavior/fairness (fair, partially fair, unfair) across partners in a modified serial dictator game)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 1754 (from two online studies combined; original recruitment N = 1998, reduced due to dropout/failed control questions); general population sample from Prolific Academic (UK, fluent English, no current/history of mental illness)

**Publication type:** peer-reviewed journal

**Preregistered:** Partial -- original behavioral studies were preregistered (aspredicted.org), but the computational analysis was explicitly noted as not preregistered.

**Role of modeling:** mediator / correlate (Bayesian model parameters were correlated with a measured (not manipulated) trait, pre-existing paranoia (GPTS): higher paranoia was associated with greater partner-policy uncertainty (uP) and baseline attribution uncertainty (uHI0, uSI0), and paranoia moderated the relationship between learning rate and harmful-intent attributions.)

**Code / repository:** [https://osf.io/24urf/](https://osf.io/24urf/)

**Limitations (from the paper):**

- Cannot capture all social nuance present in real-world interaction
- other social factors may influence learning rates and uncertainty over inferred social intentions (e.g., eye contact, multiple social actors)
- unable to separately fit participants' own noisy reporting (emission noise) vs. noisy aspects of their generative model of others (dictator policy uncertainty) due to limited data per dictator
- computational analysis was not preregistered

**Future directions (from the paper):**

- There may be a host of other social factors that may influence learning rates and uncertainty over inferred social intentions in paranoia such as eye contact and multiple social actors, and we feel this is an important topic for future research.
- Future work may consider validating both inferential and response models using a greater amount of data per participant and specially designed conditions.
- The parameters identified in our study may be useful probes to modulate in future experiments
- we hypothesise that interventions to induce heightened dopamine transmission at D2 receptors will result in heightened probabilities of harmful intent attributions and greater uncertainty of partner policy.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM -- beta coefficients reported but many are standardized z-scaled; no Cohen's d or R-squared for key computational model effects
- model_params mean fitted values: LOW -- density distributions shown in Fig 7 but no numeric mean/median parameter values reported in text
- winning_model formula: HIGH -- full equations provided (Eqs 1-4)
- preregistered: MEDIUM -- behavioral study preregistered but computational modeling was not

---

Study ID `a2b27883579d6f342_s1` · [Open this study on the review website](../index.html#paper/barnby2020a)
