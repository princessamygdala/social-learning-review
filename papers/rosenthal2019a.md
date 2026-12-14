# Rosenthal et al. (2019)

**Deconstructing theory-of-mind impairment in high-functioning adults with autism**

Rosenthal, I. A., Hutcherson, C. A., Adolphs, R., & Stanley, D. A. (2019). Deconstructing theory-of-mind impairment in high-functioning adults with autism. *Current Biology*, *29*(3), 513–519. https://doi.org/10.1016/j.cub.2018.12.039

2019 · peer-reviewed journal · [DOI: 10.1016/j.cub.2018.12.039](https://doi.org/10.1016/j.cub.2018.12.039) · [code/repository](https://osf.io/ahp5q/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: code available, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Decomposing the task showed that autistic adults tracked another person's beliefs about the task as well as controls did but learned that person's preferences more slowly, and the intention-learning difference related to clinical social measures. Theory of mind fractionates into separable learning components, and the difficulty here is specific rather than global.

**Research question (LLM generated):** Whether theory-of-mind difficulty in autism reflects trouble tracking what another person believes, what they want, or both.

**Study focus (LLM generated):** Mentalizing learning / Theory-of-mind learning — decomposing ToM into belief-tracking and intention-learning components in ASD vs. controls

**Task description:** Participants first completed a charitable donation task themselves, then observed another person (the Agent) complete the same task. On each trial, participants estimated the Agent's belief about the current program mode (normal vs. reversal), the Agent's intention (donate vs. keep), and predicted the Agent's choice, receiving feedback on the Agent's actual choice and reversal outcome.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (observed agent); agent's choice outcomes interpreted in context of agent's beliefs |
| Target (learns about) | Other (observed agent); agent's beliefs about program mode and intentions/preferences toward charities |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | λ_Bel (belief learning rate), λ_Int (intent learning rate) |
| θ, social parameter | $\lambda_{Int}$ [S] |
| Y, fit to | choice behavior (binary responses: belief, intent, and choice predictions on each trial) |

## Computational level

**Players:** Single agent (participant/mentalizer), single target (observed agent whose choices were replayed)

**Agent constellation:** Dyadic-observation (Participant passively observes one other agent's (the 'Agent') replayed choices to infer belief/intention; no live back-and-forth exchange.)

**Topic (LLM generated):** Mentalizing and social inference; Belief and knowledge inference; Intention and goal inference

**Agent goal:**

- Prediction: Predicting on each trial whether the Agent will donate or keep, given the participant's current estimates of the Agent's belief and intent.
- Inference: Inferring the Agent's belief about whether the program is in normal or reversal mode (including false beliefs after unsignalled reversals) and the Agent's intention to donate to or keep from each of three charities.
- Simulation / planning: Combining the inferred belief and the inferred intention through the task's logic to work out what the Agent's action would be, i.e. running the Agent's decision forward.

**Partner type:** human (The Agent's trial-by-trial behavior was a replay of the actual choices of a real healthy individual who had previously completed the charity task; the Agent did not interact with the participant in real time.)

**Setting:** lab

**Stimuli:** Pictures of agent and charities, binary choice outcomes (donate/keep), computer reversal feedback (executed/reversed), monetary amounts (\$7–\$13)

### Main results and effect sizes

- ASD intent learning rate significantly lower than both CTL groups (ASD: $\lambda_I$ = 0.18, 95% CI [0.12, 0.25]; CTL1: $\lambda_I$ = 0.58, 95% CI [0.44, 0.72]; CTL2: $\lambda_I$ = 0.48, 95% CI [0.32, 0.66]; CIs non-overlapping)
- Belief learning rates did not differ across groups (ASD: $\lambda_B$ = 0.56, 95% CI [0.42, 0.68]; CTL1: $\lambda_B$ = 0.49, 95% CI [0.38, 0.61]; CTL2: $\lambda_B$ = 0.63, 95% CI [0.52, 0.72])
- Out-of-sample model accuracy: CTL-fit models predicted ASD intent performance significantly worse than CTL intent performance (Intent DiffAcc = 10.4%, 95% CI [5.3%, 15.7%])
- Belief accuracy correlated with ADOS Social Affect CSS (r = -0.39, 95% CI [-0.68, -0.03])
- Intent learning correlated with ADOS Social Affect CSS (r = -0.46, 95% CI [-0.78, -0.07])
- Bayesian model comparison: M1 was winning model for CTL groups (CTL1 pxp = 0.99, bor = 5.9e-6; CTL2 pxp = 0.95, bor = 1.3e-5); ASD group was heterogeneous (M1 pxp = 0.26, M2 pxp = 0.44, M5 pxp = 0.30, bor = 0.775)  Note: Authors explicitly eschew p-values and report only bootstrapped 95% CIs. No Cohen's d, eta-squared, or other standardized effect sizes reported.

**Effect sizes:**

- No standardized effect sizes (d, r-squared, eta-squared) reported for group comparisons; only raw Pearson r for correlations and bootstrapped CIs for mean differences.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent) [social] |
| Source content | action/policy (agent's donation choices) and outcomes (whether computer reversed the choice) [social] |
| Target type | other (observed agent) [social] |
| Target content | state (mental state; beliefs about program mode) and state (mental state; intentions/preferences toward charities) [social] |

## Algorithmic level

**Winning model:** Modified Rescorla-Wagner with 2 learning rates: $\lambda_{Bel}$ (belief), $\lambda_{Int}$ (intent; attenuates over time as $\lambda_{Int}/t$). M1 — the a priori model.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\lambda_{Bel}$ (learning rate for belief about program mode; range [0, 1]): CTL1 mean = 0.49, CTL2 mean = 0.63, ASD mean = 0.56
- $\lambda_{Int}$ (learning rate for intent/charity preferences; range [0, 1]; attenuated by 1/t): CTL1 mean = 0.58, CTL2 mean = 0.48, ASD mean = 0.18
- [S] $\lambda_{Int}$ — this parameter governs learning about another person's intentions, which is inherently social

**Update rule (LLM generated):**

```text
B_t+1 = B_t + (λ_Bel) · MPE_t; MPE_t = (MO_t − B_t); I_t+1 = I_t + (λ_Int / t) · IPE_t; IPE_t = (IO_t − I_t); IO_t = |CO_t + round(B_t) − 1|; C_t = |1 − round(B_t) − I_t|; P(R_t) = e^(E_t) / (e^(E_t) + e^(1 − E_t)) (STAR Methods, 'ToM Learning Model', pp. e4–e5; model M1)
```

**Social term (LLM generated):**

```text
IO_t = |CO_t + round(B_t) − 1| and C_t = |1 − round(B_t) − I_t| (STAR Methods, p. e5): the Agent's observed choice outcome CO_t is interpreted in the light of the Mentalizer's estimate of the Agent's belief B_t to yield the intent outcome, and belief and intent estimates are combined to predict the Agent's choice
```

**Social parameter(s):** $\lambda_{Int}$ [S] — learning rate for inferring the Agent's charitable intentions from observed choices, attenuated over time ($\lambda_{Int}/t$). This is the key social parameter; ASD participants had significantly lower $\lambda_{Int}$ than controls.

**Social parameter, fitted value:** $\lambda_{Int}$ [S]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 (a priori: RW with attenuating intent LR) | Rescorla-Wagner | 2 | BMS (protected exceedance probability) |
| M2 (simple RW; no attenuation of intent LR) | Rescorla-Wagner | 2 | BMS |
| M3 (actual mode replaces belief estimates) | Rescorla-Wagner (modified) | 1 | BMS |
| M4 (actual mode for intent outcomes but not belief estimates) | Rescorla-Wagner (modified) | 2 | BMS |
| M5 (choice outcomes used directly, ignoring belief) | Rescorla-Wagner (modified) | 2 | BMS |
| M6 (belief fixed to normal for entire experiment) | Rescorla-Wagner (modified) | 1 | BMS |
| M7 (belief fixed to reversal for entire experiment) | Rescorla-Wagner (modified) | 1 | BMS |

**Comparison metric:** Bayesian model selection (BMS) — protected exceedance probability (pxp) and Bayesian omnibus risk (bor), implemented via hierarchical Bayesian fitting (mfit toolbox)

**Fitting method:** individual-level-fit (hierarchical Bayesian fitting with group priors estimated first, then individual learning rates estimated under those priors)

**Fitted data:** choice behavior (binary responses: belief, intent, and choice predictions on each trial)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical (20–59)

**Sample size:** N = 79 (53 CTL [split into CTL1 n=27, CTL2 n=26], 26 ASD); all high-functioning adults. CTL mean age = 31.6 (range 20–59); ASD mean age = 29.5 (range 20–59). 5 participants excluded (2 CTL, 3 ASD) for not performing task correctly.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (HIGH — no mention of preregistration anywhere in the paper)

**Role of modeling:** outcome / biomarker (Learning rates were compared between the ASD and control groups (groups not manipulated): ASD had a selectively lower intent learning rate (λI) than both control groups while belief learning rate was intact; belief accuracy and intent learning also correlated negatively with ADOS social-affect severity.)

**Code / repository:** [https://osf.io/ahp5q/](https://osf.io/ahp5q/)

**Limitations (from the paper):**

- Task was artificial and did not involve actual social interactions with people
- task decomposed an aspect of social cognition not normally encountered as such in the real world
- important for future work to design ecologically valid tasks that better mimic the real world
- study limited to high-functioning adults with ASD necessitated by demands of the task
- deficit could be further tested with simplified tasks in children and lower-functioning individuals
- approximate time to complete experiment was ~2 hours making it challenging as a clinical instrument
- within-ASD heterogeneity source remains an open question requiring longer tasks and test-retest validation

**Future directions (from the paper):**

- design simpler more compact tasks focusing on one component
- design ecologically valid tasks (videos, VR)
- disambiguate ToM mechanisms (interpret actions vs intention-updating vs readout)
- conduct task with neuroimaging to identify component-process neural systems
- test deficit with simplified tasks in children and lower-functioning individuals
- collect much larger sample with revised optimized task

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/af233726c38e0f373.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `af233726c38e0f373_s1` · [Open this study on the review website](../index.html#paper/rosenthal2019a)
