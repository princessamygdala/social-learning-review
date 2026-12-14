# Selbing et al. (2025)

**Effects of described demonstrator ability on brain and behavior when learning from others**

Selbing, I., Becker, N., Pan, Y., Lindström, B., & Olsson, A. (2025). Effects of described demonstrator ability on brain and behavior when learning from others. npj Science of Learning, 10, 4. https://doi.org/10.1038/s41539-024-00292-0

2025 · peer-reviewed journal · [DOI: 10.1038/s41539-024-00292-0](https://doi.org/10.1038/s41539-024-00292-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI / eye tracking · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether observers learn better from demonstrators described as high versus low in ability (conceptual replication of an earlier behavioral finding), and which neural mechanisms, in regions linked to mentalizing, attention and observational learning, underlie this description-biased observational learning.

**Study focus (LLM generated):** Observational learning under beliefs about demonstrator competence: how a verbal description of a demonstrator's ability (Best vs Worst group) shapes copying of the demonstrator's choices versus learning from the observed outcomes of those choices, in a probabilistic shock-avoidance task, and the neural correlates of that description-sensitive learning.

**Task description:** Participants performed a probabilistic two-choice aversive task in an MRI scanner in which they repeatedly chose between two abstract pictures, one of which carried a lower probability of an electric shock, and on every trial first observed the choice and the outcome (shock or no shock) of an alleged previous participant before making their own choice and receiving their own outcome. Across blocks the demonstrator was described as coming from the group that had learned the task best or worst, while the demonstrators' choices were in fact pre-programmed and always random.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator): observed choice (action) and observed outcome (shock / no shock); plus self: own choice outcome. The demonstrator's described ability is a social attribute that modulates weighting of the observed choice. |
| Target (learns about) | World: which of two abstract pictures carries the lower probability of an electric shock (stimulus-shock contingencies) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_Individual (also serving as α_Observational), β (softmax temperature), κ_Worst (copying rate; κ_Best fixed at 0) |
| Y, fit to | choice behavior (participants' binary choices, coded by optimality); model-derived latent variables (kappa, observational and individual prediction errors) were then used as fMRI regressors |

## Computational level

**Players:** Single agent (participant), dyadic and sequential (one alleged demonstrator observed per block; demonstrators drawn allegedly from a 'Best' or a 'Worst' group of previous participants, in reality pre-programmed random agents represented by avatars)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Observational learning; Copy strategies; Source credibility and expertise

**Agent goal:**

- Prediction: Predicting which of the two abstract pictures carries the lower shock probability, with Q-values updated from the demonstrator's observed outcome (observational prediction error) and from the participant's own outcome (individual prediction error).
- Action / policy: Selecting the picture to avoid shock, including a copying or avoidance tendency (kappa) toward the demonstrator's observed choice that depends on whether the demonstrator was described as Best or Worst.

**Partner type:** artificial (Demonstrators were pre-programmed agents whose choices were always random, presented as previous participants drawn from a 'Best' or 'Worst' learning group and represented by avatars; at debriefing 26 of 38 participants reported believing they were real, 6 did not, 5 partially.)

**Setting:** lab

**Stimuli:** Neutral abstract pictures of equal luminance (40 pictures, 18 seen per participant), avatars representing self and demonstrator, tilted fixation cross indicating the chosen option, T-shaped symbol (upright = shock, inverted = no shock), 100 ms DC-pulse electric shock to the left wrist

### Main results and effect sizes

- Manipulation check: demonstrators described as Best were rated as performing better than those described as Worst (beta = 2.32, SE = 0.57, Z = 4.10); adding actual demonstrator performance (direct or indirect measure) did not improve model fit.
- Contrary to the preregistered-style hypothesis and to Selbing & Olsson (2017), described ability had no effect on choice optimality (no significant effect of Description); there was a main effect of Trial indicating learning over time (beta = 0.93, SE = 0.32, Z = 2.93).
- Post-hoc analysis: significant Description x Demonstrator-choice interaction (beta = 0.71, SE = 0.22, Z = 3.30), participants matched the demonstrator's choice more when the demonstrator was described as Best than as Worst; no three-way interaction with Block.
- No overall main effect of Demonstrator's choice (copying) on participants' choices.
- Supplementary: performance was better in easier blocks (larger difference in shock probability between options); no effect of Description.
- RL modeling: of 50 models, the lowest mean AIC was model 49 (mean AIC = 58.24, adjusted pseudo-R-squared = 0.331, non-adjusted pseudo-R-squared = 0.400), an observational-outcome-learning-plus-copying model in which the observational learning rate was set equal to the individual learning rate and copying was description-sensitive (kappa_Best fixed at 0, kappa_Worst free). Authors state this is not a clear winner (AIC advantage of at least 2 only over the 26th-best model and worse).
- In the winning model, kappa_Worst differed significantly from zero (t(37) = -2.62; mean = -0.14, median = -0.02), indicating an overall tendency to AVOID choices made by demonstrators described as Worst.
- Individual-level model fitting split participants into a pure observational-outcome-learning subgroup (17 participants; best model = model 3, description-sensitive observational learning rates, mean AIC 59.01) and a mixed-strategy subgroup (19 participants; best model = model 48, description-sensitive copying with description-insensitive observational outcome learning, mean AIC 58.57); all but one participant was best described by a model including at least one form of observational learning.
- Observational-outcome-learning subgroup: no systematic difference in observational learning rates by description (mean difference = -0.09, t(16.00) = -0.7). Mixed-strategy subgroup: significant difference in copying rates by description (t(18) = 2.57, mean difference = 0.19, higher copying / less avoidance for Best); neither kappa_Best (mean = 0.1) nor kappa_Worst (mean = -0.09) differed from zero individually.
- Model validation: mean probability of the data was 70% (best overall model), 76% (best model for observational outcome learners) and 70% (best model for mixed-strategy learners).
- fMRI, observation phase: bilateral middle temporal cortex activation at the demonstrator's choice and at the demonstrator's outcome (plus medial superior frontal and right inferior frontal pars triangularis at the outcome), for both Best and Worst descriptions versus baseline; paired t-tests showed NO significant differences as a function of demonstrator description, and Best > Worst and Worst > Best contrasts yielded no significant results in either phase.
- fMRI, action phase: left middle temporal cortex activation at stimulus presentation when the demonstrator was described as Worst (but not Best) versus baseline, with no significant difference between descriptions.
- fMRI, model-based: the copying rate kappa (from the full model 20) significantly modulated activity at presentation of the choice stimuli when the demonstrator was described as Best but not Worst, in bilateral supramarginal gyrus, left middle temporal cortex, right inferior temporal cortex and right middle cingulum.
- No modulatory effects of either the observational or the individual prediction error were found in the striatum ROI during either phase.
- Supplementary cross-study comparison with Selbing & Olsson (2017): performance was worse in the present study when the demonstrator was described as high in ability (beta = 0.45, SE = 0.20, Z = 2.21), but did not differ for the low-ability description; the difference was driven by the mixed-strategy subgroup (beta = 0.58, SE = 0.26, Z = 2.51).

**Effect sizes:**

- Standardized effect sizes (Cohen's d, r, eta-squared) are NOT reported anywhere in the paper or supplement. Reported quantities are unstandardized GLMM/CLM regression coefficients with SE and Z, t statistics, mean AIC, and pseudo-R-squared: demonstrator rating beta = 2.32 (SE = 0.57, Z = 4.10); Trial beta = 0.93 (SE = 0.32, Z = 2.93); Description x Demonstrator-choice interaction beta = 0.71 (SE = 0.22, Z = 3.30); cross-study comparison beta = 0.45 (SE = 0.20, Z = 2.21) and beta = 0.58 (SE = 0.26, Z = 2.51); winning model mean AIC = 58.24, adjusted pseudo-R-squared = 0.331, McFadden pseudo-R-squared = 0.400; kappa_Worst t(37) = -2.62 (mean = -0.14); mixed-strategy copying-rate difference t(18) = 2.57 (mean difference = 0.19); observational learning rate difference t(16.00) = -0.7 (mean = -0.09). fMRI peak t values are given in Table 1 (range 4.53-13.79); no fMRI effect sizes beyond peak t and cluster extent.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an alleged previous participant, the demonstrator) and, in parallel, Source type (non-social): self (own choice outcomes). Source content (social): joint - action/policy (the demonstrator's observed choice) and outcome (whether the demonstrator was shocked); Source content (non-social): outcome (own shock / no shock). Learning about: Target type (non-social): world (the stimulus-shock contingencies of the two pictures). Target content (non-social): outcome (probability of shock associated with each stimulus). Note: the described-ability manipulation makes a social attribute (believed demonstrator competence) a modulator of learning, but the learning target itself is non-social. [social] |
| Source content | joint - action/policy (the demonstrator's observed choice) and outcome (whether the demonstrator was shocked); Source content (non-social): outcome (own shock / no shock). Learning about: Target type (non-social): world (the stimulus-shock contingencies of the two pictures). Target content (non-social): outcome (probability of shock associated with each stimulus). Note: the described-ability manipulation makes a social attribute (believed demonstrator competence) a modulator of learning, but the learning target itself is non-social. [social] |
| Target type | world (the stimulus-shock contingencies of the two pictures). Target content (non-social): outcome (probability of shock associated with each stimulus). Note: the described-ability manipulation makes a social attribute (believed demonstrator competence) a modulator of learning, but the learning target itself is non-social. [non-social] |
| Target content | outcome (probability of shock associated with each stimulus). Note: the described-ability manipulation makes a social attribute (believed demonstrator competence) a modulator of learning, but the learning target itself is non-social. [non-social] |

## Algorithmic level

**Winning model:** Q-learning with observational outcome learning plus description-sensitive copying, model 49: observational learning rate constrained to equal the individual learning rate (alpha_Observational = alpha_Individual, description-insensitive), softmax choice, then choice probabilities shifted toward/away from the demonstrator's choice by a copying rate that is description-sensitive with kappa_Best fixed at 0 and kappa_Worst free. Three free parameters (alpha_Individual, beta, kappa_Worst). Mean AIC = 58.24. Key equations: PE_observation(t) = Outcome_D.Choice(t) - Q_D.Choice(t); Q_D.Choice(t+0.5) = Q_D.Choice(t) + alpha_observation * PE_observation(t); softmax p_i(t+0.5) = exp(Q_i(t+0.5)/beta) / sum_j exp(Q_j(t+0.5)/beta); copying step p_D.Choice(t+1) = p_D.Choice(t+0.5) + kappa * (1 - p_D.Choice(t+0.5)); PE_Individual(t) = Outcome_P.Choice(t) - Q_P.Choice(t+0.5); Q_P.Choice(t+1) = Q_P.Choice(t+0.5) + alpha_Individual * PE_Individual(t). Outcomes coded -1 (shock) / +1 (no shock); Q-values initialized at 0; Q-values updated twice per trial (after the observation phase and after the action phase). Fitted mean kappa_Worst = -0.14 (median -0.02); mean fitted alpha_Individual and beta are NOT reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (delta-rule / Rescorla-Wagner-type value updating) with a softmax choice rule, extended by an additive choice-probability shift toward or away from the observed demonstrator's choice

**Class:** Prediction error learning from both observed and own outcomes, combined with an imitation/decision-bias term on the action-selection stage

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Full model family: alpha_Individual (individual/own-outcome learning rate, constrained to [0,1]); beta (softmax temperature, constrained to [0,5]); alpha_Observational^Best [S] and alpha_Observational^Worst [S] (observational outcome learning rates, each either 0, free in [0,1], or fixed to alpha_Individual); kappa_Best [S] and kappa_Worst [S] (copying rates, constrained to [-1,1], negative values denoting avoidance of the demonstrator's choice). WINNING MODEL 49 has three free parameters: alpha_Individual (also serving as the observational learning rate), beta, and kappa_Worst [S] (kappa_Best fixed at 0). Fitted values reported: kappa_Worst mean = -0.14, median = -0.02. In the full model 20 used for fMRI, mean kappa_Best = -0.04 (SD 0.34) and mean kappa_Worst = -0.23 (SD 0.44). In the mixed-strategy subgroup's model 48, mean kappa_Best = 0.1 and mean kappa_Worst = -0.09. Mean fitted alpha_Individual, alpha_Observational and beta are NOT reported in the main text or supplement.

**Update rule (LLM generated):**

```text
PE_observation(t) = Outcome_D.Choice(t) − Q_D.Choice(t) (Eq. 1); Q_D.Choice(t+0.5) = Q_D.Choice(t) + α_observation · PE_observation(t) (Eq. 2); Q_¬D.Choice(t+0.5) = Q_¬D.Choice(t) (Eq. 3); p_i(t+0.5) = exp(Q_i(t+0.5)/β) / Σ_{j=1}^{2} exp(Q_j(t+0.5)/β) (Eq. 4); PE_Individual(t) = Outcome_P.Choice(t) − Q_P.Choice(t+0.5) (Eq. 7); Q_P.Choice(t+1) = Q_P.Choice(t+0.5) + α_Individual · PE_Individual(t) (Eq. 8); Q_¬P.Choice(t+1) = Q_¬P.Choice(t+0.5) (Eq. 9) (Methods, 'Computational modeling')
```

**Social term (LLM generated):**

```text
p_D.Choice(t+1) = p_D.Choice(t+0.5) + κ · (1 − p_D.Choice(t+0.5)) (Eq. 5); p_¬D.Choice(t+1) = 1 − p_D.Choice(t+1) (Eq. 6), where κ is the copying rate toward the demonstrator's choice (negative values = avoidance; probabilities below 0 set to 0), estimated separately for demonstrators described as Best or Worst; the observational update (Eqs. 1-2) uses the demonstrator's outcome with α_observation
```

**Social parameter(s):** kappa (copying rate) [S]: the tendency to shift choice probability toward (positive) or away from (negative) the choice made by the observed demonstrator, estimated separately for demonstrators described as Best and as Worst; this description-sensitivity of kappa is the paper's key social parameter. alpha_Observational [S]: the learning rate applied to prediction errors generated by the outcome of the demonstrator's choice, also allowed to differ by described ability.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 50-model factorial family varying (a) inclusion and description-sensitivity of the observational outcome learning rate alpha_Observational (Best/Worst each set to 0, free, or fixed to alpha_Individual = 9 combinations) and (b) inclusion and description-sensitivity of the copying rate kappa (Best/Worst each set to 0 or free, with one or two free parameters = 4 combinations); all models included alpha_Individual and beta as free parameters | Q-learning + copying bias | 2-6 | mean AIC across participants; adjusted and non-adjusted pseudo-R-squared |
| Model 1: individual (non-social) learning only | Q-learning | 2 | mean AIC = 75.75; adj. pseudo-R2 = 0.129 |
| Models 2-10: pure observational outcome learning (9 models) | Q-learning with observational value updating | 2-4 | mean AIC 58.50-69.09; best of subgroup is model 3 (alpha_Obs^Best and alpha_Obs^Worst both free, description-sensitive), 4 params, mean AIC = 59.01, adj. pseudo-R2 = 0.322 |
| Models 11-14: pure copying (4 models) | Q-learning with imitation bias only | 3-4 | mean AIC 75.43-75.95 |
| Models 15-50: mixed strategy, observational outcome learning + copying (36 models) | Q-learning + copying bias | 3-6 | mean AIC 58.24-68.67 |
| Model 49 (WINNING, lowest mean AIC): alpha_Obs = alpha_Individual (description-insensitive), kappa_Best = 0, kappa_Worst free | Q-learning + description-sensitive copying | 3 | mean AIC = 58.24; adj. pseudo-R2 = 0.331; pseudo-R2 = 0.400 |
| Model 48 (best for the mixed-strategy subgroup): alpha_Obs = alpha_Individual, kappa_Best and kappa_Worst both free | Q-learning + description-sensitive copying | 4 | mean AIC = 58.57; adj. pseudo-R2 = 0.327 |
| Model 20 (full/maximum model, used to derive kappa for the model-based fMRI regressor): alpha_Obs^Best, alpha_Obs^Worst, kappa_Best, kappa_Worst all free | Q-learning + description-sensitive copying | 6 | mean AIC = 58.66; adj. pseudo-R2 = 0.326 |

**Comparison metric:** AIC (mean AIC across participants; AIC = 2*theta - 2*log(L)), with adjusted (Camerer & Ho) and non-adjusted (McFadden) pseudo-R-squared also tabulated. Burnham & Anderson's delta-AIC = 2 rule of thumb applied to judge support; the winning model did not exceed it relative to the next 25 models.

**Fitting method:** individual-level-fit (each model fit separately to each participant's choices across all trials by minimizing negative log-likelihood; mle2 from the bbmle R package, optim with BFGS)

**Fitted data:** choice behavior (participants' binary choices, coded by optimality); model-derived latent variables (kappa, observational and individual prediction errors) were then used as fMRI regressors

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** univariate GLM plus model-based fMRI (parametric regressors): SPM12 GLMs with events convolved with the HRF; one GLM modeling demonstrator description (23 events of interest), with the presentation of choice stimuli parametrically modulated by the model-derived copying rate kappa taken from the full model 20; a second GLM (19 events) with outcome presentation parametrically modulated by the participants' observational and individual prediction errors. No MVPA, PPI, DCM, RSA or hyperscanning.

**Analysis type:** ROI

**Contrasts:**

- Observation phase, Demonstrator choice (Worst) > baseline: bilateral middle temporal cortex, right supramarginal gyrus (peak t = 11.46, 9.07, 6.60)
- Observation phase, Demonstrator choice (Best) > baseline: bilateral middle temporal cortex (peak t = 9.95, 8.33)
- Observation phase, Demonstrator outcome (Worst) > baseline: bilateral middle temporal cortex, right medial superior frontal cortex, right inferior frontal gyrus pars triangularis (peak t = 13.79, 12.39, 6.77, 6.52)
- Observation phase, Demonstrator outcome (Best) > baseline: right middle temporal cortex, left middle occipital cortex, right inferior frontal gyrus pars triangularis, left medial superior frontal cortex (peak t = 10.35, 8.78, 7.96, 7.00)
- Best > Worst and Worst > Best (both phases
- demonstrator's choice, demonstrator's outcome, and stimulus presentation): no significant results
- Paired t-tests comparing Worst vs Best at demonstrator choice and at demonstrator outcome: no significant differences
- also no difference as a function of outcome (shock vs no shock)
- Action phase, Presentation of stimuli (Worst) > baseline: left middle temporal cortex (peak t = 4.53)
- no significant difference between descriptions
- Action phase, Presentation of stimuli (Best) parametrically modulated by the model-derived copying rate kappa: bilateral supramarginal gyrus, left middle temporal cortex, right middle cingulum, right inferior temporal cortex (peak t = 10.68, 8.89, 8.12, 8.07, 7.48)
- the same modulation was not significant for Worst
- Observational prediction error and individual prediction error parametric modulators (striatum ROI, both phases): no significant modulation

**Key regions:** Bilateral middle temporal cortex tracked the demonstrator's choice and outcome irrespective of described ability; medial superior frontal and right inferior frontal (pars triangularis) cortex responded to the demonstrator's outcome; left middle temporal cortex responded at own-choice stimulus presentation only for demonstrators described as Worst; the model-derived copying rate kappa modulated bilateral supramarginal gyrus, left middle temporal, right inferior temporal and right middle cingulate cortex at own-choice stimulus presentation for Best-described demonstrators only. No region distinguished Best from Worst descriptions, and no striatal prediction-error signal was detected.

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, TPJ, dmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Temporal Mid R (BA37) | 46 | -64 | 2 |
| Temporal Mid L (BA37) | -52 | -68 | 6 |
| SupraMarginal R (BA40) | 38 | -34 | 44 |
| Temporal Mid R (BA37) | 48 | -60 | 4 |
| Temporal Mid L (BA37) | -50 | -68 | 6 |
| Temporal Mid R (BA37) | 48 | -64 | 2 |
| Temporal Mid L (BA37) | -50 | -68 | 6 |
| Frontal Sup Medial R (BA32) | 8 | 26 | 44 |
| Frontal Inf Tri R (BA45) | 50 | 32 | 30 |
| Temporal Mid R (BA37) | 46 | -64 | 2 |
| Occipital Mid L (BA37) | -48 | -68 | 6 |
| Frontal Inf Tri R (BA45) | 44 | 28 | 26 |
| Frontal Sup Medial L (BA32) | -4 | 20 | 42 |
| Temporal Mid L (BA21) | -56 | -4 | -18 |
| SupraMarginal R (BA40) | 62 | -24 | 24 |
| SupraMarginal L (BA40) | -60 | -26 | 24 |
| Temporal Mid L (BA19) | -52 | -70 | 4 |
| Cingulum Mid R (BA8) | 2 | 24 | 38 |
| Temporal Inf R (BA37) | 50 | -70 | -2 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3-T GE MR750, univariate and model-based GLM in SPM12); behavioral choice data with GLMM/cumulative link modeling; reinforcement learning modeling; eye-tracking attempted but discarded for poor data quality

**Population:** Healthy adults, largely university students; right-handed, normal or corrected-to-normal vision, no psychiatric or psychological disorders (Mean age 26.5 years (SD 5.08) in the behavioral sample and 26.49 years (SD 5.10) in the fMRI sample; minimum and maximum ages not reported)

**Sample size:** N=45 recruited; 3 withdrew during data collection and 4 were excluded for technical problems, leaving a final behavioral sample of N=38 (19 male, mean age 26.5 years, SD 5.08). One further participant was excluded from the fMRI analyses for incomplete neuroimaging data, leaving N=37 for fMRI (18 men, mean age 26.49 years, SD 5.10). Analyses of demonstrator performance ratings used N=37 (one participant lacked ratings data). Sample largely university students. A priori power analysis based on a behavioral pilot indicated 35 participants were needed for 80% power. Model-based subgroups: 17 pure observational outcome learners, 19 mixed-strategy learners. Eye-tracking data were unusable for 18 of 38 participants and were discarded entirely.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- In our fMRI analyses, the conclusions about psychological processes that we draw from brain activity are based on prior literature. This method has its weaknesses and could be considered inferential in nature. Our results should therefore be interpreted with care
- It is unclear to what extent our findings would generalize to a real-life context. In real-life contexts, consequences of decisions are often delayed or obscured from an observer's point of view
- given that we failed to find support for our hypothesis based on previous findings, several of our results are based on post-hoc analyses, and should be interpreted with caution
- A replication of these findings is needed to establish reliability in our results
- Due to time constraints, our paradigm was not optimized to capture neural signals of individual prediction errors, which is likely the main reason for why we did not observe such activity
- The absence of prediction errors in our fMRI data may also be related to the specific model used. This model, which was not a clear winner, may not have captured the neural processes closely enough
- One possible explanation for the null results with regards to the effects of demonstrator description could be that the behavioral differences between the two conditions were driven by more subtle neural dynamics than our current fMRI analyses could capture
- We do not know if these subgroups of individuals differ in other aspects
- The reasons for the different observations between the present study and our previous work are not entirely clear
- Due to technical problems, eye-tracking data for eighteen of the thirty-eight participants were either missing or of very poor quality and data for the remaining twenty participants were in many cases of relatively poor quality. Therefore, no further analysis was performed on the eye-tracking data
- Our analyses (although based on a small sample) thus suggest that even though almost half of our participants seem to learn the task in a similar manner as participants in the previous study, an almost equally sized group in the present study instead copies to a larger extent and performs worse.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_mb_mf: MF - HIGH for the value-learning component (model-free Q-learning delta rule with no state-transition model); the copying term is a direct action-probability bias rather than a value computation, so 'MF' is a slight simplification. MEDIUM confidence that MF is the right single label. | analysis_type: ROI - HIGH that an explicit a priori ROI mask constrained all group-level analyses ('All masks were combined to a bilateral binary gray-matter mask that was used as an explicit mask in all group-level analyses'), MEDIUM that 'ROI' rather than 'both' is the best label, since within the mask the analysis was voxelwise with cluster-level FWE correction rather than an averaged-signal ROI extraction. | wc_rule3 (Partial): MEDIUM - simulation IS described (200 virtual participants) but it was performed for parameter recovery after fitting, with parameters drawn from the range of already-fitted values, not as a pre-fitting model-development simulation; model-predicted behavior was also simulated for validation. Scored Partial rather than Yes or No for that reason. | wc_rule10 (Partial): HIGH - behavioral choice data are on OSF, but neuroimaging data and analysis code are only 'upon reasonable request'. | effect_size: HIGH that no standardized effect sizes exist in the paper; only unstandardized betas, Z, t, AIC and pseudo-R-squared. | model_params fitted means: HIGH that mean alpha and beta are absent from both main text and supplement. | learning_mode target coding as non-social: MEDIUM - the learning target (stimulus-shock contingencies) is non-social, while the social element is the demonstrator as source and the described-ability attribute as a modulator; a coder emphasizing the ability inference could argue for a partly social target. | Subgroup arithmetic: MEDIUM - 17 + 19 = 36 of 38, with one participant stated to be best described by a non-social (individual learning) model; the remaining one participant is not explicitly assigned in the text and is most plausibly a pure-copying learner. This is an inference, not a statement in the paper. | population_age_range: MEDIUM - only mean and SD are given, no minimum/maximum.

---

Study ID `7c1b3503e74bc8ae2_s1` · [Open this study on the review website](../index.html#paper/selbing2025a)
