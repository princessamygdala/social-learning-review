# Koban et al. (2023)

**Brain mediators of biased social learning of self-perception in social anxiety disorder**

Koban, L., Andrews-Hanna, J. R., Ives, L., Wager, T. D., & Arch, J. J. (2023). Brain mediators of biased social learning of self-perception in social anxiety disorder. *Translational Psychiatry*, *13*, 292. https://doi.org/10.1038/s41398-023-02587-z

2023 · peer-reviewed journal · [DOI: 10.1038/s41398-023-02587-z](https://doi.org/10.1038/s41398-023-02587-z) · [code/repository](https://github.com/canlab)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: code available, fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Healthy participants updated self-evaluation and mood preferentially from positive feedback, and socially anxious participants lost that asymmetry and were moved more by negative feedback. Responses in salience and frontoparietal regions mediated the effect while ventromedial prefrontal responses were associated with buffering it, indicating that self-esteem is maintained by a learning bias that is weakened in social anxiety rather than by an insensitivity to criticism.

**Research question (LLM generated):** Whether social anxiety disorder involves a biased use of others' evaluative feedback when updating beliefs about oneself, and what mediates it.

**Study focus (LLM generated):** Social approval learning; biased social learning of self-perception in social anxiety disorder. How positive versus negative social feedback alters self-evaluation and state self-esteem, and how these processes differ in SAD versus healthy controls.

**Task description:** Participants prepared and delivered a 3-minute speech in an fMRI scanner, believing two judges would evaluate them. Across 52 trials, they rated their own performance on evaluative statements, received (manipulated) judge feedback, and rated their state self-esteem; approximately 20 minutes later, they re-rated themselves on the same statements without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (judges' evaluative feedback); social feedback mismatch between judges' rating and own self-evaluation |
| Target (learns about) | Self; own speech performance evaluation and state self-esteem |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Feeling_Self(0) (initial value), α_SelfPos, α_SelfNeg |
| θ, social parameter | alpha_SelfPos |
| Y, fit to | self-report ratings (state self-esteem VAS ratings across 52 trials) |

## Computational level

**Players:** Single agent (participant), multi-target (2 confederate judges)

**Agent constellation:** Group [medium confidence] (Two confederate judges evaluate the participant's speech together and their feedback is presented as a single undifferentiated 'judges' feedback' stream per trial (not attributed/tracked separately per judge), so this is coded as simultaneous exposure to multiple others (Group) rather than a single dyadic target; feedback itself is one-way (no interactive exchange back to the judges).)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Modulators and contexts of learning; Social approval and self-esteem; Self-efficacy and ability beliefs; Evaluative feedback from an agent; Stress and threat inductions

**Agent goal:**

- Prediction: Anticipating how the judges would rate one's own speech performance on each evaluative statement; the signed mismatch between the judges' rating and the participant's own prior self-evaluation acts as the prediction error driving updating.
- Evaluation: Updating self-evaluation of speech performance ('self-evaluation updating') and state self-esteem ('affective updating') as a function of positive versus negative feedback, with separate positive and negative learning rates.

**Partner type:** human (Two confederate 'judges' in the control room, one introduced in person in a lab coat before the speech; their feedback was experimentally manipulated.)

**Setting:** lab

**Stimuli:** Evaluative text statements about speech performance (e.g., "appeared confident, " "seemed nervous"), visual analogue scale ratings, judge feedback displayed as a second cursor on the same VAS

### Main results and effect sizes

- Group x valence interaction on social influence bias: SAD updated self-evaluation more from negative than positive feedback compared to HC (t(37.7) = 2.52, p = 0.016, Cohen's d = 0.77)
- SAD negative feedback influence > HC negative feedback influence (t(35.4) = 2.15, p = 0.039, Cohen's d = 0.65)
- Group x valence interaction on affective updating learning rates (t(25.0) = 2.75, p = 0.011, Cohen's d = 0.84)
- HC positive updating bias: difference between alpha_SelfPos vs alpha_SelfNeg (t(22) = 3.91, p < 0.001, Cohen's d = 0.82)
- SAD initial self-esteem lower than HC (t(35.0) = 2.40, p = 0.022, Cohen's d = 0.73)
- Correlation between affective updating bias and social influence bias (r = 0.54, p = 0.00014; partial r = 0.46, p = 0.0017 controlling for group)
- FPN response to feedback: HC > SAD (t(29.9) = 2.23, p = 0.034, Cohen's d = 0.79)
- FPN modulation by valence: HC > SAD (t(29.9) = 2.11, p = 0.043, Cohen's d = 0.75)
- FPN response correlated with learning bias (Spearman's r = 0.42, p = 0.017)
- FPN valence modulation correlated with positive learning (Spearman's r = 0.46, p = 0.008)

**Effect sizes:**

- Cohen's d = 0.77 (group x valence social influence); d = 0.84 (group x valence affective updating); d = 0.82 (HC positive updating bias); d = 0.79 (FPN group difference); d = 0.75 (FPN valence group difference); r = 0.54 (updating bias correlation); Spearman's r = 0.42, 0.46 (FPN-learning correlations)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (judges/confederates) [social] |
| Source content | outcome (evaluative feedback on speech performance — positive vs. negative mismatch relative to self-evaluation) [social] |
| Target type | self [social] |
| Target content | state (self-evaluation of performance; state self-esteem) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 2 learning rates: alpha_SelfPos (positive APE), alpha_SelfNeg (negative APE); initial Feeling_Self as free parameter. Feeling_Self(t) = Feeling_Self(t-1) + alpha * APE, where APE = V_Feedback(t) - Feeling_Self(t-1)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_SelfPos [S]: Learning rate for positive affective prediction errors (positive social feedback). HC showed higher values than SAD (HC positive bias: d = 0.82).
- alpha_SelfNeg [S]: Learning rate for negative affective prediction errors (negative social feedback).
- Feeling_Self(0): Initial value of state self-esteem. SAD lower than HC (d = 0.73).
- Note: Exact mean fitted parameter values not reported in main text or supplement.  Additionally, for the social influence analysis (GLM, not RL model):
- beta_pos: Weight for positive feedback mismatch on T2 self-evaluation
- beta_neg: Weight for negative feedback mismatch on T2 self-evaluation

**Update rule (LLM generated):**

```text
Feeling_Self(t) = Feeling_Self(t − 1) + { α_SelfPos · APE for APE > 0; α_SelfNeg · APE for APE < 0 }, where APE = V_Feedback(t) − Feeling_Self(t − 1) (Methods, 'Computational modeling of affective updating', p. 3)
```

**Social term (LLM generated):**

```text
APE = V_Feedback(t) − Feeling_Self(t − 1), where V_Feedback(t) is 'the valence of the judges' feedback in the current trial' (Methods, p. 3)
```

**Social parameter(s):** alpha_SelfPos and alpha_SelfNeg — learning rates governing how strongly positive versus negative social feedback prediction errors update state self-esteem. The difference (alpha_SelfPos - alpha_SelfNeg) captures the affective updating bias, which is positive in HC and absent/reversed in SAD.

**Social parameter, fitted value:** alpha_SelfPos = 0.82

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW with 1 learning rate | Rescorla-Wagner | 2 | BIC |
| RW with 2 learning rates (positive/negative) | Rescorla-Wagner | 3 | BIC |

**Comparison metric:** BIC

**Fitting method:** individual-level-fit (fmincon in MATLAB Optimization Toolbox, minimizing sum of squared errors between modeled and observed self-esteem time course)

**Fitted data:** self-report ratings (state self-esteem VAS ratings across 52 trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + multilevel mediation analysis

**Analysis type:** both (whole-brain mediation analysis + ROI analysis using canonical FPN mask from Yeo et al., 2011)

**Contrasts:**

- Path a: Brain activity related to positive vs. negative feedback mismatch (parametric modulator for delta-Eval)
- Path b: Brain activity related to changes in self-evaluation (T1 to T2), controlling for Path a
- Path ab (mediation): Brain activity mediating effect of feedback mismatch on self-evaluation changes
- Conjunction of Paths a, b, and ab
- Correlation with individual learning bias (positive - negative)
- Group difference (HC > SAD) in overall feedback response
- Group difference (HC > SAD) in valence-modulated feedback response (positive > negative delta-Eval)
- FPN mask response to feedback (HC > SAD)
- FPN mask modulation by valence (HC > SAD)

**Key regions:** striatum, vmPFC, mPFC, dmPFC, dlPFC, dACC, ACC, AI, precuneus, parietal

### Peak coordinates (MNI)

unavailable — not in main text or supplement. The paper reports whole-brain maps (Fig. 3) but does not provide a table of peak MNI coordinates in either the main text or the supplementary materials.

## Study methodology, limitations and future directions

**Study design:** experiment (positive vs negative social feedback (feedback-mismatch valence) after a public-speaking stressor; group comparison SAD vs healthy controls)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** clinical (18–40)

**Sample size:** N = 44 (21 SAD, 23 HC); fMRI subsample N = 32 (16 SAD, 16 HC); ages 18-40, M = ~23.6; predominantly white

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "The data analysis plan was not preregistered")

**Role of modeling:** outcome / biomarker (Controls showed a positive updating bias (alpha_pos>alpha_neg) whereas SAD showed a negative bias; a group x valence interaction in learning rates distinguished the two groups.)

**Code / repository:** [https://github.com/canlab](https://github.com/canlab)

**Limitations (from the paper):**

- Sample was relatively small and predominantly white, findings should be replicated in larger and more diverse samples
- the speech and feedback paradigm was a robust stressor especially for socially anxious individuals and acute threat generally reduces reward and increases punishment sensitivity, so it remains an open question whether acute stress evocation contributed to or enhanced group differences in self-related learning biases
- future research should test whether learning biases are stronger for evaluative statements individuals are most concerned about and for negative compared to positive statements

**Future directions (from the paper):**

- Our sample was relatively small and predominantly white, and thus our findings should be replicated in larger and more diverse samples.
- Future studies could also test this experimental paradigm in other anxiety disorders and investigate whether the present findings are specific to SAD or generalizable across different internalizing disorders when using disorder-relevant task content.
- It remains an open question whether the acute stress evocation may have contributed to or enhanced group differences in self-related learning biases.
- Future research should also test whether learning biases are stronger for evaluative statements that individuals are most concerned about and for negative compared to positive statements.
- Future studies could evaluate the effect of therapeutic interventions on self-related learning, for example by testing whether interventions such as psychoeducation, cognitive-behavioral therapy, medication, or self-compassion interventions reduce negative behavioral and frontoparietal biases.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: LOW — No peak coordinate table in main text or supplement; only whole-brain map figures provided
- model_params (mean fitted values): MEDIUM — Exact numerical values for alpha_SelfPos and alpha_SelfNeg not reported, only depicted in bar graphs (Fig. 2B)
- wc_guidelines rule 8: MEDIUM — Example subject time courses shown but no formal posterior predictive check

## Task figure

![Task figure](../task_figures/a95540e306d318922.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a95540e306d318922_s1` · [Open this study on the review website](../index.html#paper/koban2023a)
