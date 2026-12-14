# Avdic et al. (2023)

**Reduced effects of social feedback on learning in Turner syndrome**

Björlin Avdic, H., Strannegård, C., Engberg, H., Willfors, C., Nordgren, I., Frisén, L., Lindén Hirschberg, A., Guath, M., Nordgren, A., & Lundin Kleberg, J. (2023). Reduced effects of social feedback on learning in Turner syndrome. *Scientific Reports*, *13*, 15858. https://doi.org/10.1038/s41598-023-42628-7

2023 · peer-reviewed journal · [DOI: 10.1038/s41598-023-42628-7](https://doi.org/10.1038/s41598-023-42628-7)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In the comparison group, smiling-face feedback produced more exploratory and slightly less accurate choices than matched non-social feedback, whereas the Turner syndrome group performed alike under both. Typical sensitivity to social reinforcers can itself introduce variability into learning, so a reduced difference between social and non-social feedback is not straightforwardly a deficit.

**Research question (LLM generated):** Whether social feedback supports probabilistic reward learning differently from equivalent non-social feedback, and whether this differs in women with Turner syndrome.

**Study focus (LLM generated):** Probabilistic reward learning with social vs non-social feedback stimuli (facial expressions vs gold coins) in women with Turner syndrome vs matched controls

**Task description:** Participants chose between two stimuli (balloons) across 75 trials, where one stimulus had a 2/3 probability and the other a 1/3 probability of winning a point. Correct choices were followed by either social feedback (animated smiling face) or non-social feedback (animated gold coins), while incorrect choices were followed by an "X" animation in both conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; reward/loss outcome feedback delivered via social (smiling face) or non-social (gold coins) cues. |
| Target (learns about) | World; which of two stimuli has a higher probability of reward. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner (feedback is pre-programmed; social stimulus is a static face animation, not an interactive agent).

**Agent constellation:** Individual (Confirmed from main text: feedback is a pre-programmed animated smiling face (social condition) or gold coins (non-social condition), not an interactive agent; no live social partner or target exists in the task.)

**Topic (LLM generated):** Advice, instruction and communicated information; Evaluative feedback from an agent; Exploration and exploitation [low confidence]

**Agent goal:**

- Prediction: Predicting which of two balloons is more likely (2/3 vs 1/3) to yield a point.
- Evaluation: Updating the expected value of each balloon from win/loss feedback via reinforcement-learning prediction errors.
- Action / policy: Balancing exploitation of the learned better balloon against exploration, indexed by the fitted inverse-temperature/exploration parameter.

**Partner type:** none (No social counterpart at all; the 'social' condition differs only in that correct-choice feedback is an animated smiling face rather than a stack of gold coins.)

**Setting:** lab

**Stimuli:** Abstract stimuli (colored balloons), social feedback (animated smiling woman's face), non-social feedback (animated gold coins), loss feedback (animated letter "X").

### Main results and effect sizes

- Social feedback led to lower %correct in controls compared to non-social feedback (group × condition interaction: b = 5.17, t = 2.23)
- Controls showed higher %correct in non-social vs. social condition (b = 5.01, t = 3.45)
- No effect of condition on %correct in Turner syndrome group (b = −0.16, t = 0.13)
- β (exploitation-exploration) was higher in non-social than social condition in controls (b = 0.56, t = 2.89) — social feedback shifted controls toward exploration
- No effect of condition on β in Turner syndrome group (b = −0.07, t = 0.27)
- Group × condition interaction on β (b = 0.61, t = 2.16)
- Turner syndrome group showed higher %switch-lose in non-social vs. social condition (b = 8.26, t = 2.80)
- No condition effect on α in either group

**Effect sizes:**

- Group comparison (demographics): age d = 0.39; WAIS Vocabulary d = 0.41
- Affective rating of non-social feedback: d = −0.53 (controls rated higher)
- Group × condition interaction on %correct: b = 5.17
- Group × condition interaction on β: b = 0.61
- Group × condition interaction on %switch-lose: b = −7.57
- Note: Most effects reported as regression coefficients (b) and t-statistics from LMMs; no Cohen's d for main experimental effects.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | world [non-social] |
| Target content | stimulus (which of two stimuli has higher reward probability) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (single update; 2 params: α, β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): governs degree to which prediction error updates value. Range [0, 1]. Control social Md = 0.61 (MAD = 0.41); Control non-social Md = 0.61 (MAD = 0.37); TS social Md = 0.63 (MAD = 0.38); TS non-social Md = 0.76 (MAD = 0.28).
- β (inverse temperature / exploitation-exploration): governs choice determinism. Range [0, ∞). Higher = more exploitative. Control non-social > social (b = 0.56); TS no condition difference.

**Update rule (LLM generated):**

$$
V(c)_{t+1} = V(c)_t + \alpha (r_t - V(c)_t)
$$

**Social parameter(s):** No explicitly social parameter in the model. The social manipulation is at the task design level (social vs. non-social feedback condition), not parameterized within the model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 — Standard RW (single update) | Rescorla-Wagner | 2 | AIC (Akaike weights) |
| Model 2 — RW with separate α for pos/neg outcomes | Rescorla-Wagner | 3 | AIC (Akaike weights) |
| Model 3 — RW dual update (chosen + unchosen) | Rescorla-Wagner | 2 | AIC (Akaike weights) |
| Model 4 — RW dual update + loss/reward weight d | Rescorla-Wagner | 3 | AIC (Akaike weights) |
| Model 5 — Alternating switch (probability 1) | Heuristic | 0 | AIC (Akaike weights) |
| Model 6 — Random choice (p = 0.5) | Null/random | 0 | AIC (Akaike weights) |

**Comparison metric:** AIC (Akaike weights)

**Fitting method:** individual-level-fit (MLE with Gaussian priors; repeated 50 times with random starting points per participant per condition)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (social vs non-social feedback (within-subject condition))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** healthy adults (M=33.83 (SD=10.80))

**Sample size:** N = 72 (35 Turner syndrome, 37 controls); ages range approximately 18–53 (TS M = 33.83, SD = 10.80; Control M = 38.10, SD = 15.05). 7 TS participants completed only one condition. WAIS Vocabulary available for subset (n = 26 TS, n = 18 controls).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (RW parameters were compared across the feedback conditions and groups; β was higher in the non-social than social condition in controls but showed no condition effect in Turner syndrome (group × condition interaction), while α did not differ.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Large within-group variability
- no qualitative information about participants' experiences or interpretation of the task was collected
- no psychiatric or medical assessment including medication history was possible due to online data collection
- unable to directly observe participants during the task or monitor environment
- social feedback used only for wins (not losses)
- relatively small sample size may explain null findings
- control group partly overlapping with another study.

**Future directions (from the paper):**

- examine whether individual differences link to genetic findings or psychiatric symptoms
- combine social RL tasks with physiological measures (pupillometry, fMRI)
- collect qualitative information about participants' experience/interpretation
- compare social vs non-social feedback for wins and losses with emotional faces
- compare data collected online and in a research environment

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode: MEDIUM — the social element is in the feedback modality, not in the learning target; classification of source as "world" with social overlay is an interpretation
- social_param: HIGH — paper explicitly states no social parameter in the model
- effect_size: MEDIUM — main experimental effects reported only as regression coefficients, not standardized effect sizes
- wc_guidelines rule 3: MEDIUM — simulations done but unclear if conducted prior to data collection

## Task figure

![Task figure](../task_figures/ae90896dda8a10f7a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ae90896dda8a10f7a_s1` · [Open this study on the review website](../index.html#paper/bjorlinavdic2023a)
