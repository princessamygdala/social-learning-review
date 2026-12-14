# Wieland et al. (2023)

**Acute stress alters probabilistic reversal learning in healthy male adults**

Wieland, L., Ebrahimi, C., Katthagen, T., Panitz, M., Luettgau, L., Heinz, A., Schlagenhauf, F., & Sjoerds, Z. (2023). Acute stress alters probabilistic reversal learning in healthy male adults. *European Journal of Neuroscience, 57*(5), 824--839. https://doi.org/10.1111/ejn.15916

2023 · peer-reviewed journal · [DOI: 10.1111/ejn.15916](https://doi.org/10.1111/ejn.15916)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Stress left the rate of learning from each outcome unchanged but made choices less noisy and strengthened striatal responses to better-than-expected outcomes. Stress acted on how learned value was converted into action rather than on learning itself. The stressor was social while the learning task was not, so this bears on social context as a modulator rather than on social learning.

**Research question (LLM generated):** Whether acute social stress changes reward learning and the neural prediction-error signals underlying it.

**Study focus (LLM generated):** Reversal learning under acute psychosocial stress -- how stress modulates reward prediction error-driven learning and its neural correlates during probabilistic reversal learning.

**Task description:** In a within-subjects design, participants chose between two cards with anti-correlated probabilistic reward contingencies (80/20) that reversed four times across 160 trials, once after the Trier Social Stress Test and once after a control condition. They received monetary feedback (win/loss of 10 cents) on each trial.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary win/loss feedback on chosen card |
| Target (learns about) | World; stimulus-reward contingency structure (which card is better) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_win, α_loss, β_win, β_loss, stress-weight on β_win, stress-weight on β_loss |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no social interaction partner during task

**Agent constellation:** Individual (Probabilistic reversal learning task performed with no social partner or target during the task itself; the Trier Social Stress Test is a social stress manipulation preceding the task, not part of the learning task's interaction structure.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Stress and threat inductions; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of two cards currently carries the 80% reward probability, with model-derived reward prediction errors used as fMRI regressors in striatum and vmPFC.
- Action / policy: Choosing between the two cards and switching after reversals; the winning model was a double-update learner with an altered choice temperature under stress.

**Partner type:** none (No social counterpart during the learning task. A TSST evaluation committee (human) was present only during the stress induction that preceded the task.)

**Setting:** lab

**Stimuli:** Abstract geometric figures on cards, binary monetary feedback (10 cent coin / crossed-out coin)

**Keywords:** cognitive flexibility, computational modelling, decision-making, TSST

### Main results and effect sizes

- Stress slightly increased correct response rates (OR = 1.13, CI: 1.02--1.24)
- Cortisol as continuous predictor also predicted correct responses (OR = 1.09, CI: 1.01--1.17)
- Winning model: RW-DU-2al with stress affecting only temperature parameters (PXP = 0.92)
- Loss learning rate higher than win learning rate (t(27) = -6.7)
- Choice temperature higher after win vs. loss trials (F(1,27) = 22.77)
- Main effect of RPE across conditions in vmPFC, bilateral ventral striatum, PCC, bilateral insula (pFWE < 0.05 whole-brain)
- Stress > control: stronger RPE coding for win trials in left striatum (t = 6.43, pFWE = 0.041)
- With order modeling: stress reduced choice stochasticity (stress scaling win t(27) = 7.1; stress scaling loss t(27) = 6.6)

**Effect sizes:**

- Condition effect on correct responses: OR = 1.13
- Cortisol effect on correct responses: OR = 1.09
- Subjective arousal stress response: d = 0.9
- Subjective valence stress response: d = 0.8
- Subjective stress response: d = 1.3
- Cortisol stress response: d = 0.5
- Marginal/conditional R2 for correct responses model: 0.053/0.088

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary win/loss feedback) [non-social] |
| Target type | world (stimulus-reward contingencies) [non-social] |
| Target content | state (reward probabilities of choice options) [non-social] |

## Algorithmic level

**Winning model:** RW double-update, 2 learning rates, stress scaling on betas: RW-DU-2al-StressBetas (alpha_win, alpha_loss, beta_control_win, beta_control_loss, beta_stress_win, beta_stress_loss; 6 free params)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_win: learning rate for win trials (M = 0.19, SD = 0.11)
- alpha_loss: learning rate for loss trials (M = 0.36, SD = 0.17)
- beta_control_win: inverse temperature for win trials, control (M = 6.01, SD = 3.99)
- beta_control_loss: inverse temperature for loss trials, control (M = 3.21, SD = 2.52)
- beta_stress_win: inverse temperature for win trials, stress (M = 5.61, SD = 4.68)
- beta_stress_loss: inverse temperature for loss trials, stress (M = 3.08, SD = 3.33)  No parameters marked [S] -- no social parameters in the model.

**Update rule (LLM generated):**

$$
\delta _{Q_{a,t}} = R_t - Q_{a,t}
$$

**Social parameter(s):** None -- no social parameter in the model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW-SU-1al | Rescorla-Wagner | 3 | PXP |
| RW-SU-2al | Rescorla-Wagner | 4 | PXP |
| RW-DU-1al | Rescorla-Wagner | 3 | PXP |
| RW-DU-2al | Rescorla-Wagner | 4 | PXP (winner, PXP=0.62) |
| RW-iDU-1al | Rescorla-Wagner | 4 | PXP |
| RW-iDU-2al | Rescorla-Wagner | 5 | PXP |
| PH | Pearce-Hall | 3 | PXP |
| No-learning | null | 1 | PXP |
| RW-DU-2al-NoStress | Rescorla-Wagner | 4 | PXP |
| RW-DU-2al-StressLearning | Rescorla-Wagner | 6 | PXP |
| RW-DU-2al-StressBetas | Rescorla-Wagner | 6 | PXP (winner, PXP=0.92) |
| RW-DU-2al-StressAll | Rescorla-Wagner | 8 | PXP |

**Comparison metric:** Protected exceedance probability (PXP) from hierarchical Bayesian model comparison (cbm toolbox)

**Fitting method:** Individual-level fit via hierarchical Bayesian inference (cbm toolbox; Piray & Daw, 2020)

**Fitted data:** Choice behavior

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors -- model-derived RPE as parametric modulator)

**Analysis type:** Both (whole-brain FWE corrected for main effects; SVC mask of main task effect for condition contrasts)

**Contrasts:**

- Main effect of RPE across both conditions (vmPFC, VS, PCC, insula
- pFWE < 0.05 whole-brain)
- Stress > Control: RPE win trials in left striatum ([-10, 10, -2], t = 6.43, pFWE = 0.041)
- Stress > Control: RPE combined win+loss -- right insula trend (t = 4.02, pFWE SVC = 0.068)
- No significant stress effect for loss trial RPEs

**Key regions:** VS, striatum, vmPFC, mPFC, PCC, insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, ACC, PCC/precuneus, striatum, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Middle frontal gyrus (L) | 10 | 42 | -12 |
| Middle frontal gyrus (R) | 4 | 40 | -12 |
| ACC pregenual (L) | -2 | 48 | -4 |
| Posterior cingulate cortex (L) | -8 | -52 | 32 |
| Precuneus (L) | -2 | -56 | 26 |
| Precuneus (L) | 0 | -56 | 18 |
| Ventral striatum (R) | 10 | 2 | -12 |
| Ventral striatum (R) | 10 | 10 | -10 |
| Insula (L) | -36 | 2 | 12 |
| Insula (L) | -36 | -6 | 18 |
| IFG pars orbitalis (L) | -22 | 32 | -12 |
| Ventral striatum (L) | -10 | -6 | -10 |
| Putamen (L) | -32 | -12 | 2 |
| Insula (R) | 38 | 6 | 12 |
| Left striatum | -10 | 10 | -2 |
| Right insula | 46 | 4 | 10 |

## Study methodology, limitations and future directions

**Study design:** experiment (acute psychosocial stress (Trier Social Stress Test) vs control, within-subjects)

**Field of study:** Neuroscience

**Method:** fMRI (model-based fMRI with parametric regressors)

**Population:** healthy adults (M=26.9)

**Sample size:** N = 28 (final analyzed; from initial 38; all male, right-handed; mean age 26.9, SD = 5.7, range 18--41)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Model comparison showed acute stress altered the choice temperature parameters (beta) but not the learning rates; model-derived striatal RPE signaling was stronger under stress for win trials.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Low power due to small sample size (N=28, power=0.46)
- male-only sample limits generalizability across sex and gender
- homogeneously young and highly educated sample
- task does not temporally disentangle value and RPE representations in the brain
- stress effects may relate to value representation rather than RPE
- between-condition differences in probabilistic feedback events required exclusion of 6 participants
- effects should be replicated independently

**Future directions (from the paper):**

- investigate effects in non-male, older, lower-educated, and patient samples
- dissociate value representation and RPE computations under acute stress
- assess decision-making under acute stress in at-risk psychiatric populations
- low power
- effects should be replicated independently

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM -- the TSST is a psychosocial stressor, but the learning task itself involves no social interaction or social learning target
- social_param: HIGH -- confirmed no social parameters, model is purely reward-learning
- wc_3 (simulate): MEDIUM -- no explicit mention of simulation before fitting; could have been done but not reported
- Step 1 winning model PXP: MEDIUM -- PXP = 0.62 is modest evidence

## Task figure

![Task figure](../task_figures/afafb165757dcce50.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afafb165757dcce50_s1` · [Open this study on the review website](../index.html#paper/wieland2023a)
