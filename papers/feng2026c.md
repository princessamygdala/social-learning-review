# Feng et al. (2026), Study 3 of 3

**Interactive representations of power and status signals in learning social hierarchies**

Feng, C., Liu, F., Yang, B., Derrington, E., Luo, Y., Qu, C., & Dreher, J.-C. (2026). Interactive representations of power and status signals in learning social hierarchies. Proceedings of the National Academy of Sciences of the United States of America, 123(35), e2532908123. https://doi.org/10.1073/pnas.2532908123

2026 · peer-reviewed journal article · [DOI: 10.1073/pnas.2532908123](https://doi.org/10.1073/pnas.2532908123)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Studies in this paper: [Study 1](feng2026a.md) · [Study 2](feng2026b.md) · Study 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Social hierarchy learning: how people acquire knowledge about others' status (prestige earned through contribution to collective earnings) and power (unilateral control over reward allocation), and whether the two dimensions are learned as separable, unitary, or interacting representations

**Task description:** Participants were told they formed a five-member team with four same-gender partners and, over repeated trials, chose between two partners: on status trials ('Please vote') they picked the partner to serve as the team's current earner, and feedback revealed whether that partner's prior time-estimation performance earned the team 20 or 5 monetary units. On power trials ('Please guess') they picked which of two partners controlled how the earned payoff was allocated, and feedback revealed whether that partner held allocation power.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partners); trial-by-trial feedback about each partner's contribution to team earnings (status) and about who controlled allocation (power) |
| Target (learns about) | Other (partners); their relative status and relative power |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | tau_p->s, tau_s->p |
| Y, fit to | Choice behavior (binary partner choices on status and power trials) |

## Computational level

**Players:** Single agent (participant) learning about multiple targets (four partners, crossed high/low status x high/low power); pairwise comparisons on each trial

**Agent constellation:** Social structure-hierarchy

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Social hierarchy and status; Competence and reliability as attributes; Trait and impression learning

**Agent goal:**

- Inference: Inferring each of the four partners' latent standing on two orthogonal hierarchy dimensions: status (whether their prior time-estimation performance earned the team 20 or 5 units) and power (whether they hold unilateral control over allocation of the team payoff).
- Evaluation: Maintaining trial-by-trial status and power value estimates for each partner, which are also expressed in post-learning ratings of status, power, likability, friendliness and trustworthiness.
- Action / policy: Selecting, on each pairwise trial, which partner to vote in as the team's earner or to nominate as the power-holder; the winning interactive choice model (M6) places the cross-dimensional interaction (tau_p->s, tau_s->p) at the level of the choice policy rather than at learning or updating.

**Partner type:** artificial (Participants were told they formed a five-member team with four same-gender partners identified by face photographs, but status and power were experimentally crossed and the feedback sequence was preset by the design, so the partners were scripted rather than real interaction partners. The main text does not state this in so many words; the SI Appendix, which would, is not available in the local papers folder.)

**Setting:** lab

**Stimuli:** Face photographs of four same-gender partners (cartoon avatars shown in the figure for illustration only), verbal cues ('Please vote' / 'Please guess'), and binary performance/power feedback with monetary amounts (20 vs 5 units)

### Main results and effect sizes

- Status trials: high-status partners were voted for more often (OR = 2.52, 95% CI [2.34, 2.71]); partners' power also biased the vote (OR = 1.21, 95% CI [1.13, 1.29])
- Power trials: high-power partners were identified more often (OR = 2.42, 95% CI [2.25, 2.60]); partners' status also biased the judgment (OR = 1.09, 95% CI [1.02, 1.17])
- tau_p->s was greater than zero one-tailed only (t(26) = 1.77, 90% CI [0.02, 1.21], Cohen's d = 0.341); tau_s->p showed the same direction but was not reliable (t(26) = 1.29, Cohen's d = 0.248)
- Status value estimates parametrically modulated bilateral mPFC (BA 32/10, t(26) = 4.55, 275 voxels), PCC/precuneus, left STG/MTG, left cuneus and right middle occipital gyrus during status trials
- Power value estimates parametrically modulated bilateral amygdala during power trials (left t(26) = 5.02, 80 voxels; right t(26) = 4.26, 76 voxels), under small-volume correction
- MVPA distinguished status from power estimates in mPFC (AUC = 0.69) and in amygdala (AUC = 0.69)
- Individual tau_p->s scaled with retrosplenial cortex response to power estimates during status trials (BA 31/30, t(25) = 4.45, 751 voxels, cluster-defining threshold P < 0.01); status estimates modulated left RSC during power trials (BA 30, t(26) = 5.29, 187 voxels)

**Effect sizes:**

- OR = 2.52 [2.34, 2.71]; OR = 1.21 [1.13, 1.29]; OR = 2.42 [2.25, 2.60]; OR = 1.09 [1.02, 1.17]; Cohen's d = 0.341 (tau_p->s, one-tailed); Cohen's d = 0.248 (tau_s->p, not reliable); MVPA AUC = 0.69 (mPFC status vs power); MVPA AUC = 0.69 (amygdala power vs status). Cluster-level t values are given in the main text; no effect size is reported for the univariate fMRI clusters.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four team partners) [social] |
| Source content | outcome (status trials: feedback on the chosen partner's time-estimation performance and the resulting team payoff, 20 vs 5 monetary units) and state (power trials: feedback revealing whether the chosen partner held allocation power) [social] |
| Target type | other (each of the four partners) [social] |
| Target content | state (the partner's standing on two hierarchy dimensions, status and power) [social] |

## Algorithmic level

**Winning model:** M6, interactive choice model: separate reinforcement-learning value estimates for status and power, with each trial's choice driven by the task-relevant value plus a weighted contribution of the task-irrelevant value (weights tau_p->s and tau_s->p)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner reinforcement learning (value updating by prediction error) with an additive cross-dimensional term in the choice rule

**Class:** Prediction error learning with multidimensional value integration at the choice/policy stage

**MB / MF / Bayesian:** MF (model-free reinforcement learning with separate value estimates per hierarchy dimension); fitted in a hierarchical Bayesian framework. Exact equations are stated to be in the SI Appendix Methods, which is not held locally, so the algebraic form could not be verified.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Reported in the main text: tau_p->s (weight of power value on choices in status trials) and tau_s->p (weight of status value on choices in power trials). Learning rates and inverse-temperature parameters are implied by the reinforcement-learning family but are not named or given numerically in the main text; the full parameter list and fitted means are stated to be in SI Appendix Table S4, which is not held locally. Greek letters written as words: tau.

**Social parameter(s):** tau_p->s and tau_s->p: cross-dimensional social-influence weights quantifying how much the value estimate on the hierarchy dimension that is irrelevant to the current decision biases choice on the relevant dimension. Both were greater than zero pooled across experiments (tau_p->s: t(98) = 6.59, Cohen's d = 0.663; tau_s->p: t(98) = 6.28, Cohen's d = 0.631). The status and power value estimates themselves are also social quantities.

**Social parameter, fitted value:** tau_p->s, tau_s->p

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 random choice | null/baseline (no learning) | not reported in main text | LOOIC and WAIC weights |
| M2 united learning (one value representation shared by both hierarchy dimensions) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M3 independent learning (separate status and power values) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M4 interactive learning (feedback on one dimension updates both values) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M5 interactive updating (update magnitude on one dimension modulated by the current value of the other) | Rescorla-Wagner reinforcement learning | not reported in main text | LOOIC and WAIC weights |
| M6 interactive choice (separate status and power values, both integrated at choice) - WINNER | Rescorla-Wagner reinforcement learning with cross-dimensional choice weights | not reported in main text | LOOIC and WAIC weights |

**Comparison metric:** Leave-one-out information criterion (LOOIC) and widely applicable information criterion (WAIC), compared via model weights (SI Appendix Fig. S13 and Table S2)

**Fitting method:** Individual-level fit within a group/hierarchical Bayesian scheme (inferred from the use of LOOIC and WAIC weights and of participant-specific parameters as second-level fMRI covariates; the estimation algorithm is not described in the main text and the SI Appendix Methods is not held locally)

**Fitted data:** Choice behavior (binary partner choices on status and power trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors derived from the winning computational model, modeled at choice, response and outcome onsets) plus exploratory MVPA (linear support vector machine, leave-one-subject-out cross-validation)

**Analysis type:** both (whole-brain cluster correction with cluster-defining threshold P < 0.001 and FWE-corrected P < 0.05, plus small-volume correction and MVPA within amygdala and mPFC ROIs defined from a Neurosynth meta-analytic coactivation parcellation, repeated with AAL anatomical masks)

**Contrasts:**

- Parametric modulation by status value estimates during status trials (mPFC, PCC/precuneus, left STG/MTG, left cuneus, right middle occipital gyrus)
- Parametric modulation by power value estimates during power trials (bilateral amygdala, small-volume corrected)
- Status value estimates > power value estimates (mPFC, PCC/precuneus)
- power > status yielded no corrected clusters, only an uncorrected left-amygdala trend
- Parametric modulation by power estimates during status trials, with individual tau_p->s as a group-level covariate (right retrosplenial cortex)
- Parametric modulation by status estimates during power trials (left retrosplenial cortex)
- MVPA decoding of status vs power estimates within mPFC (AUC = 0.69) and within amygdala (AUC = 0.69)
- Prediction-error regressors for status and power are mentioned as included in the GLM, with results reported in SI Appendix Fig. S34, which is not held locally.

**Key regions:** Status value estimates tracked in medial prefrontal cortex and posterior cingulate/precuneus; power value estimates tracked in bilateral amygdala; retrosplenial cortex carried the hierarchy dimension that was irrelevant to the current decision, and its response to power scaled with how strongly power biased status choices. Multivariate patterns in both mPFC and amygdala separated status from power.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| medial prefrontal cortex, bilateral (BA 32/10) | 12 | 40 | -4 |
| left superior/middle temporal gyrus (BA 22) | -46 | -56 | 2 |
| left cuneus (BA 19) | -6 | -88 | 32 |
| right middle occipital gyrus (BA 39) | 34 | -68 | 4 |
| medial prefrontal cortex (BA 32/10, small-volume corrected) | 12 | 36 | -4 |
| posterior cingulate cortex/precuneus (BA 31) | 0 | -32 | 32 |
| left amygdala | -22 | 2 | -20 |
| right amygdala | 26 | 2 | -18 |
| right retrosplenial cortex (BA 31/30), response to power estimates during status trials covarying with tau_p->s | 20 | -56 | 24 |
| left retrosplenial cortex (BA 30), parametric modulation by status estimates during power trials | -16 | -54 | 12 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3 T Siemens Prisma; model-based fMRI with parametric modulators plus exploratory MVPA)

**Population:** Healthy young adults (Chinese university students) (Young adults; mean age 20.52 years, SD 1.80 (exact range not reported))

**Sample size:** N = 30 recruited, 27 analyzed (3 excluded for technical problems during data collection); 9 male, 18 female; mean age 20.52 years, SD 1.80 (Experiment 3)

**Publication type:** peer-reviewed journal article

**Preregistered:** Not reported (no preregistration statement appears in the main text; the SI Appendix was not available to check)

**Code / repository:** not reported

**Limitations (from the paper):**

- The current operational definitions capture specific aspects of hierarchical structure that are commonly used in laboratory paradigms to induce rank differences under controlled conditions, so the findings should be interpreted within these operational boundaries
- the study did not examine whether neural representations of status and power acquired during learning are re-engaged during the advice-taking phase, or whether such reinstatement contributes to behavioral biases
- interpretations of the retrosplenial cortex result remain tentative given that part of the evidence is based on individual-difference analyses with model-derived parameters in a relatively modest fMRI sample, so they should be considered preliminary
- all three experiments included a greater proportion of female than male participants, and future studies using more balanced samples will be important
- the engagement of mPFC/PCC and amygdala should not be interpreted as fixed mappings onto specific psychological constructs or selective representations of status and power
- advice-taking effects were modest

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params: MEDIUM-to-LOW. Only tau_p->s and tau_s->p are named in the main text; learning rates and choice temperatures are inferred from the model family, and no fitted means are available because SI Appendix Table S4 is not held.
- all_models_tested: MEDIUM. Model names and verbal descriptions are from the main text; n_params and per-model fit values are not reported there.
- how_model_fit: MEDIUM. Hierarchical/individual Bayesian estimation is inferred from the use of LOOIC and WAIC weights and from participant-specific parameters entering second-level fMRI analyses; the main text never states the fitting method.
- model_mb_mf: MEDIUM. Classified as model-free from the verbal description of value updating; no equations were available.
- preregistered: MEDIUM. No preregistration statement in the main text; the SI Appendix could not be checked.
- coordinates_peak: MEDIUM. Coordinates are read directly from the main text, but the y coordinate of the PCC/precuneus status cluster is rendered as 'v40' in the text conversion and could not be recovered; every other value is unambiguous.
- wc_rule5: MEDIUM. Parameter recovery is asserted in the main text with a pointer to SI Appendix Table S3 (learning task) and Table S7 (influence task); the tables themselves were not available to verify.

---

Study ID `d556629d2278b3f4a_s5` · [Open this study on the review website](../index.html#paper/feng2026c)
