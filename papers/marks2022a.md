# Marks (2022), Study 1 of 3

**How Messenger Characteristics Influence Expertise Learning and Information-Seeking Choices — Study 3 (Chapter 3)**

Marks, J. A. (2022). How messenger characteristics influence expertise learning and information-seeking choices [Doctoral thesis, University College London]. UCL (University College London). No DOI reported in the document.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](marks2022b.md) · [Study 3](marks2022c.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning about others' generosity (charitable donation behaviour) interferes with the ability to learn about and utilise their expertise on an unrelated general knowledge task, with trial-by-trial belief updating formalised in computational models.

**Study focus (LLM generated):** Whether observed generosity (charitable donation behaviour) biases how people learn about others' expertise on general-knowledge quiz questions, formalized as a congruence bias in trial-by-trial belief updating; and reciprocally, whether observed quiz expertise biases learning about generosity.

**Task description:** In an 80-trial learning stage participants saw a general-knowledge question or a charity name and bet, by clicking or not clicking each of four animal avatars, on which sources would answer the quiz question correctly or would donate 50p of a £1 endowment, then saw feedback on all four sources' responses plus points earned (+10 correct, -10 incorrect); two sources were accurate on 80% of quiz trials and two on 50%, crossed with two sources donating on 80% and two on 20% of charity trials. After rating each source's competence and generosity, participants answered 24 novel quiz questions, rated confidence, chose one of a presented pair of sources to hear from, saw that source's answer, and could revise their answer and confidence.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; four sources' quiz correct/incorrect outcomes and charity give/keep choices, delivered as feedback after the participant's own bets |
| Target (learns about) | other; each source's general-knowledge expertise and each source's generosity |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β1_0, β2_0 (prior Beta shape parameters, shared across the four sources), τ (subject-specific logistic gain) |
| Y, fit to | choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the quiz question correctly (expertise models) or would donate to the charity (generosity models) |

## Computational level

**Players:** Single agent (participant), multi-target (4 sources, crossed 2 quiz accuracy x 2 generosity); sources are non-interactive algorithmic response streams presented as previous human participants

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Source credibility and expertise; Social information seeking; Advice taking; Competence and reliability as attributes; Trait and impression learning

**Agent goal:**

- Prediction: On each learning-stage trial, betting on which of the four sources will answer the general-knowledge question correctly and which will donate 50p to the named charity, before seeing all four responses.
- Inference: Inferring each source's expertise (probability of answering quiz questions correctly) and generosity (probability of donating), with competence and generosity ratings collected after learning.
- Action / policy: In the choice stage, selecting which of two presented sources to hear from on each novel quiz question and deciding whether to revise one's answer and confidence after seeing that source's response.

**Partner type:** artificial (The four sources (animal avatars) were presented as previous participants but were algorithms responding probabilistically by trial type (quiz accuracy 80% or 50% crossed with the second attribute at 80% or 20%).)

**Setting:** lab

**Stimuli:** 40 pub-quiz general-knowledge questions with two answer options (learning stage) plus 24 more (choice stage); 40 named UK charities with a give-50p/keep-£1 option; four animal photographs standing for the four sources presented in a 2x2 matrix; points feedback; 0-100 confidence scale; 6-point competence and generosity rating scales

### Main results and effect sizes

- Information-seeking: GLME showed the probability of choosing a source increased with the standardized difference in source quiz accuracy (beta = 0.66, SE = 0.19, 95% CI [0.29, 1.03]) but not with the standardized difference in source generosity (beta = 0.08, SE = 0.16, CI [-0.22, 0.39]); no interaction (beta = -0.03, CI [-0.20, 0.15]). Controlling for initial confidence left this unchanged (accuracy beta = 0.57, CI [0.14, 1.00]; generosity beta = 0.03, CI [-0.31, 0.37])
- Equivalent rmANOVA: main effect of source accuracy on percent chosen (eta_p^2 = 0.17), no effect of generosity (eta_p^2 < 0.01), no interaction (eta_p^2 = 0.02)
- Competence ratings tracked accuracy only (beta = 0.40, SE = 0.08, CI [0.23, 0.56]; rmANOVA eta_p^2 = 0.31) with no effect of generosity (beta = -0.02, CI [-0.15, 0.11]; eta_p^2 < 0.01) and no interaction
- Generosity ratings tracked generosity only (beta = 0.72, SE = 0.06, CI [0.60, 0.84]; rmANOVA eta_p^2 = 0.70) with no effect of quiz accuracy (beta = 0.07, CI [-0.01, 0.16]; eta_p^2 = 0.05)
- Betting on quiz trials: main effect of source accuracy (eta_p^2 = 0.29), no effect of source generosity (eta_p^2 < 0.01), no interaction (eta_p^2 = 0.02)
- Betting on charity trials: main effect of source generosity (eta_p^2 = 0.59), no effect of source accuracy (eta_p^2 = 0.04), no interaction (eta_p^2 = 0.01)
- Change of Mind did not vary with the chosen source's accuracy (beta = 2.26, SE = 1.50, CI [-0.68, 5.19]) or generosity (beta = -0.06, CI [-2.11, 1.99]); COM was greater on disagreement than agreement trials (beta = 8.16, CI [5.05, 11.26]) and the intercept was reliably positive (beta = 24.05, CI [20.23, 27.87])
- Model comparison, expertise learning (quiz trials, Set 1): RL Unbiased BIC 10478 / AIC 10159 / pseudo-R^2 0.14 (best-BIC for 81% of participants); RL Congruence Bias BIC 10483 / AIC 10004 / 0.16 (19%); BB Unbiased BIC 10482 / AIC 10002 / 0.16 (73%); BB with 1 scaling parameter BIC 10689 / AIC 10050 / 0.16 (6%); BB Congruence Bias BIC 10680 / AIC 9880 / 0.19 (21%)
- Model comparison, generosity learning (charity trials, Set 1): RL Unbiased BIC 9179 / AIC 8860 / 0.25 (79%); RL Congruence Bias 9283 / 8803 / 0.26 (21%); BB Unbiased 9241 / 8761 / 0.27 (90%); BB 1 scaling 9468 / 8829 / 0.27 (2%); BB Congruence Bias 9598 / 8798 / 0.28 (8%)
- Congruent vs incongruent learning rates (RL) and scaling parameters (beta-binomial) did not differ in any of the four expertise-learning congruence-bias models (Wilcoxon Z = 0.14, 1.11, -0.49, 1.02) nor in any of the four generosity-learning models (Z = 0.35, 1.38, -0.26, 1.17)
- Posterior predictive simulation (1000 runs per participant with best-fit parameters): the standard beta-binomial model reproduced 60% of bets on quiz trials (64.92% Accurate/Generous, 63.35% Accurate/Selfish, 55.61% Inaccurate/Generous, 55.09% Inaccurate/Selfish) and 65% of bets on charity trials (67.54%, 63.57%, 65.88%, 64.44%), in-sample

**Effect sizes:**

- GLME/LME standardized betas with 95% CIs as listed above; eta_p^2 = 0.17 (accuracy on choice), < 0.01 (generosity on choice); eta_p^2 = 0.31 (accuracy on competence ratings), < 0.01 (generosity); eta_p^2 = 0.70 (generosity on generosity ratings), 0.05 (accuracy); eta_p^2 = 0.29 (accuracy on quiz bets); eta_p^2 = 0.59 (generosity on charity bets); manipulation checks eta_p^2 = 0.94 (accuracy) and 0.99 (generosity). Model fit: BIC/AIC and McFadden pseudo-R^2 values 0.14-0.28 as tabulated. No Cohen's d, r or BF reported for this study.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four 'sources' presented as previous participants; in fact response-generating algorithms) [social] |
| Source content | **joint** — action/policy (whether the source donated 50p or kept the whole £1 on charity trials) and outcome (whether the source's quiz answer was correct) [social] |
| Target type | other (each of the four sources) [social] |
| Target content | state (mental state; trait) — **joint**: (i) the source's quiz expertise/competence and (ii) the source's generosity/prosociality [social] |

## Algorithmic level

**Winning model:** Unbiased (standard) beta-binomial Bayesian belief-updating model: Beta(beta1_t+1, beta2_t+1) = Beta(beta1_t + k_t^s, beta2_t + n - k_t^s), with a subject-specific logistic choice rule p(bet = Correct) = 1 / (1 + exp(-tau*(E_t - 0.5))). Three free parameters (beta1_t=0, beta2_t=0, tau). It was the model the authors validated and plotted, and it fit best for the most participants by BIC in the beta-binomial families (73% quiz, 90% charity). CAVEAT the extraction must not smooth over: the comparison is genuinely equivocal. In the quiz-trial Set 1 comparison the lowest overall BIC belonged to the unbiased RL model (10478) and the lowest overall AIC to the beta-binomial congruence-bias model (9880). The authors' stated conclusion is only that unbiased models generally beat congruence-bias models, not that one specific model won.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Beta-binomial conjugate Bayesian updating (winning); Rescorla-Wagner / temporal-difference reinforcement learning (competing family)

**Class:** Belief updating about a latent trait, with a logistic response rule mapping the posterior mean onto a binary prediction; the competing family instantiates prediction-error learning with valence/congruence-dependent step sizes

**MB / MF / Bayesian:** Bayesian (winning beta-binomial model); the competing RL models are model-free (MF)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning beta-binomial model: beta1_t=0 and beta2_t=0 (free parameters describing the prior Beta distribution over each source's accuracy/generosity, assumed identical across the four sources), tau (subject-specific gain of the logistic bet rule). Competing RL models: alpha (learning rate), Q_0 fixed at 0.5, tau. Congruence-bias variants add a second social step-size: alpha_1 [S] for congruent evidence and alpha_2 [S] for incongruent evidence in the RL models, gamma_1 [S] and gamma_2 [S] in the beta-binomial models. Only the medians of the congruence-bias parameters are reported: expertise learning Set 1 RL alpha_1 = 0.05, alpha_2 = 0.05; Set 1 BB gamma_1 = 0.42, gamma_2 = 0.29; Set 2 RL alpha_1 = 0.04, alpha_2 = 0.03; Set 2 BB gamma_1 = 0.61, gamma_2 = 0.68. Generosity learning Set 1 RL 0.05 / 0.05; Set 1 BB 1.01 / 0.68; Set 2 RL 0.03 / 0.03; Set 2 BB 0.99 / 1.09. NO fitted values (mean or median) are reported anywhere for the winning unbiased model's own parameters (beta1_0, beta2_0, tau) — see cannot_find.

**Update rule (LLM generated):**

```text
Beta(β1_{t+1}^s, β2_{t+1}^s) = Beta(β1_t^s + k_t^s, β2_t^s + n − k_t^s) (Table 3, Model 3 'BB Unbiased'; also Eq. 19: Q_t^s | k_t^s, t, β1_t^s, β2_t^s ~ Beta(β1_t^s + k_t^s, β2_t^s + t − k_t^s)); mean estimate β̂_t^s = β1_t^s / (β1_t^s + β2_t^s) (Eq. 21); p(bet = Correct)_{t+1} = 1 / (1 + e^{−τ(E_t − 0.5)}) (Eq. 22) (Chapter 3, Study 3, 'Bayesian Models' and 'Model Fitting and Comparison')
```

**Social term (LLM generated):**

```text
No social parameter in the winning unbiased model: k_t^s is the number of correct (or generous) responses observed from source s, so the whole belief is about the other person's expertise or generosity; the losing congruence-bias models scale the evidence by γ_1 (congruent) or γ_2 (incongruent) depending on the source's other trait: Beta(β1_t^s + γ·k_t^s, β2_t^s + γ·(n − k_t^s)) (Table 3, Models 4-5; Eq. 20)
```

**Social parameter(s):** alpha_1 / alpha_2 (RL) and gamma_1 / gamma_2 (beta-binomial): congruence-contingent learning rates and evidence-scaling parameters. Congruent evidence means a generous source answering a quiz question correctly or a selfish source answering incorrectly; incongruent evidence means the reverse. These parameters instantiate the hypothesis that a socially desirable trait (generosity) modulates how strongly diagnostic evidence about an unrelated trait (expertise) is incorporated. They belong to the LOSING models: the winning unbiased beta-binomial model contains no social parameter at all, which is itself the study's finding.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL Unbiased | Rescorla-Wagner / temporal-difference RL | 2 | BIC 10478 / AIC 10159 (quiz Set 1); BIC 9179 / AIC 8860 (charity Set 1); pseudo-R2 0.14 / 0.25 |
| RL Congruence Bias (separate alpha for congruent vs incongruent evidence) | Rescorla-Wagner / temporal-difference RL | 3 | BIC 10483 / AIC 10004 (quiz Set 1); BIC 9283 / AIC 8803 (charity Set 1) |
| BB Unbiased (standard beta-binomial) | Beta-binomial Bayesian updating | 3 | BIC 10482 / AIC 10002 (quiz Set 1); BIC 9241 / AIC 8761 (charity Set 1); pseudo-R2 0.16 / 0.27 |
| BB with 1 scaling parameter (gamma) | Beta-binomial Bayesian updating | 4 | BIC 10689 / AIC 10050 (quiz Set 1); BIC 9468 / AIC 8829 (charity Set 1) |
| BB Congruence Bias (gamma_1 congruent, gamma_2 incongruent) | Beta-binomial Bayesian updating | 5 | BIC 10680 / AIC 9880 (quiz Set 1); BIC 9598 / AIC 8798 (charity Set 1) |

**Comparison metric:** BIC and AIC (summed across participants and counted as the percentage of participants best fit by each model), plus McFadden pseudo-R^2 against a null model betting on each source with 50% probability, plus Wilcoxon signed-rank tests comparing the paired congruent vs incongruent parameters

**Fitting method:** individual-level-fit — maximum-likelihood estimation using Matlab R2019a fmincon to minimize the negative log likelihood, separately for each participant

**Fitted data:** choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the quiz question correctly (expertise models) or would donate to the charity (generosity models)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (in-person lab class, Qualtrics)

**Population:** healthy young adults; first-year UCL BSc Psychology undergraduates tested in person as part of a lab class (mean age 18.79 (SD = 0.75); exact range not reported)

**Sample size:** N=52 analysed (43 female, 9 male; mean age 18.79, SD = 0.75); 53 first-year UCL BSc Psychology undergraduates completed the study, one excluded for a technical error. Sample size was set by class enrolment, not by a power analysis, though a post-hoc power analysis on Study 1 data indicated 50 participants would give 95% power for the smallest effect of interest (eta_p^2 = 0.09).

**Publication type:** thesis

**Preregistered:** Not reported (no preregistration mentioned for Study 3; only Study 6 in this thesis was preregistered)

**Code / repository:** not reported

**Limitations (from the paper):**

- Clearly, a lot of changes were made in these studies relative to those conducted in Chapter 2 and it is difficult to disentangle which might have driven the changes in results
- one possibility is that motivated reasoning drove the effects that we observed in Study 1 and 2, and participants in Study 3 and 4 lacked sufficient motivation to alter how they learned about others
- observing another acting generously will not activate a sense of shared group membership
- another possibility is that participants paid more attention to the information they received in these studies compared to those in the previous chapter
- the sample size was therefore not based on a power analysis but was determined according to the number of students enrolled on the course
- unfortunately, this [Qualtrics] feature balanced the number of times each source was presented across rather than within participants, meaning that some participants were able to hear from a source on more than 50% of trials while others could hear from that same source on less than 50% of trials
- it is important to note that these figures represent in-sample, rather than out-of-sample, prediction accuracy, as the model was trained on the same data it was then used to predict
- the Pseudo R-squared statistics may not appear too large
- our congruence bias models assumed that people overweight positive [negative] information about sources that possess [un]desirable characteristics and discount evidence to the contrary — it is possible that the generosity learning bias we observed is more specific than this
- it is possible that our models are not correctly parameterised to capture the specific learning bias that participants are exhibiting
- in reality, however, participants learned about the sources' generosity throughout the learning stage and could therefore not have had a differential updating rule from the first trial
- the downside of this latter change is that it increases the amount of information that needs to be processed on each trial
- one concern with using a quiz task is that participants might have prior beliefs about the types of people who are competent on such tasks

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model — MEDIUM: the authors never nominate a single winning model; they conclude only that unbiased models outperform congruence-bias models, and BIC and AIC point to different specific winners (RL Unbiased has the lowest quiz-trial BIC, BB Congruence Bias the lowest AIC). I have named the standard beta-binomial because it is the model they validated, plotted and used for simulation, but this is an extraction judgement, not the paper's own statement. all_models_tested n_params — MEDIUM: parameter counts are inferred from the equations plus tau; never tabulated. model_params — MEDIUM/LOW: no fitted values at all are given for the winning model's parameters. doi — MEDIUM/LOW: none printed. wc_rule3 — MEDIUM: simulations ARE run (1000 per participant), but only after fitting and only to validate, which is rule 8, not rule 3. wc_rule8 — MEDIUM: the posterior predictive check is explicitly in-sample, which the authors flag themselves.

---

Study ID `e444ce79433e53afa_s3` · [Open this study on the review website](../index.html#paper/marks2022a)
