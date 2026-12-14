# Wang et al. (2026), Study 2 of 2

**The role of oxytocin and cultural tightness in model-based learning of social incongruency (Study 2)**

Wang, J.-X., & Mu, Y. (2026). The role of oxytocin and cultural tightness in model-based learning of social incongruency. Hormones and Behavior, 177, 105873. https://doi.org/10.1016/j.yhbeh.2025.105873

2026 · peer-reviewed journal · [DOI: 10.1016/j.yhbeh.2025.105873](https://doi.org/10.1016/j.yhbeh.2025.105873)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Studies in this paper: [Study 1](wang2026b.md) · Study 2

Tags: preregistered, pharmacological, Healthy adults, Pharmacology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Whether intranasal oxytocin modulates adaptation to norm-based social incongruency, and whether that modulation depends on perceived cultural tightness. Study 2 repeats the Study 1 paradigm under a double-blind, placebo-controlled, within-subjects oxytocin administration, testing the social salience theory prediction that oxytocin selectively amplifies the trial-by-trial congruency sequence effect for ambiguous (weak) norm violations and accelerates the decline of the Bayesian learning rate over time, with both effects expected to be absent in the non-social control tasks and stronger in participants who perceive their daily environment as culturally tight.

**Task description:** Eighty Chinese men completed two sessions at least seven days apart in which they self-administered, under supervision and double-blind, a single 24 IU intranasal dose of oxytocin in one session and placebo in the other, and 40 minutes later performed the same three congruency tasks as Study 1 in random order: the social (behavior-scene appropriateness) task and the face-gender and color-category control tasks. In each session participants also completed the daily tightness-looseness scale, a trait anxiety inventory, the Interpersonal Reactivity Index, the PANAS, and appropriateness ratings of all stimuli before and after the tasks.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; the sequence of behavior-scene stimuli and their congruency level, together with the participant's own trial-by-trial response speed, under oxytocin versus placebo. No social agent, no feedback, no outcome. |
| Target (learns about) | World/self; the current level of control demand in the task environment (how much incongruency to expect next), expressed as a Bayesian learning rate; interpreted by the authors as adaptive learning of social norm incongruency. |
| f, model | Bayesian belief updating (generic) |
| θ, social parameter | learning rate |
| Y, fit to | Response times, specifically response speed (1/RT) on a trial-by-trial basis with the congruency level of each trial. Error trials, post-error trials, outliers beyond 2.5 SD and post-outlier trials were excluded before analysis. Appropriateness judgments were analyzed as error rates and 7-point ratings but were not fitted by the model. |

## Computational level

**Players:** Single agent (participant) alone. No partner, no co-player, no feedback. The 'social' content is entirely in the stimulus material, not in any present or represented interaction partner.

**Agent constellation:** Individual

**Topic (LLM generated):** Norms, conformity and collective influence; Uncertainty and change; Modulators and contexts of learning; Norm learning; Uncertainty and change; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting the control demand of the upcoming trial from the recent congruency sequence, estimated as the Bayesian flexible model's trial-by-trial learning rate over response speed, compared between the oxytocin and placebo sessions and across the three runs.
- Evaluation: Judging on each trial whether the displayed social behavior is appropriate in the displayed scene, under oxytocin versus placebo.

**Partner type:** none (No partner or co-player; the only social content is the depicted behaviors and scenes and the faces used in the control task. An experimenter supervised the self-administered nasal spray outside the task.)

**Setting:** lab

**Stimuli:** Identical to Study 1: 24 behavior-scene compounds (8 congruent, 8 weakly incongruent, 8 strongly incongruent; labeled behaviors such as SHOUTING or SLEEPING superimposed on photographs of everyday scenes such as a subway platform or museum); 24 face-gender compounds from the Max Planck FACES database; 36 color-category compounds using six warm/cool ink colors on warm/cool color words in Chinese. All matched for brightness, white background, 800 x 533 pixels. Pharmacological stimulus: a single intranasal dose of 24 IU oxytocin versus placebo containing all inactive ingredients except the neuropeptide.

### Main results and effect sizes

- Congruency effect on RT replicated: F(2,158) = 15.79, partial eta-squared = 0.167 (weakly > strongly > congruent). No main effect of Treatment, F(1,79) = 1.89, partial eta-squared = 0.023, and no Treatment x Congruency interaction, F(2,158) = 0.65, partial eta-squared = 0.008.
- Error rates replicated the congruency effect, F(2,158) = 41.70, partial eta-squared = 0.345, with no Treatment effect (F(1,79) = 0.23) and no interaction (F(2,158) = 1.50). Appropriateness ratings likewise showed a congruency effect (F(2,158) = 2639.19, partial eta-squared = 0.971) with no Treatment effect (F(1,79) = 2.87) and no interaction (F(2,158) = 1.12).
- Congruency sequence effects: under placebo only CSEsI-wI was significant, t(79) = 2.25, Cohen's d = 0.252 (replicating Study 1); under oxytocin only CSEwI-wI was significant, t(79) = 2.50, Cohen's d = 0.280. The Treatment x CSE-type interaction was significant, F(2,237) = 4.45, partial eta-squared = 0.053 (degrees of freedom as printed). Post hoc, oxytocin selectively enlarged CSEwI-wI (50.92 ms +/- 181.87 versus -28.1 ms +/- 276.69 under placebo), t(79) = 2.35, Cohen's d = 0.26. The supplementary three-way ANOVA confirmed a Treatment x Current x Previous Congruency interaction for CSEwI-wI, F(1,79) = 5.50, partial eta-squared = 0.065 (oxytocin: congruency effect 18.29 ms +/- 164.52 after a weakly incongruent trial versus 69.21 ms +/- 122.48 after a congruent trial; placebo: 80.15 ms +/- 257.38 versus 52.08 ms +/- 112.86). No oxytocin effect on any CSE in the face or color task.
- Learning rate: significant Treatment x Time (run) interaction, F(2,158) = 4.12, partial eta-squared = 0.050. Under placebo the rate declined from run 1 to runs 2 and 3 (run 1 versus 2 t(79) = 2.06, d = 0.230; run 1 versus 3 t(79) = 3.30, d = 0.369; run 2 versus 3 not significant), replicating Study 1; under oxytocin the decline continued across all runs (run 1 versus 2 t(79) = 5.17, d = 0.578; run 2 versus 3 t(79) = 2.55, d = 0.285). No treatment effect on learning rates in the face or color tasks.
- Task effect on average learning rate replicated: F(2,158) = 4.09, partial eta-squared = 0.049 (social 0.0193 versus color 0.0190, t(79) = 3.19, d = 0.7178 as printed; social versus face 0.0193 versus 0.0191, t(79) = 1.87, d = 0.421, marginal). No Treatment main effect (F(1,79) = 0.70) and no Treatment x Task interaction (F(2,158) = 0.28) on average learning rates.
- Cultural tightness: significant Culture x Treatment x Congruency interaction on appropriateness ratings, F(2,156) = 4.05, partial eta-squared = 0.049; under oxytocin tight participants rated strongly incongruent stimuli as less appropriate than loose participants (1.29 +/- 0.36 versus 1.57 +/- 0.58, t(78) = -2.68, Cohen's d = -0.602), with no difference under placebo (1.47 +/- 0.53 versus 1.45 +/- 0.51, t(78) = 0.22, d = 0.049). No Culture effect on RTs (three-way F(2,156) = 1.00; Culture main effect F(1,78) = 0.25).
- Under oxytocin, tight participants showed a larger CSEwI-sI than loose participants (72.16 ms +/- 162.35 versus -25.83 ms +/- 157.89), t(78) = 2.71, Cohen's d = 0.611; no such difference under placebo. The supplementary four-way ANOVA gave Culture x Treatment x Current x Previous Congruency F(4,312) = 2.59, partial eta-squared = 0.032.
- Mixed linear model with culture continuous: significant Treatment x Previous Congruency x Current Congruency x Culture interaction, F(4744.40) = 2.98 (as printed); under oxytocin, RTs on weakly-incongruent-then-strongly-incongruent sequences shortened as perceived tightness increased (estimate = -19.77, df = 744.405, t = -2.98).
- Learning rate by culture: Culture x Treatment interaction F(2,78) = 4.05, partial eta-squared = 0.049; the oxytocin facilitation of the declining learning rate was significant in tight participants (t(78) = -2.26, Cohen's d = 0.512) but not loose participants (t(78) = 0.67, d = 0.152); no Culture main effect (F(1,78) = 1.99, partial eta-squared = 0.025).
- Perceived cultural tightness correlated with the individual oxytocin-minus-placebo learning-rate difference, r = -0.253.
- Control checks: oxytocin and placebo sessions did not differ on the tightness-looseness scale, trait anxiety, IRI or PANAS (Table S20).

**Effect sizes:**

- Partial eta-squared: 0.167 (congruency effect on RT), 0.345 (congruency effect on error rate), 0.971 (congruency effect on ratings), 0.023 (Treatment main effect, not significant), 0.008 (Treatment x Congruency, not significant), 0.053 (Treatment x CSE type), 0.065 (Treatment x Current x Previous Congruency for CSEwI-wI), 0.050 (Treatment x Time on learning rate), 0.049 (Task effect on learning rate), 0.049 (Culture x Treatment x Congruency on ratings), 0.049 (Culture x Treatment on learning rate), 0.032 (four-way Culture x Treatment x Current x Previous Congruency), 0.025 (Culture main effect on learning rate, not significant), 0.013 and 0.003 (three-way and Culture main effect on RT, not significant). Cohen's d: 0.252 (placebo CSEsI-wI), 0.280 (oxytocin CSEwI-wI), 0.26 (oxytocin versus placebo CSEwI-wI), 0.230/0.369 (placebo learning-rate decline), 0.578/0.285 (oxytocin learning-rate decline), 0.7178 as printed and 0.421 (social versus color and social versus face learning rate), -0.602 (tight versus loose appropriateness rating of strong violations under oxytocin), 0.049 (same under placebo, not significant), 0.611 (tight versus loose CSEwI-sI under oxytocin), 0.512 (oxytocin effect on learning rate in tight participants), 0.152 (same in loose participants, not significant), 0.347 and 0.404 (face-task CSE under oxytocin and placebo), -0.008 and 0.026 (color-task CSE, not significant), 4.565 to 8.433 (appropriateness rating post hoc contrasts). Correlation: r = -0.253 between perceived tightness and the oxytocin-minus-placebo learning-rate difference. Mixed model fixed effect: estimate = -19.77, t = -2.98, df = 744.405.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (the sequence of stimuli delivered by the task, specifically the congruency level of the preceding trial). No agent produces the information: no partner, no feedback, no outcome. Social content lies in the stimuli (labeled behaviors superimposed on everyday scenes). [non-social, socially themed] |
| Source content | stimulus (the behavior-scene compound and its degree of norm incongruency, plus the participant's own response speed, which is the only quantity entering the model). [social content, non-social channel] |
| Target type | world/self (the volatility of the task environment and hence how much of one's own cognitive control to deploy next). No target person, no group, no belief about another mind. [non-social, socially themed] |
| Target content | state (the estimated current level of control demand / expected incongruency), indexed by the Bayesian learning rate. The pharmacological and cultural manipulations act on this estimate, not on any representation of a social partner. [non-social] |

## Algorithmic level

**Winning model:** Bayesian flexible control model of Jiang, Heller and Egner (2014) and Jiang, Beck, Heller and Egner (2015), applied to response speed (1/RT) as a function of trial congruency level, yielding one learning rate per participant, per run and per treatment session. Lower rates are interpreted as a belief in a stable environment and therefore more efficient, less effortful control. NO EQUATIONS ARE GIVEN anywhere in the main text or the supplement; no priors, no full parameter set, no estimation procedure and no software are stated, and the model is specified only by citation. Fitted average learning rates in Study 2: social 0.0193, face 0.0191, color 0.0190; by run under placebo, social 0.0196 (run 1) to 0.0192 (run 3), face 0.0194 to 0.0188, color 0.0195 to 0.0187; under oxytocin, social 0.0197 (run 1) to 0.0189 (run 3), face 0.0196 to 0.0187, color 0.0195 to 0.0186.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating over a volatile latent variable (adaptive control-demand estimator in the Jiang et al. family)

**Class:** Control-demand estimation / dynamic adjustment of cognitive control, indexed by a volatility-sensitive learning rate over expected conflict, here used as the dependent measure for a pharmacological and a cultural moderator

**MB / MF / Bayesian:** Bayesian (a Bayesian volatility-tracking estimator of control demand; not a reinforcement-learning model, so the model-based/model-free distinction does not apply, and 'model-based learning' in the title means modeling-based, not model-based RL)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Learning rate (the only parameter reported) - the participant's estimated rate of change in control demand for the current trial, computed per participant, per run and per treatment session from response speed (1/RT) and trial congruency. Fitted averages in Study 2: social 0.0193, face 0.0191, color 0.0190. By run: placebo social 0.0196 (run 1), 0.0192 (run 3); oxytocin social 0.0197 (run 1), 0.0189 (run 3); face placebo 0.0194 to 0.0188, oxytocin 0.0196 to 0.0187; color placebo 0.0195 to 0.0187, oxytocin 0.0195 to 0.0186. SDs are printed as 0.00 throughout. A derived individual-difference index, the oxytocin-minus-placebo learning-rate difference, was used as the measure of oxytocin sensitivity. No prior, bound, estimation procedure or software is reported anywhere.

**Social parameter(s):** None within the model. As in Study 1, no parameter is specific to social content; social specificity is tested by comparing the same generic learning rate between the social task and the two non-social control tasks, where no oxytocin effect appeared. The two social moderators, intranasal oxytocin (24 IU) as a pharmacological manipulation of social salience and perceived cultural tightness (20-item daily tightness-looseness scale, Cronbach's alpha = 0.81 in Study 2) as an individual-difference measure, act on the parameter from outside the model rather than being parameterized within it.

**Social parameter, fitted value:** learning rate

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian flexible control model (Jiang et al., 2014, 2015), fitted separately for each task, each run and each treatment session | Bayesian belief updating / adaptive control-demand estimation | Not stated. Only the learning rate is reported; the paper never states how many free parameters the model has. | No model comparison was performed. No fit index, no BIC/AIC/WAIC/LOOIC, no Bayes factor, no posterior predictive check, no parameter or model recovery appears in the main text or the supplement. |

**Comparison metric:** None. Only one model was applied and no alternative was implemented, so no comparison metric exists. Inference was performed on the extracted learning rates by repeated-measures ANOVA, t-tests, correlation and a mixed linear model.

**Fitting method:** individual-level-fit, stated only as calculating learning rates for each participant, each treatment session and each run. No fitting procedure, priors, optimizer or sampler, convergence diagnostics or software are reported anywhere in the main text or the supplement; the model is invoked entirely by citation of Jiang et al. (2014, 2015).

**Fitted data:** Response times, specifically response speed (1/RT) on a trial-by-trial basis with the congruency level of each trial. Error trials, post-error trials, outliers beyond 2.5 SD and post-outlier trials were excluded before analysis. Appropriateness judgments were analyzed as error rates and 7-point ratings but were not fitted by the model.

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

- N/A (no neuroimaging). The behavioral contrasts are: treatment (oxytocin versus placebo, within subjects), congruency level (congruent versus weakly versus strongly incongruent), previous crossed with current congruency (four congruency sequence effects), task (social versus face versus color), run (1 versus 2 versus 3), and perceived cultural tightness (median split, and continuous in the mixed model).

**Key regions:** N/A (no neuroimaging). The discussion cites oxytocin receptor expression in anterior cingulate cortex in relation to cultural tightness, and an insula-frontostriatal network from Jiang et al. (2015), only as prior literature.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology

**Method:** Behavioral psychopharmacology: randomized, double-blind, placebo-controlled, within-subjects (crossover) intranasal oxytocin administration (24 IU, self-administered by nasal spray under experimenter supervision, tasks starting 40 minutes later, sessions at least 7 days apart, order counterbalanced). Analyses: repeated-measures ANOVAs and t-tests in JASP, one-sample t-tests on congruency sequence effects, a mixed linear model with culture as a continuous fixed effect and participants as random effects (JASP 0.19.3 R console), and the Bayesian flexible control model (Jiang et al., 2014, 2015) applied to 1/RT to yield per-participant, per-run learning rates. No neuroimaging, no hormone assays.

**Population:** Healthy Chinese men, paid volunteers, recruited in Beijing (Institute of Psychology, Chinese Academy of Sciences). Male-only by design because of documented sex differences in oxytocin effects and possible interactions with the female hormonal cycle. No clinical, developmental or patient group; exclusions for medical or psychiatric illness, medication, heavy smoking and drug or alcohol abuse. Cultural tightness was measured as an individual perception (44 tight, 36 loose by median split) rather than as a national-level variable. (Mean 25.6 years (SD 4.07). Minimum and maximum ages are not reported.)

**Sample size:** N = 87 Chinese men recruited, 7 (5.75%) dropped for failing to complete the study, N = 80 analyzed, all male, mean age 25.6 years (SD 4.07), all completing both the oxytocin and the placebo session. Cultural tightness median split gave 44 tight and 36 loose participants. All had normal or corrected-to-normal vision and no history of neurological or psychiatric disorder; exclusions for significant medical or psychiatric illness, medication, smoking more than 15 cigarettes per day, and drug or alcohol abuse; participants refrained from smoking and from drinking anything but water for 2 hours before testing. A G*Power calculation for a 2 x 2 x 3 x 3 mixed design (alpha = 0.05, power = 0.80, f = 0.25, r = 0.5, non-sphericity 0.1) indicated a minimum of 62.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (with documented deviations). The protocol was preregistered on OSF (doi:10.17605/OSF.IO/6NMDP); the preregistered hypotheses concerned reaction times, namely that RTs would be longer in the social congruency task and that oxytocin would produce RT modulation specific to social incongruency relative to the control tasks. Deviations are listed in supplementary Table S1: Study 1 was a pilot reported post hoc as a study; the face congruency task was added after preregistration (only social and color tasks were preregistered as dependent variables); 'Stroop task' was renamed 'congruency task'; and the planned uniform 4-factor mixed ANOVA was replaced by task-by-task analysis plus Bayesian learning modeling because the ANOVAs 'did not demonstrate the anticipated sensitivity'. Data are available at https://www.scidb.cn/en/anonymous/YmFJM20y.

**Code / repository:** not reported

**Limitations (from the paper):**

- The present study exclusively included male participants, based on well-documented sex differences in oxytocin effects and potential interactions between oxytocin and the female hormonal cycle that could influence social memory
- while this approach enhanced internal validity by controlling for sex-related confounds, it necessarily limits the generalizability of our findings, and future studies are encouraged to explicitly examine these effects in females to fully understand oxytocin's role in social learning processes
- consistent with prior studies, we interpreted reduced learning rates as evidence of adaptive learning characterized by greater stability and lower cognitive demand, however lower learning rates may also indicate reduced sensitivity to incongruent cues, as participants might perceive weak or strong incongruence as less reliable or salient, and future research should further disentangle these distinct cognitive processes in the context of social norm learning
- we did not observe any effect of oxytocin on subjective appropriateness ratings of norm violations, which leaves it unclear whether oxytocin influences individuals' explicit tolerance for such violations, a question that future research should explore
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

- winning_model and model_params (HIGH that the information is absent, LOW for any reconstruction): no equations, priors, parameter counts, estimation procedure or software appear in the main text or the supplement. I have recorded the absence rather than reconstructing the model from Jiang et al. (2014, 2015), which I did not read.
- model_family and model_class (MEDIUM): assigned from the paper's prose description and its volatility framing.
- wc_rule4 (MEDIUM): scored Partial because per-participant, per-run, per-session learning rates were clearly derived from data but no fitting method is reported.
- main_result Treatment x CSE-type interaction (LOW for the statistic as printed): F(2,237) = 4.45 does not match a 2 x 4 repeated-measures design on N = 80; recorded as printed.
- main_result mixed-model statistic (LOW): printed as 'F 4744.40 = 2.98, p = 0.019', which is not an interpretable F statistic; recorded as printed.
- effect_size d = 0.7178 for the social versus color learning-rate contrast (LOW): printed to four decimal places and out of line with the accompanying t(79) = 3.19, which would imply about d = 0.36 for a paired test; recorded as printed.
- eligibility_flag (MEDIUM): facts clear, ruling is a project-level judgment.
- learning_mode source and target typing (MEDIUM): coded non-social with social stimulus content, which a reviewer might reverse.
- sample_size (HIGH): N = 87 recruited and 80 analyzed are both stated; the paper's abstract says '137 participants' across the two studies, which is 50 + 87 recruited, not 50 + 80 analyzed.

---

Study ID `097ba6d0b5a0df4ba_s2` · [Open this study on the review website](../index.html#paper/wang2026c)
