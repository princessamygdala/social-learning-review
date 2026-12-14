# Hoffmann et al. (2024), Study 1 of 2

**Lack of optimistic bias during social evaluation learning reflects reduced positive self-beliefs in depression and social anxiety, but via distinct mechanisms**

Hoffmann, J. A., Hobbs, C., Moutoussis, M., & Button, K. S. (2024). Lack of optimistic bias during social evaluation learning reflects reduced positive self-beliefs in depression and social anxiety, but via distinct mechanisms. Scientific Reports, 14, 22471. https://doi.org/10.1038/s41598-024-72749-6

2024 · peer-reviewed journal · [DOI: 10.1038/s41598-024-72749-6](https://doi.org/10.1038/s41598-024-72749-6)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](hoffmann2024b.md)

Tags: pharmacological, Clinical or lesion, Pharmacology, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do depression and social anxiety symptoms relate to optimistic bias in social evaluation learning, and whether reduced optimism reflects biased initial self-beliefs or biased feedback updating, tested in a mega-analysis of nine lab studies.

**Study focus (LLM generated):** Social evaluation learning: how people learn whether an evaluator likes or dislikes them (self-referential) or a fictional other (other-referential), and how the resulting optimistic bias and its underlying trait beliefs relate to depression (PHQ-9) and social anxiety (BFNE). This row is the Mega-analysis dataset, a pooled re-analysis of nine previously collected studies from the authors' research group.

**Task description:** In a two-alternative forced-choice probabilistic Social Evaluation Learning Task, participants chose on each trial between a positive and a negative social-evaluative word to predict how a computer evaluated either themselves (self-referential condition) or a fictional other person (other-referential condition), then received 'correct'/'wrong' feedback. Blocks implemented a positive 'Like' rule (positive word correct on 60-80% of trials), a negative 'Dislike' rule (20-40%), and in some studies a 'neutral' rule (50%), and participants rated at the end of each block how much the computer liked the person being learned about (0-10).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (automated evaluator); binary approval/disapproval feedback on the chosen evaluative word |
| Target (learns about) | self (how positively the evaluator regards oneself) and, in a separate condition, a fictional other person |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | λ (updating rate), η (memory decay rate), b_Self (trait belief, self-referential condition), b_Other (trait belief, other-referential condition) |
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

**Setting:** lab

**Stimuli:** Positive and negative social-evaluative words (trait adjectives), binary 'correct'/'wrong' feedback, and a 0-10 liking rating scale at the end of each block

### Main results and effect sizes

- On average participants showed an optimistic bias, making fewer errors to criterion on the positive 'Like' rule than on the negative 'Dislike' rule (main effect of Rule, partial eta-squared = 0.060); the bias did not differ reliably between the self- and other-referential conditions (Rule x Condition, partial eta-squared = 0.002). Mean bias scores: self 2.6 (SD 7.6), other 2.0 (SD 6.6).
- Greater optimistic bias about the SELF predicted fewer depressive symptoms (standardized beta = -0.25, 95% CI [-0.34, -0.15]) and lower social anxiety (beta = -0.19, 95% CI [-0.28, -0.10]). Optimistic bias about the OTHER was unrelated to either (PHQ-9: beta = 0.01, 95% CI [-0.09, 0.10]; BFNE: beta = 0.04, 95% CI [-0.05, 0.13]).
- Decomposing into errors to criterion: higher social anxiety was associated with FEWER errors before learning the negative self rule (beta = -0.17, 95% CI [-0.27, -0.07]) but was unrelated to the positive self rule (beta = 0.09, 95% CI [-0.01, 0.20]). Higher depression was associated with MORE errors on the positive self rule (beta = 0.28, 95% CI [0.19, 0.38]) and marginally fewer on the negative self rule (beta = -0.10, 95% CI [-0.20, -0.00]).
- Belief-updating models fit better than associative learning models on both AIC and BIC, and this ordering replicated across both datasets (Figure A7). The winning model overall was the Decay-Trait Belief S-O belief-updating model.
- In the winning model, a more positive trait belief about the self (b_Self) predicted lower social anxiety (beta = -0.18, 95% CI [-0.27, -0.08]) and lower depression (beta = -0.22, 95% CI [-0.31, -0.13]). A slower updating rate lambda was associated with more depressive symptoms (beta = -0.15, 95% CI [-0.25, -0.05]) but not with social anxiety (beta = -0.06, 95% CI [-0.16, 0.03]). The decay rate eta and the trait belief about the other (b_Other) predicted neither.
- A principal component analysis of model parameters plus descriptive learning measures gave a four-factor solution explaining 86.8% of the variance; b_Self loaded on the same component as the self optimistic bias score (loadings 0.90 and 0.99), confirming that the model attributes the behavioral optimistic bias to the trait-belief parameter rather than to valence-specific learning rates.
- Per-participant BIC weights favoring the associative over the belief-updating model were not consistently related to social anxiety (r = -.03) or depression (r = .08), so 'learning style' itself did not track symptoms.

**Effect sizes:**

- Mixed ANOVA on errors to criterion: Rule partial eta-squared = 0.060; Study partial eta-squared = 0.103; Condition partial eta-squared < .001; Rule x Condition partial eta-squared = 0.002. SEM standardized betas (95% CI): optimistic bias self -> PHQ-9 = -0.25 [-0.34, -0.15]; -> BFNE = -0.19 [-0.28, -0.10]; optimistic bias other -> PHQ-9 = 0.01 [-0.09, 0.10]; -> BFNE = 0.04 [-0.05, 0.13]. Errors to criterion -> PHQ-9: self-positive 0.28 [0.19, 0.38]; self-negative -0.10 [-0.20, -0.00]; other-positive -0.02 [-0.11, 0.08]; other-negative -0.00 [-0.11, 0.10]. Errors to criterion -> BFNE: self-positive 0.09 [-0.01, 0.20]; self-negative -0.17 [-0.27, -0.07]; other-positive -0.03 [-0.13, 0.07]; other-negative 0.03 [-0.07, 0.13]. Model parameters -> PHQ-9: lambda -0.15 [-0.25, -0.05]; eta 0.02 [-0.07, 0.11]; b_Self -0.22 [-0.31, -0.13]; b_Other -0.01 [-0.11, 0.09]. Model parameters -> BFNE: lambda -0.06 [-0.16, 0.03]; eta -0.06 [-0.15, 0.03]; b_Self -0.18 [-0.27, -0.08]; b_Other 0.07 [-0.03, 0.17]. Zero-order correlations (Table A9): b_Self with BFNE r = -.15 [-.24, -.06], with PHQ-9 r = -.25 [-.34, -.15]; lambda with PHQ-9 r = -.14 [-.23, -.04]; b_Other with PHQ-9 r = -.12 [-.24, -.02]. PHQ-9 and BFNE correlate r = .39-.40. Between-dataset SEM comparisons: bias model delta chi-squared(4) = 10.9, RMSEA = 0.05; errors model delta chi-squared(8) = 21.0, RMSEA = 0.05; parameter model delta chi-squared(8) = 14.8, RMSEA = 0.04. PCA: four factors, 86.8% variance explained.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an automated evaluator, described to participants as 'the computer' that evaluates the person in question) [social] |
| Source content | outcome (binary 'correct'/'wrong' feedback on the chosen positive or negative evaluative word, that is, whether that evaluation of the target was endorsed) [social] |
| Target type | joint across blocks - self (self-referential condition) and other (a fictional other person, other-referential condition); the two are separate task conditions, not combined within a block [social] |
| Target content | state (mental state of the evaluator toward the target, that is, 'this evaluator likes / dislikes me' or '...likes / dislikes this other person'); the paper models this as a trait-like belief about how positively the target is viewed [social] |

## Algorithmic level

**Winning model:** Decay-Trait Belief S-O belief-updating model: Q_{t+1}(a, s) = (1 - eta) * Q_t(a, s) + eta + lambda * r_{a, t}, with a logistic choice rule over the difference in accumulated evidence between the positive and negative option plus a state-specific trait-belief term b_{a+, s}, where b is estimated separately as b_Self and b_Other. Four free parameters: lambda (updating rate), eta (memory decay), b_Self, b_Other. Fitted means (SE) in this dataset: lambda = .51 (.01), eta = .19 (.01), b_Self = 0.29 (0.04), b_Other = 0.22 (0.03).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Evidence-accumulation belief updating: a leaky evidence integrator with exponential memory decay (evidence decays toward 1, not 0), combined with a logistic/softmax choice rule carrying an additive state-specific bias term. Not Bayesian in the formal sense; no posterior distributions are computed. Contrasted throughout against Rescorla-Wagner-style associative (delta-rule) value learning.

**Class:** Accumulation of social evidence about how positively a target is evaluated, plus a static prior response tendency (trait belief / schema) that biases choice independently of accumulated evidence; explicitly compared against prediction-error value learning as the rival functional account.

**MB / MF / Bayesian:** Belief updating (leaky evidence accumulation; not formally Bayesian, no posterior distributions, fitted by maximum likelihood). The runner-up class, associative learning, is model-free (MF). Neither class is model-based in the standard MB/MF sense; no state-transition model is learned.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Winning belief-updating model (Decay-Trait Belief S-O), fitted means (SE) in the Mega-analysis: lambda = .51 (.01), updating rate, strength of evidence accrued from each new evaluation; eta = .19 (.01), decay rate of previously accumulated evidence in memory; b_Self [S] = 0.29 (0.04), trait belief in the self-referential condition, a static tendency to choose the positive evaluation when learning how the evaluator regards oneself; b_Other [S] = 0.22 (0.03), the same trait belief for the fictional other. No inverse-temperature / decision-noise parameter is reported for this model; the evidence scale is set by lambda. Best associative model (Confirmation-Positivity S-O), fitted means: lambda_Conf = .57 (.01), lambda_DConf = .37 (.01), b_Self [S] = 0.27 (0.04), b_Other [S] = 0.20 (0.03).

**Update rule (LLM generated):**

```text
Q_{t+1}(a_{t+1}, s_{t+1}) = (1 − η) Q_t(a_t, s_t) + η + λ r_{a, t} (SI Eq. 3, 'Belief updating models'), with r_{a, t} = 1 if the feedback provides new evidence for action a and 0 if it doesn't; choice: π(a_t; s_t) = 1 / (1 + e^{Q_t(a+, s_t) − Q_t(−, s_t) + b_{a+, s}}) (SI Eq. 1, as printed on p. 11 of the rendered supplement; the .txt garbles it) (Supplementary Information, 'Computational modelling of social evaluative learning', pp. 11-13)
```

**Social term (LLM generated):**

```text
b_{a+, s} in SI Eq. 1, π(a_t; s_t) = 1 / (1 + e^{Q_t(a+, s_t) − Q_t(−, s_t) + b_{a+, s}}): 'a general tendency to select the positive evaluation, that is a positivity bias (or a positive trait belief in belief updating)', estimated separately for the self-referential (b_Self) and other-referential (b_Other) condition in the winning Decay Trait Belief S-O model; the feedback r_{a, t} is the computer's social evaluation of the self or the other (SI pp. 11-12)
```

**Social parameter(s):** b_Self [S] - trait belief (positivity bias) in the self-referential condition: a static, evidence-independent tendency to choose the positive evaluative word when learning how an evaluator regards oneself, interpreted by the authors as an activated positive self-schema. This is the only parameter that predicted both depression and social anxiety in both datasets. b_Other [S] is its counterpart for the fictional other and predicted neither symptom dimension. lambda and eta are not valence- or referent-specific in the winning model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Simple RL | Associative (Rescorla-Wagner delta rule) | 1 | AIC, BIC, AIC/BIC weights; train (n=361) / validation (n=89) split |
| Initial Bias | Associative | 2 | AIC, BIC |
| Initial Bias S-O | Associative | 3 | AIC, BIC |
| Positivity Bias | Associative | 2 | AIC, BIC |
| Positivity Bias S-O | Associative | 3 | AIC, BIC |
| Valence | Associative, valence-asymmetric learning rates | 2 | AIC, BIC |
| Simple RL S-O | Associative | 2 | AIC, BIC |
| Valence S-O | Associative, valence-asymmetric learning rates by referent | 4 | AIC, BIC |
| Confirmation | Associative, confirmation-asymmetric learning rates | 2 | AIC, BIC |
| Valence-Confirmation | Associative | 4 | AIC, BIC |
| Confirmation-Positivity S-O (best associative model) | Associative | 4 | AIC, BIC; loses overall to the belief-updating class |
| Simple BUP | Belief updating / evidence accumulation | 1 | AIC, BIC |
| Trait Beliefs | Belief updating | 2 | AIC, BIC |
| Trait Beliefs S-O | Belief updating | 3 | AIC, BIC |
| Decay | Belief updating | 2 | AIC, BIC |
| Decay Trait Beliefs | Belief updating | 3 | AIC, BIC |
| Decay Trait Beliefs S-O (WINNER) | Belief updating | 4 | Best AIC/BIC among belief-updating models and best overall across both datasets |
| BUP S-O | Belief updating | 2 | AIC, BIC |
| Decay S-O | Belief updating | 4 | AIC, BIC |
| BUP AU (asymmetric updating) | Belief updating, valence-asymmetric updating rates | 2 | AIC, BIC; did not win |
| BUP AU S-O | Belief updating, valence-asymmetric updating rates by referent | 4 | AIC, BIC; did not win |
| Decay AU | Belief updating, asymmetric decay | 3 | AIC, BIC; did not win |

**Comparison metric:** AIC and BIC, plus per-participant AIC and BIC model weights (Wagenmakers & Farrell, 2004), reported as differences from the baseline Simple RL / Simple BUP models. An initial model search used a train (n = 361) / validation (n = 89) split of this dataset; parameter-symptom correlations were required to be stable across models as a secondary selection criterion.

**Fitting method:** individual-level-fit; maximum likelihood estimation minimizing the deviance -2LL per participant

**Fitted data:** choice behavior (trial-by-trial binary choice between the positive and the negative evaluative word)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this paper)

**Key regions:** N/A (no neuroimaging in this paper)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Psychiatry / Computational psychiatry

**Method:** behavioural (lab-based; all nine constituent studies were run under researcher supervision in psychology labs). Two constituent studies used pharmacological manipulations and only their control/placebo data were pooled; one study contributed only its first testing session. No neuroimaging data are analyzed in this paper.

**Population:** community and student volunteers with varying subclinical to clinical-range depression and social anxiety symptoms; four of the nine constituent studies used extreme-group recruitment on BFNE or PHQ-9, the rest recruited healthy volunteers or unselected community members (Mean 23.6 years (SD 7.2); constituent study inclusion criteria span ages 16 to 65, most commonly 18-50)

**Sample size:** N = 450 pooled across nine studies from the authors' group (Button et al. 2015 n=100; Button unpublished a n=48; Button et al. 2016 n=48; Button unpublished b n=53; Brennan-Craddock & Button unpublished n=17; Brennan-Craddock et al. unpublished a n=8; Brennan-Craddock et al. unpublished b n=11; Hobbs et al. 2021 n=144; Hobbs et al. 2020 n=21). 303 female (75.4%), 98 male (24.4%); mean age 23.6 (SD 7.2); 74.1% White; 74.5% students. PHQ-9 M = 6.2 (SD 5.2), BFNE M = 37.2 (SD 11.1); 20.9% at or above the PHQ-9 cut-off of 10. PHQ-9 was not measured in all constituent studies, so parameter-depression analyses use n = 402.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial - the analysis hypotheses (H1.1, H1.2, H2.1, H2.2) were pre-registered on OSF (https://osf.io/r3peu, study registration https://osf.io/ke3d5), but the Mega-analysis re-analyzes data collected before that registration. The authors state openly that H2.2 had to be reformulated after model selection, because the winning belief-updating model did not separate updating rates for self and other.

**Code / repository:** not reported

**Limitations (from the paper):**

- Our study design was not suited to determine causal relationships
- whilst we found strong evidence of a cross-sectional relationship between social evaluation learning, depression, and social anxiety, we limited the assessment of social anxiety to fear of negative evaluation, whereas social anxiety is characterized by a high general fear of evaluation, often measured as fear of positive and negative evaluation
- it is possible that social cognitive processes are symptomatic as well as perpetuating of these disorders (feedback loops), and future longitudinal and interventional research is required to dissect this possibly circular causality
- psychopathological traits showed a weaker association to social evaluation learning in the Preregistered dataset compared to our Mega-analysis
- some studies within the Mega-analysis used extreme group designs and selectively recruited individuals with very high or low levels of symptoms which may contribute to larger effect estimates
- we changed the methodology from lab-based assessment in the Mega-analysis to online assessment in the Preregistered study
- remote participants may report more often depressive symptoms or get more easily distracted
- demographic differences and recruitment policies may also play a role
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

- wc_rule1 = Partial (MEDIUM): the task itself is well suited to the targeted process, but this row is a pooled re-analysis of nine studies whose designs differ in trial count, feedback contingency and referential conditions, so 'design a good experiment' is only partly attributable. | wc_rule10 = Partial (HIGH): code and Preregistered-dataset data are public on OSF (https://osf.io/utyw5/), but Mega-analysis data are available only on request because participants did not consent to open publication. | all_models_tested n_params (MEDIUM): parameter counts are not stated by the authors; they are derived from the parameter columns of SI Tables A4-A7 and from the model descriptions. No inverse-temperature parameter appears anywhere, which is unusual for a softmax choice rule and may mean an unreported parameter exists. | winning_model choice-rule equation (MEDIUM): the softmax in main-text Equation 1 is garbled in the text extraction of the PDF ('1/(1+e^{Q_t(a+, s) - Q_t(-, s) + b_{a+, s})'), so the exact sign convention could not be verified; the structure (logistic function of the evidence difference plus an additive trait-belief term) is unambiguous. | model_mb_mf (MEDIUM): the MB/MF distinction does not map cleanly onto this model; the label given describes what the model actually is. | learning_mode target type (MEDIUM): self and other are separate blocked conditions within the same task, marked here as spanning both rather than as a joint target. | main_result BIC-weight correlations (LOW): the reported r = -.03 with CI [-0.06, 0.13] is internally inconsistent in the paper (see concerns) and should not be quoted.

---

Study ID `503971b7bfbeceb21_s1` · [Open this study on the review website](../index.html#paper/hoffmann2024a)
