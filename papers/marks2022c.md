# Marks (2022), Study 3 of 3

**How Messenger Characteristics Influence Expertise Learning and Information-Seeking Choices — Study 6 (Chapter 4)**

Marks, J. A. (2022). How messenger characteristics influence expertise learning and information-seeking choices [Doctoral thesis, University College London]. UCL (University College London). No DOI reported in the document.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](marks2022a.md) · [Study 2](marks2022b.md) · Study 3

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether asking participants to bet on (predict) how sources will answer questions before seeing their answers attenuates or eliminates the biasing effect of value similarity on expertise learning and information-seeking decisions.

**Study focus (LLM generated):** Whether requiring people to predict (bet on) how others will answer, before seeing the answers, enhances learning about others' task expertise and thereby attenuates the biasing effect of personal-value similarity on perceived competence and on whom people choose to seek information from; and whether a congruence bias in trial-by-trial belief updating can be detected in the betting data.

**Task description:** Participants were randomly assigned to a betting or non-betting condition and completed the Study 5 paradigm: an 80-trial learning stage of interleaved blup and personal-values trials with 2x2 feedback matrices showing all four sources' responses, two sources accurate on 80% and two on 50% of blup trials crossed with two agreeing on 80% and two on 20% of value trials. Betting-condition participants additionally predicted, before each feedback screen, which sources would answer the blup question correctly and which would agree with them on the value question; all participants then completed a similarity learning test, competence and similarity ratings, and a 24-trial advisor-choice stage with confidence ratings before and after seeing the chosen source's answer.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; four sources' blup correct/incorrect outcomes and agree/disagree responses on personal-values questions, in half the sample preceded by the participant's own explicit prediction |
| Target (learns about) | other; each source's shape-categorization competence and each source's similarity in personal values |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β1_0, β2_0 (prior Beta shape parameters, shared across the four sources), τ (subject-specific logistic gain) |
| Y, fit to | choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the blup question correctly (expertise models) or would agree with the participant's answer on the personal-values question (similarity models); betting-condition participants only |

## Computational level

**Players:** Single agent (participant), multi-target (4 sources, crossed 2 accuracy x 2 value similarity), with a between-subjects betting vs non-betting manipulation; sources are non-interactive algorithmic response streams presented as previous human participants

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Learning strategies, modalities and selection; Source credibility and expertise; Social information seeking; Advice taking; Competence and reliability as attributes; Trait and impression learning; Active versus passive learning

**Agent goal:**

- Prediction: In the betting condition only, predicting before each feedback screen which of the four sources will categorize the blup correctly and which will agree with the participant on the personal-values question; the non-betting condition passively observes the feedback matrices.
- Inference: Inferring each source's shape-categorization (blup) competence and similarity in personal values, with a similarity learning test and competence and similarity ratings after learning.
- Action / policy: In the choice stage, selecting which of two presented sources to hear from on each novel quiz question and deciding whether to revise one's answer and confidence after seeing that source's response.

**Partner type:** artificial (The four sources (animal avatars) were presented as previous participants but were algorithms responding probabilistically by trial type (quiz accuracy 80% or 50% crossed with the second attribute at 80% or 20%).)

**Setting:** online

**Stimuli:** Coloured abstract shapes ('blups'); personal-values questions adapted from the Hogan Motives, Values, and Preferences Inventory; four animal photographs in a 2x2 matrix; binary correct/incorrect and agree/disagree feedback; 0-100 confidence and rating scales; course credit plus two £40 Amazon vouchers

### Main results and effect sizes

- CONFIRMATORY. Information-seeking: main effect of value similarity (beta = 0.34, SE = 0.05, 95% CI [0.24, 0.44]) and main effect of source accuracy (beta = 0.22, SE = 0.05, CI [0.12, 0.33]). H1b was supported by an accuracy x betting-condition interaction (beta = 0.26, SE = 0.08, CI [0.12, 0.41]): the accuracy effect was larger in the betting condition (beta = 0.49, CI [0.38, 0.59]) than the non-betting condition (beta = 0.22, CI [0.12, 0.33]). H1a was NOT supported — no similarity x betting interaction (beta = -0.11, SE = 0.07, CI [-0.26, 0.04]); no three-way interaction (beta = -0.09, CI [-0.26, 0.07])
- CONFIRMATORY. Competence ratings: main effect of source accuracy (eta_p^2 = 0.25) and an accuracy x betting interaction (eta_p^2 = 0.05) supporting H2b — the accurate-minus-inaccurate rating difference was larger in the betting condition (M = 20.87, SD = 26.45) than the non-betting condition (M = 9.44, SD = 26.75). H2a was NOT supported: no similarity x betting interaction (eta_p^2 = 0.01) and no main effect of similarity (eta_p^2 < 0.01), but an accuracy x similarity interaction (eta_p^2 = 0.09) driven by Inaccurate/Similar being rated more competent than Inaccurate/Dissimilar; three-way interaction not significant (eta_p^2 = 0.02)
- EXPLORATORY. Similarity ratings were predicted both by objective value similarity (eta_p^2 = 0.53) and by objective blup accuracy (eta_p^2 = 0.10) — a reverse epistemic spillover, not moderated by betting (similarity x betting eta_p^2 = 0.01; accuracy x betting eta_p^2 < 0.01)
- EXPLORATORY. Betting behaviour on blup trials tracked source accuracy (eta_p^2 = 0.32) but not value similarity (eta_p^2 = 0.01); betting on value trials tracked both value similarity (eta_p^2 = 0.42) and blup accuracy (eta_p^2 = 0.08)
- EXPLORATORY. Change of Mind: main effect of chosen-source accuracy (beta = 2.09, SE = 0.78, CI [0.57, 3.61]) and an accuracy x betting interaction (beta = 1.94, SE = 0.77, CI [0.43, 3.46]); no effect of value similarity (beta = 0.37, CI [-1.12, 1.86]) and no similarity x betting interaction (beta = -0.11, CI [-1.60, 1.37]); COM greater on disagreement trials (beta = 19.50, CI [18.05, 20.96]); intercept reliably positive (beta = 24.45, CI [21.76, 27.15])
- MODELLING, expertise learning (blup trials, Set 1): RL Unbiased BIC 13188 / AIC 12807 / pseudo-R^2 0.09 (best-BIC for 74% of participants); RL Congruence Bias 13160 / 12588 / 0.11 (26%); BB Unbiased 13028 / 12456 / 0.12 (65%); BB 1 scaling 13116 / 12354 / 0.14 (15%); BB Congruence Bias 13093 / 12140 / 0.16 (21%). The unbiased model fit best for the most participants in every comparison; congruent vs incongruent parameters did not differ in any of the four models (Wilcoxon Z = -0.65, -0.33, -1.23, 0.35)
- MODELLING, similarity learning (value trials, Set 1): RL Unbiased BIC 13184 / AIC 12803 / 0.09 (85%); RL Congruence Bias 13374 / 12802 / 0.10 (15%); BB Unbiased 13109 / 12537 / 0.12 (92%); BB 1 scaling 13267 / 12504 / 0.13 (6%); BB Congruence Bias 13477 / 12523 / 0.13 (2%). Here the parameter tests were inconsistent: the beta-binomial scaling parameters showed gamma_congruent > gamma_incongruent (Set 1 medians 0.49 vs 0.11, Z = 3.24; Set 2 medians 0.37 vs 0.23, Z = 2.92) but the Set 2 RL learning rates showed the OPPOSITE direction (medians 0.01 vs 0.02, Z = -2.54), and all congruence models fit worse than their unbiased comparators, so the authors concluded there was no general congruence bias
- Posterior predictive simulation (1000 runs per participant): the standard beta-binomial model reproduced 57% of bets on blup trials (59.17% Accurate/Similar, 59.90% Accurate/Dissimilar, 54.16% Inaccurate/Similar, 54.08% Inaccurate/Dissimilar) and 57% on value trials (58.60%, 55.50%, 57.74%, 55.56%), against a 50% chance floor, in-sample

**Effect sizes:**

- GLME/LME betas with 95% CIs as listed; eta_p^2 = 0.25 (accuracy on competence ratings), 0.05 (accuracy x betting), 0.01 (similarity x betting, n.s.), 0.09 (accuracy x similarity), 0.02 (three-way, n.s.); eta_p^2 = 0.53 (similarity) and 0.10 (accuracy) on similarity ratings; eta_p^2 = 0.32 (accuracy on blup bets), 0.01 (similarity, n.s.); eta_p^2 = 0.42 (similarity) and 0.08 (accuracy) on value bets; manipulation checks eta_p^2 = 0.94 (accuracy) and 0.99 (similarity). Model fit: BIC/AIC and McFadden pseudo-R^2 0.09-0.16 as tabulated. No Cohen's d, r or BF reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four 'sources' presented as previous participants; in fact response-generating algorithms) [social] |
| Source content | **joint** — action/policy (the source's yes/no answer) and outcome (whether the source's blup answer was correct; whether the source agreed with the participant's value answer) [social] |
| Target type | other (each of the four sources) [social] |
| Target content | state (mental state; trait) — **joint**: (i) the source's shape-categorization competence and (ii) the source's similarity to the self in personal values [social] |

## Algorithmic level

**Winning model:** Unbiased (standard) beta-binomial Bayesian belief-updating model: Beta(beta1_t+1, beta2_t+1) = Beta(beta1_t + k_t^s, beta2_t + n - k_t^s), with a subject-specific logistic bet rule p(bet = Correct) = 1 / (1 + exp(-tau*(E_t - 0.5))); three free parameters (beta1_t=0, beta2_t=0, tau). It has the lowest BIC of any model in both Set 1 comparisons (13028 blup trials, 13109 value trials) and fits best for the most participants (65% and 92% by BIC). CAVEAT: AIC again favours the congruence-bias beta-binomial (12140 and, for value trials, the 1-scaling variant at 12504), and the authors state explicitly that 'the overall BICs and AICs tend to offer contradictory conclusions' and that the comparison is best read off the per-participant best-fit counts.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Beta-binomial conjugate Bayesian updating (winning); Rescorla-Wagner / temporal-difference reinforcement learning (competing family)

**Class:** Belief updating about a latent trait, with a logistic response rule mapping the posterior mean onto a binary prediction; competing family instantiates prediction-error learning with congruence-dependent step sizes

**MB / MF / Bayesian:** Bayesian (winning beta-binomial model); the competing RL models are model-free (MF)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning beta-binomial model: beta1_t=0, beta2_t=0 (free prior-shape parameters, assumed identical across the four sources), tau (subject-specific logistic gain). Competing RL models: alpha, Q_0 fixed at 0.5, tau. Congruence-bias variants add alpha_1 [S] / alpha_2 [S] (RL) or gamma_1 [S] / gamma_2 [S] (beta-binomial). Reported medians for the congruence-bias parameters only: expertise learning Set 1 RL alpha_1 = 0.08, alpha_2 = 0.08; Set 1 BB gamma_1 = 0.23, gamma_2 = 0.60; Set 2 RL 0.01 / 0.03; Set 2 BB 1.01 / 1.27. Similarity learning Set 1 RL 0.04 / 0.04; Set 1 BB 0.49 / 0.11 (Z = 3.24); Set 2 RL 0.01 / 0.02 (Z = -2.54); Set 2 BB 0.37 / 0.23 (Z = 2.92). NO fitted values are reported for the winning unbiased model's own parameters.

**Update rule (LLM generated):**

```text
Beta(β1_{t+1}^s, β2_{t+1}^s) = Beta(β1_t^s + k_t^s, β2_t^s + n − k_t^s) (Table 3, Model 3 'BB Unbiased'; also Eq. 19: Q_t^s | k_t^s, t, β1_t^s, β2_t^s ~ Beta(β1_t^s + k_t^s, β2_t^s + t − k_t^s)); mean estimate β̂_t^s = β1_t^s / (β1_t^s + β2_t^s) (Eq. 21); p(bet = Correct)_{t+1} = 1 / (1 + e^{−τ(E_t − 0.5)}) (Eq. 22) (Chapter 3, Study 3, 'Bayesian Models' and 'Model Fitting and Comparison')
```

**Social term (LLM generated):**

```text
No social parameter in the winning unbiased model: k_t^s is the number of correct (or generous) responses observed from source s, so the whole belief is about the other person's expertise or generosity; the losing congruence-bias models scale the evidence by γ_1 (congruent) or γ_2 (incongruent) depending on the source's other trait: Beta(β1_t^s + γ·k_t^s, β2_t^s + γ·(n − k_t^s)) (Table 3, Models 4-5; Eq. 20)
```

**Social parameter(s):** alpha_1 / alpha_2 (RL) and gamma_1 / gamma_2 (beta-binomial): congruence-contingent learning rates and evidence-scaling parameters, where congruent evidence means a value-similar source answering a blup question correctly or a dissimilar source answering incorrectly (expertise models), or an accurate source agreeing with the participant on a value question or an inaccurate source disagreeing (similarity models). These belong to the LOSING models. The winning unbiased model has no social parameter, which is the study's modelling conclusion.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL Unbiased | Rescorla-Wagner / temporal-difference RL | 2 | BIC 13188 / AIC 12807 (blup Set 1); BIC 13184 / AIC 12803 (value Set 1); pseudo-R2 0.09 |
| RL Congruence Bias (separate alpha for congruent vs incongruent evidence) | Rescorla-Wagner / temporal-difference RL | 3 | BIC 13160 / AIC 12588 (blup Set 1); BIC 13374 / AIC 12802 (value Set 1) |
| BB Unbiased (standard beta-binomial) | Beta-binomial Bayesian updating | 3 | BIC 13028 / AIC 12456 (blup Set 1); BIC 13109 / AIC 12537 (value Set 1); pseudo-R2 0.12 |
| BB with 1 scaling parameter (gamma) | Beta-binomial Bayesian updating | 4 | BIC 13116 / AIC 12354 (blup Set 1); BIC 13267 / AIC 12504 (value Set 1) |
| BB Congruence Bias (gamma_1 congruent, gamma_2 incongruent) | Beta-binomial Bayesian updating | 5 | BIC 13093 / AIC 12140 (blup Set 1); BIC 13477 / AIC 12523 (value Set 1) |

**Comparison metric:** BIC and AIC (summed across participants and as the percentage of participants best fit by each model), McFadden pseudo-R^2 against a 50%-betting null model, and Wilcoxon signed-rank tests on the paired congruent vs incongruent parameters. The authors state the per-participant best-fit counts are the most interpretable index because the aggregate BIC and AIC disagree.

**Fitting method:** individual-level-fit — maximum-likelihood estimation using Matlab R2019a fmincon to minimize the negative log likelihood, separately for each betting-condition participant

**Fitted data:** choice behavior — the participant's trial-by-trial binary bets on whether each of the four sources would answer the blup question correctly (expertise models) or would agree with the participant's answer on the personal-values question (similarity models); betting-condition participants only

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

**Method:** behavioural (online; UCL Psychology subject pool, Qualtrics); preregistered between-subjects design

**Population:** healthy young adults; first-year UCL BSc Psychology undergraduates recruited through the departmental subject pool, tested online (mean age 18.57 (SD = 0.88); exact range not reported)

**Sample size:** N=128 analysed (113 female, 13 male, 2 other; mean age 18.57, SD = 0.88), first-year UCL BSc Psychology undergraduates recruited through the departmental subject pool. 135 collected; 7 excluded (3 used phones, 1 used an incompatible browser, 1 data-recording error, 2 failed more than one attention check). Betting condition n = 62 by the rmANOVA degrees of freedom (F(1,61)); computational models were fit to this betting subsample only. Preregistered target was 110-135 based on power analyses giving 85% power.

**Publication type:** thesis

**Preregistered:** Yes — design, statistical analyses and hypotheses (H1a, H1b, H2a, H2b), the random-intercept-only GLME specification, the exclusion rule and the follow-up analyses were preregistered on the Open Science Framework at https://osf.io/yj3m7. Deviations and exploratory analyses are labelled as such in the text.

**Code / repository:** not reported

**Limitations (from the paper):**

- Contrary to what we predicted in H1a, there was no interaction between source similarity and the betting condition
- the rmANOVA did not support our hypothesis (H2a) that betting would attenuate the effect of value similarity on participants' competence ratings
- it should be noted that we did not power our experiment to investigate this three-way interaction
- in contrast to the results of the confirmatory analysis, two analyses of the betting data from the Blup trials indicated that participants were no more likely to expect sources that shared their values to be correct
- it is possible that participants in the non-betting condition were able to fully learn about value similarity (i.e., they were at ceiling levels), due to the large discrepancy between similar sources (80% agreement) and dissimilar sources (20% agreement)
- computational modelling did not indicate that this difference in betting behaviour at the average level was characterised by a congruence bias — it is possible that the modelling procedure provided a less sensitive test than the analysis of the mean behaviour across all trials
- alternatively, the bias that we observed at the average level may have been driven by a different mechanism from the one we tested
- as these models provided a worse fit to the data than the unbiased versions, and the analyses of the learning rates and scaling parameters is inconsistent, we concluded that they do not indicate that there is a general congruence bias
- the overall BICs and AICs tend to offer contradictory conclusions
- it is possible that our models are not correctly parameterised to capture the specific learning bias that participants are exhibiting
- there are several features, other than the inclusion of betting, that could explain why we found similarity influenced expertise learning and information-seeking in the studies in chapter two and four but not three
- further research would be needed to disentangle whether each of these features affect the degree to which irrelevant source characteristics influence expertise learning and information-seeking in this experimental task

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model — MEDIUM: the unbiased beta-binomial has the lowest BIC and the highest best-fit counts, but AIC favours congruence-bias variants throughout and the authors explicitly decline to adjudicate on aggregate fit. Additionally the text names 'the standard beta-binomial model (Model 5)' for the simulation, but Model 5 is the congruence-bias model, so which model generated Figure 31 cannot be confirmed. all_models_tested n_params — MEDIUM: inferred, never tabulated. model_params — MEDIUM/LOW: no fitted values for the winning model. sample_size betting-condition n — MEDIUM: n = 62 is inferred from F(1,61) degrees of freedom, not stated directly. doi — MEDIUM/LOW: none printed. wc_rule3 — MEDIUM: simulations are post-fit validation, not pre-fit design simulation. wc_rule8 — MEDIUM: the posterior predictive check is in-sample and reaches only 57% accuracy against a 50% floor. main_result similarity-learning parameter tests — MEDIUM: reported faithfully but internally contradictory, and Table 16's row labels are wrong (they say political/quiz trials in a study that has value/blup trials).

---

Study ID `e444ce79433e53afa_s6` · [Open this study on the review website](../index.html#paper/marks2022c)
