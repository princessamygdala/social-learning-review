# Yoon et al. (2018)

**Development of MPFC function mediates shifts in self-protective behavior provoked by social feedback**

Yoon, L., Somerville, L. H., & Kim, H. (2018). Development of MPFC function mediates shifts in self-protective behavior provoked by social feedback. *Nature Communications*, *9*, 3086. https://doi.org/10.1038/s41467-018-05553-2

2018 · peer-reviewed journal · [DOI: 10.1038/s41467-018-05553-2](https://doi.org/10.1038/s41467-018-05553-2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Younger participants responded to whatever feedback they had just received, while older ones responded to the history of feedback accumulated so far, a shift matched by slower updating and mediated by medial prefrontal responses. What develops here is the timescale over which social feedback is integrated rather than whether it is used at all.

**Research question (LLM generated):** How the use of social evaluative feedback to justify derogating others changes between late childhood and adulthood.

**Study focus (LLM generated):** Self-protective behavior learning; developmental shift in social feedback integration for self-protection

**Task description:** In a reciprocal artwork evaluation task, participants (ages 10-25) viewed feedback from 75 partners on their own artwork, then evaluated each partner's artwork. Feedback was pre-determined (25 positive, 25 negative, 25 neutral) and participants made binary creativity judgments.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partners); social-evaluative feedback (positive/negative/neutral) on one's own artwork |
| Target (learns about) | Self; value of self-protection (self-protective motivation to derogate partners) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate) |
| θ, social parameter | alpha |
| Y, fit to | Choice behavior (binary partner-evaluation decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (75 fictitious partners)

**Agent constellation:** Dyadic-interactive (Reciprocal artwork evaluation task with 75 distinct fictitious partners (one per trial across 75 trials); participant both receives feedback from and evaluates each partner. Multi-partner exposure with no explicit network structure among the 75 partners.)

**Topic (LLM generated):** Self in the social world; Social exchange; Social approval and self-esteem; Punishment and sanctioning [medium confidence]

**Agent goal:**

- Evaluation: Computing the value of self-protective behavior (VSP) by integrating current and accumulated social feedback about one's own creativity, updated by the discrepancy between current feedback and previously estimated VSP.
- Action / policy: Deciding, trial by trial, whether to judge the current partner's artwork as creative or not, i.e. whether to derogate the evaluator when self-protection is valuable.

**Partner type:** artificial (Seventy-five 'supposed partners' presented by name with artworks; feedback was pre-determined (25 positive, 25 negative, 25 neutral) rather than produced by real evaluators.)

**Setting:** lab

**Stimuli:** Creative artworks (photographs), partner names (gender-neutral), light bulb icons (lit = creative, unlit = not creative) for feedback

### Main results and effect sizes

- Age-related decrease in current feedback (cFB) influence on partner evaluation (F(1,56) = 5.420; no ES reported beyond F)
- Age-related increase in accumulated feedback (accFB) influence (F(1,56) = 8.434)
- Age x feedback type interaction (ANCOVA F(1,56) = 19.234)
- Age-related decrease in RL learning rate (Bootstrap regression B = -0.029, 95% CI [-0.05 to -0.006])
- Learning rate positively correlated with cFB influence (Spearman r_s(53) = 0.383)
- Learning rate negatively correlated with accFB influence (Spearman r_s(53) = -0.44)
- VMPFC mediation of age-related decrease in cFB influence (indirect effect B = -0.02, 95% CI [-0.0382 to -0.0036])
- VMPFC mediation of age-related increase in accFB influence (indirect effect B = 0.02, 95% CI [0.0064 to 0.0405])
- RMPFC mediation of age-related increase in accFB influence (indirect effect B = 0.02, 95% CI [0.0035 to 0.0442])
- R-VMPFC mediation of age-related decrease in learning rate (indirect effect B = -0.02, 95% CI [-0.03 to -0.006])
- PPC mediation of age-related decrease in learning rate (indirect effect B = -0.01, 95% CI [-0.0244 to -0.0031])
- Replication in independent adult sample: accFB influence (t(27) = 2.874); learning rate median = 0.1372

**Effect sizes:**

- MEDIUM — no standardized effect sizes (d, eta-squared) for main behavioral effects; only regression B, F-statistics, and Spearman correlations reported

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (75 partners/evaluators) [social] |
| Source content | outcome (positive/negative/neutral creativity evaluation feedback on participant's artwork) [social] |
| Target type | self (own social standing / self-protective value) [social] |
| Target content | state (mental state; value of self-protection / self-worth) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 free parameter: alpha learning rate); VSP_t = VSP_{t-1} + alpha * [FB_t - VSP_{t-1}]

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- MEDIUM — mean learning rate across developmental sample not reported; only adult replication median (0.1372) given

**Update rule (LLM generated):**

$$
VSP_t = VSP_{t-1} + \alpha  \times  [FB_t - VSP_{t-1}]
$$

**Social term (LLM generated):**

```text
FB_t in Eq. (2) is the partner's social feedback, reverse-coded (FB = 1: negative FB, FB = 0: no FB, FB = −1: positive FB), 'assuming that a negative feedback increases the VSP' (Methods, p. 9); no separate social parameter
```

**Social parameter(s):** alpha (learning rate) — determines depth of social feedback integration for self-protection; lower alpha = more weight on accumulated social feedback history, higher alpha = more weight on immediate social feedback.

**Social parameter, fitted value:** alpha

### Model comparison

- Only one computational model tested:
- [{"name": "RL (Rescorla-Wagner) for VSP updating", "family": "Rescorla-Wagner", "n_params": 1, "metric": "maximum log-likelihood"}]
- Note: A logistic regression model (Eq. 1) was also used as a descriptive behavioral model but was not compared against the RL model — they served different analytic purposes.

**Comparison metric:** Maximum log-likelihood (used for parameter estimation only; no model comparison between competing models)

**Fitting method:** Individual-level fit; grid search over alpha (0 to 1, step 0.0001) maximizing log-likelihood of logistic regression predicting partner-evaluation decisions.

**Fitted data:** Choice behavior (binary partner-evaluation decisions)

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

**fMRI model type:** Model-based fMRI (parametric regressors)

**Analysis type:** Both (ROI with SVC FWE correction as primary; exploratory whole-brain FWE as secondary)

**Contrasts:**

- GLM1: cFB parametric modulation at feedback receipt event, correlated with individual cFB influence → VMPFC (SVC FWE p < 0.05)
- GLM1: accFB parametric modulation at partner-evaluation event, correlated with individual accFB influence → VMPFC (SVC FWE p < 0.05) and RMPFC (SVC FWE and whole-brain FWE p < 0.05)
- GLM2: PE parametric modulation at feedback receipt event, negatively correlated with learning rate → R-VMPFC (SVC FWE and whole-brain FWE p < 0.05) and PPC (whole-brain FWE p < 0.05)

**Key regions:** vmPFC, mPFC, ACC, parietal

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| VMPFC (cFB, feedback receipt) | 10 | 24 | -18 |
| VMPFC (accFB, partner evaluation) | -6 | 36 | -14 |
| RMPFC (accFB, partner evaluation, SVC) | -4 | 62 | 16 |
| RMPFC (accFB, partner evaluation, whole-brain) | -4 | 62 | 16 |
| R-VMPFC (PE, SVC) | -6 | 62 | 10 |
| VMPFC (PE, SVC) | 10 | 50 | -18 |
| R-VMPFC (PE, whole-brain) | -6 | 62 | 10 |
| PPC (PE, whole-brain) | 6 | -54 | 26 |

## Study methodology, limitations and future directions

**Study design:** mixed (Preprogrammed social feedback valence (positive/negative/neutral) on own artwork in reciprocal evaluation task; cross-sectional developmental sample age 10-25 during fMRI)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (10–25)

**Sample size:** N = 60 total recruited; N = 58 behavioral (2 excluded for uniform button press); N = 57 fMRI (1 additional excluded for head motion); ages 10-25 (mean = 16.4; 29 males, 29 females). Independent replication: N = 28 adults (mean age = 23.1, range 20-27). 3 additional participants excluded from RL analysis for violating model assumption.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (HIGH confidence — no mention of preregistration)

**Role of modeling:** mediator / correlate (Learning rate decreased with age (higher alpha = weighting current feedback, lower alpha = integrating accumulated feedback); R-VMPFC/PPC prediction-error signals negatively tracking learning rate mediated the age-related shift toward accumulated-feedback-based self-protection.)

**Code / repository:** not reported

**Limitations (from the paper):**

- A future study including nonsocial-evaluative feedback (e.g., from a computer rather than a human) would further elucidate whether the RMPFC is uniquely involved in self-protective behavior due to social feedback
- given the cross-sectional nature of the present study, a future longitudinal study accompanied by additional collection of hormonal levels, structural brain maturation, and environmental factors would be needed to have a more complete view of intra-individual developmental changes in self-protective behavior.

**Future directions (from the paper):**

- A future study including nonsocial-evaluative feedback (e.g., from a computer rather than a human) would further elucidate whether the RMPFC is uniquely involved in self-protective behavior due to social feedback.
- Given the cross-sectional nature of the present study, a future longitudinal study accompanied by additional collection of hormonal levels, structural brain maturation, and environmental factors would be needed to have a more complete view of intra-individual developmental changes in self-protective behavior.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

---

Study ID `aa29ab1115d964d7c_s1` · [Open this study on the review website](../index.html#paper/yoon2018a)
