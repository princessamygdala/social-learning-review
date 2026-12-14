# Lenow et al. (2018)

**Altered trust learning mechanisms among female adolescent victims of interpersonal violence**

Lenow, J. K., Cisler, J. M., & Bush, K. (2018). Altered trust learning mechanisms among female adolescent victims of interpersonal violence. Journal of Interpersonal Violence, 33(1), 159-179. https://doi.org/10.1177/0886260515604411

2018 · peer-reviewed journal · [DOI: 10.1177/0886260515604411](https://doi.org/10.1177/0886260515604411)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 11

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether female adolescent victims of interpersonal violence show diminished performance on a social (trust) learning task and altered computationally modeled learning mechanisms (learning rate and preference stochasticity) compared with non-exposed adolescent girls.

**Study focus (LLM generated):** Trust learning in adolescent girls exposed to interpersonal violence (IV): whether a history of directly experienced physical/sexual assault or severe caregiver abuse is associated with altered learning rate and choice stochasticity when learning which of three faces is most trustworthy from observed reciprocation, and whether these parameters scale with the frequency of assault exposure.

**Task description:** On each trial the computer invested US\$10 of the participant's US\$50 cache in one of three same-sex faces (counterbalanced, not chosen by the participant), and the face either kept the US\$10 or returned US\$20; the participant then indicated which of the three faces she believed was most trustworthy. For the first 48 trials Face 1 returned money on 80% of trials, Face 2 on 50% and Face 3 on 20%, and at the task midpoint the Face 1 and Face 3 contingencies reversed.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; three face partners' observed reciprocation (returned vs. kept the participant's money), delivered passively without any choice by the participant |
| Target (learns about) | other; each face partner's trustworthiness, formalized as the probability that face returns the money |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), τ (preference stochasticity / softmax temperature) |
| Y, fit to | choice behavior - trial-by-trial trustworthiness ratings (which of the three faces was judged most trustworthy). Because participants never actually invested, the rating on trial t was treated as the face the participant would have chosen to invest in on trial t+1, and modeled as a choice. |

## Computational level

**Players:** Single agent (participant), multi-target (three same-sex face partners); non-interactive and observational, because the participant makes no investment decisions and the faces' behavior is predetermined and non-contingent on anything the participant does.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Trust and trustworthiness

**Agent goal:**

- Prediction: Predicting, for each of the three faces, the probability that it will return the invested money (expected trustworthiness theta updated by a Rescorla-Wagner rule with learning rate alpha).
- Inference: Inferring which of the three faces is currently the most trustworthy from the sequence of observed return/keep outcomes, including after the contingency reversal.
- Action / policy: Selecting on each trial which face to nominate as most trustworthy (modeled as the face the participant would invest in next via softmax with stochasticity tau).

**Partner type:** artificial (Three same-sex face photographs whose return/keep behavior was predetermined by the experimenters and identical for all participants (80%/50%/20%, with faces 1 and 3 reversing at the midpoint). The paper does not report what participants were told about who the faces were.)

**Setting:** lab

**Stimuli:** Three same-sex faces (the article says only 'three same-sex faces'; it does not state whether these were photographs of real people or computer-generated images); monetary outcomes drawn from a US\$50 starting cache, with a US\$10 investment either kept (US\$0 returned) or doubled (US\$20 returned); a trial-by-trial three-alternative trustworthiness rating.

### Main results and effect sizes

- Assaulted girls showed significantly lower model-estimated task performance (expected value of the decisions they would have made) than control girls, t = -2.72 (no standardized effect size reported)
- Assault exposure frequency was negatively related to task performance in robust regression, t = -4.65
- Assault frequency showed a marginal negative relationship with learning rate alpha, t = -2.03; a significant positive relationship with preference stochasticity tau, t = 2.65; and a significant positive relationship with the alpha x tau interaction, t = 3.18
- Decomposing the interaction: at high preference stochasticity (0.5 SD above the mean) learning rate was positively related to assault frequency, t = 2.73; at low preference stochasticity learning rate was unrelated to assault frequency (test statistic not given)
- Internal validity check: modeled performance was strongly related to learning rate (t = 7.70), to preference stochasticity (t = -5.54) and to their interaction (t = -7.36)
- Model comparison (Figure 2): the full model, free learning rate plus softmax exploration ('lr(vary) + exp'), predicted participants' trial-wise choices best (median prediction accuracy approximately .59), above free learning rate without exploration ('lr(vary)', approximately .45) and a no-learning model with the learning rate fixed at zero ('lr(0)', approximately .36); the 95% CI notches of the three medians did not overlap
- Within the assaulted sample, modeled performance was unrelated to PTSD symptom severity, depression symptoms, or age at first assault (no test statistics reported for these null results)

**Effect sizes:**

- No standardized effect sizes are reported anywhere in the article. All behavioral and modeling results are given as t statistics from robust regressions (with p values); no Cohen's d, r, eta-squared, R-squared, standardized beta, Bayes factor or odds ratio appears. Predictor variables were z scored before the regressions, so the reported t values index standardized slopes, but the slopes themselves are not printed. Model comparison is reported only as a notched boxplot of choice prediction accuracy with no numeric values in the text.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three same-sex face partners). The participant is not the actor: the computer chooses whom to invest in, so the participant never learns from her own chosen action. [social] |
| Source content | the partner's reciprocation decision (give back vs. keep) delivering a monetary outcome to the participant -> **joint** (action/policy + outcome). The paper itself reduces this to a binary outcome r = 1 (US\$20 returned) / r = 0 (US\$10 kept) for modeling purposes. [social] |
| Target type | other (each of the three faces, tracked separately) [social] |
| Target content | state (mental state / trait; the face's trustworthiness, formalized as the estimated probability theta_i of a positive outcome from that face) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner trustworthiness update with softmax choice ('lr(vary) + exp' in Figure 2): theta_i, t+1 = theta_i, t + alpha (r_t - theta_i, t), with choice probability p(i*_t) = exp(theta_i*, t / tau) / sum_i exp(theta_i, t / tau). Two free participant-level parameters, alpha (learning rate, [0,1]) and tau (preference stochasticity, (0, infinity)); theta initialized at .5 for all three faces, assuming no prior bias. Mean fitted values of alpha and tau are not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning with stochastic (softmax) selection among social targets

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, range [0,1]) - degree to which the most recently observed outcome from a face updates the expected trustworthiness of that face [S: the updating signal is a social partner's reciprocation]; tau (preference stochasticity / softmax temperature, range (0, infinity)) - exploration-exploitation balance governing how strongly differential expected trustworthiness determines which face is selected as most trustworthy [S: the choice is among social targets]; theta_i, t (expected trustworthiness of face i on trial t, initialized at .5 for all faces) - derived state variable, not a free parameter; r_t (binary outcome, 1 = US\$20 returned, 0 = US\$10 kept) - task input, not a parameter. Mean or median fitted values of alpha and tau are NOT reported for either group or for the sample as a whole; the parameters enter the analyses only as z scores.

**Update rule (LLM generated):**

$$
\theta _{i,t+1} = \theta _{i,t} + \alpha (r_t - \theta _{i,t})
$$

**Social term (LLM generated):**

```text
No separate social term: r_t in θ_{i, t+1} = θ_{i, t} + α(r_t − θ_{i, t}) is the binary reciprocation outcome (r = 1 when the US$10 investment yields US$20) of the face i selected on trial t; θ_{i, t} is the expected trustworthiness of face i (p. 166-167)
```

**Social parameter(s):** There is no parameter that is social in mathematical form (no separate self versus other learning rates, no other-regarding weight, no mentalizing term). Both fitted parameters are social only by task context: alpha [S] indexes how strongly one observed reciprocation by a partner revises the belief about that partner's trustworthiness, and tau [S] indexes randomness in judging which partner is most trustworthy. The authors interpret alpha as a recency bias in beliefs about conspecifics and tau as exploratory instability in social preference.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| lr(0): learning rate fixed at zero (no updating; expected trustworthiness stays at .5 for all faces) | Rescorla-Wagner (degenerate/no-learning baseline) | 0 | median prediction accuracy of subject decisions approximately .36 (read off the Figure 2 boxplot; no numeric value in text). Parameter count inferred from the figure label, not stated by the authors. |
| lr(vary): free learning rate, no exploration/softmax temperature parameter | Rescorla-Wagner | 1 | median prediction accuracy approximately .45 (read off Figure 2). Parameter count inferred from the figure label, not stated. |
| lr(vary) + exp: free learning rate plus softmax preference stochasticity (WINNER) | Rescorla-Wagner with softmax choice rule | 2 | median prediction accuracy approximately .59, 95% CI notch non-overlapping with the other two models (read off Figure 2). Parameter count inferred from the figure label, not stated. |

**Comparison metric:** Prediction accuracy of subject decisions (proportion of trial-wise choices correctly predicted by the model), plotted as notched boxplots across participants; non-overlapping 95% CI notches around the medians are used as the significance criterion (McGill, Tukey, & Larsen, 1978). No BIC, AIC, likelihood-ratio test, cross-validation statement, or Bayesian model comparison is reported, and the metric carries no complexity penalty even though the three models differ in number of free parameters. Numeric accuracies appear nowhere in the text; they exist only as the Figure 2 boxplot.

**Fitting method:** individual-level-fit - alpha and tau were solved separately for each participant by grid search (citing Ahn, Busemeyer, Wagenmakers, & Stout, 2008, and Nelder & Mead, 1965). The objective function is never named: the text states only that the trustworthiness and face-selection models 'yield trial-by-trial probability distribution estimates over the participant's choice of trustworthy faces for each pair of participant-specific parameters' and that 'we solved for each participant's parameters by grid search'. Grid bounds, grid resolution, priors and any regularization are not reported.

**Fitted data:** choice behavior - trial-by-trial trustworthiness ratings (which of the three faces was judged most trustworthy). Because participants never actually invested, the rating on trial t was treated as the face the participant would have chosen to invest in on trial t+1, and modeled as a choice.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging in this study

**Key regions:** N/A - no neuroimaging in this study

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural

**Population:** Clinical / at-risk versus healthy comparison: adolescent girls with a documented history of directly experienced interpersonal violence (sexual assault, physical assault, severe caregiver abuse), recruited from trauma-specialty clinics, general outpatient mental health clinics, community advertising and newspaper ads (n = 15; 20% current PTSD, 13.3% current MDD), compared with non-assaulted adolescent girls with no mental health diagnoses and no psychopharmacological treatment (n = 17). Exposure was characterized with the National Survey of Adolescents trauma interview; diagnoses with the K-SADS. (12-16 years; female only. Assaulted group M = 15.07 (SD 1.10), control group M = 14.29 (SD 1.21).)

**Sample size:** N = 32 adolescent girls aged 12-16: 15 with a history of directly experienced interpersonal violence (mean 3.67 (SD 2.61) direct assault types; mean age at first assault 7.27 (SD 3.35); mean age at last assault 12.13 (SD 2.97)) and 17 non-assaulted controls. Assaulted group mean age 15.07 (SD 1.10), control mean age 14.29 (SD 1.21). Current PTSD in 20% and current MDD in 13.3% of the assaulted group versus 0% of controls; verbal IQ did not differ (100.80 vs 106.53).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported - the article contains no preregistration statement and no data or code availability statement; only a conflict-of-interest declaration and a funding statement (NIH grants 1R21MH097784-01, T32 DA022981-02, UL1RR029884).

**Code / repository:** not reported

**Limitations (from the paper):**

- the groups do not differ exclusively on exposure to IV
- there are additional behavioral differences between the groups (e.g., past psychiatric diagnoses), which introduces an ambiguity as to whether the study's observed between-group differences in modeling outcomes are associated with exposure to IV per se
- because of the cross-sectional, correlational design of the current study, we cannot make causal inferences regarding the observed relationship between exposure to IV and the observed differences in modeling outcomes
- the small size of its sample, which was notably limited to female adolescents
- it is not clear that the current results would generalize to older- or mixed-sexed samples
- we cannot know whether the observed differences are specific to the social domain (i.e., the extent to which the current study's task selectively manipulated social cognitive constructs) or are, rather, domain-general
- we cannot disambiguate with the current study design whether the observed alterations reflect a task-specific overcorrection in learning rate and preference stochasticity or whether they reflect a preexisting bias in these learning variables

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested - LOW to MEDIUM: the identities of the three compared models are recoverable only from the Figure 2 x-axis label ('1 = lr(0); 2 = lr(vary); 3 = lr(vary) + exp'), which I read from the rendered figure image; the main text describes them only as 'models of participant behavior that incrementally increase complexity'. Parameter counts (0, 1, 2) are inferred from those labels, never stated. Median accuracies (.36, .45, .59) are read off the boxplot and are approximate.
- model_comparison_metric - MEDIUM: the y-axis of Figure 2 reads 'Prediction Accuracy of Subject Decision' and the caption describes the notch criterion, but the text never names the metric, gives no numbers, and never says whether accuracy was cross-validated or in-sample.
- model_params fitted values - HIGH confidence that no fitted values are reported; the parameters appear only as z scores in regressions.
- how_model_fit - MEDIUM: grid search is stated explicitly; the objective function (presumably maximum likelihood of the trial-wise choices) is implied by the description of the choice probability distribution but never named.
- task_description trial count - MEDIUM: 48 pre-reversal trials are stated and the reversal is at 'the task's midpoint', implying 96 total, but the total is never given.
- stimuli - MEDIUM: 'three same-sex faces' is the full description; the article does not say whether the faces were photographs or synthetic, nor whether the US\$50 was real money.
- eligibility_flag (automated agent) - MEDIUM: the flag rests on the absence of any statement about a cover story rather than on a positive statement that the faces were computerized. The give/keep sequences being predetermined and identical across participants is stated explicitly (HIGH).
- main_result null results - MEDIUM: the PTSD, depression and age-at-first-assault nulls are reported as p values only, with no test statistics.
- model_mb_mf - HIGH: model-free by construction (value updating from experienced outcomes with no transition or belief model).
- citation year - HIGH: 2018, see other_notes.
- social_param - MEDIUM: the judgment that neither parameter is social in mathematical form is mine, not the authors'; they describe alpha and tau as general learning and decision variables applied to a social task.

---

Study ID `dc7b96cddd99e31e3_s1` · [Open this study on the review website](../index.html#paper/lenow2018a)
