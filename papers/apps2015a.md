# Apps et al. (2015)

**Vicarious reinforcement learning signals when instructing others**

Apps, M. A. J., Lesage, E., & Ramnani, N. (2015). Vicarious reinforcement learning signals when instructing others. *The Journal of Neuroscience*, *35*(7), 2904–2913. https://doi.org/10.1523/JNEUROSCI.3669-14.2015

2015 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.3669-14.2015](https://doi.org/10.1523/JNEUROSCI.3669-14.2015)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Teaching involves running a model of the learner. The instructor, who has nothing left to learn, nonetheless carries signals corresponding to the student's expected value and to the signed error in the student's prediction, kept separate from signals for the instructor's own knowledge of the right answer. Vicarious prediction error thus provides a mechanism for monitoring what another person knows, which is a prerequisite for instructing them.

**Research question (LLM generated):** Whether someone instructing another person tracks that learner's expectations and errors using the prediction-error machinery normally engaged when learning for oneself.

**Study focus (LLM generated):** Teaching / instructing others - vicarious prediction-error signals in an instructor monitoring another agent's pre-programmed trial-and-error learning; the participant delivers evaluative feedback and does not learn

**Task description:** Participants (teachers) had pre-learned arbitrary stimulus-response associations and then monitored a student's (confederate's) trial-and-error learning of the same associations inside an fMRI scanner, providing positive or negative feedback on each trial. The student's responses were actually pre-programmed computer-controlled replays of a pilot participant.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (student's observable responses/actions) and own expert knowledge of correct associations (world). Source: other + world. |
| Target (learns about) | Other's learning state — student's predictions and prediction errors about stimulus-response associations. Target: other (student's mental state/knowledge). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), λ (asymptotic value of correct action), β (inverse temperature) |
| Y, fit to | Choice behavior (student's action selections) |

## Computational level

**Players:** Single agent (teacher/participant in scanner), dyadic (confederate student outside scanner; actually computer-controlled)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant (teacher) monitors a confederate 'student' making trial-by-trial responses and delivers positive/negative feedback to them within the same session, a bidirectional teacher-student exchange structure; however, the 'student' was in fact computer-generated/pre-recorded from a pilot participant (teacher was deceived into believing the student was a live, naive partner), so the live-interactivity is nominal rather than reactive in real time.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Belief and knowledge inference

**Agent goal:**

- Prediction: Computing, at the time of the student's response, the discrepancy between the student's predicted associative value of the chosen action and the true value known to the teacher, i.e. a vicarious prediction error.
- Inference: Inferring what the student currently knows about each of the ten arbitrary cue-response associations from their observed responses.
- Evaluation: Evaluating whether the observed student response was correct or incorrect against the pre-learned correct association, in order to select which feedback to deliver.
- Simulation / planning: Simulating the student's Rescorla-Wagner value estimates and softmax action selection in order to anticipate which response the student would make on each trial.

**Partner type:** artificial (Teachers were introduced to one of three confederates presented as a naive participant sitting outside the scanner, but every 'student' response they saw was a computer-controlled replay of a fast-learning pilot participant's behavior; debriefing confirmed the deception held.)

**Setting:** lab

**Stimuli:** Abstract colored shape instruction cues (10 cues), four motor response options, pound coin (correct) or crossed-out pound coin (incorrect) feedback images

**Keywords:** cingulate, fMRI, prediction error, reinforcement learning, social, teaching

### Main results and effect sizes

- Main Results:
- ACCg (anterior cingulate gyrus) activity covaried with the PE parameter from the R-W model at time of student's response (MNI 2, 30, 12; Z = 3.17, p < 0.005 SVC)
- ACCg PE signal was better explained by signed PE than unsigned PE or simple error detection parameter (p < 0.01 uncorrected)
- VmPFC activity covaried with student's predicted value parameter (MNI -14, 32, -10; Z = 5.06, p < 0.05 FDR)
- Right short insular gyrus activity covaried with student's predicted value parameter (MNI 48, -4, -2; Z = 4.08, p < 0.05 FDR)
- Teacher's valuation (actual value) covaried with activity in superior frontal sulcus (MNI -20, 32, 46; Z = 5.06, p < 0.05 FDR) and posterior cingulate cortex (MNI -14, -52, 32; Z = 5.57, p < 0.05 FDR)
- No effect sizes reported as Cohen's d, r, or similar standardized metrics; results reported as Z-statistics and p-values from parametric modulation GLM analyses

**Effect sizes:**

- Main Results:
- ACCg (anterior cingulate gyrus) activity covaried with the PE parameter from the R-W model at time of student's response (MNI 2, 30, 12; Z = 3.17, p < 0.005 SVC)
- ACCg PE signal was better explained by signed PE than unsigned PE or simple error detection parameter (p < 0.01 uncorrected)
- VmPFC activity covaried with student's predicted value parameter (MNI -14, 32, -10; Z = 5.06, p < 0.05 FDR)
- Right short insular gyrus activity covaried with student's predicted value parameter (MNI 48, -4, -2; Z = 4.08, p < 0.05 FDR)
- Teacher's valuation (actual value) covaried with activity in superior frontal sulcus (MNI -20, 32, 46; Z = 5.06, p < 0.05 FDR) and posterior cingulate cortex (MNI -14, -52, 32; Z = 5.57, p < 0.05 FDR)
- No effect sizes reported as Cohen's d, r, or similar standardized metrics; results reported as Z-statistics and p-values from parametric modulation GLM analyses

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (student/confederate) [social] |
| Source content | action/policy (student's response choices) [social] |
| Target type | other (student) [social] |
| Target content | state (mental state; student's prediction/knowledge state) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 learning rate alpha; 1 asymptotic value lambda; 1 inverse temperature beta) — fitted to student's behavior, used as parametric regressors in teacher's fMRI analysis

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): fitted value = 0.95 (range 0–1, step 0.05)
- lambda (asymptotic value of correct action): fitted value = 1 (range 0–5, step 0.1; 0 for incorrect response)
- beta (inverse temperature/stochasticity): fitted value = 2.3–2.7 (range 0–5, step 0.1; varied across feedback conditions)
- Initial associative strength: lambda/4 (set given equiprobability of 4 actions)

**Update rule (LLM generated):**

$$
V_a(n+1) = V_a(n) + \eta  x \delta
$$

**Social parameter(s):** No explicitly designated social parameter. The model was a standard R-W model fitted to the student's behavior; the "social" aspect is that the teacher's brain activity was regressed against the model's PE, predicted value, and actual value parameters — treating the teacher as vicariously computing these signals for the student.

### Model comparison

- [{"name": "Rescorla-Wagner with softmax", "family": "Rescorla-Wagner", "n_params": 3, "metric": "maximum likelihood (grid search)"}]
- Note: Only one model was tested. The authors explicitly state that model comparison could not be meaningfully applied because all subjects observed the same (computer-controlled) student behavior.

**Comparison metric:** Maximum likelihood (grid search); no formal model comparison conducted (only 1 model tested)

**Fitting method:** Individual-level-fit (grid search over parameter space using maximum likelihood on student's choice data given teacher's feedback; however, since student behavior was identical across all teachers, parameter variation only arose from teacher feedback errors)

**Fitted data:** Choice behavior (student's action selections)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from R-W model used as first-order parametric modulators in GLM)

**Analysis type:** Both (ACCg analyzed with SVC using 80% probability anatomical mask; whole-brain analyses with FDR correction)

**Contrasts:**

- PE parameter (signed) as parametric modulator of student response event > baseline (ACCg)
- Signed PE > unsigned PE (ACCg, p < 0.01 uncorrected)
- Signed PE > error detection parameter (ACCg, p < 0.01 uncorrected)
- Student predicted value (Va) as parametric modulator > baseline (VmPFC, right insula)
- Actual value (lambda) as parametric modulator > baseline (superior frontal sulcus, PCC)

**Key regions:** caudate, vmPFC, mPFC, ACC, PCC, insula, SFG, VTA

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, vmPFC, insula, PCC/precuneus, dmPFC, hippocampus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| ACCg (PE) | 2 | 30 | 12 |
| VmPFC (student predicted value) | -14 | 32 | -10 |
| Right short insular gyrus (student predicted value) | 48 | -4 | -2 |
| Superior frontal sulcus (actual value) | -20 | 32 | 46 |
| Posterior cingulate cortex (actual value) | -14 | -52 | 32 |
| cerebellar lobule VI | -20 | -38 | 34 |
| VmPFC | 10 | 54 | 12 |
| hippocampus | 36 | -12 | -20 |
| left temporal pole | -56 | -10 | -24 |
| bilateral superior frontal sulcus | 26 | 0 | 42 |
| and -34, -2, 40; PCC | -14 | -22 | 34 |
| intraparietal sulcus | -44 | -38 | 50 |

## Study methodology, limitations and future directions

**Study design:** experiment (controlled teaching paradigm: participant acts as teacher giving feedback to a (computer-controlled) student; single teaching condition (deception))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–32)

**Sample size:** N = 15 (16 scanned, 1 excluded for incomplete session; ages 18–32; 10 female)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A single RL model fit to the (fixed) student's behavior generated PE and value regressors that covaried with the teacher's ACCg (PE), insula and vmPFC (predicted value) activity; no model comparison possible.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the task design was suboptimal for comparing processing of one's own versus others' actions
- the study cannot determine whether ACCg PE signals reflect fictive PEs
- results on individual differences should be interpreted with caution given the low sample size and uncorrected thresholds
- model comparison could not be meaningfully applied to a single subject's data.

**Future directions (from the paper):**

- Whether this PE is signaled by neurons that also signal fictive PEs (PEs for the outcomes of unchosen actions) that have been found in the ACC is yet to be determined.
- These results should be interpreted with caution, given the low sample size for exploring individual differences and that the results are reported at an uncorrected threshold.
- Our design was suboptimal for asking questions about differences in how one's own compared with others' actions are processed in the brain, an issue other studies have used specifically designed tasks to tackle.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: LOW — No standardized effect sizes (Cohen's d, r, etc.) reported; only Z-statistics and p-values from GLM analyses
- social_param: MEDIUM — No explicitly designated social parameter; the social aspect is in the application of a standard model to vicarious processing
- model_comparison_metric: MEDIUM — Only maximum likelihood reported; no formal model comparison conducted
- individual differences results: LOW — Reported at uncorrected threshold with small N

## Task figure

![Task figure](../task_figures/ad1a6e903ea4d2f38.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ad1a6e903ea4d2f38_s1` · [Open this study on the review website](../index.html#paper/apps2015a)
