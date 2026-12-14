# Seaman et al. (2023)

**Age-related differences in the social associative learning of trust information**

Seaman, K. L., Christensen, A. P., Senn, K. D., Cooper, J. A., & Cassidy, B. S. (2023). Age-related differences in the social associative learning of trust information. *Neurobiology of Aging*, *125*, 32–40. https://doi.org/10.1016/j.neurobiolaging.2023.01.011

2023 · peer-reviewed journal · [DOI: 10.1016/j.neurobiolaging.2023.01.011](https://doi.org/10.1016/j.neurobiolaging.2023.01.011) · [code/repository](https://osf.io/b3au5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, fMRI · neural, Older adults or lifespan, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Older adults kept investing in an untrustworthy partner and did not translate their experience into differentiated impressions or into liking, yet their fitted learning rates matched those of younger adults and a portion of them were best described as not learning at all. The age difference lies in whether accumulated experience is consolidated into a usable reputation, rather than in error-driven updating as such.

**Research question (LLM generated):** Whether younger and older adults differ in how they learn a partner's trustworthiness through repeated interaction.

**Study focus (LLM generated):** Trust learning — age-related differences in how younger and older adults learn partner trustworthiness through repeated interaction in an iterated trust game.

**Task description:** Participants played an iterated trust game with 3 partners (trustworthy [93% reciprocation], neutral [60%], untrustworthy [7%]) over 45 trials (15 per partner). On each trial, participants chose how much of a \$9 endowment to share; shared amounts were quadrupled, and the partner chose to reciprocate half or keep all.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); reciprocation/defection outcomes in trust game |
| Target (learns about) | Other (partner); trustworthiness (probability of reciprocation) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_gain, α_loss, β |
| θ, social parameter | α_gain |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictitious partners varying in trustworthiness)

**Agent constellation:** Dyadic-interactive (Iterated trust game where the partner also acts (chooses to reciprocate or keep) each trial; 3 partners are interleaved across 45 trials but each trial is a single live dyadic exchange.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Trait and impression learning; Reciprocity

**Agent goal:**

- Prediction: Predicting whether a given partner will reciprocate the shared amount on the coming trial.
- Inference: Inferring each partner's trustworthiness, that is their underlying probability of reciprocating, from the accumulated history of returns and defections.
- Evaluation: Updating the perceived reciprocation probability of each partner with separate learning rates for gains and losses.
- Action / policy: Choosing how much of the \$9 endowment (\$0, \$3, \$6 or \$9) to share with the partner on each trial.

**Partner type:** artificial (Three fictitious trustees represented by a face photo and a name, with experimenter-fixed reciprocation probabilities.)

**Setting:** lab

**Stimuli:** Face photographs with names representing partners, monetary endowments (\$0/\$3/\$6/\$9 sharing options), binary feedback (reciprocate/keep)

**Keywords:** Aging, Trust, Learning, Memory

### Main results and effect sizes

- Older adults shared more with untrustworthy partners than younger adults (t = 4.25, p = .001; confidence: HIGH)
- Age Group x Partner Type interaction on sharing: significant for neutral (b = -1.07, 95% CI [-1.63, -0.51]) and untrustworthy (b = -1.29, 95% CI [-1.90, -0.69]) contrasts (confidence: HIGH)
- Age Group x Partner Type x Experience three-way interaction: older adults showed blunted learning slopes relative to younger adults for untrustworthy partner (b = -0.52, 95% CI [-0.79, -0.25]) (confidence: HIGH)
- Marginal R² = 0.270, Conditional R² = 0.531 for behavioral mixed model (confidence: HIGH)
- No age-related differences in gain or loss learning rates from computational model (ps > .05) (confidence: HIGH)
- ~1/3 of older adults (N = 11) best fit by baseline (non-learning) model (confidence: HIGH)
- Older adult learners > non-learners: greater reputation-related activity in R angular gyrus (48, -36, 24; t = 4.02) and R parahippocampal gyrus (24, -20, -18; t = 3.59) during decision phase (confidence: HIGH)
- Prediction error positively related to striatum, insula, and frontal regions across all participants (confidence: HIGH)
- Post-experiment likability: younger adults differentiated partners (η² = 0.426); older adults did not (η² = 0.059) (confidence: HIGH)
- Sharing-likability correlation: younger adults r = .720, older adults r = .235; difference z = 4.51, p < .001 (confidence: HIGH)

**Effect sizes:**

- See inline above. Key: Marginal R² = 0.270; η² = 0.426 (younger partner differentiation); η² = 0.138 (age x partner interaction on likability); r = .720 (younger sharing-likability); r = .235 (older sharing-likability)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (trust game partner) [social] |
| Source content | outcome (reciprocation or defection by partner) [social] |
| Target type | other (trust game partner) [social] |
| Target content | state (mental state; trustworthiness / probability of reciprocation) [social] |

## Algorithmic level

**Winning model:** Gain-loss learning model (RW-type, 2 LRs: α_gain, α_loss; 1 β; softmax decision)  Formula: p_i(t) = p_i(t-1) + α_gain * max(γ - p_i(t-1), 0) + α_loss * min(γ - p_i(t-1), 1), where γ = 1 (partner shares) or 0 (partner keeps). EV_ai(t) = p_i(t) * v_i(t) + v_r(t). Choice via softmax with β.  Fitted values (means): - Younger: α_gain = 0.16 (SD = 0.29), α_loss = 0.27 (SD = 0.34), β = 10.81 (SD = 9.65) - Older: α_gain = 0.25 (SD = 0.38), α_loss = 0.30 (SD = 0.37), β = 7.95 (SD = 9.39)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_gain [S]: learning rate for gains (partner reciprocates). Mean: YA = 0.16, OA = 0.25
- α_loss [S]: learning rate for losses (partner defects). Mean: YA = 0.27, OA = 0.30
- β: softmax inverse temperature (decision noise). Mean: YA = 10.81, OA = 7.95
- p_i(0) = 0.5 (fixed initial probability, not free)

**Update rule (LLM generated):**

```text
p_i(t) = p_i(t−1) + α_gain ∗ max(γ − p_i(t−1), 0) + α_loss ∗ min(γ − p_i(t−1), 1), where γ = 1 when partner shares and 0 when partner keeps; EV_ai(t) = p_i(t) ∗ v_i(t) + v_r(t); choices via softmax with decision slope β; p_i(0) = 0.5 (Methods 2.5, 'Computational modeling', gain-loss learning model)
```

**Social term (LLM generated):**

```text
p_i(t) = p_i(t−1) + α_gain ∗ max(γ − p_i(t−1), 0) + α_loss ∗ min(γ − p_i(t−1), 1): p_i is the perceived probability that partner i reciprocates and γ is the partner's share/keep outcome (Methods 2.5)
```

**Social parameter(s):** α_gain and α_loss — learning rates for updating perceived trustworthiness (probability of partner reciprocation) following positive (gain) and negative (loss) social feedback.

**Social parameter, fitted value:** α_gain = 0.16

### Model comparison

- 1. Baseline model (random/equal probability) — 0 free params — AIC: 129.51 (YA), 128.04 (OA)
- BIC: 126.71 (YA), 125.22 (OA)
- 2. General learning model (single α, β) — 2 free params — AIC: 95.94 (YA), 111.99 (OA)
- BIC: 96.93 (YA), 112.95 (OA)
- 3. Gain-loss learning model (α_gain, α_loss, β) — 3 free params — AIC: 87.11 (YA), 104.68 (OA)
- BIC: 91.89 (YA), 109.42 (OA) **[WINNER]**
- 4. Forgetting general learning model (α, β, φ) — 3 free params — described in supplement, did not provide good fit
- 5. Forgetting gain-loss learning model (α_gain, α_loss, β, φ) — 4 free params — described in supplement, did not provide good fit
- 6. Initial beliefs gain-loss learning model (α_gain, α_loss, β, p_initial_trustworthy, p_initial_neutral, p_initial_untrustworthy) — 6 free params — described in supplement, did not provide good fit

**Comparison metric:** AIC, BIC

**Fitting method:** individual-level-fit (scipy.optimize in Python)

**Fitted data:** choice behavior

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

**fMRI model type:** model-based fMRI (parametric regressors — reputation at decision phase, prediction error at feedback phase)

**Analysis type:** whole-brain

**Contrasts:**

- Reputation (probability of reciprocation) as parametric modulator during decision phase: all participants, YA > OA, OA > YA, OA learners > OA non-learners
- Prediction error as parametric modulator during feedback phase: all participants, YA > OA, OA > YA, OA learners > OA non-learners
- Threshold: p < .005, k = 50 (exploratory)

**Key regions:** putamen, insula, hippocampus, FFA, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, TPJ, hippocampus, PCC/precuneus, vmPFC, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| L middle occipital gyrus | -30 | -74 | 36 |
| R lingual gyrus | 16 | -78 | 2 |
| R inferior frontal gyrus | 52 | 28 | 24 |
| L postcentral/supramarginal gyrus | -50 | -20 | 26 |
| R superior temporal/angular gyrus | 48 | -36 | 24 |
| L angular gyrus/middle temporal | -46 | -52 | 26 |
| R parahippocampal gyrus/hippocampus | 24 | -20 | -18 |
| L precuneus/cuneus | -2 | -60 | 28 |
| L superior temporal gyrus/pole | -44 | -8 | -8 |
| L middle cingulate gyrus | -10 | -44 | 36 |
| R cuneus/superior occipital/precuneus | 18 | -66 | 32 |
| L fusiform gyrus | -46 | -56 | -16 |
| R middle occipital gyrus | 30 | -92 | 2 |
| L precentral/IFG | -40 | 2 | 36 |
| R superior frontal/IFG | 28 | 10 | 64 |
| L insula/putamen | -30 | 16 | -4 |
| L superior frontal gyrus | -20 | 26 | 56 |
| L superior occipital/cuneus | -20 | -78 | 20 |
| L superior/middle temporal gyrus | -50 | -18 | 4 |
| R inferior temporal/lingual/middle temporal | 46 | -66 | -8 |
| R precentral gyrus | 42 | -6 | 52 |
| L hippocampus | -22 | -36 | 8 |

## Study methodology, limitations and future directions

**Study design:** observational (partner trustworthiness (trustworthy/neutral/untrustworthy) within-task; extreme-group age comparison (younger vs older adults) not manipulated)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** mixed (19–32)

**Sample size:** N = 63 (33 younger adults, M_age = 22.45, SD = 3.62, range 19–32, 19 female; 30 older adults, M_age = 69.27, SD = 5.49, range 61–80, 21 female). For exploratory imaging: 1 older adult excluded (scanner error), yielding N = 62 for fMRI. OA learners N = 19, OA non-learners N = 11.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF: https://osf.io/b3au5)

**Role of modeling:** outcome / biomarker (Gain-loss model learning rates were compared across age groups: no significant age differences in gain or loss learning rates, but ~1/3 of older adults were best fit by the baseline (non-learner) model, and this learner/non-learner split defined the fMRI group contrasts.)

**Code / repository:** [https://osf.io/b3au5](https://osf.io/b3au5)

**Limitations (from the paper):**

- Our notably unbalanced and underpowered analysis comparing older learners to older non-learners does not support this compensatory interpretation"
- "these analyses are exploratory and are intended to inform future work"
- "these analyses are not corrected for multiple comparisons, and only one would survive correction for multiple comparisons"
- authors note partners were all younger men creating potential age group in-group confound

**Future directions (from the paper):**

- the extent to which this is driven by focusing on positive or negative feedback remains an open question.
- As with the other exploratory analyses reported here, future studies are need to explicitly test any compensation interpretations.
- Future work could examine if this same pattern holds for partners who are in the same in-group (e.g., older adults learning from older adult partners).
- our exploratory analyses uncovered several other potential mechanisms that should be assessed in future work.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- Fit statistics for models 4–6 (forgetting and initial beliefs models): not reported numerically in text or supplement — flagged as MEDIUM confidence that they were inferior (authors state "did not provide a good fit")
- β parameter recovery relatively weak (r = .41) — noted but not flagged by authors

## Task figure

![Task figure](../task_figures/ae1b2a9ecf9194340.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ae1b2a9ecf9194340_s1` · [Open this study on the review website](../index.html#paper/seaman2023a)
