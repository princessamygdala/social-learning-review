# Watanabe et al. (2013)

**Reward prediction error signal enhanced by striatum-amygdala interaction explains the acceleration of probabilistic reward learning by emotion**

Watanabe, N., Sakagami, M., & Haruno, M. (2013). Reward prediction error signal enhanced by striatum-amygdala interaction explains the acceleration of probabilistic reward learning by emotion. *The Journal of Neuroscience*, *33*(10), 4487-4493. https://doi.org/10.1523/JNEUROSCI.3400-12.2013

2013 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.3400-12.2013](https://doi.org/10.1523/JNEUROSCI.3400-12.2013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Fearful faces that carried no task information sped up learning and were accompanied by stronger striatal prediction error responses coupled to amygdala activity. Incidental social signals can modulate a general-purpose learning signal, which is one route by which social context shapes learning without supplying any relevant content.

**Research question (LLM generated):** Whether an emotional face that is irrelevant to the task changes how quickly people learn which cues predict reward.

**Study focus (LLM generated):** Emotional modulation of reward prediction error learning — how task-independent emotional faces (fearful vs neutral) accelerate probabilistic cue-reward association learning by enhancing RPE signals via striatum-amygdala interaction.

**Task description:** Participants learned probabilistic associations (65%/35%) between four visual cues and two reward amounts (¥100 or ¥1) by trial and error. Before each cue, a task-independent fearful or neutral face was presented; participants pressed a button indicating which reward they expected, and the actual reward was shown regardless of choice (classical conditioning).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic monetary reward outcomes on visual cues, modulated by emotional faces from others (fearful vs neutral) |
| Target (learns about) | World; cue-reward associations (which cue predicts which reward magnitude) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (exploration/inverse temperature), b (yen-100 bias) |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner

**Agent constellation:** Individual (Single-agent classical conditioning task (cue-reward associative learning); fearful/neutral faces are task-independent incidental affective primes, not an interactive or observed social agent.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social threat and fear

**Agent goal:**

- Prediction: Predicting which reward magnitude (¥100 vs ¥1) will follow each of the four visual cues, indicated by button press before the outcome.
- Evaluation: Learning the expected value V(S) of each cue by minimizing reward prediction error; the fitted learning rate alpha and the ventral-striatal RPE signal are the dependent measures.

**Partner type:** none (No social counterpart. Faces (NimStim fearful/neutral) are passive visual primes, not agents; participants act alone.)

**Setting:** lab

**Stimuli:** Visual cues (abstract), fearful and neutral facial expressions (NimStim), monetary reward outcomes (¥100 or ¥1)

### Main results and effect sizes

- Fearful faces accelerated probabilistic reward learning compared to neutral faces (ANOVA main effect of emotion: F(1,19) = 4.618, p = 0.045)
- Exponential curve fitting showed faster learning speed for fearful vs neutral condition (F(1,19) = 6.597, p = 0.019)
- RL model: learning rate higher for fearful (α_F = 0.038) vs neutral (α_N = 0.010) condition (Wilcoxon Z = -2.053, p = 0.040)
- RPE signal in ventral striatum enhanced in fearful vs neutral condition (paired t(33) = 2.132, p = 0.041 in 10mm ROI; paired t(33) = 2.409, p = 0.022 in anatomical NAcc ROI)
- Bilateral amygdala showed greater activity for fearful vs neutral faces (paired t(33) = 3.64, p < 0.001, anatomical ROI)
- PPI analysis: amygdala activity modulated RPE-correlated striatal activity (left vStr: t = 3.02, p = 0.001; right dorsal striatum: t = 3.59, p < 0.001)

**Effect sizes:**

- Learning rate fearful: α_F = 0.038 ± 0.011 (SEM); neutral: α_N = 0.010 ± 0.004 (Wilcoxon Z = -2.053)
- No Cohen's d, r², or η² explicitly reported; only F-values, t-values, and Z-values provided

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (probabilistic monetary reward) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus-outcome associations (cue-reward contingencies) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with learning rate and ¥100 bias (α, β, b) — selected by AIC. Simpler α, β model selected by BIC. Both yield consistent results on emotion effect.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): controls effect of RPE on value updating. Fearful: 0.038 ± 0.011; Neutral: 0.010 ± 0.004
- β (exploration/inverse temperature): controls choice determinism. Fearful: 9.917 ± 2.246; Neutral: 14.556 ± 1.920
- b (¥100 bias): value-independent bias toward ¥100 choice. Fearful: -0.211 ± 0.080; Neutral: not significantly different from 0
- γ (reward sensitivity): transforms actual reward to subjective reward (in αβγ and αβγb models; not in winning model by BIC)

**Update rule (LLM generated):**

```text
V_{t+1}(S_t) = V_t(S_t) + ε_f (R_t − V_t(S_t)) [Eq. 1, Materials and Methods, 'Reinforcement learning model'; ε_f = learning rate for face condition f]; R_t = δ_f r_t [Eq. 2, reward sensitivity]; P(a_t | S_t) = exp(β_f V_t(S_t) + b_f(a_t)) / Σ_a' exp(β_f V_t(S_t) + b_f(a_t')) [Eq. 3]
```

**Social parameter(s):** None explicitly. The social manipulation (fearful face) is a task design variable, not a model parameter. The learning rate α varies by emotion condition but is not parameterized as a social parameter within the model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| αβ | Rescorla-Wagner | 2 | AIC/BIC |
| αβγ | Rescorla-Wagner | 3 | AIC/BIC |
| αβb | Rescorla-Wagner | 3 | AIC/BIC |
| αβγb | Rescorla-Wagner | 4 | AIC/BIC |

**Comparison metric:** AIC and BIC

**Fitting method:** individual-level-fit (maximum likelihood estimation using MATLAB fmincon, per participant)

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

**fMRI model type:** model-based fMRI (parametric regressors for value and RPE) + PPI

**Analysis type:** both (whole-brain search with ROI confirmation using anatomical masks from IBASPM/AAL and 10mm sphere ROIs via MarsBar)

**Contrasts:**

- RPE at outcome timing: Fearful > Neutral, masked by common regions (p < 0.005): right vStr (18, 16, -4), left vStr (-20, 14, -8)
- Face timing: Fearful > Neutral: bilateral amygdala (L: -28, 0, -10
- R: 20, -6, -10), inferior frontal triangularis (R: 56, 34, 8)
- PPI (amygdala × [Fear RPE > Neutral RPE]): dorsal striatum (R: 10, 16, 12), ventral striatum (L: -6, 10, 2)
- Split analysis RPE (R-V): Fear > Neutral in right vStr (16, 18, -4
- t(33) = 3.27)
- Expected value: left putamen (-30, 12, -4
- no emotion difference)

**Key regions:** VS, NAcc, striatum, ACC, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, insula, dmPFC, dlPFC, amygdala

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventral striatum R | 18 | 16 | -4 |
| Primary motor area L | -42 | -10 | 54 |
| Inferior frontal operculum L | -44 | 6 | 30 |
| Primary motor area R | 46 | -8 | 56 |
| Cuneus L | -8 | -88 | 40 |
| Putamen L | -30 | 12 | -4 |
| Anterior cingulate R | 14 | 48 | 26 |
| Inferior frontal triangularis R | 56 | 34 | 8 |
| Amygdala L | -28 | 0 | -10 |
| Amygdala R | 20 | -6 | -10 |
| Dorsal striatum R | 10 | 16 | 12 |
| Ventral striatum L | -6 | 10 | 2 |
| Calcarine sulcus L | -14 | -90 | -6 |
| Lingual gyrus R | 18 | -88 | -4 |
| Middle occipital lobe L | -20 | -92 | 4 |
| Inferior occipital lobe R | 32 | -84 | -6 |
| Primary motor area R | 46 | 8 | 32 |
| Insula cortex L | -28 | 24 | 0 |
| Primary motor area L | -44 | 4 | 30 |
| Supplementary motor area R | 8 | 20 | 46 |
| Pallidum L | -10 | 6 | -4 |
| Pallidum R | 10 | 6 | -6 |
| Middle frontal lobe L | -26 | 54 | 14 |
| Insula cortex R (Fear > Neutral) | 30 | 18 | -16 |

## Study methodology, limitations and future directions

**Study design:** experiment (task-independent fearful vs neutral face presented before the reward-predicting cue (emotion), crossed with reward size)

**Field of study:** Neuroscience

**Method:** fMRI (behavioral experiment N=20; fMRI experiment N=34)

**Population:** healthy adults (M=20.0)

**Sample size:** N=20 (10 male, 10 female; mean age 20.0 ± 0.7) for behavioral experiment; N=34 (17 male, 17 female; mean age 19.8 ± 1.2; all right-handed) for fMRI experiment (from original 58, after pre-scan learning criterion)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Fitted learning rate α was higher in the fearful than the neutral condition, and the model-derived RPE signal in ventral striatum was enhanced for fearful vs neutral faces.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The dynamic property of the modulation during learning remains an open question for future study
- difficulty drawing strong conclusions regarding causality with fMRI
- subjects simply confirmed already learned associations in fMRI experiments, creating a possibility that behavioral and fMRI results do not have one-to-one interpretation

**Future directions (from the paper):**

- It is also indicated from the task design that learning-related attention does not have a major role in the emotional modulation of the RPE signal
- however, the dynamic property of the modulation during learning remains an open question for future study.
- This suggests that the amygdala plays a role in modulating RPE signals, although it is difficult to draw strong conclusions regarding causality with fMRI.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- `social_param`: LOW — no explicit social parameter in the model; emotion condition is a design variable, not a fitted parameter
- `eligibility_flag`: MEDIUM — borderline social learning; emotional faces as modulators rather than social learning sources
- `effect_size`: MEDIUM — no standard effect sizes (d, r², η²) reported; only F, t, Z statistics available
- `winning_model`: MEDIUM — AIC and BIC disagree (αβb vs αβ); paper reports both

---

Study ID `a2174e45d82a22e2a_s1` · [Open this study on the review website](../index.html#paper/watanabe2013a)
