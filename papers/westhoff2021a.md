# Westhoff et al. (2021)

**Increased ventromedial prefrontal cortex activity in adolescence benefits prosocial reinforcement learning**

Westhoff, B., Blankenstein, N. E., Schreuders, E., Crone, E. A., & van Duijvenvoorde, A. C. K. (2021). Increased ventromedial prefrontal cortex activity in adolescence benefits prosocial reinforcement learning. *Developmental Cognitive Neuroscience*, *52*, 101018. https://doi.org/10.1016/j.dcn.2021.101018

2021 · peer-reviewed journal · [DOI: 10.1016/j.dcn.2021.101018](https://doi.org/10.1016/j.dcn.2021.101018)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning on behalf of someone else improves with age more than learning for oneself does, so prosocial learning appears to develop on its own trajectory rather than as a byproduct of general improvement. With age, medial prefrontal cortex increasingly distinguished prediction errors for another person from those for oneself, and this distinction was stronger in participants with greater cognitive empathy.

**Research question (LLM generated):** How the ability to learn which actions benefit another person develops across adolescence, and whether the brain treats prediction errors for others differently from those for oneself.

**Study focus (LLM generated):** Prosocial learning — developmental differences in learning to benefit others via reinforcement learning across adolescence, and the neural tracking of prediction errors for self vs. others.

**Task description:** Participants performed a two-choice probabilistic reinforcement learning task where they selected between two stimuli (common objects) with 75%/25% reward contingencies. Outcomes (+1 or -1 point) resulted in monetary consequences for themselves (Self), an unknown other participant (Other), or no one (No One), across 144 trials (48 per condition).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (monetary gain/loss feedback on chosen stimulus) |
| Target (learns about) | Other (unknown peer); which stimulus produces positive monetary outcomes for the other person. Also: Self; which stimulus produces positive outcomes for self. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature); fitted separately per recipient condition (Self, Other, No One), 6 values per participant in total |
| θ, social parameter | α_other |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single-target (unknown other peer participant who cannot reciprocate)

**Agent constellation:** Individual (Participant alone chooses between two stimuli across Self/Other/No One conditions; the 'other' is an unknown, non-present peer who never acts, responds, or is observed acting within the task -- purely a passive outcome-recipient target, so per spec this counts as individual learning despite the socially-framed (prosocial) target.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Predicting which of two common-object stimuli is the 75% rewarded one in the current block for the current recipient, driven by prediction errors under a Rescorla-Wagner model.
- Evaluation: Updating expected values of the two stimuli separately per recipient condition with a single learning rate alpha and softmax beta fitted per condition.
- Action / policy: Choosing the stimulus that maximizes points for the currently cued recipient (self, other, or no one).

**Partner type:** human (An unknown real peer participant who received the points earned in the Other condition; participants never met them and were told the other could not reciprocate and did not know who played for them.)

**Setting:** lab

**Stimuli:** Common object images (chairs, apples, shoes), binary monetary feedback (+1/-1 point)

**Keywords:** Adolescence, Prosocial, Reinforcement learning, Prediction error, Ventromedial prefrontal cortex, Cognitive empathy

### Main results and effect sizes

- Performance improved linearly with age (GLMM main effect of Age, p = .001)
- Age-related improvement in performance was larger for Other than Self (Age x Condition interaction, p = .005; Other vs Self p = .009)
- Learning rates decreased with age (b = -0.04, p = .023), more strongly for Other than Self (b = -0.02, p < .001)
- Common PE coding across all conditions in vmPFC, ventral striatum, and sgACC (conjunction)
- Left ventral striatum responded more to Self PEs than Other PEs (Z = 4.37, p < .001 SVC-FWE)
- vmPFC showed age-related increase in Other PE > Self PE coding (Z = 4.95, p = .004 SVC-FWE)
- Cognitive empathy related to better prosocial learning performance (rs = 0.30, p = .01) and lower learning rates for Other (rs = -0.26, p = .027)
- Cognitive empathy related to greater Other > Self PE activation in vmPFC (rs = 0.31, p = .007)

**Effect sizes:**

- Age x Condition on performance: p = .005 (no Cohen's d reported)
- Age effect on learning rate: b = -0.04
- Age x Condition on learning rate (Other vs Self): b = -0.02
- Cognitive empathy - prosocial performance: rs = 0.30
- Cognitive empathy - Other learning rate: rs = -0.26
- Cognitive empathy - vmPFC Other>Self PE: rs = 0.31
- vmPFC conjunction PE: Z = 5.33
- VS Self > Other PE: Z = 4.37
- vmPFC age-related Other > Self PE: Z = 4.95

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own choices and experienced outcomes) [non-social] |
| Source content | outcome (monetary gain/loss feedback, +1 or -1 point) [non-social] |
| Target type | other (unknown peer participant) [social] |
| Target content | outcome (which stimulus yields positive monetary outcomes for the other) [social] |

## Algorithmic level

**Winning model:** RW (1 LR per condition: α_self, α_other, α_noone; 1 shared β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) [S for Other condition]: bounded 0-1, fitted separately per condition. Mean values not reported in main text (noted as in Supplementary Table S1). Prior: Beta(1.2, 1.2). Learning rates decreased with age; were higher for Other and No One than Self.
- β (inverse temperature): shared across conditions, Gaussian prior (0, 10). Increased with age (see Fig. S2).

**Update rule (LLM generated):**

```text
Q_{t+1}(i) = Q_t(i) + α ∗ [R_t − Q_t(i)] (prediction error) (Methods 2.5 'Computational modeling', p. 4)
```

**Social term (LLM generated):**

```text
Same update with condition-specific α: 'we fitted ... the Self, Other, and No One conditions separately, using a standard Rescorla-Wagner reinforcement learning model' (Methods 2.5, p. 4); no explicit social term inside the equation
```

**Social parameter(s):** α_other — learning rate for the Other (prosocial) condition, indexing how quickly participants update stimulus values when outcomes benefit an unknown other. Lower α_other (more integration across trials) was associated with better prosocial learning and higher cognitive empathy.

**Social parameter, fitted value:** α_other

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW 1-learning-rate | Rescorla-Wagner | 2 | BIC |
| RW 2-learning-rates (separate for gains/losses) | Rescorla-Wagner | 3 | BIC |

**Comparison metric:** BIC

**Fitting method:** individual-level-fit (MAP estimation with weakly informative priors per subject per condition)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — GLM with parametric modulators from RL model: expected value at choice onset, prediction error at outcome onset.

**Analysis type:** ROI (primary hypotheses tested in a priori anatomical ROIs: bilateral ventral striatum, vmPFC, sgACC, with SVC-FWE correction; whole-brain results reported in supplemental tables)

**Contrasts:**

- Conjunction: PE Self ∩ PE Other ∩ PE No One (vmPFC, VS, sgACC)
- Self PE > Other PE (left ventral striatum: Z = 4.37, p < .001 SVC-FWE)
- Other PE > Self PE (no significant voxels in ROIs at group level)
- Other PE > Self PE × Age linear (vmPFC: Z = 4.95, p = .004 SVC-FWE)

**Key regions:** VS, striatum, vmPFC, mPFC, ACC, sgACC

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| vmPFC | -9 | 44 | -11 |
| L ventral striatum | -9 | 11 | -11 |
| R ventral striatum | 12 | 14 | -8 |
| L sgACC | -6 | 14 | -8 |
| R sgACC | 6 | 17 | -8 |
| R sgACC | 9 | 8 | -14 |
| L ventral striatum | 12 | 11 | -11 |
| vmPFC | -15 | 50 | 8 |

## Study methodology, limitations and future directions

**Study design:** experiment (within-task beneficiary condition (Self vs Other vs No One) in a probabilistic reinforcement learning task; age treated as continuous cross-sectional covariate)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=15.64 (SD=4.18))

**Sample size:** N = 74 (39 female; age range 9.03-21.77 years, M = 15.64, SD = 4.18); all fMRI. Two participants excluded from original 76 (psychiatric diagnosis, scanner discomfort). Four participants missing one run.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were compared across beneficiary conditions (lower for Self than Other/No One) and across age (decreasing more steeply for Other), and learning rate for Other correlated with cognitive empathy.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Prosocial learning was restricted to unknown others and participants did not meet these others
- it would be interesting to extend to other beneficiaries (friends, family)
- the No One condition showed an intermediate pattern that is difficult to interpret
- the study used separate learning rates per condition rather than formally testing whether different parameters are needed across conditions
- cross-sectional design
- narrower age range (9-21) may have limited ability to detect quadratic effects

**Future directions (from the paper):**

- However, longitudinal studies are more powerful and essential for examining the true developmental trajectories of prosocial learning.
- Future studies could more explicitly assess several social-cognitive skills, strategies, and motivations along with a prosocial learning task to examine what behavioral mechanisms rely most on adolescents' prosocial learning.
- Future studies are needed to assess whether age-related improvements in learning performance may be more strongly related to strategic learning differences (e.g., model-based versus model-free learning).
- Future studies should further examine whether such differences between beneficiaries are also visible in prosocial learning and whether this affects the concurrent neural tracking of PEs.
- Future studies should further examine the influence of reinforcement structures (e.g., gains/losses versus gains/no-gains) on observed age-related differences in reinforcement learning.
- It may have been more salient to include a confederate, as used in previous studies on prosocial learning in which participants played for a stranger who they met prior to the experimental task.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params mean fitted values: MEDIUM confidence — referenced to Supplementary Table S1, not accessible (no supplement file found)
- coordinates_peak hemisphere labeling: LOW confidence — x = 12 labeled as "left" ventral striatum in Self > Other PE contrast appears inconsistent
- social_param: MEDIUM confidence — no dedicated social parameter in the model; α_other is simply the learning rate fit to the Other condition, not a parameter that explicitly encodes social information

## Task figure

![Task figure](../task_figures/ad11fe61eb364c4c2.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ad11fe61eb364c4c2_s1` · [Open this study on the review website](../index.html#paper/westhoff2021a)
