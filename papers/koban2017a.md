# Koban et al. (2017)

**Social anxiety is characterized by biased learning about performance and the self**

Koban, L., Schneider, R., Ashar, Y. K., Andrews-Hanna, J. R., Landy, L., Moscovitch, D. A., Wager, T. D., & Arch, J. J. (2017). Social anxiety is characterized by biased learning about performance and the self. *Emotion*, *17*(8), 1144–1155. http://dx.doi.org/10.1037/emo0000296

2017 · peer-reviewed journal · [DOI: 10.1037/emo0000296](https://doi.org/10.1037/emo0000296)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Clinical or lesion, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Socially anxious participants revised how they felt about themselves more from negative than from positive evaluation, and this asymmetry rather than the feedback itself distinguished them from controls. The bias tracked trait anxiety, fear of negative evaluation and rumination, and left a mark on self-evaluations long afterwards, suggesting that a valence-asymmetric learning rule applied to the self is part of what maintains social anxiety.

**Research question (LLM generated):** Whether social anxiety involves biased updating of feelings about the self after evaluative feedback from others.

**Study focus (LLM generated):** Social self-esteem learning; biased affective updating from social performance feedback in social anxiety disorder vs. healthy controls.

**Task description:** Participants delivered a speech in front of three confederate judges, then completed a social feedback task in which they rated their own performance on 58 dimensions, received the judges' ratings on the same dimensions, and rated how they felt about themselves and the judges after each trial. Follow-up self-evaluations were collected at 20 min and ~1 year.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (judges); social performance evaluation feedback |
| Target (learns about) | Self; feelings about the self (state self-esteem) and self-evaluated speech performance |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_SelfPos, α_SelfNeg, initial Feeling_Self |
| θ, social parameter | α_SelfPos |
| Y, fit to | self-report ratings (VAS ratings of feelings about self and judges) |

## Computational level

**Players:** Single agent (participant), multi-target (3 confederate judges)

**Agent constellation:** Group (Three confederate judges simultaneously provide performance feedback on each of 58 dimensions after a live speech; multi-source social feedback without any network/hierarchy structure among the judges.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Social approval and self-esteem; Self-efficacy and ability beliefs; Evaluative feedback from an agent

**Agent goal:**

- Prediction: The participant's own rating on each dimension serves as the expectation against which the judges' rating is compared, generating the signed feedback prediction error that drives affective updating.
- Evaluation: Updating how good the participant feels about the self (state self-esteem) and how competent they judge their own speech performance to be, separately for positive and negative feedback.

**Partner type:** human (Three live confederate judges (one positive, one neutral, one negative in demeanor) who watched the speech and produced real ratings; an optimization algorithm selected which judge's rating was shown per item so feedback valence was roughly uniformly distributed.)

**Setting:** lab

**Stimuli:** Text-based evaluative statements (58 speech performance dimensions), VAS ratings from judges, VAS self-ratings

**Keywords:** social anxiety disorder, learning, social emotions, positivity bias, feedback monitoring

### Main results and effect sizes

- Main Results:
- Significant Valence x Rating Type x Group interaction on learning rates (F(1,54) = 16.25, partial η² = 0.23)
- Group x Valence interaction on self-directed affective updating (F(1,54) = 13.55, partial η² = 0.20)
- SAD had significantly higher negative learning rates than HCs for feelings about self (d = 0.93)
- Two-learning-rate model outperformed one-learning-rate model for Feeling_Self (BIC: -712.9 vs. -217.7; d = 1.74)
- Significant feedback valence x group interaction on performance self-ratings across T2 and T3 (F(1,31) = 10.83, partial η² = 0.26)
- Overall influence of judges' feedback on performance self-ratings (F(1,31) = 52.67, partial η² = 0.63)
- Positivity bias difference (α_Self_diff) negatively correlated with trait anxiety (STAI: partial r = -0.46), fear of negative evaluation (FNE: partial r = -0.48), rumination (RRQ: partial r = -0.37), and positively with self-compassion (SCS: partial r = 0.39)
- α_Self_diff negatively correlated with negative affect words in spontaneous thought (partial robust r = -0.37)

**Effect sizes:**

- Main Results:
- Significant Valence x Rating Type x Group interaction on learning rates (F(1,54) = 16.25, partial η² = 0.23)
- Group x Valence interaction on self-directed affective updating (F(1,54) = 13.55, partial η² = 0.20)
- SAD had significantly higher negative learning rates than HCs for feelings about self (d = 0.93)
- Two-learning-rate model outperformed one-learning-rate model for Feeling_Self (BIC: -712.9 vs. -217.7; d = 1.74)
- Significant feedback valence x group interaction on performance self-ratings across T2 and T3 (F(1,31) = 10.83, partial η² = 0.26)
- Overall influence of judges' feedback on performance self-ratings (F(1,31) = 52.67, partial η² = 0.63)
- Positivity bias difference (α_Self_diff) negatively correlated with trait anxiety (STAI: partial r = -0.46), fear of negative evaluation (FNE: partial r = -0.48), rumination (RRQ: partial r = -0.37), and positively with self-compassion (SCS: partial r = 0.39)
- α_Self_diff negatively correlated with negative affect words in spontaneous thought (partial robust r = -0.37)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (judges/confederates) [social] |
| Source content | outcome (performance evaluation feedback on VAS) [social] |
| Target type | self [social] |
| Target content | state (affective state; feelings about the self / state self-esteem) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 2 learning rates (α_pos, α_neg) + initial feeling state value; Feeling_Self(t) = Feeling_Self(t-1) + α * APE, where APE = V_Feedback(t) - Feeling_Self(t-1), separate α for positive vs. negative APE

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_SelfPos [S]: Learning rate for positive affective prediction errors (feelings about self). Mean fitted values: SAD = 0.22 (STE 0.07), HCs = 0.34 (STE 0.06)
- α_SelfNeg [S]: Learning rate for negative affective prediction errors (feelings about self). Mean fitted values: SAD = 0.27 (STE 0.05), HCs = 0.06 (STE 0.04)
- Initial Feeling_Self: Initial value of feeling about self (constrained 0-1)
- α_JudgesPos: Learning rate for positive APE (feelings about judges)
- α_JudgesNeg: Learning rate for negative APE (feelings about judges)
- Initial Feeling_Judges: Initial value of feeling about judges (constrained 0-1)

**Update rule (LLM generated):**

```text
Feeling_Self(t) = Feeling_Self(t − 1) + {α_SelfPos APE for APE > 0; α_SelfNeg APE for APE < 0}, with APE = V_Feedback(t) − Feeling_Self(t − 1) (Method, 'Model fitting (affective updating)', p. 1148)
```

**Social term (LLM generated):**

```text
APE = V_Feedback(t) − Feeling_Self(t − 1), where V_Feedback(t) is the judges' performance rating on trial t (Method, p. 1148)
```

**Social parameter(s):** α_SelfPos and α_SelfNeg — learning rates for integrating positive vs. negative social performance feedback into feelings about the self. The difference (α_Self_diff = α_SelfPos - α_SelfNeg) indexes the positivity/negativity bias in social self-esteem updating.

**Social parameter, fitted value:** α_SelfPos = 0.22

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1-learning-rate RW (Feeling_Self) | Rescorla-Wagner | 2 | BIC |
| 2-learning-rate RW (Feeling_Self) | Rescorla-Wagner | 3 | BIC |
| 1-learning-rate RW (Feeling_Judges) | Rescorla-Wagner | 2 | BIC |
| 2-learning-rate RW (Feeling_Judges) | Rescorla-Wagner | 3 | BIC |

**Comparison metric:** BIC

**Fitting method:** individual-level-fit (Matlab Optimization toolbox, minimizing sum of squared errors)

**Fitted data:** self-report ratings (VAS ratings of feelings about self and judges)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** mixed (valence of social performance feedback from judges (positive vs negative mismatch), with a cross-sectional SAD vs healthy-control group comparison)

**Field of study:** Cognitive science

**Method:** behavioral

**Population:** mixed (18–40)

**Sample size:** N = 56 (21 SAD, 35 HC); ages 18–40; T3 follow-up: N = 33 (14 SAD, 19 HC after exclusion of 1 SAD outlier). Predominantly female in SAD group (19/21 female).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were compared between groups: SAD participants had significantly higher negative learning rate for self-feelings than controls, who showed a positivity bias (higher positive than negative rate); the positivity bias was absent/reversed in SAD.)

**Code / repository:** not reported

**Limitations (from the paper):**

- We cannot make claims regarding the specificity of the present findings for SAD versus their generalizability across a wider range of psychological disorders"
- "questionnaire measures related to anxiety and to ruminative and depressive tendencies were associated with a reduced positivity bias, which thus may be characteristic of anxiety and affective disorders more broadly"
- "we cannot completely rule out some of its residual effects [regression to the mean]"
- "the follow-up time period (T3) was nonstandardized (ranging between 7 and 16 months)"
- "the present sample was not perfectly matched with regard to demographics and only included two male participants with diagnosed SAD

**Future directions (from the paper):**

- identify which degree of positivity bias is optimal for healthy self-image
- investigate links among biased learning rates, spontaneous thoughts, stress reactivity
- assess interventions targeting biased social learning for SAD
- test whether learning biases occur independently of attentional biases
- assess gender differences in better-matched groups
- employ computer-generated ratings for experimental control

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `wc_guidelines` rule 3 (simulation): LOW — no mention of simulation anywhere in text
- `wc_guidelines` rule 8 (validation): LOW — no posterior predictive check mentioned
- Supplement not accessible (referenced at http://dx.doi.org/10.1037/emo0000296.supp) — supplement .txt file not found in papers folder

## Task figure

![Task figure](../task_figures/aed34e7341d5fced8.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aed34e7341d5fced8_s1` · [Open this study on the review website](../index.html#paper/koban2017a)
