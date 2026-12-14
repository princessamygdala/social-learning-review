# Schulreich et al. (2026)

**Moral inference under stress: When we doubt our beliefs about good people**

Schulreich, S., Siegel, J., Stoffel, T., Crockett, M. J., & Schwabe, L. (2026). Moral inference under stress: When we doubt our beliefs about good people. Psychoneuroendocrinology, 192, 107972. https://doi.org/10.1016/j.psyneuen.2026.107972

2026 · peer-reviewed journal · [DOI: 10.1016/j.psyneuen.2026.107972](https://doi.org/10.1016/j.psyneuen.2026.107972)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral inference: learning another person's moral character (harm aversion) from their repeated money-versus-shock choices, and how acute psychosocial stress and cortisol reactivity change the volatility and uncertainty of those beliefs. The study tests whether stress amplifies the known asymmetry by which beliefs about harmful ('bad') agents are more volatile than beliefs about harm-averse ('good') agents.

**Task description:** After either the Trier Social Stress Test or a matched control procedure, participants predicted 48 consecutive choices of each of two agents (96 trials total, agent order counterbalanced) who decided between more money for themselves with more electric shocks to an anonymous third party, or less money with fewer shocks, and saw the agent's actual choice as feedback on every trial. One agent was simulated as harm-averse ('good', kappa = 0.7) and the other as less harm-averse ('bad', kappa = 0.3); every three trials participants rated their impression of the agent's character and their certainty about that impression.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (an observed agent); the agent's trial-by-trial choices between own money and shocks to a third party, shown as feedback after each prediction. |
| Target (learns about) | Other (the observed agent); their latent moral character, operationalized as harm aversion kappa (the exchange rate between own monetary gain and another person's pain). |
| f, model | hierarchical Gaussian filter |
| θ, social parameter | omega |
| Y, fit to | choice behavior (trial-by-trial binary predictions of the agent's choice). Subjective impression and certainty ratings were analyzed separately as model-free measures and were NOT fitted by the model. |

## Computational level

**Players:** Single agent (participant) as a passive observer, observing two targets sequentially (one 'good' and one 'bad' agent, order counterbalanced); a third party (anonymous shock recipient) is affected but never seen. Agents were presented as real previous participants but their choices were simulated.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Uncertainty and change; Modulators and contexts of learning; Moral learning; Harm and harm avoidance; Trait and impression learning; Uncertainty and change; Stress and threat inductions

**Agent goal:**

- Prediction: Predicting, on each of 48 trials per agent, which of the two money-versus-shock options the agent will choose, then seeing the agent's actual choice as feedback.
- Inference: Inferring each agent's latent moral character, operationalized as harm aversion kappa, the exchange rate between the agent's own monetary gain and another person's pain; impressions of character and certainty in them were rated every three trials.

**Partner type:** artificial (The two observed agents were simulated: their trial-by-trial choices were generated from a utility model with kappa fixed at 0.7 (good) or 0.3 (bad) and beta_agent fixed at 100. Participants were told the choices had been recorded from earlier participants; the supplement reports a manipulation check of how real participants believed the choices to be, and belief volatility for the bad agent correlated with that rating.)

**Setting:** lab

**Stimuli:** Trial-wise money-versus-shock option pairs presented on screen (monetary amounts in euros and numbers of electric shocks to a third party); visual analogue scales for character impression (0 = bad, 100 = good) and certainty (0 = very uncertain, 100 = very certain). Neither agent nor victim was physically present and no faces or identities were shown.

### Main results and effect sizes

- Stress manipulation check: TSST raised heart rate (Group x Time F(3.15, 377.91) = 33.17, partial eta-squared = 0.22), systolic BP (F(5.54, 664.42) = 9.91, partial eta-squared = 0.08), diastolic BP (F(4.95, 593.72) = 16.43, partial eta-squared = 0.12) and salivary cortisol (F(1.99, 239.25) = 31.01, partial eta-squared = 0.21), with cortisol peaking at +30 min, just before the first agent; within the stress group cortisol was higher before the first than the second agent (t(60) = 5.385, d = 0.69).
- Model comparison: the standard HGF won with a protected exceedance probability of 1 for both agents, and similarly when the stress and control groups were evaluated separately.
- Baseline asymmetry replicated: beliefs about the bad agent were more volatile (omega: bad M = -4.53 +/- 0.59; good M = -4.81 +/- 0.48; F(1, 118) = 20.39, partial eta-squared = 0.15) and more uncertain (mean sigma: bad 0.051 +/- 0.010; good 0.047 +/- 0.007; F(1, 118) = 14.87, partial eta-squared = 0.11) than beliefs about the good agent; final beliefs tracked the true characters (final mu: bad 0.25 +/- 0.03, good 0.74 +/- 0.02; F(1, 118) = 15966.21, partial eta-squared = 0.99).
- The asymmetry exceeded that of an ideal Bayesian observer (delta omega bad-good: participants 0.28 +/- 0.70 versus Bayesian 0.13 +/- 0.25; t(121) = 2.256, d = 0.20), i.e. the bias is not a property of the trial sequences.
- Subjective ratings mirrored it: less certainty about the bad agent (bad 70.00 +/- 17.49; good 73.14 +/- 16.39; F(1, 110) = 8.66, partial eta-squared = 0.07) and larger rating-to-rating updates for the bad agent (bad 6.33 +/- 4.33; good 5.48 +/- 3.32; F(1, 113) = 5.75, partial eta-squared = 0.05).
- MAIN RESULT: stress increased belief volatility for the good agent only, and only when the good agent came first (Group x Agent Type x Agent Order for omega: F(1, 118) = 4.15, partial eta-squared = 0.03; decomposed: good-first Group x Agent Type F(1, 59) = 5.65, partial eta-squared = 0.09, pcorr = .042; bad-first F(1, 59) = 0.32, partial eta-squared = 0.01). Pairwise: omega good-first stress = -4.64 +/- 0.55 versus control -4.89 +/- 0.52 (t(59) = 2.11, d = 0.54); no stress effect for bad-first (t(59) = 0.20, d = 0.05) or for either agent observed second.
- The same pattern appeared in belief uncertainty (final sigma: Group x Agent Type x Agent Order F(1, 118) = 5.38, partial eta-squared = 0.04) and in a trial-wise LMM (four-way interaction with log trial number: t(11290) = -5.44; good-first slope difference delta beta = 0.0009 +/- 0.0003, pcorr = .024).
- The effect survived the full unexcluded sample (F(1, 124) = 4.10, partial eta-squared = 0.03), control for chronic stress (p = .045), control for perceived realness of the agents' choices (F(1, 116) = 5.67, partial eta-squared = 0.05) and inclusion of sex (F(1, 114) = 4.41, partial eta-squared = 0.04). It disappeared when Agent Order was omitted (all p > .228).
- Cortisol: delta Cortisol x Agent Type x Agent Order on omega F(1, 118) = 5.44, partial eta-squared = 0.04 (and on mean uncertainty F(1, 118) = 4.96, partial eta-squared = 0.04). Robust regression: higher cortisol predicted higher volatility only for good-first (B = 0.0006, standardized beta = 0.23, t(59) = 2.15); good-second beta = -0.09, bad-first beta = -0.04, bad-second beta = -0.17. Within-group regressions were not significant (stress t(29) = 0.23; control t(28) = 1.51). The equivalent analysis with heart-rate reactivity was null (F(1, 118) = 1.62, partial eta-squared = 0.01).
- Stress reduced prediction accuracy for the good agent observed first (stress 81.38% versus control 84.93%; Group x Agent Type x Agent Order F(1, 118) = 4.32, partial eta-squared = 0.04; t(59) = 2.10, d = 0.53).
- Stress increased subjective impression updating overall (main effect F(1, 113) = 4.05, partial eta-squared = 0.04) but did not affect subjective certainty, final character ratings, prior expectations from first predictions, prediction noise beta, or trust-game behavior.
- Chronic stress (TICS) was unrelated to belief volatility (r good = -.006; r bad = .053).

**Effect sizes:**

- Partial eta-squared and Cohen's d throughout. Key values: stress manipulation partial eta-squared = 0.22 (heart rate), 0.21 (cortisol), 0.12 and 0.08 (blood pressure); agent-type asymmetry partial eta-squared = 0.15 (omega), 0.11 (mean sigma), 0.99 (final mu), 0.07 (subjective certainty), 0.05 (impression updating); the three-way stress interaction on omega partial eta-squared = 0.03, decomposed good-first partial eta-squared = 0.09 with d = 0.54; final sigma partial eta-squared = 0.04; cortisol three-way partial eta-squared = 0.04 with standardized beta = 0.23; prediction accuracy partial eta-squared = 0.04 with d = 0.53; deviation from the ideal Bayesian observer d = 0.20; cortisol peak before first versus second agent d = 0.69; null heart-rate analogue partial eta-squared = 0.01; chronic stress correlations r = -.006 and r = .053.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of two observed agents, described as real people who had taken part in earlier experiments; their choices were in fact simulated from a utility model). [social] |
| Source content | action/policy (the agent's binary choice between a more harmful, more profitable option and a less harmful, less profitable one, revealed as feedback after the participant's prediction). The monetary and shock magnitudes attached to each option are non-social stimulus features. [social] |
| Target type | other (the observed agent). [social] |
| Target content | state (mental state; the agent's latent moral trait, i.e. the harm-aversion parameter kappa expressing their exchange rate between own money and another person's pain). [social] |

## Algorithmic level

**Winning model:** Standard two-level Hierarchical Gaussian Filter (HGF) with a unit-square-sigmoid response model. x1 = the agent's upcoming choice on a trial; x2 = the agent's logit-transformed harm aversion kappa, evolving as a Gaussian random walk whose step size is set by the participant-specific tonic volatility parameter omega. Beliefs (mean mu, variance sigma) are updated by precision-weighted prediction errors under variational Bayesian inversion with a mean-field approximation. The response model maps the current belief onto a predicted choice via the same harm-aversion utility function used to simulate the agents, Vharm = (1 - kappa)*delta_money - kappa*delta_shocks, passed through a softmax with prediction-noise parameter beta_prediction. Priors (Table S2): omega mean -4, variance 1 (native space); mu2 fixed at 0.5 with variance 0 (logit space, equidistant from both agents' true kappa); sigma2 fixed at 0.35 with variance 0 (log space); beta mean 1, variance 1 (log space). Fitted group means for omega: bad agent -4.53 +/- 0.59, good agent -4.81 +/- 0.48.

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (two-level, reduced), with a softmax utility-based response model

**Class:** belief updating under uncertainty (precision-weighted updating of a latent trait estimate), with trait inference about another agent's moral disposition

**MB / MF / Bayesian:** Bayesian. The winning model is a hierarchical Bayesian filter over a latent trait, not a model-free RL scheme; the two Rescorla-Wagner competitors it beats are the model-free comparisons. The response model embeds a structural assumption about how the agent generates choices (the harm-aversion utility function), which is model-based in character.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega [S] - participant- and agent-specific tonic belief volatility at the second level, the rate at which beliefs about the agent's harm aversion evolve; prior mean -4, variance 1, estimated in native space. Fitted means: bad agent -4.53 +/- 0.59, good agent -4.81 +/- 0.48; good-first stress -4.64 +/- 0.55 versus good-first control -4.89 +/- 0.52; bad-first stress -4.38 +/- 0.74 versus bad-first control -4.49 +/- 0.51. beta_prediction - prediction noise / sensitivity of predictions to the inferred relative utility; prior mean 1, variance 1, estimated in log space; no group or agent effects (all p > .071); fitted values not reported. mu2 [S] - prior mean belief about the agent's kappa, FIXED at 0.5 (logit space) with variance 0, deliberately equidistant from both agents' true kappa. sigma2 [S] - prior variance on x2, FIXED at 0.35 (log space) with variance 0 so that good-versus-bad differences cannot arise from the priors. Derived latent quantities analyzed as outcomes rather than free parameters: trial-wise belief mean mu (final mu: bad 0.25 +/- 0.03, good 0.74 +/- 0.02) and trial-wise belief uncertainty sigma (mean sigma: bad 0.051 +/- 0.010, good 0.047 +/- 0.007). kappa_agent - the simulated agents' harm aversion, an experimental design value not a fitted parameter (bad 0.3, good 0.7), with beta_agent fixed at 100 to make the agents deterministic.

**Social parameter(s):** omega, tonic belief volatility, is the social parameter of interest: it quantifies how flexibly a participant revises a belief about another person's moral character, is estimated separately for the good and the bad agent, and carries both the replicated good/bad asymmetry and the stress effect. The derived belief uncertainty sigma is its coupled partner. mu2 and sigma2 are social priors about the target's character but are fixed by design rather than fitted, precisely so that group and agent differences cannot be attributed to them. kappa itself (harm aversion) is the social content being inferred, held in the model as the hidden state x2.

**Social parameter, fitted value:** omega

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF (standard; winning model) | two-level Hierarchical Gaussian Filter with fixed prior mean and variance on x2, plus utility/softmax response model | 2 free (omega tonic volatility; beta_prediction prediction noise); mu2 and sigma2 priors fixed | Bayesian model selection on log model evidences (random-effects, Rigoux/Stephan): protected exceedance probability = 1 for both agents, and similar when stress and control groups were evaluated separately |
| HGF_nofixmu | same HGF but with the prior belief about the agent's moral character freely estimated instead of fixed | 3 free (omega, beta_prediction, free prior mu2) | protected exceedance probability approximately 0 (Figure S1); numeric posterior model probability not stated |
| HGF_subkappa | same HGF but with the participant's own harm aversion (kappa_decision from the moral decision task) as the subject-specific prior on the agent's character | 2 free (omega, beta_prediction), prior set from an independently measured quantity | protected exceedance probability approximately 0 (Figure S1); numeric value not stated. Its loss is the paper's evidence that participants do not project their own moral preferences onto others. |
| 1-learning-rate Rescorla-Wagner | Rescorla-Wagner delta rule with a single fixed learning rate; no uncertainty-dependent updating | 2 (learning rate, prediction noise); not stated explicitly in the paper | protected exceedance probability approximately 0 (Figure S1); numeric value not stated |
| 2-learning-rate Rescorla-Wagner | Rescorla-Wagner with separate fixed learning rates for positive and negative outcomes | 3 (two learning rates, prediction noise); not stated explicitly in the paper | protected exceedance probability approximately 0 (Figure S1); numeric value not stated |

**Comparison metric:** Random-effects Bayesian model selection on log model evidences (Stephan et al. 2009; Rigoux et al. 2014), reported as posterior model probabilities and protected exceedance probabilities; the standard HGF reached a protected exceedance probability of 1 for both agents, computed for the whole sample and again separately for the stress and control groups.

**Fitting method:** individual-level-fit: variational Bayesian model inversion per participant and per agent using the HGF functions of the TAPAS toolbox in Matlab, with fixed priors listed in Supplementary Table S2; group-level comparison by random-effects BMS

**Fitted data:** choice behavior (trial-by-trial binary predictions of the agent's choice). Subjective impression and certainty ratings were analyzed separately as model-free measures and were NOT fitted by the model.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The design contrasts are Group (TSST stress versus control, between-subjects) x Agent Type (good versus bad, within-subjects) x Agent Order (good-bad versus bad-good, between-subjects), plus cortisol reactivity (AUCi) as a continuous between-subjects predictor.

**Key regions:** N/A (no neuroimaging). The paper speculates in the discussion about dmPFC, TPJ, anterior cingulate cortex and locus coeruleus on the basis of cited work, not its own data.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral plus psychoneuroendocrine: between-subjects TSST versus control stress induction with repeated salivary cortisol (6 time points, AUCi), blood pressure and heart rate (7 time points) and subjective stress ratings; hierarchical Bayesian computational modeling (HGF, TAPAS toolbox) of trial-wise predictions. No neuroimaging.

**Population:** healthy young adults, screened to exclude any lifetime neurological or mental disorder, current medication, smoking, illicit drug use, BMI outside 18.5-30, more than one year of psychology study, and (in women) hormonal contraception, pregnancy or lactation; university community sample, Hamburg, Germany (18-40 years by inclusion criterion; final sample M = 26.73, SD = 5.44 years)

**Sample size:** N = 122 in the final sample (61 women, 61 men; M age = 26.73, SD = 5.44 years; range restricted to 18-40 by screening), split evenly into stress (N = 61: 29 women, 32 men; M age = 26.64, SD = 5.94) and control (N = 61: 32 women, 29 men; M age = 26.82, SD = 4.95). 128 recruited; 6 excluded (2 for clinically relevant depression or social anxiety scores, 3 for chance-level prediction accuracy, 1 for an extreme cortisol response in the control group). Sub-analyses used smaller Ns: impression ratings N = 117, certainty ratings N = 114, trust game N = 114 (good agent) and N = 112 (bad agent), RMET N = 118, beauty contest N = 121. Recruited by campus advertisement and a student job portal at the University of Hamburg; hormonal contraception, pregnancy and lactation excluded in women, along with smoking, medication, BMI outside 18.5-30, and any neurological or mental disorder history.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes - preregistered at https://osf.io/rwudy on 30 May 2022, before data collection began on 1 June 2022, including an a priori power analysis. Deviations are listed in Supplementary Table S1: two non-preregistered exclusion criteria, a final N of 122 rather than 128, some counterbalancing imbalance from experimenter error (1 participant in the wrong Agent Order, 7 in the wrong trial sequence), 35 rather than 20 moral decision trials, and the addition of Agent Order as an analysis factor.

**Code / repository:** not reported

**Limitations (from the paper):**

- cortisol-specific effects cannot be dissociated from the broader stress manipulation given the current data and design
- although the observed association between cortisol and moral inference is consistent with a specific role for cortisol, it remains correlational
- future studies could employ pharmacological manipulations to determine whether cortisol causally mediates the stress effect
- we note for transparency that the factor Agent Order was not preregistered
- an alternative explanation of the time-dependent effect of stress on moral inference is that it reflects sequence effects induced by agent presentation order rather than dynamics of the stress response
- a key question that arises is whether the observed stress effect is specific to the moral domain or instead reflects a more domain-general effect
- the effect might not be unique to the moral domain either, if potentially domain-general but specific attributes drive the effect ... future research should therefore directly compare moral with other social (but non-moral) or non-social learning domains
- participant blinding was not possible due to the perceptible nature of the stress manipulation
- the present findings do not provide direct evidence that this mechanism is affiliative
- this does not rule out a potential role of stimulus-related arousal during the task, which was not measured
- future research should nevertheless consider perceived realness, for example by using task designs in which observations or interactions appear as realistic as possible
- due to the relocation of the first author to another country, data collection could not be continued to fill the gap (final N = 122 versus the preregistered 128)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested (MEDIUM - the four losing models' posterior model probabilities and protected exceedance probabilities are shown only as a bar chart in Figure S1, with no numeric table, and the free-parameter counts of the two Rescorla-Wagner variants are never stated; I have inferred them from the model descriptions and labeled them as not stated); model_params (MEDIUM - fitted values of beta_prediction are never reported, only that it showed no group or agent effects); wc_rule3 (MEDIUM - simulation is present but only for stimulus design and for the ideal-observer benchmark, not as a validation of the fitted model space; see other_notes); effect_size (HIGH - taken directly from the reported partial eta-squared and Cohen's d values); row granularity (MEDIUM - see other_notes: the moral decision task is recorded as a separate row under the contract's two-tasks-one-sample rule, and a human should confirm that split).

---

Study ID `ac9fbcd5d14409f4f_s1` · [Open this study on the review website](../index.html#paper/schulreich2026a)
