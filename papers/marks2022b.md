# Marks (2022), Study 2 of 3

**How Messenger Characteristics Influence Expertise Learning and Information-Seeking Choices — Study 4 (Chapter 3)**

Marks, J. A. (2022). How messenger characteristics influence expertise learning and information-seeking choices [Doctoral thesis, University College London]. UCL (University College London). No DOI reported in the document.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](marks2022a.md) · Study 2 · [Study 3](marks2022c.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning about others' political similarity biases trial-by-trial learning about their general-knowledge expertise and subsequent information-seeking choices when participants bet on how the sources will answer, and whether the null result of Study 3 was due to the generosity manipulation or to other changes in the paradigm.

**Study focus (LLM generated):** Whether political similarity biases trial-by-trial learning about others' general-knowledge expertise, formalized as a congruence bias in belief updating; and reciprocally, whether observed quiz expertise biases learning about political similarity. Designed as the modelling-enabled conceptual replication of Studies 1-2, using UK political stimuli.

**Task description:** Identical in structure to Study 3 except that political similarity replaced generosity: on alternating learning-stage trials participants chose between two opposing UK political statements and bet on which of four sources gave the same answer as them, with two sources programmed to agree on 80% and two on 20% of political trials, crossed with quiz accuracy of 80% versus 50%. After rating each source's competence and political similarity, participants answered 24 novel quiz questions, rated confidence, chose whose answer to see, and could revise their answer and confidence.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; four sources' quiz correct/incorrect outcomes and agree/disagree responses on paired political statements, delivered as feedback after the participant's own bets |
| Target (learns about) | other; each source's general-knowledge expertise and each source's political similarity to the self |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β1_0, β2_0 (prior Beta shape parameters, shared across the four sources), τ (subject-specific logistic gain) |
| Y, fit to | choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the quiz question correctly (expertise models) or would give the same political answer as the participant (similarity models) |

## Computational level

**Players:** Single agent (participant), multi-target (4 sources, crossed 2 quiz accuracy x 2 political similarity); sources are non-interactive algorithmic response streams presented as previous human participants

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Groups, identity and social structure; Source credibility and expertise; Social information seeking; Advice taking; Competence and reliability as attributes; Trait and impression learning; Prejudice and intergroup bias

**Agent goal:**

- Prediction: On each learning-stage trial, betting on which of the four sources will answer the general-knowledge question correctly and which will choose the same side as the participant on a pair of opposing UK political statements.
- Inference: Inferring each source's expertise (probability of answering quiz questions correctly) and political similarity to the self (probability of agreeing), with competence and similarity ratings collected after learning.
- Action / policy: In the choice stage, selecting which of two presented sources to hear from on each novel quiz question and deciding whether to revise one's answer and confidence after seeing that source's response.

**Partner type:** artificial (The four sources (animal avatars) were presented as previous participants but were algorithms responding probabilistically by trial type (quiz accuracy 80% or 50% crossed with the second attribute at 80% or 20%).)

**Setting:** lab

**Stimuli:** 40 pub-quiz general-knowledge questions with two answer options (learning stage) plus 24 more (choice stage); paired opposing UK political statements adapted from uk.isidewith.com covering economic, social, criminal, foreign-policy, education, environmental, healthcare, immigration, science and transport issues; four animal photographs in a 2x2 matrix; points feedback; 0-100 confidence scale; 6-point competence and similarity rating scales

### Main results and effect sizes

- Information-seeking: GLME showed the probability of choosing a source increased with the standardized difference in source quiz accuracy (beta = 0.78, SE = 0.17, 95% CI [0.45, 1.11]) but not with the standardized difference in political similarity (beta = -0.05, SE = 0.12, CI [-0.29, 0.19]); no interaction (beta = 0.05, CI [-0.13, 0.23]). Controlling for initial confidence left this unchanged (accuracy beta = 0.84, CI [0.48, 1.20]; similarity beta = -0.05, CI [-0.32, 0.22])
- Equivalent rmANOVA: main effect of source accuracy on percent chosen (eta_p^2 = 0.31), no effect of political similarity (eta_p^2 < 0.01), no interaction (eta_p^2 = 0.05) — a direct failure to replicate Studies 1 and 2
- Competence ratings tracked accuracy only (beta = 0.37, SE = 0.06, CI [0.25, 0.49]; rmANOVA eta_p^2 = 0.42), with no effect of political similarity (beta = 0.02, CI [-0.14, 0.18]; eta_p^2 < 0.01)
- Reverse spillover DID appear: similarity ratings were predicted both by objective political similarity (beta = 0.58, SE = 0.07, CI [0.44, 0.72]; eta_p^2 = 0.55) and, surprisingly, by objective quiz accuracy (beta = 0.18, SE = 0.05, CI [0.08, 0.28]; eta_p^2 = 0.20) — participants judged more accurate sources to be more politically like-minded
- Betting on quiz trials: main effect of source accuracy (eta_p^2 = 0.41), no effect of political similarity (eta_p^2 < 0.01)
- Betting on political trials: main effect of source similarity (eta_p^2 = 0.50) AND a main effect of source quiz accuracy (eta_p^2 = 0.16), no interaction (eta_p^2 = 0.02)
- Change of Mind did not vary with the chosen source's accuracy (beta = 2.54, SE = 1.31, CI [-0.03, 5.11]) or political similarity (beta = -0.09, CI [-3.08, 1.21]); COM was greater on disagreement trials (beta = 8.40, CI [5.51, 11.28]) and the intercept was reliably positive (beta = 21.59, CI [17.76, 25.41])
- Model comparison, expertise learning (quiz trials, Set 1): RL Unbiased BIC 10255 / AIC 9947 / pseudo-R^2 0.12 (best-BIC for 74% of participants); RL Congruence Bias 10291 / 9829 / 0.14 (26%); BB Unbiased 10210 / 9748 / 0.15 (82%); BB 1 scaling 10391 / 9776 / 0.15 (6%); BB Congruence Bias 10445 / 9677 / 0.17 (12%). In every comparison BIC favoured the unbiased model and AIC the congruence-bias model, but the unbiased model fit best for more participants under both criteria
- Model comparison, similarity learning (political trials, Set 1): RL Unbiased BIC 10453 / AIC 10146 / 0.10 (88%); RL Congruence Bias 10567 / 10106 / 0.12 (12%); BB Unbiased 10442 / 9981 / 0.13 (94%); BB 1 scaling 10622 / 10007 / 0.13 (4%); BB Congruence Bias 10793 / 10024 / 0.14 (2%)
- Congruent vs incongruent parameters did not differ in any of the four expertise-learning congruence-bias models (Wilcoxon Z = -1.02, 0.95, -0.95, 1.67). For similarity learning, three of four showed no difference (Z = 1.70, -0.19, -0.81), but the Set 2 beta-binomial model showed gamma_congruent (median 0.63) greater than gamma_incongruent (median 0.36), Z = 3.10 — the only congruence signal in this study, and it came from a model that fit worse than the unbiased alternative
- Posterior predictive simulation (1000 runs per participant): the standard beta-binomial model reproduced 59% of bets on quiz trials (63.48% Accurate/Similar, 62.55% Accurate/Dissimilar, 53.79% Inaccurate/Similar, 54.28% Inaccurate/Dissimilar) and 58% of bets on political trials (62.39%, 54.47%, 59.75%, 55.04%), in-sample

**Effect sizes:**

- GLME/LME standardized betas with 95% CIs as listed; eta_p^2 = 0.31 (accuracy on choice), < 0.01 (similarity on choice); eta_p^2 = 0.42 (accuracy on competence ratings), < 0.01 (similarity); eta_p^2 = 0.55 (similarity on similarity ratings) and 0.20 (accuracy on similarity ratings — the reverse spillover); eta_p^2 = 0.41 (accuracy on quiz bets); eta_p^2 = 0.50 (similarity) and 0.16 (accuracy) on political bets; manipulation checks eta_p^2 = 0.95 (accuracy) and 0.99 (similarity). Model fit: BIC/AIC and McFadden pseudo-R^2 0.10-0.17 as tabulated. No Cohen's d, r or BF reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four 'sources' presented as previous participants; in fact response-generating algorithms) [social] |
| Source content | **joint** — action/policy (which political statement the source endorsed) and outcome (whether the source's quiz answer was correct; whether the source's political choice matched the participant's own) [social] |
| Target type | other (each of the four sources) [social] |
| Target content | state (mental state; trait) — **joint**: (i) the source's general-knowledge expertise and (ii) the source's political similarity to the self [social] |

## Algorithmic level

**Winning model:** Unbiased (standard) beta-binomial Bayesian belief-updating model: Beta(beta1_t+1, beta2_t+1) = Beta(beta1_t + k_t^s, beta2_t + n - k_t^s), with a subject-specific logistic bet rule p(bet = Correct) = 1 / (1 + exp(-tau*(E_t - 0.5))); three free parameters (beta1_t=0, beta2_t=0, tau). Here the beta-binomial unbiased model has the lowest BIC in both Set 1 comparisons (10210 for quiz trials, 10442 for political trials) and fits best for the most participants (82% and 94% by BIC), so it is a cleaner winner than in Study 3. CAVEAT: AIC favours the congruence-bias beta-binomial in every comparison (e.g. 9677 vs 9748 for quiz trials), and the authors report this disagreement explicitly rather than resolving it.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Beta-binomial conjugate Bayesian updating (winning); Rescorla-Wagner / temporal-difference reinforcement learning (competing family)

**Class:** Belief updating about a latent trait, with a logistic response rule mapping the posterior mean onto a binary prediction; competing family instantiates prediction-error learning with congruence-dependent step sizes

**MB / MF / Bayesian:** Bayesian (winning beta-binomial model); the competing RL models are model-free (MF)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning beta-binomial model: beta1_t=0, beta2_t=0 (free prior-shape parameters, assumed identical across the four sources), tau (subject-specific logistic gain). Competing RL models: alpha, Q_0 fixed at 0.5, tau. Congruence-bias variants add alpha_1 [S] / alpha_2 [S] (RL) or gamma_1 [S] / gamma_2 [S] (beta-binomial). Reported medians for the congruence-bias parameters only: expertise learning Set 1 RL alpha_1 = 0.07, alpha_2 = 0.07; Set 1 BB gamma_1 = 0.44, gamma_2 = 0.34; Set 2 RL 0.03 / 0.04; Set 2 BB 1.13 / 0.77. Similarity learning Set 1 RL 0.05 / 0.03; Set 1 BB 0.35 / 0.26; Set 2 RL 0.01 / 0.01; Set 2 BB 0.63 / 0.36 (the one significant difference, Z = 3.10). NO fitted values are reported for the winning unbiased model's own parameters.

**Update rule (LLM generated):**

```text
Beta(β1_{t+1}^s, β2_{t+1}^s) = Beta(β1_t^s + k_t^s, β2_t^s + n − k_t^s) (Table 3, Model 3 'BB Unbiased'; also Eq. 19: Q_t^s | k_t^s, t, β1_t^s, β2_t^s ~ Beta(β1_t^s + k_t^s, β2_t^s + t − k_t^s)); mean estimate β̂_t^s = β1_t^s / (β1_t^s + β2_t^s) (Eq. 21); p(bet = Correct)_{t+1} = 1 / (1 + e^{−τ(E_t − 0.5)}) (Eq. 22) (Chapter 3, Study 3, 'Bayesian Models' and 'Model Fitting and Comparison')
```

**Social term (LLM generated):**

```text
No social parameter in the winning unbiased model: k_t^s is the number of correct (or generous) responses observed from source s, so the whole belief is about the other person's expertise or generosity; the losing congruence-bias models scale the evidence by γ_1 (congruent) or γ_2 (incongruent) depending on the source's other trait: Beta(β1_t^s + γ·k_t^s, β2_t^s + γ·(n − k_t^s)) (Table 3, Models 4-5; Eq. 20)
```

**Social parameter(s):** alpha_1 / alpha_2 (RL) and gamma_1 / gamma_2 (beta-binomial): congruence-contingent learning rates and evidence-scaling parameters. Congruent evidence means a politically similar source answering a quiz question correctly or a dissimilar source answering incorrectly; incongruent means the reverse. As in Study 3 these live in the LOSING models; the winning unbiased model has no social parameter, which is the study's finding.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL Unbiased | Rescorla-Wagner / temporal-difference RL | 2 | BIC 10255 / AIC 9947 (quiz Set 1); BIC 10453 / AIC 10146 (political Set 1); pseudo-R2 0.12 / 0.10 |
| RL Congruence Bias (separate alpha for congruent vs incongruent evidence) | Rescorla-Wagner / temporal-difference RL | 3 | BIC 10291 / AIC 9829 (quiz Set 1); BIC 10567 / AIC 10106 (political Set 1) |
| BB Unbiased (standard beta-binomial) | Beta-binomial Bayesian updating | 3 | BIC 10210 / AIC 9748 (quiz Set 1); BIC 10442 / AIC 9981 (political Set 1); pseudo-R2 0.15 / 0.13 |
| BB with 1 scaling parameter (gamma) | Beta-binomial Bayesian updating | 4 | BIC 10391 / AIC 9776 (quiz Set 1); BIC 10622 / AIC 10007 (political Set 1) |
| BB Congruence Bias (gamma_1 congruent, gamma_2 incongruent) | Beta-binomial Bayesian updating | 5 | BIC 10445 / AIC 9677 (quiz Set 1); BIC 10793 / AIC 10024 (political Set 1) |

**Comparison metric:** BIC and AIC (summed across participants and as the percentage of participants best fit by each model), McFadden pseudo-R^2 against a 50%-betting null model, and Wilcoxon signed-rank tests on the paired congruent vs incongruent parameters

**Fitting method:** individual-level-fit — maximum-likelihood estimation using Matlab R2019a fmincon to minimize the negative log likelihood, separately for each participant

**Fitted data:** choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the quiz question correctly (expertise models) or would give the same political answer as the participant (similarity models)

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

**Population:** healthy young adults; first-year UCL BSc Psychology undergraduates tested in person as part of a lab class (40% not UK nationals) (mean age 18.78 (SD = 0.68); exact range not reported)

**Sample size:** N=50 analysed (45 female, 5 male; mean age 18.78, SD = 0.68); 51 first-year UCL BSc Psychology undergraduates completed the study, one excluded for a technical error. Sample size set by class enrolment rather than a power analysis.

**Publication type:** thesis

**Preregistered:** Not reported (no preregistration mentioned for Study 4; only Study 6 in this thesis was preregistered)

**Code / repository:** not reported

**Limitations (from the paper):**

- This study was a conceptual replication of those reported in Chapter 2, however unlike the studies reported in Chapter 2, here we did not find an effect of political similarity
- applying computational models to the data did not help in providing an explanation for this phenomenon
- our modelling procedure cannot therefore help to shed light on why participants rated sources that were more accurate on the quiz task as more politically like-minded
- we did not know which political opinion the participant chose, but merely which letter they selected
- clearly, a lot of changes were made in these studies relative to those conducted in Chapter 2 and it is difficult to disentangle which might have driven the changes in results
- it is quite possible that the manipulation used in this study also failed to activate a valued group identity — as many of the students who took part in Study 3 (33%) and 4 (40%) were not UK nationals, the average level of connection to British politics in these studies was likely relatively weak
- the sample size was therefore not based on a power analysis but was determined according to the number of students enrolled on the course
- it is possible that the interaction would have arisen with greater experimental power
- it is possible that our models are not correctly parameterised to capture the specific learning bias that participants are exhibiting
- our congruence bias models assumed that people overweight positive [negative] information about sources that possess [un]desirable characteristics and discount evidence to the contrary — it is possible that the generosity learning bias we observed is more specific than this
- these figures represent in-sample, rather than out-of-sample, prediction accuracy
- there is more subjectivity in similarity judgments than accuracy judgments, therefore the influence of expertise beliefs on similarity learning provides weaker evidence that people violate normative principles of learning

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model — MEDIUM: the unbiased beta-binomial has the lowest BIC and the highest best-fit participant counts, but AIC favours the congruence-bias beta-binomial in every comparison and the authors do not adjudicate. all_models_tested n_params — MEDIUM: inferred from equations plus tau; never tabulated. model_params — MEDIUM/LOW: no fitted values for the winning model. doi — MEDIUM/LOW: none printed. learning_mode_description — MEDIUM: the political-similarity target is defined relative to a participant response that was deliberately never recorded, so the target attribute cannot be independently verified. wc_rule3 — MEDIUM: simulations are post-fit validation, not pre-fit design simulation. wc_rule8 — MEDIUM: the posterior predictive check is explicitly in-sample.

---

Study ID `e444ce79433e53afa_s4` · [Open this study on the review website](../index.html#paper/marks2022b)
