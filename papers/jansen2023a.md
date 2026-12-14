# Jansen et al. (2023)

**l-DOPA and oxytocin influence the neurocomputational mechanisms of self-benefitting and prosocial reinforcement learning**

Jansen, M., Lockwood, P. L., Cutler, J., & de Bruijn, E. R. A. (2023). l-DOPA and oxytocin influence the neurocomputational mechanisms of self-benefitting and prosocial reinforcement learning. *NeuroImage*, *270*, 119983. https://doi.org/10.1016/j.neuroimage.2023.119983

2023 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2023.119983](https://doi.org/10.1016/j.neuroimage.2023.119983)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI / pharmacological · neural, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Neither drug changed how quickly participants learned for themselves or for another, although learning was somewhat faster on another's behalf throughout. Both drugs dampened striatal reward error signaling and oxytocin separated self-directed from prosocial error signals in cingulate, insular and temporal cortex in proportion to prosocial learning, so the pharmacological effects were visible in the neural implementation without a corresponding behavioral change.

**Research question (LLM generated):** Whether dopamine and oxytocin alter the mechanisms of learning that benefits oneself versus another person.

**Study focus (LLM generated):** Prosocial learning; pharmacological modulation of self-benefitting versus prosocial reinforcement learning by dopamine (l-DOPA) and oxytocin

**Task description:** In a probabilistic reinforcement learning task, participants chose between two abstract symbols (75% vs 25% reward probability) to earn points converted to money for themselves (self), an anonymous other participant (prosocial), or no one (control), across three pharmacological sessions (l-DOPA, oxytocin, placebo) in a double-blind crossover design. Participants performed 3 blocks of 16 trials per recipient condition (144 trials per session) while undergoing fMRI.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes (100 vs 0 points) on chosen abstract symbol |
| Target (learns about) | Stimulus-reward probability associations; outcomes benefit self, other (anonymous participant), or no one |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self, α_other, α_no_one, β |
| θ, social parameter | alpha_other |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single anonymous other (recipient in prosocial condition); N=30 healthy males

**Agent constellation:** Individual (Recipient manipulation (self/anonymous other/no one) only changes who benefits from the reward; the 'other' is an anonymous, non-interacting, non-present recipient, not a live partner or target in the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting which of two abstract symbols carries the 75% reward probability in each recipient block, with signed prediction errors and separate learning rates per recipient.
- Evaluation: Weighting rewards that benefit another person against rewards that benefit oneself or no one, captured by the winning model's recipient-specific learning rates and by recipient-dependent prediction error signaling.
- Action / policy: Choosing between the two symbols on each trial to maximize points for the current recipient.

**Partner type:** human (An anonymous other participant who received the points earned in the prosocial blocks; the other person was never present, observed or interacted with during the task.)

**Setting:** lab

**Stimuli:** Abstract symbols (pairs), binary feedback (100 vs 0 points), text indicating recipient ("you / other / no one")

**Keywords:** Reinforcement learning, Prediction error, Dopamine, Oxytocin, Prosocial behavior

### Main results and effect sizes

- Main Results:
- Behavior best explained by 3alpha-1beta model (exceedance probability = 0.62; iBIC = 10,713; R^2 = 0.724)
- Learning rates higher for Other vs Self (b = 0.0038, SE = 0.0010, t = 3.69, BF10 = 42.3)
- Learning rates higher for Other vs No one (b = 0.0104, SE = 0.0037, t = 2.80, BF10 = 11.3)
- No significant drug effects on learning rates or beta parameters (BF10 l-DOPA = 0.186; BF10 OT = 0.179)
- Both l-DOPA and OT blunted positive PE signaling in VS (l-DOPA: left VS, Z = 3.66, P = 0.020 SVC-FWE; OT: bilateral VS clusters, all Ps < 0.043 SVC-FWE)
- Both drugs induced negative PE signaling in aMCC, dlPFC, IPG, precentral gyrus (all P < 0.05 FWE whole-brain)
- OT x Recipient interaction: opposing self vs prosocial PE signaling in dACC (Z = 4.90, P = 0.011 FWE), insula (Z = 4.76, P = 0.019 FWE), STG (Z = 6.16, P < 0.001 FWE)
- After OT, prosocial PE signals in dACC correlated with prosocial learning rate (r = 0.507, P = 0.006)
- After OT, prosocial PE signals in insula correlated with prosocial learning rate (r = 0.537, P = 0.003)
- After OT, prosocial PE signals in STG correlated with prosocial learning rate (r = 0.547, P = 0.003)

**Effect sizes:**

- Main Results:
- Behavior best explained by 3alpha-1beta model (exceedance probability = 0.62; iBIC = 10,713; R^2 = 0.724)
- Learning rates higher for Other vs Self (b = 0.0038, SE = 0.0010, t = 3.69, BF10 = 42.3)
- Learning rates higher for Other vs No one (b = 0.0104, SE = 0.0037, t = 2.80, BF10 = 11.3)
- No significant drug effects on learning rates or beta parameters (BF10 l-DOPA = 0.186; BF10 OT = 0.179)
- Both l-DOPA and OT blunted positive PE signaling in VS (l-DOPA: left VS, Z = 3.66, P = 0.020 SVC-FWE; OT: bilateral VS clusters, all Ps < 0.043 SVC-FWE)
- Both drugs induced negative PE signaling in aMCC, dlPFC, IPG, precentral gyrus (all P < 0.05 FWE whole-brain)
- OT x Recipient interaction: opposing self vs prosocial PE signaling in dACC (Z = 4.90, P = 0.011 FWE), insula (Z = 4.76, P = 0.019 FWE), STG (Z = 6.16, P < 0.001 FWE)
- After OT, prosocial PE signals in dACC correlated with prosocial learning rate (r = 0.507, P = 0.006)
- After OT, prosocial PE signals in insula correlated with prosocial learning rate (r = 0.537, P = 0.003)
- After OT, prosocial PE signals in STG correlated with prosocial learning rate (r = 0.547, P = 0.003)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own choices) [non-social] |
| Source content | outcome (monetary reward/no reward for chosen symbol) [non-social] |
| Target type | other (anonymous other participant) [in prosocial condition] [social] |
| Target content | stimulus (stimulus-reward probability associations) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (3 alpha, 1 beta: alpha_self, alpha_other, alpha_no_one; 1 beta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- MEDIUM confidence — mean fitted parameter values for learning rates not reported numerically in text (shown only in figures); beta values also not reported numerically

**Update rule (LLM generated):**

```text
Q_{t+1}(i) = Q_t(i) + α ∗ [R_t − Q_t(i)], with the bracketed term the prediction error δ_t (Eq. 1); p_t(i | Q_t(i)) = e^{(Q_t(i)/β)} / Σ_{i'} e^{(Q_t(i')/β)} (Eq. 2) (Section 2.4 Computational modeling, p. 4)
```

**Social term (LLM generated):**

```text
No separate term in the equation: the winning 3α1β model fits Eq. 1 with a separate learning rate for each recipient, α_self, α_other, α_no one (Table 1 and Section 3.1.1); α_other governs learning when outcomes go to the anonymous other
```

**Social parameter(s):** alpha_other — learning rate specific to learning when outcomes benefit an anonymous other person; alpha_self — learning rate for self-benefitting learning. The recipient-specific learning rates capture how quickly participants update stimulus values depending on who benefits.

**Social parameter, fitted value:** alpha_other

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1alpha-1beta | Rescorla-Wagner | 2 | iBIC=10837, R2=0.701, EP=0.38 |
| 3alpha-1beta | Rescorla-Wagner | 4 | iBIC=10713, R2=0.724, EP=0.62 |
| 2alpha-1beta (self vs not-self) | Rescorla-Wagner | 3 | iBIC=10820, R2=0.713, EP=0.00 |
| 3alpha-3beta | Rescorla-Wagner | 6 | iBIC=10960, R2=0.721, EP=0.00 |

**Comparison metric:** iBIC (integrated Bayesian Information Criterion), exceedance probability (random-effects BMS via SPM12 spm_BMS), choice probability R^2

**Fitting method:** Individual-level fit using iterative MAP (maximum a posteriori) estimation: first MLE, then MAP with group-level Gaussian priors, iterated until convergence (change in posterior likelihood < 0.001 or max 800 steps). Fitted across drug sessions (pooled).

**Fitted data:** Choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors: PE at outcome, expected value at cue)

**Analysis type:** Both (ROI + whole-brain)

**Contrasts:**

- Placebo > l-DOPA: PE signaling (main effect of drug, domain-general)
- Placebo > OT: PE signaling (main effect of drug, domain-general)
- Conjunction [Placebo > l-DOPA] = [Placebo > OT]: overlap in drug effects on PE
- OT x Recipient interaction: Placebo:Self[1]-Other[-1], OT:Self[-1]-Other[1] (opposing self vs prosocial PE signaling)
- l-DOPA x Recipient interaction in SPG
- ROI analyses in VS, sgACC, midbrain

**Key regions:** dlPFC, dACC, ACC, sgACC, insula, AI, midbrain

### Peak coordinates (MNI)

MEDIUM confidence — full coordinate tables are in Table S4 of supplement, but the table was extracted as text headers only (column labels visible but coordinate rows may not have fully extracted from PDF). Key peaks from main text are reported above. Note: "reported in Table S4" for some whole-brain peaks because the supplement text extraction did not include the full tabular data.

## Study methodology, limitations and future directions

**Study design:** experiment (drug (l-DOPA vs oxytocin vs placebo, double-blind crossover) crossed with recipient (self/other/no-one))

**Intervention:** pharmacological (intranasal oxytocin 24 IU; l-DOPA 100mg + carbidopa)

**Field of study:** Pharmacology, Neuroscience

**Method:** fMRI (pharmacological: l-DOPA, oxytocin, placebo cross-over)

**Population:** healthy adults (18–35)

**Sample size:** N = 30 (healthy right-handed males, ages 18-35, M = 22.8, SD = 3.6); N = 28 for fMRI analyses (2 excluded for excessive motion; 2 additional participants had one session excluded each)

**Publication type:** peer-reviewed journal

**Preregistered:** HIGH confidence — no mention of preregistration anywhere in paper

**Role of modeling:** outcome / biomarker (Neither l-DOPA nor oxytocin changed behavioral learning rates or beta, but both drugs blunted model-derived prediction-error signaling in the ventral striatum relative to placebo.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Current study focused on one specific type of prosocial setting with no personal cost
- learning took place in private context
- played for anonymous peer only, not close others
- male-only sample
- ceiling effects possible given high accuracy
- lack of behavioral drug effects may reflect insufficient sensitivity of learning paradigm
- healthy adults may already show optimal DA levels limiting further enhancement
- task design cannot disentangle whether negative PE signaling reflects inverse tracking of better-than-expected outcomes or increased tracking of worse-than-expected outcomes
- OT effects may be dose-dependent
- cultural differences with previous UK-based studies

**Future directions (from the paper):**

- These inconsistent results highlight the need for further research on the exact circumstances under which (different types of) DA-stimulating drugs lead to enhanced versus reduced VS encoding of PEs during reward learning.
- It may be interesting for future research to study how l-DOPA affects learning for others when this comes at personal costs.
- It may be worthwhile for future studies to explore drug effects on learning tasks that require higher effort or cognitive demands, using different doses.
- Such effects of l-DOPA may only be captured with more complex reinforcement learning models that differentiate between directed and random exploration.
- Prosocial learning may also differ depending on the beneficiary, and l-DOPA and OT may differentially modulate learning when benefitting close others such as friends or family members as compared to those with higher perceived social distance
- future research should therefore aim to explore these different kinds of scenarios.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | dedicated |

---

Study ID `afb8dab514dfd4d76_s1` · [Open this study on the review website](../index.html#paper/jansen2023a)
