# Kumar et al. (2009)

**Frontal operculum temporal difference signals and social motor response learning**

Kumar, P., Waiter, G., Ahearn, T., Milders, M., Reid, I., & Steele, J. D. (2009). Frontal operculum temporal difference signals and social motor response learning. Human Brain Mapping, 30(5), 1421-1430. https://doi.org/10.1002/hbm.20611

2009 · peer-reviewed journal · [DOI: 10.1002/hbm.20611](https://doi.org/10.1002/hbm.20611)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether an identical temporal difference (TD) model captures neural responses during a social motor response learning task (learning the changing likelihood of being included in a ball-tossing group) as it does during Pavlovian learning, and whether these signals arise in different brain regions.

**Study focus (LLM generated):** Social motor response learning: learning the changing likelihood of being included by a group during a ball-tossing animation (social inclusion/exclusion learning), tested for a temporal difference prediction error signal.

**Task description:** Participants viewed a Cyberball-style cartoon animation in which they and two computer-driven figures passed a ball, pressing one of two buttons to throw the ball back whenever they received it. The probability that the participant was included (received a pass) was varied slowly across 17 blocks between 100% and 0%, while participants were led to believe the other two figures were controlled by other people.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; the co-players' ball passes (inclusion vs exclusion outcomes) |
| Target (learns about) | the group's likelihood of including the participant (probability of receiving a pass) |
| f, model | Q-learning or temporal-difference |
| θ, parameters | none fitted (α = 0.1 and γ = 1.0 fixed a priori) |
| Y, fit to | neural activity (BOLD); the TD signal was generated from event timings and convolved with the HRF as a parametric regressor. The model was not fit to choice behavior, response times or self-report ratings. |

## Computational level

**Players:** Single agent (participant), multi-target (group of 2 computer-driven cartoon co-players treated as one group)

**Agent constellation:** Group

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Social approval as reinforcement; Social exclusion and isolation; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting whether a co-player who has the opportunity to throw will pass the ball to the participant (inclusion) or to the other figure (exclusion), as the inclusion probability drifts between 0 and 100%; the TD error moves from the outcome to the cue as this is learned.

**Partner type:** artificial (Two computer-driven cartoon figures with identical, preprogrammed inclusion/exclusion histories; participants were 'encouraged to believe' the figures were controlled by other people pressing buttons (Eisenberger et al. 2003 animation).)

**Setting:** lab

**Stimuli:** Animated cartoon figures throwing a ball (Eisenberger et al., 2003 animation, decomposed into separately timed components); button-press responses; outcome is receiving or not receiving a ball pass

### Main results and effect sizes

- A significant TD prediction error signal was detected during the social task in the dorsal anterior cingulate (z = 4.92) and bilateral frontal operculum (left z = 3.60; right z = 3.90), P < 0.05 FDR whole-brain corrected
- Direct paired comparison of the two tasks: TD signal significantly stronger in the social than the Pavlovian task in dorsal anterior cingulate (z = 3.53) and left frontal operculum (z = 3.60), and significantly weaker in right ventral striatum (z = -2.80) and bilateral amygdala (z = -3.15 left; z = -4.35 right)
- No ventral striatal, amygdala or thalamic TD signal reached significance in the social task
- Post-scan ratings indicated participants experienced incomplete inclusion: belongingness 3.16 (SD 1.63) on a 0-10 scale; felt valued by other participants 5.12 (2.11); ignored 4.41 (2.11); noticed 4.71 (2.33); and they correctly estimated that the other players received 74.8% (11.4) of total throws
- Qualitative fit of the HRF-convolved predicted TD signal to the observed dorsal anterior cingulate BOLD time course was good for both unexpected inclusion and unexpected exclusion trials (Figure 4)
- Re-running the analysis with social exclusion coded as the reinforcer produced no significant TD signal; only inclusion-as-reinforcer yielded a detectable signal
- Results were stable across alpha = 0.1 vs 0.4, gamma = 1.0 vs 0.4, and CS-US intervals of 1.5 vs 2.0 s, with no significant differences

**Effect sizes:**

- No standardized effect sizes reported. The paper gives only z statistics for imaging peaks (dAC 4.92; left frontal operculum 3.60; right frontal operculum 3.90; task comparison 3.53, 3.60, -2.80, -3.15, -4.35) with FDR-corrected P values, and means (SD) for post-scan ratings. No d, r, eta-squared, beta, R-squared, BF or OR anywhere in the paper.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (two computer-driven cartoon co-players, believed by participants to be other people) [social] |
| Source content | action/policy (which figure a co-player throws the ball to), delivering the outcome of inclusion vs exclusion for the participant [social] |
| Target type | group (the two co-players as a group; the paper studies group inclusion, not member identity) [social] |
| Target content | action/policy (whether the group will throw the ball to the participant on the next opportunity), i.e. probability of social inclusion [social] |

## Algorithmic level

**Winning model:** TD(0) with linear value function and fixed parameters: V(t) = sum_i w_i x_i(t); delta(t) = r(t) + gamma*V(t+1) - V(t); delta w_i = alpha * x_i(t) * delta(t); alpha = 0.1, gamma = 1.0, both fixed a priori; 6 time points per trial; r(t) = 1 for social inclusion, 0 otherwise; CS time point set 1.5 s before the actual ball pass

**Family:** Q-learning or temporal-difference

**Family, as the paper names it (from the paper):** Temporal difference (Sutton & Barto TD) learning with a linear, stimulus-vector value function (a generalization of Rescorla-Wagner)

**Class:** prediction error learning (reward/reinforcer prediction, used as a parametric neural regressor)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) = 0.1, fixed a priori (following O'Doherty et al., 2006), not fitted; gamma (discount factor) = 1.0, fixed a priori, not fitted; w_i (stimulus weights) updated online within the model; no free parameters estimated from data; identical parameter values used for every subject and for both tasks. No social-specific parameters.

**Update rule (LLM generated):**

```text
V̂(t) = Σ_i w_i x_i(t); δ(t) = r(t) + γ V̂(t+1) − V̂(t); Δw_i = α x_i(t) δ(t), where α was the learning rate (Methods, 'Temporal difference model', p. 1423-1424; γ = 1.0 and α = 0.1 fixed)
```

**Social term (LLM generated):**

```text
No separate term: r(t) codes social inclusion (receiving a ball pass) as the reinforcer in δ(t) = r(t) + γ V̂(t+1) − V̂(t) (Methods, p. 1424)
```

**Social parameter(s):** None. The model contains no social-specific parameter; sociality enters only through what the reinforcement term r(t) codes (social inclusion, i.e. receiving a ball pass, coded as unity) rather than through any parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| TD model, inclusion coded as reinforcer (alpha = 0.1, gamma = 1.0, CS-US = 1.5 s) | temporal difference learning | 0 | no formal model comparison; this is the single reported model |
| Stability variant: alpha = 0.4 | temporal difference learning | 0 | t test of no difference in the imaging result; no significant difference |
| Stability variant: gamma = 0.4 | temporal difference learning | 0 | t test of no difference in the imaging result; no significant difference |
| Stability variant: CS-US interval 2.0 s instead of 1.5 s | temporal difference learning | 0 | t test of no difference in the imaging result; no significant effect |
| Variant: social exclusion coded as reinforcing, inclusion neutral | temporal difference learning | 0 | whole-brain FDR P < 0.05; no significant TD signal detected |

**Comparison metric:** None. No formal model comparison metric (no BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT) was reported. Only a stability/sensitivity analysis comparing imaging results under different fixed parameter values using t tests.

**Fitting method:** params-calculated-independently (alpha and gamma fixed a priori from prior literature, identical across all subjects and both tasks; TD time courses generated from each subject's event log file and used as fMRI regressors)

**Fitted data:** neural activity (BOLD); the TD signal was generated from event timings and convolved with the HRF as a parametric regressor. The model was not fit to choice behavior, response times or self-report ratings.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric TD prediction error regressor convolved with the canonical HRF in SPM2), random-effects event-related design

**Analysis type:** both

**Contrasts:**

- TD prediction error regressor > implicit baseline, social task: dorsal AC (z = 4.92, FDR P = 0.021)
- left frontal operculum (z = 3.60, FDR P = 0.005)
- right frontal operculum (z = 3.90, FDR P = 0.021)
- Social task > Pavlovian task TD signal (paired t test, 10 mm SVC at Table II peaks): dorsal anterior cingulate (z = 3.53, FDR P = 0.011)
- left frontal operculum (z = 3.60, FDR P = 0.005)
- Pavlovian task > Social task TD signal: right ventral striatum (z = -2.80, FDR P = 0.012)
- left amygdala (z = -3.15, FDR P = 0.035)
- right amygdala (z = -4.35, FDR P = 0.001)
- Covariates of no interest: ball-pass event onsets, six motion parameters, constant term

**Key regions:** TD prediction error signal during social motor response learning in dorsal anterior cingulate and bilateral frontal operculum; the operculum and dAC signals were significantly stronger than in the matched Pavlovian task, while ventral striatal and amygdala TD signals were significantly weaker.

**Regions, atlas parcels of the reported peaks (LLM generated):** insula, dlPFC, amygdala

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Dorsal anterior cingulate | -4 | 6 | 50 |
| Frontal operculum (left) | -44 | 12 | -4 |
| Frontal operculum (right) | 44 | 18 | 4 |
| Dorsal anterior cingulate | -4 | 10 | 46 |
| Frontal operculum (left) | -44 | 12 | -4 |
| Ventral striatum (right; stronger in Pavlovian) | 32 | 2 | -12 |
| Amygdala (left; stronger in Pavlovian) | -20 | -2 | -14 |
| Amygdala (right; stronger in Pavlovian) | 26 | -2 | -14 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (community volunteers, no history of psychiatric illness, head injury, major physical illness or drug misuse; no brain-active medications) (mean 42 years, SD 12 (exact range not reported))

**Sample size:** N=18 healthy adults (11 female), mean age 42 (SD 12) years; the same 18 subjects completed both the Pavlovian and the social task. No exclusions reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The Pavlovian and Social tasks were clearly dissimilar in many ways, yet an identical TD model predicted brain activity with both tasks
- the differences between the Social and Pavlovian task results should be interpreted with caution as the task details were not finely matched: e.g., total number of trials, the timing of the stimuli within a trial, number of blocks of different associations, and of course types of visual stimuli (animated cartoon figures vs static fractal pictures)
- a stronger dAC signal in the Social task could have been due to a better signal/noise ratio as a consequence of more trials
- the BOLD TD signal may not be a direct measure of DA, and exploration of this link was outwith our current study
- it is possible that some overall measure of motivation for the Social task differed from the Pavlovian task, and this in turn might have affected TD signal detection - for instance, subjects were deprived of liquids but not social contacts prior to the experiment
- it is also possible that belief in the cartoon figures representing the actions of other subjects might have affected TD signal detection in the Social task.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak (HIGH): the PDF font encodes the minus sign as the digit '2', so the extracted text reads e.g. '(244,12,24)'. Page images were rendered at high resolution and the true values were read directly from Tables II and III as (-44,12, -4) etc.; all coordinates above are verified against the rendered page. Space is MNI (SPM2 template).; all_models_tested (MEDIUM): the paper tests one model with parameter/coding variants, not competing models; entries after the first are sensitivity variants, coded as such.; model_mb_mf (MEDIUM): TD(0) with a linear stimulus-weight value function is model-free by construction, but the paper never uses MB/MF terminology.; wc_rule3 (MEDIUM): predicted TD time courses were generated and plotted (Figure 2) before being used as regressors, which is a weak form of simulation, but there is no simulate-and-recover or synthetic-data validation, hence Partial.; wc_rule8 (MEDIUM): validation is a qualitative visual comparison of the HRF-convolved predicted TD signal with observed BOLD peri-stimulus time courses (Figure 4) plus a parameter stability analysis; no formal posterior predictive check.; effect_size (HIGH): confirmed absent - the paper reports only z statistics, FDR P values, percentages and means (SD).; players / n_players (HIGH): stated in the methods that both animated figures were computer driven with identical inclusion/exclusion histories.

---

Study ID `a5b173a28ce538dea_s1` · [Open this study on the review website](../index.html#paper/kumar2009a)
