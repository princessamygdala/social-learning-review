# Rybicki et al. (2022)

**Dopaminergic challenge dissociates learning from primary versus secondary sources of information**

Rybicki, A. J., Sowden, S. L., Schuster, B., & Cook, J. L. (2022). Dopaminergic challenge dissociates learning from primary versus secondary sources of information. eLife, 11, e74893. https://doi.org/10.7554/eLife.74893

2022 · peer-reviewed journal · [DOI: 10.7554/eLife.74893](https://doi.org/10.7554/eLife.74893)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, pharmacological, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether dopaminergic modulation (the D2 antagonist haloperidol) dissociates learning from two simultaneous information sources along a social-versus-individual axis or along a primary-versus-secondary axis.

**Study focus (LLM generated):** Neurochemical specificity of social learning: whether dopaminergic modulation (D2 antagonism with haloperidol) dissociates learning along a social versus individual axis or along a primary versus secondary (learning-hierarchy status) axis, by orthogonalizing the two factors in a between-groups pharmacological design.

**Task description:** Participants completed an adapted version of the Behrens et al. (2008) volatility task in which they chose between two options for points while a red stimulus indicated the most popular choice of four participants who had previously completed the task; both the reward probabilities of the colored options and the accuracy of the group's recommendation varied across stable and volatile phases according to uncorrelated schedules. In the individual-primary group the colored boxes appeared first, were highly salient and were directly indicated by the feedback (social information secondary); in the social-primary group the group's red box appeared first, was highly salient and was directly indicated by the tick/cross feedback (color information secondary). Each participant performed 120 trials on each of two days, once under 2.5 mg haloperidol and once under placebo (double-blind, counterbalanced crossover).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes) and group (four previous participants' modal choice); which of the two is the primary source is set by between-groups assignment |
| Target (learns about) | World (which color is currently rewarded) and group (probability that the group's recommendation is currently correct) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_primary_stable, α_primary_volatile, α_secondary_stable, α_secondary_volatile, β, ζ, V_primary(initial), V_secondary(initial) |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (a group of four previous participants represented by one aggregate cue); between-groups manipulation of which source is primary

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Social cue integration; Source credibility and expertise; Individual versus social learning trade-off; Strategy arbitration and selection; Pharmacological intervention; Uncertainty and change

**Agent goal:**

- Prediction: Predicting on each trial whether blue or green (or going with the group) will be rewarded, from own outcome history and from the group's recommendation, with separate learning rates for primary and secondary sources in stable and volatile phases.
- Evaluation: Evaluating how to weight the secondary relative to the primary information source when choosing (parameter zeta) and tracking whether the group's recommendation is currently correct.

**Partner type:** artificial (The red box/frame was described as the most popular choice of four participants who had previously completed the task; its accuracy followed an uncorrelated pseudo-randomised schedule (Appendix 2), so no real prior participants' choices were used.)

**Setting:** lab

**Stimuli:** Abstract colored shapes (blue/green boxes or frames; yellow/purple on day 2), a red box/frame standing for the group's modal choice (blue frame on day 2), blue/green or tick/cross feedback indicators, points

### Main results and effect sizes

- Manipulation check (placebo only): beta_optimal weights were higher for the primary than the secondary information source (F(1,29) = 6.594; primary mean 0.872 (SE 0.101) vs secondary 0.438 (SE 0.101), t(29) = 2.568), and higher overall for the social-primary than the individual-primary group (F(1,29) = 10.423; 0.833 (0.078) vs 0.477 (0.078), t(29) = 3.228), with no information x group interaction (F(1,29) = 0.067), i.e. participants learned more optimally from the primary source irrespective of its social nature
- Drug x information-source interaction on learning rate alpha (square-root transformed): F(1,203) = 6.852, unstandardized beta = 0.026 (SE 0.010), t = 2.62, 95% CI [0.010, 0.050]
- Haloperidol reduced alpha_primary relative to placebo (z(30) = -2.050) but did not significantly change alpha_secondary (z(30) = 1.654)
- Under placebo alpha_primary (0.451, SE 0.025) exceeded alpha_secondary (0.370, SE 0.025; z(30) = 2.861); this difference was abolished under haloperidol (0.393 vs 0.417; z(30) = -0.843)
- No drug x information x group interaction (F(1,203) = 0.098), with BF_excl = 7.516 (moderate evidence for the null), i.e. the dopaminergic effect did not track the social/individual axis
- No main effects of drug (F(1,203) = 0.074), group (F(1,29) = 3.148) or volatility (F(1,203) = 1.470) on alpha; no drug effects on zeta (F(1,29) = 1.941, beta = -0.07 (0.050), CI [-0.170, 0.003]) or on beta (all n.s.)
- Optimality: drug x information interaction on alpha_diff (fitted minus optimal alpha) F(1,203) = 4.895, beta = 0.019 (SE 0.010), t = 2.212, CI [0.000, 0.040]; alpha_diff_primary differed significantly from zero under placebo (t(30) = 2.259) but not under haloperidol (t(30) = 0.319), i.e. haloperidol brought primary learning rates into the optimal range
- No main effect of drug on accuracy (haloperidol 0.600 (0.013) vs placebo 0.611 (0.010); F(1,29) = 0.904, eta_p^2 = 0.030)
- Under haloperidol, accuracy was predicted by a model containing alpha_secondary and alpha_primary (R = 0.450, F(2,28) = 3.560), with alpha_primary a significant positive predictor (standardized beta = 0.404 in the main text; standardized beta = 0.431 in Appendix 4-table 1); under placebo only alpha_secondary approached significance (F(1,29) = 3.981; R reported as 0.121 in the main text and 0.347 in Appendix 4iii)
- Accuracy was higher for the social-primary than the individual-primary group (0.629 (0.013) vs 0.586 (0.013); F(1,29) = 5.196, eta_p^2 = 0.152)
- Model validation: simulated and observed accuracy did not differ (placebo t = -0.866; haloperidol t = -0.280) and correlated (placebo r = 0.487; haloperidol r = 0.712); model-derived values for chosen options (0.607 (0.008)) exceeded unchosen (0.393 (0.008); t(30) = 12.558)
- Parameter recovery: recovered vs estimated alpha correlated under haloperidol (alpha_primary r = 0.991, alpha_secondary r = 0.961) and placebo (alpha_primary r = 0.975, alpha_secondary r = 0.984)
- Drug side effects: higher negative affect under haloperidol (F(1,31) = 4.749, eta_p^2 = 0.133) and slower log reaction times (1.580 (0.147) s vs 1.242 (0.150) s, eta^2 = 0.292)
- Supplementary n = 41 sample: the drug x information interaction was F(1,234) = 3.727, p = 0.054

**Effect sizes:**

- eta_p^2 = 0.030 (drug on accuracy); eta_p^2 = 0.152 (group on accuracy); eta_p^2 = 0.133 (drug on negative affect); eta^2 = 0.292 (drug on log RT); BF_excl = 7.516 (drug x information x group interaction); unstandardized LMM beta = 0.026 (SE 0.010), CI [0.010, 0.050] (drug x information on alpha); unstandardized LMM beta = 0.019 (SE 0.010), CI [0.000, 0.040] (drug x information on alpha_diff); standardized beta = 0.404 (main text) / 0.431 (Appendix 4-table 1) for alpha_primary predicting accuracy under haloperidol; R = 0.450 (haloperidol accuracy regression); r = 0.487 / 0.712 (simulated vs observed accuracy, placebo / haloperidol); r = 0.961-0.991 (parameter recovery). Most of the central learning-rate contrasts are reported only as F, t or z statistics with no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own trial-wise reward feedback) [non-social] |
| Source content | outcome (reward/no-reward indicator) [non-social] |
| Target type | world (reward contingencies of the blue/green stimuli) [non-social] |
| Target content | outcome (probability that a given color is correct) [non-social] |

## Algorithmic level

**Winning model:** Adapted Rescorla-Wagner, 'Model 4': 4 learning rates (alpha_primary_stable, alpha_primary_volatile, alpha_secondary_stable, alpha_secondary_volatile) + beta (inverse temperature) + zeta (weighting of secondary relative to primary value), with the two value streams combined as V_primary_combined = zeta*V_secondary_advice_weighted + (1-zeta)*V_primary and choice generated by a unit-square sigmoid

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with weighted integration of two parallel information sources

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_primary_stable: learning rate for the primary source in stable phases. Untransformed fitted means: placebo 0.290 (SE 0.041, range 0.027-0.721), haloperidol 0.218 (SE 0.033, range 0.013-0.699)
- alpha_primary_volatile: learning rate for the primary source in volatile phases. Placebo 0.184 (SE 0.018, range 0.024-0.477), haloperidol 0.169 (SE 0.029, range 0.010-0.578)
- alpha_secondary_stable: learning rate for the secondary source in stable phases. Placebo 0.151 (SE 0.025, range 0.004-0.612), haloperidol 0.202 (SE 0.026, range 0.011-0.584)
- alpha_secondary_volatile: learning rate for the secondary source in volatile phases. Placebo 0.187 (SE 0.028, range 0.011-0.591), haloperidol 0.200 (SE 0.023, range 0.014-0.481)
- beta: inverse decision temperature governing how deterministically learned values drive choice (prior log(48), variance 1). Fitted group mean not reported; authors state no drug, group or drug x group effects
- zeta [S]: weighting of the secondary relative to the primary information source (prior 0 in logit space, i.e. equal weighting; variance 10^2). Fitted group mean not reported; no significant drug or group effects
- V_primary(i), V_secondary(i): initial value estimates, allowed to vary across individuals (prior logit(0.5,1), variance 1); fitted means not reported, but both entered the accuracy regressions in Appendix 4iii
- Note on [S] tagging: no parameter is intrinsically social. For the individual-primary group alpha_secondary (and the secondary component of zeta) is the social parameter; for the social-primary group alpha_primary is the social parameter. This reversal is the paper's central design feature.
- Reference optimal values from the Bayesian optimal-learner fit to 100 synthetic datasets: alpha_optimal_primary_stable = 0.16, alpha_optimal_primary_volatile = 0.21, alpha_optimal_secondary_stable = 0.17, alpha_optimal_secondary_volatile = 0.19

**Update rule (LLM generated):**

```text
V_(i+1) = V_i + α(r_i − V_i) (Materials and methods, 'Perceptual model', p. 17), run as two RW predictors giving α_primary_stable, α_primary_volatile, α_secondary_stable, α_secondary_volatile; response model: V_primary(i+1) = ζ(V_secondary_advice_weighted(i+1)) + (1 − ζ)(V_primary(i+1)); V_secondary_advice_weighted(i+1) = |advice − V_secondary(i+1)|; P(y_(i+1) = 1 | V_primary(i+1)) = V_primary(i+1)^β / (V_primary(i+1)^β + (1 − V_primary(i+1))^β) (unit square sigmoid) ('Response model', pp. 17-18)
```

**Social term (LLM generated):**

```text
V_primary(i+1) = ζ(V_secondary_advice_weighted(i+1)) + (1 − ζ)(V_primary(i+1)), 'where ζ is a parameter that varies between individuals and that controls the weighting of secondary relative to primary sources of information', with V_secondary_advice_weighted(i+1) = |advice − V_secondary(i+1)| ('Response model', p. 18); which source is social depends on group (secondary = group cue for the individual-primary group, primary = group cue for the social-primary group)
```

**Social parameter(s):** zeta [S] -- the relative weighting of the secondary versus primary information source; in the individual-primary group this indexes reliance on the social (group) cue, in the social-primary group it indexes reliance on the non-social (color) cue. alpha_primary / alpha_secondary [S] -- the learning rate attaching to whichever source is social for that participant's group (social for alpha_secondary in the individual-primary group, social for alpha_primary in the social-primary group). Also relevant: beta_optimal, the regression weight of an optimal social-learner model against choices, used as a manipulation check rather than as a fitted model parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: classic RW, single learning rate | Rescorla-Wagner | 1 alpha (total free parameter count not stated) | random-effects BMS (exceedance / posterior model probability) |
| Model 2: separate alpha for primary and secondary sources | Rescorla-Wagner | 2 alpha (total not stated) | random-effects BMS |
| Model 3: single source alpha, separate alpha for volatile and stable blocks | Rescorla-Wagner | 2 alpha (total not stated) | random-effects BMS |
| Model 4 (WINNING): separate alpha for primary/secondary x volatile/stable | Rescorla-Wagner | 4 alpha + beta + zeta (initial values V_primary(i), V_secondary(i) were also allowed to vary; total free parameter count not stated) | random-effects BMS; exceedance probability ~1; posterior model probability p(H1\|y) = 0.762 placebo, 0.998 haloperidol; between-conditions p(H1\|y) = 0.999, protected exceedance probability 0.999 |
| Model 5: single source, separate alpha for rewarded and unrewarded trials | Rescorla-Wagner | 2 alpha (total not stated) | random-effects BMS |
| Model 6: separate alpha for primary/secondary x rewarded/unrewarded | Rescorla-Wagner | 4 alpha (total not stated) | random-effects BMS |
| Model 7: single source, separate alpha for volatile/stable x rewarded/unrewarded | Rescorla-Wagner | 4 alpha (total not stated) | random-effects BMS |
| Model 8: separate alpha for primary/secondary x volatile/stable x rewarded/unrewarded | Rescorla-Wagner | 8 alpha (total not stated) | random-effects BMS |

**Comparison metric:** Random-effects Bayesian model selection (VBA toolbox, VBA_groupBMC_btwConds.m): exceedance probability, protected exceedance probability and posterior model probability, with log model evidence approximated by free energy (F)

**Fitting method:** individual-level-fit (maximum a posteriori estimation with a quasi-Newton optimizer, quasinewton_optim_config.m, HGF toolbox v3 / TAPAS; alpha estimated in logit space with uninformative priors)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A -- no neuroimaging data were collected (behavioral pharmacology study)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Neuroscience

**Method:** pharmacological / behavioral

**Population:** healthy adults (19–42)

**Sample size:** N = 43 completed at least one session (Methods: aged 19-42, mean 26 (SD 6.3), 19 female; Results text instead gives aged 19-38, mean 25.950 (SE 0.970), 24 male / 19 female). Group allocation among the 43: individual-primary n = 21, social-primary n = 22. 33 completed both study days; 2 excluded for below-chance accuracy, giving the main analysed sample n = 31 (individual-primary n = 15, social-primary n = 16), matched on age, gender, BMI and verbal working memory. A supplementary analysis uses n = 41 (all participants with at least one complete day).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Code / repository:** not reported

**Limitations (from the paper):**

- Since temporal order, saliency, and reward feedback were manipulated simultaneously, we cannot determine which manipulation is the most influential
- though our results suggest shared neurochemical mechanisms for social and individual learning when they are matched in status, it does not follow that there are no dimensions along which social learning may be dissociated from individual learning -- it is possible that HAL has comparable effects on social and individual learning but that these effects (seen at an algorithmic level of analysis) are associated with activity in different brain regions (i.e. dissociations at an implementation level of analysis), and such a location-based dissociation requires further empirical investigation
- since we did not observe significant effects of HAL on learning from social or individual sources when they were secondary in status, it remains a logical possibility that social and individual learning can be neurochemically dissociated when they are the secondary source of information
- it is possible that social and individual learning share common dopaminergic mechanisms when they are the primary source, but differentially recruit other neurochemical systems, for instance serotonergic mechanisms
- an open question concerns whether HAL truly optimises or simply reduces learning rate -- since the current paradigm was not designed to test this hypothesis, a reduction in learning rate herein also corresponds to an optimisation of learning rate
- the success of our orthogonalisation depended on a design wherein the status of the learning source varied only between participants, so our study was not optimised for studying the rapid remodelling of learning hierarchies.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3 (MEDIUM): simulation is described (tapas_simModel.m used to generate synthetic response data, and 100 synthetic datasets were used to derive optimal learning rates), but it was performed after fitting, as model validation and parameter recovery, not as a pre-fitting design check. Scored Partial rather than Yes on that basis.
- effect_size (MEDIUM): the paper reports the central learning-rate results as F, t and z statistics with unstandardized mixed-model beta estimates and CIs; standardized effect sizes (eta_p^2) are given only for accuracy, mood, RT and some appendix analyses. The values transcribed are exactly as printed.
- sample_size (MEDIUM): the Results section and the Methods section disagree on the age range and mean (19-38, mean 25.950 vs 19-42, mean 26 (SD 6.3)) and the Methods gives '19 female' for n = 43 while the Results gives '24 males, 19 females'. Both reported verbatim rather than reconciled.
- all_models_tested n_params (LOW): the paper gives the update equations for all eight models but never states the total number of free parameters for any of them. The counts recorded are the number of learning rates readable from the equations; whether beta, zeta and the two initial values are free in every model is not stated.
- model_params beta and zeta fitted values (LOW): the paper reports only that there were no significant drug or group effects on beta and zeta; no group means or SEs are given anywhere in the article or appendices.
- Model 6 equation (LOW): the text prints only the V_primary update for Model 6; the parallel V_secondary update is implied by the naming scheme but not printed.
- partner_type (MEDIUM): the group cue is described to participants as the modal choice of four real previous participants, but the accuracy of that cue followed experimenter-set pseudo-randomized schedules and the instructions state the order of the other people's trials was shuffled, so it functions as a pre-recorded/predetermined rather than live social partner.
- main_result placebo regression statistic (MEDIUM): main text 'R = 0.121' and Appendix 4iii 'R = 0.347' refer to the same model; both are reported here rather than silently choosing one.
- eligibility_flag / other_notes (HIGH on the facts, MEDIUM on the recommended fix): the thesis chapter identification was verified directly against the thesis text file in papers/, where Chapter 6 carries this article's exact title and Chapter 4 is the separate genetics study.

---

Study ID `3b9a054a8b2343562_s1` · [Open this study on the review website](../index.html#paper/rybicki2022a)
