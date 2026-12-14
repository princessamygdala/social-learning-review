# DeJoseph et al. (2024)

**Learning in context: Socioemotional stimuli enhance cognitive learning processes but not psychophysiological engagement in early adolescence. [Preprint]. https://osf.io/xqj8w/**

DeJoseph, M. L., Thomas, K. M., Frankenhuis, W. E., & Berry, D. (2024). Learning in context: Socioemotional stimuli enhance cognitive learning processes but not psychophysiological engagement in early adolescence. [Preprint]. https://osf.io/xqj8w/

2024 · preprint

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: preregistered, preprint, behavioral, Adolescents, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Emotionally charged images raised the rate of updating from both reward and punishment without a matching gain in how well participants actually chose. Salience speeds revision of value rather than improving decisions, which is a caution against reading faster learning as better learning.

**Research question (LLM generated):** Whether making learning stimuli socioemotionally salient changes how adolescents learn from reward and punishment.

**Study focus (LLM generated):** Contextual modulation of reinforcement learning by socioemotional stimulus salience in adolescence

**Task description:** Youth completed a within-person probabilistic reversal learning task with two stimulus versions (non-emotional line drawings vs. socioemotionally-salient IAPS images). In each version, participants learned to press or withhold pressing for 12 stimuli associated with reward (+100 pts) or punishment (-100 pts), with half of contingencies reversing after 96 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; reward/punishment feedback on chosen stimulus (+/- 100 points) |
| Target (learns about) | World; value of stimulus-outcome associations (line drawings or IAPS images) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_punishment, alpha_reward, β |
| Y, fit to | choice behavior (trial-by-trial press/no-press decisions) |

## Computational level

**Players:** Single agent (participant), no social interaction partner

**Agent constellation:** Individual (Confirmed via dissertation abstract/methods: a within-person probabilistic reversal learning task contrasting non-emotional line drawings vs. socioemotional (IAPS) images, with no live social partner or target in the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social threat and fear

**Agent goal:**

- Prediction: Predicting whether pressing the spacebar for a given image will yield +100 points (reward stimulus) or -100 points (punishment stimulus), including after half the contingencies reverse.
- Action / policy: Choosing on each trial whether to press or withhold pressing for the displayed stimulus, with the model capturing a shift toward more exploitative responding under socioemotionally salient stimuli.

**Partner type:** none (Solo computerized task; no social counterpart at any point.)

**Setting:** lab

**Stimuli:** Line drawings (non-emotional version); IAPS images rated high in arousal (positive and negative scenes; socioemotional version); binary feedback (win/lose 100 points with auditory cues)

### Main results and effect sizes

- Youth performed slightly more optimally in socioemotional vs. non-emotional version (B = 6.42, 95% CrI = [-1.42, 14.22], d = 0.22)
- Punishment learning rate higher in socioemotional version (B = 0.11, 95% CrI = [0.04, 0.18], d = 0.46)
- Reward learning rate higher in socioemotional version (B = 0.10, 95% CrI = [0.03, 0.16], d = 0.52)
- Inverse temperature showed no main effect of version (B = 0.01, 95% CrI = [-0.16, 0.18], d = 0.02) but a version x age interaction (B = 0.25, 95% CrI = [0.07, 0.43])
- Reward learning rate positively associated with cardiac complexity (B = 0.22, 95% CrI = [0.09, 0.35], β = 0.29)

**Effect sizes:**

- d = 0.22 (performance); d = 0.46 (punishment LR); d = 0.52 (reward LR); d = 0.02 (inverse temperature); β = 0.29 (reward LR → cardiac complexity)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (reward: +100 points; punishment: -100 points) [non-social] |
| Target type | world (stimulus-outcome associations) [non-social] |
| Target content | stimulus (value of line drawings or IAPS images) [non-social] |

## Algorithmic level

**Winning model:** Reward-Punishment RL model for probabilistic reversal learning (α_punishment, α_reward, β_inv_temp) — "prl_rp_multipleB" from hBayesDM

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_punishment (punishment learning rate): sensitivity to punishment prediction errors; socioemotional version M ≈ higher by 0.11 [S: No]
- α_reward (reward learning rate): sensitivity to reward prediction errors; socioemotional version M ≈ higher by 0.10 [S: No]
- β (inverse temperature): balance between exploration vs. exploitation; nearly identical across versions [S: No]
- (Mean fitted values not reported directly in text; descriptives in Table 3 referenced but not fully reproduced in accessible text)

**Update rule (LLM generated):**

```text
Dissertation (DeJoseph 2023, 'Contextual Influences on Cognitive and Psychophysiological Mechanisms of Learning in Early Adolescence'), Aim 1b, p. 31 (equation is an image; read from the rendered page): Q_{t+1}(a) = Q_t(a) + α_rew [o_t − Q_t(a)] if o_t = 1; Q_t(a) + α_pun [o_t − Q_t(a)] if o_t = −1; choice: P_t(a) = exp(β Q_t(a)) / (exp(β Q_t(a)) + exp(β Q_t(a_ns))) [hBayesDM prl_rp_multipleB]
```

**Social parameter(s):** None — no explicitly social parameters in the computational model

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Reward-Punishment Model for Multiple-Block Probabilistic Reversal Learning (prl_rp_multipleB) | Rescorla-Wagner | 3 | Bayesian hierarchical fitting via hBayesDM |

**Comparison metric:** No formal model comparison across competing models; single model fitted via Bayesian hierarchical estimation (hBayesDM with default parameters); Bayesian multilevel models used for statistical inference on parameters (brms; evidence ratios / Bayes factors, 95% credible intervals)

**Fitting method:** individual-level-fit (hierarchical Bayesian; hBayesDM estimates group and individual-level parameters)

**Fitted data:** choice behavior (trial-by-trial press/no-press decisions)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging; psychophysiology only — cardiac complexity via DFA of heart rate variability)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral (with psychophysiology/ECG)

**Population:** adolescents (12–15)

**Sample size:** N = 56 (behavioral); N = 55 (psychophysiology, 1 excluded due to BIOPAC malfunction); ages 12–15 (M = 13.3 years; 51.8% female)

**Publication type:** preprint

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- Small convenience sample due to COVID-19 pandemic, limiting model types and between-person inferences
- sample predominantly White and upper middle class, limiting generalizability
- single commonly used RL model fitted without comparing alternative models with different parameter sets
- cross-sectional design precluded examination of developmental change over time
- reliance on static visual images may have limited depth of attention and arousal
- IAPS images subject to featural confounds interacting with prior life experience
- socioemotional stimulus set too broad to examine fine-grained stimulus category effects
- heart rate may have been too peripheral a measure to detect meaningful contextual differences

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- doi: LOW — no DOI found in paper text; OSF link provided but no formal DOI
- social_param: HIGH — confirmed none present
- model_params mean fitted values: MEDIUM — descriptive values referenced in Table 3 but exact values not accessible in text
- eligibility_flag: MEDIUM — borderline social learning; socioemotional stimulus content modulates non-social RL task
- all_models_tested: HIGH — only one model tested, explicitly stated

---

Study ID `a5f0d9e7021894afb_s1` · [Open this study on the review website](../index.html#paper/dejoseph2024a)
