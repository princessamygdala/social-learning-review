# Safra et al. (2019)

**Depressive symptoms are associated with blunted reward learning in social contexts**

Safra, L., Chevallier, C., & Palminteri, S. (2019). Depressive symptoms are associated with blunted reward learning in social contexts. *PLoS Computational Biology*, *15*(7), e1007224. https://doi.org/10.1371/journal.pcbi.1007224

2019 · peer-reviewed journal (plos computational biology, open access) · [DOI: 10.1371/journal.pcbi.1007224](https://doi.org/10.1371/journal.pcbi.1007224)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Depressive symptoms were linked to poorer performance only when the useful information was another person's choice, and the model located this in the rate of learning from the social source rather than in reward learning as such. The difficulty was absent when the other person's outcomes were also visible, suggesting a selective problem in using another's behavior as evidence about the world. Correction: the association is with the private learning rate during the social blocks, not with learning from the social source. The paper reports no association with the imitation parameter or with the observational learning rate. [corrected 2026-09-30]

**Research question (LLM generated):** Whether depressive symptoms are associated with impaired learning specifically from social information rather than from reward in general.

**Study focus (LLM generated):** Observational learning; social audience effects on reward learning; depression and social reinforcement learning

**Task description:** Participants performed a probabilistic instrumental learning task choosing between two abstract symbols to maximize reward. In three conditions (Private, Social-Choice, Social-Choice+Outcome), varying levels of social information from a virtual demonstrator were displayed alongside the participant's own trial.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (virtual demonstrator); self. Source: demonstrator's choices (Social-Choice) and outcomes (Social-Choice+Outcome), plus own reward feedback. |
| Target (learns about) | World; stimulus-reward contingencies (which symbol is more rewarding). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_P, β_P, α_S, β_S, κ, α_O |
| θ, social parameter | alpha_S |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single demonstrator (simulated virtual partner). "Single agent (participant), dyadic (virtual demonstrator)

**Agent constellation:** Dyadic-observation (Participants observe a single virtual demonstrator's choices and/or outcomes (varying by condition) with no live exchange back from the demonstrator.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Observational learning; Imitation; Individual versus social learning trade-off; Social presence and audience

**Agent goal:**

- Prediction: Predicting which of the two abstract symbols is more likely to be rewarded, updated from own reward prediction errors and from the demonstrator's observed outcomes (observational prediction error).
- Action / policy: Selecting which symbol to choose, with the choice probability additionally biased toward the demonstrator's action via an action prediction error scaled by the imitation parameter kappa.

**Partner type:** artificial (A 'virtual demonstrator' with a human-face avatar whose choices were generated online by a Q-learning algorithm (learning rate 0.5, temperature 10). Participants treated it as a social partner (trustworthiness ratings of the avatar predicted performance).)

**Setting:** online

**Stimuli:** Abstract symbols (Agathodaimon font characters), binary outcomes (+1 or -1 point), avatars for participant and demonstrator

### Main results and effect sizes

- Depression scores negatively correlated with correct choice rate specifically in the Social-Choice condition (r_META = -.33, z = -3.47, p < .001), not in Private (r = .04) or Social-Choice+Outcome (r = -.05)
- Anxiety did not significantly modulate performance (Social-Choice: r_META = -0.18, z = -1.85, p = .065)
- Mixed linear regression: Social-Choice x Depression interaction (z_META = -2.85, p = .004)
- Depression specifically reduced the learning rate in Social conditions (r_META = -.25, z = -2.55, p = .011), confirmed by SEM (z_META = -2.61, p = .009)
- Controlling for Private learning rate, depression still reduced Social learning rate (z_META = -3.08, p = .002)
- Participants' performance correlated with demonstrator's performance in social conditions (Social-Choice: r_META = .20, z = 2.89, p = .004; Social-Choice+Outcome: r_META = .20, z = 2.87, p = .004)
- Model-free classifier accuracy: 73% (sensitivity 82%, specificity 53%); Model-based classifier accuracy: 64% (sensitivity 64%, specificity 65%)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/punishment feedback on own choice) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus (which abstract symbol is more rewarding) [non-social] |

## Algorithmic level

**Winning model:** Social reinforcement learning model: Q-learning with separate Private parameters (alpha_P, beta_P) and Social parameters (alpha_S, beta_S), plus imitation parameter (kappa) and observational learning rate (alpha_O). "Social RL (alpha_P, alpha_S, beta_P, beta_S, kappa, alpha_O)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with social extensions: imitation + vicarious learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_P: Private learning rate, mean = 0.58 [0-1]
- beta_P: Private choice temperature, mean = 2.20
- alpha_S [S]: Social context learning rate (own actions in social context), mean = 0.60 [0-1]
- beta_S [S]: Social context choice temperature, mean = 1.83
- kappa [S]: Imitation rate (action prediction error scaling), mean = 0.13 [0-1]
- alpha_O [S]: Observational learning rate (vicarious RPE scaling), mean = 0.46 [0-1]

**Update rule (LLM generated):**

$$
P_t(s_t, a_t) = 1 / (1 + e^{(\Delta Q_t(s_t))\cdot \beta })
$$

**Social term (LLM generated):**

$$
APE_t = 1 - P_t(s_t, a_t)
$$

**Social parameter(s):** alpha_S — learning rate for own reward prediction errors in social contexts (the parameter that depression specifically reduced); kappa — imitation rate (biases choice toward demonstrator's action); alpha_O — observational learning rate (integrates demonstrator's outcome into value updating)

**Social parameter, fitted value:** alpha_S = 0.60

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Simple Q-learning (no social influence) | Q-learning | 2 | LPP (Laplace approximation) |
| Social reinforcement learning model | Q-learning with social extensions | 6 | LPP (Laplace approximation) |
| Model with 3 learning rates + 3 temperatures (more complex) | Q-learning | 8 | LPP |

**Comparison metric:** LPP (Laplace approximation to model evidence; posterior probability and exceedance probability via Bayesian model selection). Social RL model: posterior probability = 90%, exceedance probability = 100%.

**Fitting method:** Individual-level fit (MLE with Laplace approximation priors; parameters optimized per participant)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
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

None recorded.

## Study methodology, limitations and future directions

**Study design:** mixed (level of social information available during reinforcement learning (Private vs Social-Choice vs Social-Choice+Outcome), within-subjects; depressive symptoms measured (not manipulated))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral (online, Amazon Mechanical Turk)

**Population:** clinical

**Sample size:** N = 100 total (Discovery sample: N = 50; Replication sample: N = 50). Mean age ~33 years; Discovery 28% women, Replication 42% women. Online participants via Amazon Mechanical Turk.

**Publication type:** peer-reviewed journal (plos computational biology, open access)

**Preregistered:** Not reported (the replication sample was run to replicate the discovery sample, but no formal preregistration is mentioned)

**Role of modeling:** mediator / correlate (Higher self-reported depressive symptoms correlated specifically with a lower private learning rate in the social context (αS), consistent with a secondary/negative-audience effect, while social-specific parameters (imitation κ, vicarious αO) were unrelated to depression.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Did not control for participants' actual diagnosis and treatment, which may be problematic since medication interacts with decision-making in depression
- results would benefit from replication in carefully characterized clinical populations while controlling for medication status and medical history
- only tested ability to detect depressive symptoms via self-rated scale (HAD), not clinically diagnosed depression
- longitudinal designs needed to assess test-retest reliability and whether measures reflect states or traits

**Future directions (from the paper):**

- It would be particularly interesting to contrast the effect of depressive symptoms on learning when the information is socially (as in the current study) compared to asocially provided.
- We suggest that developing tools assessing reward learning outside and inside social contexts may prove useful to improve diagnosis and personalize treatments of depressive syndromes in the long term.
- Our results would benefit from being replicated in carefully characterized population, while controlling for medication status and medical history.
- Longitudinal designs will be required to assess whether or not our behavioral and computational measures present good test-retest reliability and reflect states or traits, and whether they predict the evolution of depressive symptoms to clinical diagnosis.
- The exact cognitive and psychological mechanisms that mediate the negative effect of social signals in instrumental performance remain to be characterized.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM confidence — supplementary model space (S8-S9 Fig) includes additional models not fully specified in main text; supplement not accessible
- model parameters mean values: HIGH — reported in Table 4
- effect sizes: HIGH — directly reported in text and tables

---

Study ID `af5870f714142a70a_s1` · [Open this study on the review website](../index.html#paper/safra2019a)
