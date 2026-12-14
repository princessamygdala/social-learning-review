# Shakeri et al. (2026)

**Decoding the social mind in depression: A computational dissociation between explicit trust and implicit belief updating**

Shakeri, S., & Khodabakhsh Pirkalani, R. (2026). Decoding the social mind in depression: A computational dissociation between explicit trust and implicit belief updating. Acta Psychologica, 264, 106470. https://doi.org/10.1016/j.actpsy.2026.106470

2026 · peer-reviewed journal · [DOI: 10.1016/j.actpsy.2026.106470](https://doi.org/10.1016/j.actpsy.2026.106470)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: intracranial, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Trust learning and belief updating about a partner's trustworthiness in relation to depressive symptom severity. The paper contrasts two levels of social cognition: explicit, consciously reportable posterior beliefs about whether a trustee is trustworthy, and an implicit evidence-weighting index (the likelihood term of Bayes' rule, which the authors call 'likelihood bias') that is derived algebraically from each participant's own prior and posterior probability ratings. The core question is whether depressive symptoms bias these two levels in the same way, and whether either is context-dependent (trustworthy vs untrustworthy partner).

**Task description:** Participants played a modified Trust Game as the investor, deciding on each trial whether to invest two tokens with a 'trustee' (gaining four coins if the trustee reciprocated, losing the two tokens if not) or to decline and keep the tokens; full feedback about the trustee's choice was given on every trial. Two counterbalanced blocks of eight trials each paired the participant with a different avatar trustee who reciprocated on 75% (trustworthy) or 25% (untrustworthy) of trials, and participants rated the probability that the trustee was trustworthy immediately before and immediately after each block.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the trustee's trial-by-trial reciprocate/defect decisions and the resulting token gains and losses (full feedback each trial) |
| Target (learns about) | other; the trustee's trustworthiness (subjective probability that the partner is a trustworthy person) |
| f, model | Bayesian belief updating (generic) |
| θ, social parameter | P(O\|H) likelihood bias |
| Y, fit to | Self-report ratings: the pre-block and post-block subjective probability estimates that the trustee is trustworthy. Choice behavior (number of investment decisions) was analyzed only correlationally and was not used to derive or constrain the computational index. |

## Computational level

**Players:** Single agent (participant as investor), dyadic per block, two partners in total (one trustworthy, one untrustworthy trustee). Trustees were computer-simulated: their reciprocation was generated probabilistically (6/8 or 2/8 trials) and no real second person took part.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Belief and knowledge inference; Reciprocity

**Agent goal:**

- Inference: Inferring the probability that the trustee is a trustworthy person from their observed reciprocate/defect pattern, reported explicitly as a percentage before and after each eight-trial block (prior P(H) and posterior P(H|O)).
- Action / policy: Deciding on each trial whether to invest the two tokens with the trustee or to decline and keep them; the number of investment choices per condition is the study's cooperative-behavior measure.

**Partner type:** artificial (Two cartoon avatars with neutral expressions, both labeled 'Trustee', whose reciprocation was generated probabilistically by the program (6 of 8 trials in the trustworthy block, 2 of 8 in the untrustworthy block). The authors list the use of simulated trustees as a limitation on ecological validity.)

**Setting:** unclear

**Stimuli:** Cartoon avatars with neutral facial expressions labeled 'Trustee' (a different avatar per block, held constant within a block and re-displayed during belief ratings); monetary token outcomes (endowment of 2 tokens, return of 4 coins on reciprocation, loss of 2 coins on defection); continuous percentage probability scales for the prior and posterior trust ratings; Beck Depression Inventory-II (Persian version, 21 items).

### Main results and effect sizes

- Main effect of game condition on logit posterior belief: beliefs were lower after the untrustworthy than the trustworthy partner (standardized/unstandardized beta = -1.62, SE = 0.11, t(334) = -14.40, 95% CI [-1.85, -1.40]).
- Main effect of depression (BDI-II) on logit posterior belief: higher depressive symptoms predicted lower posterior trust beliefs (beta = -0.02, SE = 0.01, t(334) = -3.70, 95% CI [-0.03, -0.01]).
- Condition x depression interaction on posterior belief was not significant (beta = -0.01, SE = 0.01, t(334) = -1.02, 95% CI [-0.02, 0.01]), i.e. the negative association held equally in both social contexts. Model fit: AIC = 678.27, BIC = 688.89.
- Main effect of game condition on logit likelihood bias: lower likelihood bias in the untrustworthy condition (beta = -1.75, SE = 0.12, t(334) = -14.32, 95% CI [-1.99, -1.51]).
- No main effect of depression on likelihood bias (beta = 0.002, SE = 0.01, t(334) = 0.35, 95% CI [-0.010, 0.012]).
- Significant condition x depression interaction on likelihood bias (beta = -0.016, SE = 0.007, t(334) = -2.17, 95% CI [-0.030, -0.001]); simple slopes showed the depression-likelihood bias relationship only in the untrustworthy condition (beta = -0.01, SE = 0.005, t(334) = -2.80, 95% CI [-0.024, -0.004]) and not in the trustworthy condition (beta = 0.002, SE = 0.005, t(334) = 0.34, 95% CI [-0.009, 0.012]). Model fit: AIC = 725.21, BIC = 732.84.
- Depression correlated negatively with the number of cooperative (investment) choices in the untrustworthy condition (r = -0.27) but not in the trustworthy condition (r = -0.05).
- Descriptively, cooperative choices were similar across conditions (untrustworthy M = 4.2, SD = 1.49; trustworthy M = 4.5, SD = 1.48 out of 8).

**Effect sizes:**

- Unstandardized regression coefficients with SEs and 95% CIs from the two linear mixed-effects models: posterior belief - condition beta = -1.62 [-1.85, -1.40], depression beta = -0.02 [-0.03, -0.01], interaction beta = -0.01 [-0.02, 0.01]; likelihood bias - condition beta = -1.75 [-1.99, -1.51], depression beta = 0.002 [-0.010, 0.012], interaction beta = -0.016 [-0.030, -0.001], simple slope untrustworthy beta = -0.01 [-0.024, -0.004], simple slope trustworthy beta = 0.002 [-0.009, 0.012]. Pearson correlations with cooperative choice frequency: r = -0.27 (untrustworthy), r = -0.05 (trustworthy). Model fit indices: posterior-belief model AIC = 678.27, BIC = 688.89; likelihood-bias model AIC = 725.21, BIC = 732.84. No Cohen's d, eta-squared, R-squared, Bayes factor or odds ratio is reported anywhere in the paper; the a priori power analysis assumed f-squared = 0.08 but no observed f-squared is given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the 'trustee', a computer-simulated partner presented as a cartoon avatar; two different trustees, one per block). [social] |
| Source content | outcome - the trustee's reciprocation or defection on each of the 8 trials in a block, delivered as full feedback (participants saw what the trustee would have done even when they chose not to invest). The trustee's decision is simultaneously an action/policy and the outcome the participant receives, so source content is joint action/policy + outcome, with the outcome (four coins returned vs two coins lost) carrying the monetary consequence. [social] |
| Target type | other (the trustee). [social] |
| Target content | state (mental state / trait) - the probability that the trustee 'is a trustworthy person', rated as a subjective percentage before and after each block. The learning target is a dispositional attribution about the partner, not simply the reward rate, although the authors concede in their limitations that participants may have interpreted the rating as an expectation of reward rather than as stable interpersonal trust. [social] |

## Algorithmic level

**Winning model:** Simplified Bayesian-inspired updating framework: P(H|O) = P(O|H)P(H) / [P(O|H)P(H) + P(O|not-H)P(not-H)], inverted under the symmetric-precision assumption P(O|not-H) = P(not-O|H) to solve for the likelihood term P(O|H), which is taken as the 'likelihood bias' index. P(H) is the participant's pre-block probability rating and P(H|O) the post-block rating; O is the full set of 8 observed trustee behaviors in a block. There is no free parameter, no trial-by-trial update rule and no competing model, so there is no 'winning' model in the model-comparison sense.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayes' rule inversion (single-step Bayesian belief updating over a binary hypothesis, with a symmetric-precision constraint P(O|not-H) = P(not-O|H) imposed to make the inversion identifiable). The authors state explicitly that this is 'a simplified, Bayesian-inspired updating framework' and 'a heuristic simplification rather than a full Bayesian model'.

**Class:** Evidence-weighting / likelihood-estimation bias index: an algebraically recovered measure of how strongly a participant treated the observed sequence of partner behaviors as diagnostic of trustworthiness. It is a static, block-level index computed from two self-reported ratings, not a prediction-error or trial-wise learning mechanism.

**MB / MF / Bayesian:** Bayesian (single-step Bayes rule inversion; not a reinforcement-learning model, so MB/MF does not apply)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- No free parameters were estimated. The framework contains four quantities: P(H) = prior belief, the participant's pre-block percentage rating that the trustee is trustworthy [S]; P(H|O) = posterior belief, the post-block percentage rating [S]; P(O|H) = the likelihood term, computed per participant per block and used as the 'likelihood bias' index [S]; P(O|not-H) = the complementary likelihood, constrained by the symmetric-precision assumption to equal P(not-O|H). The paper reports no mean fitted value, SD or range for likelihood bias, for prior beliefs or for posterior beliefs in either condition; only the regression coefficients on the logit-transformed values are given, and the descriptive statistics reported are for cooperative-choice counts only.

**Social parameter(s):** Likelihood bias, P(O|H) [S]: the implicit weight an individual gives to the observed pattern of a social partner's behavior as evidence for the hypothesis that the partner is trustworthy. Lower values indicate that the observed behavior was treated as less consistent with trustworthiness; the authors interpret reduced P(O|H) in the untrustworthy condition as an inability to entertain the possibility that a trustworthy person might occasionally defect, i.e. dichotomous processing of negative social evidence. The explicit posterior belief P(H|O) [S] is the paired social quantity at the explicit level.

**Social parameter, fitted value:** P(O|H) likelihood bias

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Simplified Bayesian-inspired updating framework with symmetric precision (likelihood bias index) | Bayes' rule inversion over a binary hypothesis with symmetric error rates | 0 | None. No model comparison of computational models was performed: only one framework was implemented, it has no free parameters, and it was solved algebraically per participant. The AIC and BIC values reported in the Results (678.27/688.89 and 725.21/732.84) belong to the two linear mixed-effects regression models of the behavioral and derived measures, not to a comparison between computational models. |

**Comparison metric:** None for the computational framework - no model comparison was carried out because only one framework with zero free parameters was used. AIC and BIC are reported only for the two linear mixed-effects regressions (posterior-belief model AIC = 678.27, BIC = 688.89; likelihood-bias model AIC = 725.21, BIC = 732.84).

**Fitting method:** params-calculated-independently. The likelihood term was computed individually for each participant and each block by algebraic inversion of Bayes' rule applied to that participant's own pre-block and post-block probability ratings, with the symmetric-precision assumption supplying the extra constraint. No maximum-likelihood or Bayesian estimation, no optimization over trial-by-trial choices, and no hierarchical or group-level fitting was performed. The authors state that the method 'provides a static estimate of implicit probability by comparing pre- and post-task ratings'.

**Fitted data:** Self-report ratings: the pre-block and post-block subjective probability estimates that the trustee is trustworthy. Choice behavior (number of investment decisions) was analyzed only correlationally and was not used to derive or constrain the computational index.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The behavioral contrast structure was the within-subject comparison of the untrustworthy (25% reciprocation) versus trustworthy (75% reciprocation) partner blocks, crossed with continuous BDI-II score.

**Key regions:** N/A (no neuroimaging). The Discussion cites other authors' neuroanatomical findings on trust and depression vulnerability (Fermin et al., 2022) but reports no neural data of its own.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral, computer-based laboratory task with self-report questionnaire. No neuroimaging, electrophysiology or stimulation. Analyses were linear mixed-effects regressions (SPSS v26) on logit-transformed posterior belief and logit-transformed likelihood bias, plus Pearson correlations with risk-taking frequency.

**Population:** Healthy / subclinical adults: university students at the University of Tehran, with depression measured dimensionally (BDI-II) across the sample rather than by diagnosis. Participants on psychiatric medication or in ongoing psychotherapy, with current suicidal ideation, with a substance-abuse history, or with psychiatric diagnoses other than depression were excluded. Persian-speaking Iranian sample. (18-35 years (inclusion criterion). Mean age 23.25 years, SD = 5.6, reported for the 187 recruited; age statistics for the final analyzed sample of 169 are not reported separately.)

**Sample size:** N = 169 analyzed (88 female, 81 male). 187 participants were recruited (mean age 23.25 years, SD = 5.6); 16 were excluded for current neuroleptic medication or ongoing psychotherapy and 3 for incomplete data. Inclusion age range 18-35 years. Students at the University of Tehran, recruited by convenience sampling. A priori power analysis (G*Power 3.1, f-squared = 0.08, alpha = .05, power = .80) indicated a minimum of approximately 88 participants.

**Publication type:** peer-reviewed journal

**Preregistered:** No (the authors state explicitly: 'this study was not preregistered, and its analyses are exploratory in nature')

**Code / repository:** not reported

**Limitations (from the paper):**

- Trustworthiness was measured using subjective probability estimates, which participants may have interpreted more as expectations of reward than as stable interpersonal trust
- each trust game condition included only eight trials, and while this design minimized participant fatigue, the limited number of trials may have reduced the stability of belief updating estimates
- the approach to deriving the likelihood bias index represents a heuristic simplification rather than a full Bayesian model, algebraically derived from participants' prior and posterior beliefs, providing a tractable proxy for observational bias but not capturing trial-by-trial learning dynamics or subjective likelihoods as hierarchical Bayesian models would
- the use of simulated trustees may have limited ecological validity, and although computer-based simulations allow for strict experimental control, they may not fully engage the affective and cognitive processes involved in real-life social interactions
- the exclusion of individuals receiving psychopharmacological treatment or psychotherapy means the findings are most directly applicable to untreated, subclinical populations, limiting clinical translatability
- the study was not preregistered and its analyses are exploratory in nature, and the absence of a preregistered analysis plan increases the risk of false positive discoveries because the data were used both to generate and test the observed effects, so the findings must be considered preliminary and require rigorous testing in preregistered, confirmatory studies.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule1 (MEDIUM): scored Partial rather than Yes. The Trust Game is an established paradigm that engages trust belief formation, but with only 8 trials per partner and beliefs sampled only pre- and post-block, the design cannot resolve the updating process it targets.
- wc_rule4 (MEDIUM): scored No. Nothing was fitted by maximum likelihood or Bayesian estimation; the single computational quantity was solved algebraically per participant. Some reviewers might score this NA on the grounds that there is nothing to fit.
- wc_rule10 (MEDIUM): scored Partial. The anonymized dataset is deposited on OSF (https://osf.io/2va6x/) and results are reported with CIs, but no analysis code is shared and the derivation of the likelihood bias is incompletely specified, so the analysis is not reproducible from what is shared plus what is written.
- model_family and model_class (MEDIUM): the paper offers no name for its framework beyond 'Bayesian-inspired'; the labels used here are my characterization of what Equations 1-2 actually do.
- model_params (HIGH for the list of quantities, but note that no fitted values are reported for any of them).
- effect_size (HIGH for what is reported): the betas are given as reported; the paper does not state whether they are standardized, and the predictors (BDI-II total, binary condition) appear to be on raw scales, so they are read here as unstandardized.
- learning_mode target content (MEDIUM): coded as a trait/mental-state attribution because the rating asks whether the partner 'is a trustworthy person', but the authors concede participants may have treated it as a reward expectancy.
- outcome_modality (MEDIUM): the token/coin payoffs are described but the paper never says whether they were paid out in real money.

---

Study ID `7a275d851894a5b25_s1` · [Open this study on the review website](../index.html#paper/shakeri2026a)
