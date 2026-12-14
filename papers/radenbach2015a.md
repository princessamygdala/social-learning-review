# Radenbach et al. (2015)

**The interaction of acute and chronic stress impairs model-based behavioral control**

Radenbach, C., Reiter, A. M. F., Engert, V., Sjoerds, Z., Villringer, A., Heinze, H.-J., Deserno, L., & Schlagenhauf, F. (2015). The interaction of acute and chronic stress impairs model-based behavioral control. *Psychoneuroendocrinology*, *53*, 268–280.

2015 · peer-reviewed journal · [DOI: 10.1016/j.psyneuen.2014.12.017](https://doi.org/10.1016/j.psyneuen.2014.12.017)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Acute stress on its own did not shift the balance between goal-directed and habitual control; the shift appeared only in participants with more chronic life stress and stronger physiological stress responses. Susceptibility rather than the stressor itself determines whether deliberative control is lost. The stressor was social but the learning task was not, so this speaks to social context as a modulator rather than to social learning.

**Research question (LLM generated):** Whether acute social stress shifts behavioral control from goal-directed to habitual, and whether chronic stress exposure moderates this.

**Study focus (LLM generated):** Stress and model-based vs. model-free behavioral control; interaction of acute and chronic stress on goal-directed decision-making

**Task description:** Participants performed a two-stage Markov sequential decision task (Daw et al., 2011) in which they chose between two first-stage stimuli that probabilistically transitioned (70%/30%) to one of two second-stage stimulus pairs, where a second choice was rewarded (20 cents) according to slowly drifting Gaussian random walks. They performed the task under both an acute psychosocial stress condition (TSST) and a control condition in a within-subjects design.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes at second stage of sequential decision task (non-social) |
| Target (learns about) | World; stimulus-reward contingencies and state-transition structure (non-social) |
| f, model | hybrid model-based and model-free |
| θ, parameters | α_1, α_2, β_1, β_2, λ, ω, π |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social target in task itself; between-condition manipulation (stress vs. control)

**Agent constellation:** Individual (The learning task itself (two-stage Markov sequential decision task) is entirely non-social, with no social partner or target of learning; only the between-condition stress manipulation (Trier Social Stress Test vs. control) is socially framed, not the learning task.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Modulators and contexts of learning; Strategy arbitration and selection; Stress and threat inductions

**Agent goal:**

- Prediction: Predicting second-stage reward under slowly drifting Gaussian random walks on each of four second-stage stimuli.
- Action / policy: Selecting between the two first-stage stimuli on each trial as a weighted mixture of model-based and model-free values.
- Simulation / planning: Using the learned 70/30 first-to-second stage transition structure to plan first-stage choices prospectively, i.e. the model-based component of the hybrid controller.

**Partner type:** none (The decision task has no social counterpart. A TSST committee (a mock job interview panel) is present during the stress induction only, outside the learning task.)

**Setting:** lab

**Stimuli:** Chinese characters on colored boxes; binary monetary feedback (20 cents or nothing)

**Keywords:** Acute/chronic stress, Cortisol, Computational modeling, Reinforcement learning, Model-based/model-free decision-making, Behavioral control

### Main results and effect sizes

- Hybrid model best fit in both conditions (XP = 0.99 in both stress and control)
- No direct effect of acute stress on omega (balance parameter): t = 0.01, p = 0.990, d = 0.011
- Acute stress increased choice stochasticity at first stage: beta_1 lower under stress (t = 2.60, p = 0.014, d = 0.427)
- Acute stress reduced eligibility trace lambda (t = 2.08, p = 0.046, d = 0.424)
- Cortisol reactivity negatively correlated with omega during stress (r = -0.46, p = 0.004)
- Arousal reactivity positively correlated with omega during stress (r = 0.406, p = 0.010)
- Chronic life stress (24 months) predicted stress-induced reduction in omega (Beta = -0.622, t = -2.93, p = 0.007)

**Effect sizes:**

- Cortisol stress effect: d = 3.001 (peak cortisol stress vs. control)
- Heart rate increase stress effect: d = 0.983
- Acute stress on beta_1: d = 0.427
- Acute stress on lambda: d = 0.424
- Acute stress on omega: d = 0.011 (n.s.)
- Cortisol-omega correlation: r = -0.46
- Arousal-omega correlation: r = 0.406
- Chronic stress Beta on delta-omega: Beta = -0.622
- Reward main effect: eta_p^2 = 0.484
- Reward x state interaction: eta_p^2 = 0.679
- Acute stress main effect on stay: eta_p^2 = 0.155
- Cortisol covariate on omega: eta_p^2 = 0.171
- Arousal covariate on omega: eta_p^2 = 0.229

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/no reward) [non-social] |
| Target type | world (stimulus-reward contingencies and state transition structure) [non-social] |
| Target content | action/policy (optimal first-stage choice to maximize second-stage reward) [non-social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF RL (SARSA(lambda) + MB; 7 params: alpha_1, alpha_2, beta_1, beta_2, lambda, omega, pi)

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Hybrid MB/MF

**Class:** prediction error learning; arbitration between MB and MF control

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- α_1 (first-stage learning rate): Control M = 0.52 (SD = 0.18), Stress M = 0.47 (SD = 0.17)
- α_2 (second-stage learning rate): Control M = 0.49 (SD = 0.18), Stress M = 0.49 (SD = 0.24)
- β_1 (first-stage inverse temperature): Control M = 7.89 (SD = 3.07), Stress M = 6.70 (SD = 2.50)
- β_2 (second-stage inverse temperature): Control M = 3.80 (SD = 1.26), Stress M = 3.86 (SD = 1.17)
- λ (eligibility trace): Control M = 0.55 (SD = 0.13), Stress M = 0.50 (SD = 0.11)
- ω (MB/MF weighting): Control M = 0.66 (SD = 0.09), Stress M = 0.66 (SD = 0.09)
- π (perseveration): Control M = 0.13 (SD = 0.04), Stress M = 0.13 (SD = 0.04)

**Update rule (LLM generated):**

$$
Q_{MF}(s_i,t+1, a_i,t+1) = Q_{MF}(s_i,t, a_i,t) + \alpha _i \delta _i,t
$$

**Social parameter(s):** None. No parameters are specifically social; omega indexes MB/MF balance modulated by stress as a contextual factor.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full hybrid model (winning) | Hybrid MB/MF (SARSA(lambda)+MB) | 7 | BIC, BIC_int, XP |
| Hybrid, lambda=0 | Hybrid MB/MF (no eligibility trace) | 6 | BIC, BIC_int, XP |
| Pure MB (omega=1) | Model-based only | 5 | BIC, BIC_int, XP |
| Pure MF (omega=0) | Model-free only (SARSA(lambda)) | 6 | BIC, BIC_int, XP |
| Pure MF, no lambda (omega=0, lambda=0) | Model-free only (SARSA(0)) | 5 | BIC, BIC_int, XP |

**Comparison metric:** BIC (sum of individual BIC); BIC_int (integrated likelihood approximation); exceedance probability (XP) via random-effects Bayesian model selection (SPM8 spm_BMS)

**Fitting method:** individual-level-fit (MAP estimation with Expectation-Maximization; prior = MLE from group)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (acute psychosocial stress induction (Trier Social Stress Test) vs neutral control, within-subjects)

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults (21–30)

**Sample size:** N = 39 (all male, ages 21-30, mean = 25.2, SD = 2.73); cortisol responder analyses: n = 32 (7 non-responders excluded for some analyses); heart rate data available for n = 29

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Acute stress did not change ω, but increased first-stage choice stochasticity (lower β1) and reduced λ; cortisol stress reactivity correlated negatively with ω, and high chronic (24-month) life stress predicted reduced model-based control (Δω) under acute stress.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The sample selection criteria of this study might limit the generalizability of our results: only males within an age range of 21-30 years were included"
- "further studies are needed to replicate our findings in a broader range of the population.

**Future directions (from the paper):**

- elucidate neural mechanisms of vulnerability-stress interaction
- longitudinal designs for stress reactivity and model-based control interplay
- replicate in broader population beyond young males

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (HIGH): Task is non-social; only stress induction is social
- social_param (HIGH): No social parameters exist in the model
- ecological_validity (MEDIUM): Standard lab task with abstract stimuli

---

Study ID `af018a421470a9ad4_s1` · [Open this study on the review website](../index.html#paper/radenbach2015a)
