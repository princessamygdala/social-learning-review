# Wang et al. (2026), Study 1 of 2

**The role of oxytocin and cultural tightness in model-based learning of social incongruency (Study 1)**

Wang, J.-X., & Mu, Y. (2026). The role of oxytocin and cultural tightness in model-based learning of social incongruency. Hormones and Behavior, 177, 105873. https://doi.org/10.1016/j.yhbeh.2025.105873

2026 · peer-reviewed journal · [DOI: 10.1016/j.yhbeh.2025.105873](https://doi.org/10.1016/j.yhbeh.2025.105873)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Studies in this paper: Study 1 · [Study 2](wang2026c.md)

Tags: pharmacological, Healthy adults, Pharmacology, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Adaptation to and trial-by-trial learning of norm-based social incongruency: whether people show congruency effects and congruency sequence effects when judging the appropriateness of everyday social behaviors depicted in everyday scenes, and whether the dynamic learning rate estimated by a Bayesian flexible control model differs between social (behavior-scene norm violation) and non-social (face-gender, color-category) congruency tasks. Study 1 also introduces perceived cultural tightness-looseness as an individual-difference moderator and serves as the validation/pilot study for the oxytocin experiment reported as Study 2.

**Task description:** Fifty Chinese adults completed three congruency ('Stroop-like') tasks in counterbalanced order: a social congruency task in which a labeled social behavior (e.g. SINGING, SHOUTING, KISSING) was superimposed on a photograph of an everyday scene (e.g. museum, subway platform, concert) and the participant judged by key press whether the behavior was appropriate in that scene, plus a face-gender and a color-category control task. The 24 behavior-scene stimuli comprised 8 congruent, 8 weakly incongruent and 8 strongly incongruent pairs, each presented six times across three runs of 48 trials, and participants also completed a daily tightness-looseness scale, a trait anxiety inventory, and post-task appropriateness ratings of all stimuli.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; the sequence of behavior-scene stimuli and their congruency level, together with the participant's own trial-by-trial response speed. No social agent, no feedback and no outcome. |
| Target (learns about) | World/self; the current level of control demand in the task environment (how much incongruency to expect next), expressed as a Bayesian learning rate; the paper interprets this as adaptive learning of social norm incongruency. |
| f, model | Bayesian belief updating (generic) |
| θ, social parameter | learning rate |
| Y, fit to | Response times, specifically response speed (1/RT) on a trial-by-trial basis together with the congruency level of each trial. Error trials, post-error trials, outlier trials beyond 2.5 SD and post-outlier trials were excluded before analysis. Choice/appropriateness judgments themselves were analyzed as error rates and ratings but were not fitted by the model. |

## Computational level

**Players:** Single agent (participant) alone. No partner, no co-player, no experimenter interaction during the task, no feedback. The 'social' content is entirely in the stimulus material (depicted behaviors in depicted public scenes), not in any present or represented interaction partner.

**Agent constellation:** Individual

**Topic (LLM generated):** Norms, conformity and collective influence; Uncertainty and change; Norm learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting how much conflict the next trial will bring, that is the expected control demand given the recent sequence of congruent, weakly incongruent and strongly incongruent behavior-scene pairs, which the Bayesian flexible model expresses as a trial-by-trial learning rate over response speed (1/RT).
- Evaluation: Judging on each trial whether the displayed social behavior is appropriate in the displayed scene, that is evaluating the behavior against the participant's internalized norm for that setting.

**Partner type:** none (No partner, co-player or experimenter interaction during the task; the only social content is the depicted behaviors and scenes and, in the control task, photographs of faces.)

**Setting:** lab

**Stimuli:** Social congruency task: 24 behavior-scene compounds made by superimposing a Chinese textual behavior label (from singing, shouting, applauding, talking, kissing, crying, praying, biking, sleeping, bargaining, dancing) on photographs of daily scenes in which the behavior might occur; 8 congruent, 8 weakly incongruent, 8 strongly incongruent, validated in a separate pilot of 35 raters. Face congruency control task: 12 neutral-expression faces (6 male, 6 female) from the Max Planck FACES database with overlaid gender labels, giving 12 congruent and 12 incongruent compounds. Color congruency control task: six ink colors (three warm, three cold) filling warm or cool color-category Chinese characters, giving 18 congruent and 18 incongruent compounds. All images matched for brightness, white background, 800 x 533 pixels.

### Main results and effect sizes

- Congruency effect on RT in the social task: main effect of Congruency F(2,98) = 13.00, partial eta-squared = 0.210, with longer RTs for weakly incongruent (M = 967.12 ms, SD = 193.42; supplementary Table S4a gives 976.12) and strongly incongruent (931.75 ms, SD = 165.06; supplement gives 932.57) than congruent trials (908.21 ms, SD = 131.80; supplement gives 132.80 for the SD).
- RTs were longer for weakly than strongly incongruent stimuli, t(49) = 3.28, Cohen's d = 0.463.
- Error rates also showed a Congruency effect, F(2,98) = 37.42, partial eta-squared = 0.433 (weakly incongruent 29% +/- 0.12, congruent 20% +/- 0.09, strongly incongruent 17% +/- 0.08).
- Appropriateness ratings differed strongly by congruency, F(2,98) = 2138.39, partial eta-squared = 0.978.
- Congruency sequence effects: only CSEsI-wI was significant, t(49) = 2.04, Cohen's d = 0.288 (congruency effect 38.59 ms +/- 130.23 after a strongly incongruent trial versus 85.69 ms +/- 138.56 after a congruent trial; ANOVA interaction F(1,49) = 4.16, partial eta-squared = 0.078). CSEwI-wI, CSEwI-sI and CSEsI-sI were not significant, and no CSE on error rates was significant.
- Control tasks: a significant CSE in the face task, t(49) = 2.97, Cohen's d = 0.420 (17.71 ms +/- 44.72 after incongruent versus 45.41 ms +/- 55.28 after congruent trials; ANOVA F(1,49) = 8.82, partial eta-squared = 0.153), and no significant CSE in the color task, t(49) = 1.47, Cohen's d = 0.208.
- Bayesian learning rates differed by task, F(2,98) = 4.44, partial eta-squared = 0.083, with the highest rate in the social task (social versus face t(49) = 2.25, d = 0.319; social versus color t(49) = 3.03, d = 0.428; face versus color t(49) = 0.72, d = 0.101).
- Learning rates declined across runs, F(2,98) = 7.70, partial eta-squared = 0.136 (run 1 versus 2 t(49) = 3.04, d = 0.429; run 1 versus 3 t(49) = 3.44, d = 0.486; run 2 versus 3 not significant). Run-level values: run 1 social 0.0197, face 0.0195, color 0.0195; run 3 social 0.0191, face 0.0186, color 0.0185.
- Perceived cultural tightness: marginal main effect on RT, F(1,48) = 3.96, p = 0.052, partial eta-squared = 0.076, with tight participants faster (887 ms) than loose (974 ms); no Culture x Congruency interaction, F(2,96) = 1.87, partial eta-squared = 0.037. A three-way Culture x Current x Previous Congruency interaction was significant in the supplement, F(4,192) = 2.56, partial eta-squared = 0.051. No culture difference in any CSE or in average learning rate (t(48) = 0.89, d = 0.230).
- Congruency effects correlated across tasks (e.g. face and color r = 0.495), whereas CSEs did not correlate across tasks (all not significant).

**Effect sizes:**

- Partial eta-squared: 0.210 (congruency effect on RT), 0.433 (congruency effect on error rate), 0.978 (congruency effect on appropriateness ratings), 0.083 (task effect on learning rate), 0.136 (run effect on learning rate), 0.078 (CSEsI-wI interaction), 0.153 (face-task CSE interaction), 0.076 (marginal culture main effect), 0.037 (Culture x Congruency), 0.051 (Culture x Current x Previous Congruency). Cohen's d: 0.463 (weakly versus strongly incongruent RT), 0.288 (CSEsI-wI), 0.420 (face CSE), 0.208 (color CSE, not significant), 0.319 and 0.428 (social versus face and social versus color learning rate), 0.101 (face versus color learning rate), 0.429 and 0.486 (run 1 versus runs 2 and 3 learning rate), 0.230 (culture difference in learning rate, not significant), 5.980 / 9.224 / 2.331 (appropriateness rating post hoc contrasts). Correlation among congruency effects across tasks, e.g. face with color r = 0.495. Pilot validation of stimuli: congruency main effect F(2,66) = 1455.12, eta-squared = 0.978.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (the sequence of stimuli delivered by the task, specifically the congruency level of the preceding trial). No agent produces the information: there is no partner, no feedback about correctness, and no outcome. The socially relevant content lies in the stimuli themselves (labeled behaviors superimposed on daily-life scenes, e.g. SHOUTING on a subway platform). [non-social, though socially themed] |
| Source content | stimulus (the behavior-scene compound and its degree of norm incongruency, plus the participant's own response speed on that trial, which is the only quantity the model receives). [social content, non-social channel] |
| Target type | world/self (the volatility of the task environment, i.e. how likely incongruent social-norm stimuli are to recur, and thereby how much of one's own cognitive control to deploy on the next trial). The paper frames this as learning social norms, but the learned quantity in the model is a control-demand estimate, not a representation of any agent or of any norm's content. [non-social, socially themed] |
| Target content | state (the estimated current level of control demand / expected incongruency in the environment), indexed by the Bayesian learning rate. There is no target person, no belief about another mind and no outcome value. [non-social] |

## Algorithmic level

**Winning model:** Bayesian flexible control model of Jiang, Heller and Egner (2014) and Jiang, Beck, Heller and Egner (2015), applied to response speed (1/RT) as a function of trial congruency level, yielding one learning rate per participant per run. The learning rate is described as the participant's estimate of the degree of change in control demand for the current trial, with lower values indicating a belief in a stable (less volatile) environment and therefore more stable, efficient, less effortful control. NO EQUATIONS ARE GIVEN. Neither the main text nor the supplement states the model's generative equations, its prior distributions, its free parameters other than the learning rate, its estimation procedure, or the software used; the model is specified only by citation. Fitted learning-rate values in the social task: run 1 = 0.0197, run 3 = 0.0191 (face 0.0195 to 0.0186; color 0.0195 to 0.0185).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating over a volatile latent variable (a flexible/adaptive control-demand estimator in the Jiang et al. family, related to Bayesian change-point and volatility learners such as Nassar et al. and McGuire et al.)

**Class:** Control-demand estimation / dynamic adjustment of cognitive control, indexed by a volatility-sensitive learning rate over expected conflict

**MB / MF / Bayesian:** Bayesian (a Bayesian volatility-tracking estimator of control demand; not a reinforcement-learning model, so the model-based/model-free distinction does not apply, and the paper's use of 'model-based learning' in its title refers to the use of a computational model, not to model-based RL)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Learning rate (the only parameter reported) - the participant's estimated rate of change in control demand for the current trial, computed per participant and per run from response speed (1/RT) and trial congruency. Fitted means in Study 1: social task run 1 = 0.0197, run 3 = 0.0191; face task run 1 = 0.0195, run 3 = 0.0186; color task run 1 = 0.0195, run 3 = 0.0185 (all SDs printed as 0.00, i.e. rounded away). Higher values are interpreted as a belief in a more volatile environment and greater cognitive effort; lower values as a shift toward stable, efficient, less effortful control. No other parameter is named, no prior is specified, no bounds are given, and no estimation procedure or software is reported anywhere in the paper or the supplement.

**Social parameter(s):** None. No parameter in the model is specific to social content. The comparison of the learning rate between the social congruency task and the two non-social control tasks (face-gender and color-category) is the paper's operationalization of social specificity, but this is a between-task contrast of the same generic parameter, not a social parameter within a model. The social individual-difference variable (perceived cultural tightness, 20-item daily tightness-looseness scale, Cronbach's alpha = 0.77 in Study 1) is a questionnaire covariate correlated with the parameter, not a model term.

**Social parameter, fitted value:** learning rate

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian flexible control model (Jiang et al., 2014, 2015), fitted separately to each of the three congruency tasks and each of the three runs | Bayesian belief updating / adaptive control-demand estimation | Not stated. The paper reports only one quantity of interest, the learning rate, and never states how many free parameters the model has or what the others are. | No model comparison was performed. No fit index, no BIC/AIC/WAIC/LOOIC, no Bayes factor, no posterior predictive check, no parameter or model recovery is reported anywhere in the main text or the supplement. The only validation is face validity: learning rates decline across runs and differ between tasks in the expected direction. |

**Comparison metric:** None. Only one model was applied and no alternative was implemented, so no comparison metric (BIC, AIC, WAIC, LOOIC, Bayes factor, cross-validation, LRT) exists in the main text or the supplement. Group-level inference was carried out on the extracted learning rates by repeated-measures ANOVA and t-tests, not by model comparison.

**Fitting method:** individual-level-fit, stated only at the level of 'the learning rate was calculated for each participant' (and separately for each of the three runs and each of the three tasks). The fitting procedure, priors, optimizer or sampler, convergence diagnostics and software are not described anywhere in the main text or the supplement; the model is invoked entirely by citation of Jiang et al. (2014, 2015).

**Fitted data:** Response times, specifically response speed (1/RT) on a trial-by-trial basis together with the congruency level of each trial. Error trials, post-error trials, outlier trials beyond 2.5 SD and post-outlier trials were excluded before analysis. Choice/appropriateness judgments themselves were analyzed as error rates and ratings but were not fitted by the model.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The behavioral contrasts are: congruency level (congruent versus weakly incongruent versus strongly incongruent), previous-trial congruency crossed with current-trial congruency (four congruency sequence effects: CSEwI-wI, CSEsI-wI, CSEwI-sI, CSEsI-sI), task (social versus face versus color), run (1 versus 2 versus 3), and perceived cultural tightness (tight versus loose by median split).

**Key regions:** N/A (no neuroimaging). The introduction cites dorsal medial prefrontal cortex activity during incongruent trials and an insula-frontostriatal network from Jiang et al. (2015) only as prior literature; no brain data were collected here.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Psychology

**Method:** Behavioral (laboratory, key-press reaction time). No drug in Study 1. Analyses: repeated-measures ANOVAs and t-tests in JASP, one-sample t-tests on congruency sequence effects, and a Bayesian flexible control model (Jiang et al., 2014, 2015) applied to inverse reaction time (1/RT) to yield a per-participant, per-run learning rate. No neuroimaging, no physiological measures.

**Population:** Healthy Chinese adults, paid volunteers, recruited in Beijing (Institute of Psychology, Chinese Academy of Sciences). Mixed sex in Study 1. No clinical, developmental or patient group; exclusions for medical or psychiatric illness, medication, heavy smoking, and drug or alcohol abuse. The sample is relevant to the paper's cultural-tightness framing as a nominally 'tight' culture, but tightness was measured as an individual perception rather than treated as a national-level variable. (Females mean 21.8 years (SD 3.17), males mean 24.3 years (SD 4.63). No overall mean and no minimum or maximum age are reported for Study 1.)

**Sample size:** N = 50 Chinese paid volunteers analyzed (27 females, mean age 21.8, SD 3.17; 23 males, mean age 24.3, SD 4.63). All had normal or corrected-to-normal vision and no history of neurological or psychiatric disorder; exclusion criteria included significant medical or psychiatric illness, medication, smoking more than 15 cigarettes per day, and drug or alcohol abuse. A G*Power calculation for a 2 x 3 x 3 mixed design (alpha = 0.05, power = 0.80, f = 0.25, r = 0.5, non-sphericity 0.2) indicated a minimum of 44. A separate pilot of 35 raters (23 females, age 18-57, M = 24.51, SD = 8.40) validated the behavior-scene stimuli. NOTE: the Procedure section states that participants were split into culturally tight (n = 44) and loose (n = 36) groups, which sums to 80 and matches Study 2, not Study 1's N of 50; this appears to be an error in the paper.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial. The research protocol was preregistered on OSF (doi:10.17605/OSF.IO/6NMDP) and deviations are documented in supplementary Table S1. However, Table S1 states that Study 1's data were collected as a pilot before the oxytocin experiment and were reported as 'Study 1' only during the writing process; the preregistered hypotheses concerned reaction times and the oxytocin manipulation. Other documented deviations: the face congruency task was added after preregistration (only the social and color tasks were preregistered as dependent variables), 'Stroop task' was renamed 'congruency task', and the planned uniform 4-factor mixed ANOVA was abandoned in favor of task-by-task analysis plus Bayesian learning modeling because the ANOVAs 'did not demonstrate the anticipated sensitivity'.

**Code / repository:** not reported

**Limitations (from the paper):**

- The present study exclusively included male participants (this applies to Study 2
- Study 1 included both sexes), which limits the generalizability of our findings, and future studies are encouraged to explicitly examine these effects in females to fully understand oxytocin's role in social learning processes
- consistent with prior studies we interpreted reduced learning rates as evidence of adaptive learning characterized by greater stability and lower cognitive demand, however lower learning rates may also indicate reduced sensitivity to incongruent cues, as participants might perceive weak or strong incongruence as less reliable or salient, and future research should further disentangle these distinct cognitive processes in the context of social norm learning
- we did not observe any effect of oxytocin on subjective appropriateness ratings of norm violations, which leaves it unclear whether oxytocin influences individuals' explicit tolerance for such violations
- while the current study focused on adaptive learning mechanisms for negative social norm violations, future studies should systematically examine the underlying learning mechanisms of positive norm violations, such as proactive norm adherence

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model and model_params (HIGH that the information is absent, LOW for any reconstruction): no equations, priors, parameter counts, estimation procedure or software are given anywhere in the main text or the supplement. Everything I record about the model's form comes from the paper's prose description plus the citation to Jiang et al. (2014, 2015); I did not consult those source papers, and the contract forbids inferring supplement content, so I have recorded the absence rather than reconstructing the model.
- model_family and model_class (MEDIUM): assigned from the prose description ('Bayesian flexible model', learning rate as an estimate of change in control demand, volatility framing with citations to Nassar et al. and McGuire et al.).
- wc_rule4 (MEDIUM): scored Partial because per-participant, per-run learning rates were clearly estimated from data, but no fitting method is reported, so it cannot be verified as MLE or Bayesian estimation in the sense Rule 4 requires.
- main_result RT means (MEDIUM): main text and supplement disagree for Study 1 (967.12 versus 976.12 ms for weakly incongruent; 931.75 versus 932.57 for strongly incongruent; SD 131.80 versus 132.80 for congruent). I have recorded both.
- sample_size (HIGH for N = 50, LOW for the tight/loose split): the n = 44 / n = 36 split printed in the Study 1 procedure sums to 80 and cannot belong to Study 1.
- eligibility_flag (MEDIUM): the facts are clear, the ruling is a project-level judgment.
- learning_mode source and target typing (MEDIUM): I have coded the source and target as non-social with social stimulus content, which is a substantive interpretive decision that a reviewer might reverse.
- effect_size for learning rates (MEDIUM): values are reported to four decimal places with SDs printed as 0.00, so effect magnitudes cannot be assessed independently of the reported Cohen's d values.

---

Study ID `097ba6d0b5a0df4ba_s1` · [Open this study on the review website](../index.html#paper/wang2026b)
