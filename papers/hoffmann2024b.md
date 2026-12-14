# Hoffmann et al. (2024), Study 2 of 2

**Lack of optimistic bias during social evaluation learning reflects reduced positive self-beliefs in depression and social anxiety, but via distinct mechanisms**

Hoffmann, J. A., Hobbs, C., Moutoussis, M., & Button, K. S. (2024). Lack of optimistic bias during social evaluation learning reflects reduced positive self-beliefs in depression and social anxiety, but via distinct mechanisms. Scientific Reports, 14, 22471. https://doi.org/10.1038/s41598-024-72749-6

2024 · peer-reviewed journal · [DOI: 10.1038/s41598-024-72749-6](https://doi.org/10.1038/s41598-024-72749-6)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hoffmann2024a.md) · Study 2

Tags: preregistered, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the associations of depression and social anxiety with reduced optimistic bias in social evaluation learning, and their computational mechanisms, replicate in a preregistered online sample.

**Study focus (LLM generated):** Social evaluation learning: how people learn whether an evaluator likes or dislikes them (self-referential) or a fictional other (other-referential), and how the resulting optimistic bias and its underlying trait beliefs relate to depression (PHQ-9) and social anxiety (BFNE). This row is the Preregistered dataset, a new online replication study.

**Task description:** The same Social Evaluation Learning Task was administered online: on each trial participants chose between a positive and a negative social-evaluative word to predict how a computer evaluated either themselves or a fictional other person, then received 'correct'/'wrong' feedback, with a 0-10 liking rating at the end of each block. Feedback contingencies were fixed at 80% (positive 'Like' rule), 50% ('neutral' rule) and 20% (negative 'Dislike' rule) across 32-trial blocks totaling 192 trials, with participants completing all self-referential or all other-referential conditions first and rule order randomized.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (automated evaluator); binary approval/disapproval feedback on the chosen evaluative word |
| Target (learns about) | self (how positively the evaluator regards oneself) and, in a separate condition, a fictional other person |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | λ (updating rate), η (memory decay rate), b_Self, b_Other |
| Y, fit to | choice behavior (trial-by-trial binary choice between the positive and the negative evaluative word) |

## Computational level

**Players:** Single agent (participant); two learning targets across conditions (the self, and one fictional other person); the evaluator delivering feedback is an automated computer program, not a live partner

**Agent constellation:** Individual

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Mentalizing and social inference; Affective, moral and prosocial learning; Social approval and self-esteem; Evaluative feedback from an agent; Trait and impression learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting on each trial whether the computer evaluates the self (or the fictional other) with a positive or a negative social-evaluative word, given probabilistic correct/wrong feedback.
- Inference: Inferring how much the computer likes the self or the other (belief strength Q(a, s) with trait priors b_Self and b_Other; end-of-block 0-10 liking rating).
- Rule acquisition: Acquiring the block's evaluative rule ('I am liked' 60-80% positive, 'I am disliked' 20-40%, or neutral 50%), measured as errors to criterion before eight consecutive rule-congruent responses.

**Partner type:** artificial (The evaluator is 'the computer', which delivers correct/wrong feedback on the participant's prediction of whether it likes the self or a fictional other according to a probabilistic Like/Dislike/neutral rule; no ostensible human raters.)

**Setting:** online

**Stimuli:** Positive and negative social-evaluative words (trait adjectives), binary 'correct'/'wrong' feedback, and a 0-10 liking rating scale at the end of each block

### Main results and effect sizes

- The optimistic bias replicated and was larger than in the Mega-analysis: participants made fewer errors to criterion on the positive rule than the negative rule (main effect of Rule, partial eta-squared = 0.198), and here the bias was greater for the self than for the other (Rule x Condition, partial eta-squared = 0.016; main effect of Condition, partial eta-squared = 0.009). Mean bias scores: self 4.7 (SD 10.2), other 3.3 (SD 9.1).
- Greater optimistic bias about the SELF again predicted fewer depressive symptoms (standardized beta = -0.10, 95% CI [-0.18, -0.03]) and lower social anxiety (beta = -0.13, 95% CI [-0.20, -0.05]), replicating the Mega-analysis but with attenuated effects. Optimistic bias about the OTHER predicted neither (PHQ-9: beta = -0.02, 95% CI [-0.09, 0.06]; BFNE: beta = 0.07, 95% CI [-0.00, 0.15]).
- Errors to criterion: the social anxiety effect replicated, with higher BFNE associated with fewer errors before learning the negative self rule (beta = -0.12, 95% CI [-0.20, -0.05]) and no association with the positive self rule (beta = 0.03, 95% CI [-0.04, 0.10]). The depression effects were in the same direction as the Mega-analysis but their intervals overlapped zero (self-positive beta = 0.06, 95% CI [-0.01, 0.13]; self-negative beta = -0.07, 95% CI [-0.15, 0.00]).
- The same Decay-Trait Belief S-O belief-updating model was the best belief model here, and belief-updating models again outperformed associative learning models on both AIC and BIC.
- In the winning model, a more positive trait belief about the self (b_Self) again predicted lower depression (beta = -0.11, 95% CI [-0.19, -0.03]) and lower social anxiety (beta = -0.10, 95% CI [-0.18, -0.02]). The depression-updating rate association did NOT replicate (lambda -> PHQ-9 beta = -0.04, 95% CI [-0.11, 0.03]). Decay eta and b_Other predicted neither.
- Effects were systematically weaker than in the Mega-analysis (between-dataset SEM comparisons: bias model delta chi-squared(4) = 10.9, RMSEA = 0.05; errors model delta chi-squared(8) = 21.0, RMSEA = 0.05), although the parameter-symptom relationships did not differ strongly between datasets (delta chi-squared(8) = 14.8, RMSEA = 0.04).
- Per-participant BIC weights favoring the associative over the belief-updating model showed at most a weak relation to social anxiety (r = -.07, 95% CI [-0.14, -0.00]) and none to depression (r = -.01, 95% CI [-0.08, 0.06]).

**Effect sizes:**

- Mixed ANOVA on errors to criterion: Rule partial eta-squared = 0.198; Condition partial eta-squared = 0.009; Rule x Condition partial eta-squared = 0.016. SEM standardized betas (95% CI): optimistic bias self -> PHQ-9 = -0.10 [-0.18, -0.03]; -> BFNE = -0.13 [-0.20, -0.05]; optimistic bias other -> PHQ-9 = -0.02 [-0.09, 0.06]; -> BFNE = 0.07 [-0.00, 0.15]. Errors to criterion -> PHQ-9: self-positive 0.06 [-0.01, 0.13]; self-negative -0.07 [-0.15, 0.00]; other-positive -0.01 [-0.08, 0.06]; other-negative -0.04 [-0.11, 0.04]. Errors to criterion -> BFNE: self-positive 0.03 [-0.04, 0.10]; self-negative -0.12 [-0.20, -0.05]; other-positive -0.08 [-0.15, -0.004]; other-negative 0.03 [-0.04, 0.11]. Model parameters -> PHQ-9: lambda -0.04 [-0.11, 0.03]; eta 0.01 [-0.06, 0.08]; b_Self -0.11 [-0.19, -0.03]; b_Other -0.02 [-0.10, 0.06]. Model parameters -> BFNE: lambda 0.05 [-0.02, 0.12]; eta -0.02 [-0.09, 0.05]; b_Self -0.10 [-0.18, -0.02]; b_Other 0.05 [-0.03, 0.12]. Zero-order correlations (Table A9): b_Self with BFNE r = -.08 [-.15, -.01], with PHQ-9 r = -.12 [-.19, -.05]; lambda with PHQ-9 r = -.03 [-.10, .03]. PHQ-9 and BFNE correlate r = .41 [.35, .47]. BIC-weight correlations: BFNE r = -.07 [-0.14, -0.00]; PHQ-9 r = -.01 [-0.08, 0.06]. Between-dataset comparisons: delta chi-squared(4) = 10.9, RMSEA = 0.05 (bias model); delta chi-squared(8) = 21.0, RMSEA = 0.05 (errors model); delta chi-squared(8) = 14.8, RMSEA = 0.04 (parameter model).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an automated evaluator, described to participants as 'the computer' that evaluates the person in question) [social] |
| Source content | outcome (binary 'correct'/'wrong' feedback on the chosen positive or negative evaluative word, that is, whether that evaluation of the target was endorsed) [social] |
| Target type | joint across blocks - self (self-referential condition) and other (a fictional other person, other-referential condition); the two are separate task conditions, not combined within a block [social] |
| Target content | state (mental state of the evaluator toward the target, that is, 'this evaluator likes / dislikes me' or '...likes / dislikes this other person'); the paper models this as a trait-like belief about how positively the target is viewed [social] |

## Algorithmic level

**Winning model:** Decay-Trait Belief S-O belief-updating model: Q_{t+1}(a, s) = (1 - eta) * Q_t(a, s) + eta + lambda * r_{a, t}, with a logistic choice rule over the difference in accumulated evidence between the positive and negative option plus a state-specific trait-belief term b_{a+, s}, estimated separately as b_Self and b_Other. Four free parameters: lambda, eta, b_Self, b_Other. Fitted means (SE) in this dataset: lambda = .45 (.01), eta = .19 (.01), b_Self = 0.48 (0.04), b_Other = 0.31 (0.03).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Evidence-accumulation belief updating: a leaky evidence integrator with exponential memory decay (evidence decays toward 1, not 0), combined with a logistic/softmax choice rule carrying an additive state-specific bias term. Not Bayesian in the formal sense; no posterior distributions are computed. Contrasted throughout against Rescorla-Wagner-style associative (delta-rule) value learning.

**Class:** Accumulation of social evidence about how positively a target is evaluated, plus a static prior response tendency (trait belief / schema) that biases choice independently of accumulated evidence; explicitly compared against prediction-error value learning as the rival functional account.

**MB / MF / Bayesian:** Belief updating (leaky evidence accumulation; not formally Bayesian, no posterior distributions, fitted by maximum likelihood). The runner-up class, associative learning, is model-free (MF). Neither class is model-based in the standard MB/MF sense; no state-transition model is learned.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Winning belief-updating model (Decay-Trait Belief S-O), fitted means (SE) in the Preregistered dataset: lambda = .45 (.01), updating rate, strength of evidence accrued from each new evaluation; eta = .19 (.01), decay rate of previously accumulated evidence in memory; b_Self [S] = 0.48 (0.04), trait belief in the self-referential condition; b_Other [S] = 0.31 (0.03), trait belief for the fictional other. No inverse-temperature / decision-noise parameter is reported. Best associative model (Confirmation-Positivity S-O), fitted means: lambda_Conf = .53 (.01), lambda_DConf = .31 (.01), b_Self [S] = 0.42 (0.04), b_Other [S] = 0.27 (0.03). Trait beliefs about the self were substantially higher in this online sample than in the Mega-analysis (0.48 vs 0.29).

**Update rule (LLM generated):**

```text
Q_{t+1}(a_{t+1}, s_{t+1}) = (1 − η) Q_t(a_t, s_t) + η + λ r_{a, t} (SI Eq. 3, 'Belief updating models'), with r_{a, t} = 1 if the feedback provides new evidence for action a and 0 if it doesn't; choice: π(a_t; s_t) = 1 / (1 + e^{Q_t(a+, s_t) − Q_t(−, s_t) + b_{a+, s}}) (SI Eq. 1, as printed on p. 11 of the rendered supplement; the .txt garbles it) (Supplementary Information, 'Computational modelling of social evaluative learning', pp. 11-13)
```

**Social term (LLM generated):**

```text
b_{a+, s} in SI Eq. 1, π(a_t; s_t) = 1 / (1 + e^{Q_t(a+, s_t) − Q_t(−, s_t) + b_{a+, s}}): 'a general tendency to select the positive evaluation, that is a positivity bias (or a positive trait belief in belief updating)', estimated separately for the self-referential (b_Self) and other-referential (b_Other) condition in the winning Decay Trait Belief S-O model; the feedback r_{a, t} is the computer's social evaluation of the self or the other (SI pp. 11-12)
```

**Social parameter(s):** b_Self [S] - trait belief (positivity bias) in the self-referential condition: a static, evidence-independent tendency to choose the positive evaluative word when learning how an evaluator regards oneself, interpreted by the authors as an activated positive self-schema. It was the only parameter to predict both depression and social anxiety in this dataset. b_Other [S] is its counterpart for the fictional other and predicted neither. lambda and eta are not valence- or referent-specific in the winning model, and neither predicted symptoms here.

### Model comparison

- The full 22-model initial search and the six-competitor-per-class evaluation step were run on the Mega-analysis dataset (see the Mega-analysis row for the complete list). In this dataset the final competitor models of both classes were re-estimated and re-compared (SI Figure A7 panels B and D), reproducing the same ordering: belief-updating models beat associative learning models on both AIC and BIC, the Decay-Trait Belief S-O model was the best belief-updating model, and the Confirmation-Positivity S-O model (lambda_Conf = .53, lambda_DConf = .31, b_Self = 0.42, b_Other = 0.27) was the best associative model. As in the Mega-analysis, models proposing a changeable initial belief were not favored (belief-updating AIC weight M = .38, SD = .24 with initial bias vs M = .62, SD = .24 without
- BIC weight M = .06, SD = .14 vs M = .94, SD = .14).

**Comparison metric:** AIC and BIC, plus per-participant AIC and BIC model weights, reported as differences from the baseline Simple RL model. Additionally, per-participant BIC weights comparing the best associative against the best belief-updating model were correlated with symptom scores to test whether learning style itself tracks psychopathology.

**Fitting method:** individual-level-fit; maximum likelihood estimation minimizing the deviance -2LL per participant

**Fitted data:** choice behavior (trial-by-trial binary choice between the positive and the negative evaluative word)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this paper)

**Key regions:** N/A (no neuroimaging in this paper)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural, online (unsupervised remote testing via Prolific, administered through online survey and experiment software). No neuroimaging.

**Population:** general population, online (UK residents recruited via Prolific), unselected for symptoms, spanning subclinical to clinical-range depression and social anxiety (18-65 years; mean 35.1 (SD 12.6))

**Sample size:** N = 807 analyzed. 1062 recruited via Prolific (UK residents aged 18-65, native English speakers, 5 or more prior Prolific studies with 98% or higher acceptance rate); 836 (79%) completed the full study; 5 (0.6%) excluded for failed attention checks and 24 (3%) for technical errors. 455 female (56.7%), 348 male (43.3%); mean age 35.1 (SD 12.6); 86.5% White; 64.9% employed. PHQ-9 M = 6.8 (SD 5.3), BFNE M = 37.9 (SD 11.0); 25.3% at or above the PHQ-9 cut-off of 10.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes - pre-registered on the Open Science Framework (study https://osf.io/ke3d5; hypotheses https://osf.io/r3peu), with materials, data and code publicly available (https://osf.io/utyw5/). The authors state openly that hypothesis H2.2 had to be reformulated after model selection, because the winning belief-updating model did not separate updating rates for self and other.

**Code / repository:** not reported

**Limitations (from the paper):**

- Our study design was not suited to determine causal relationships
- whilst we found strong evidence of a cross-sectional relationship between social evaluation learning, depression, and social anxiety, we limited the assessment of social anxiety to fear of negative evaluation, whereas social anxiety is characterized by a high general fear of evaluation, often measured as fear of positive and negative evaluation
- it is possible that social cognitive processes are symptomatic as well as perpetuating of these disorders (feedback loops), and future longitudinal and interventional research is required to dissect this possibly circular causality
- psychopathological traits showed a weaker association to social evaluation learning in the Preregistered dataset compared to our Mega-analysis
- some studies within the Mega-analysis used extreme group designs and selectively recruited individuals with very high or low levels of symptoms which may contribute to larger effect estimates
- we changed the methodology from lab-based assessment in the Mega-analysis to online assessment in the Preregistered study
- although cognitive testing across lab and online settings has been claimed to produce comparable results, remote participants may report more often depressive symptoms or get more easily distracted
- demographic differences and recruitment policies may also play a role
- further research optimizing cognitive online tasks for depressed and socially anxious individuals would be helpful in contextualizing our results
- future research may seek to replicate our findings in independent studies and generalize these insights across different research paradigms studying social evaluation learning and different measures of social anxiety and depressive symptoms

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule8 = Partial (MEDIUM): Figure 5, the posterior-predictive-style comparison of model-predicted against observed learning curves, does not state which dataset it uses, so the check cannot be confirmed for this dataset specifically; model comparison itself (SI Figure A7 panels B and D) was definitely re-run here. | all_models_tested (MEDIUM): the full model search was run on the Mega-analysis; SI Figure A7 panels B and D show the final competitors re-fit here, but the figure is an image and the individual model names and fit values could not be read from the text extraction. | winning_model choice-rule equation (MEDIUM): the softmax in main-text Equation 1 is garbled in the text extraction of the PDF, so the exact sign convention could not be verified; the structure (logistic function of the evidence difference plus an additive trait-belief term) is unambiguous. | model_mb_mf (MEDIUM): the MB/MF distinction does not map cleanly onto this model; the label given describes what the model actually is. | learning_mode target type (MEDIUM): self and other are separate blocked conditions within the same task, marked here as spanning both rather than as a joint target. | main_result BFNE BIC-weight correlation (LOW): reported as r = -.07, 95% CI [-0.14, -0.00], an interval touching zero; treat as null.

---

Study ID `503971b7bfbeceb21_s2` · [Open this study on the review website](../index.html#paper/hoffmann2024b)
