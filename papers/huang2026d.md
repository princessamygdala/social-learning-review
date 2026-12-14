# Huang et al. (2026), Study 4 of 5

**Intention-Outcome Trade-Off in Moral Character Learning (Experiment 3a, Outcome-Intention version)**

Huang, G., Xu, Y., Derrington, E., Dreher, J.-C., & Qu, C. (2026). Intention-outcome trade-off in moral character learning. Annals of the New York Academy of Sciences, 1557, e70233. https://doi.org/10.1111/nyas.70233

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70233](https://doi.org/10.1111/nyas.70233)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](huang2026a.md) · [Study 2](huang2026b.md) · [Study 3](huang2026c.md) · Study 4 · [Study 5](huang2026e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral character learning when the harm outcome is presented before the agent's intention: whether reversing presentation order changes the interplay between intention and outcome learning, the order in which beliefs are formed, and the weight given to intention in moral evaluation

**Task description:** Participants completed 120 trials (three blocks of 40) of the same moral character learning task with the trial stages reversed: they first predicted whether they would receive an auditory shock and received feedback, then predicted which roulette wheel the agent had chosen and received feedback, then rated the agent's moral character. Version order and roulette wheel colors were counterbalanced, and each participant also completed the intention-first version (reported as a separate row).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the shock/no-shock outcome received (presented first) and then the agent's roulette wheel choice |
| Target (learns about) | other; the agent's intention (represented conditionally on the observed outcome in the outcome-first model framework), the harm they produce, and their overall moral character |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | omega, lambda1, lambda2 |
| Y, fit to | choice behavior (outcome and intention predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega |

## Computational level

**Players:** Single agent (participant, in the role of receiver), multi-target (four preprogrammed agents crossing intention and outcome valence)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Intention and goal inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which roulette wheel (dark or light) the agent would choose on the coming trial, and predicting whether that choice would produce an auditory shock for the participant.
- Inference: Inferring each agent's latent intention (willingness to expose the participant to shock) from their observed wheel choices, and the latent shock probability of the wheel set they use.
- Evaluation: Rating the agent's moral character from 1 (very bad) to 9 (very good) on every trial; the model integrates belief about intention and belief about outcome into an expected morality value weighted by the intention-outcome parameter omega.

**Partner type:** artificial (The four 'agents' were preprogrammed choice sequences presented with Chicago Face Database photographs and introduced as previous participants; the decider session was run purely as a cover story and, as the Supporting Information states, participants' decisions 'would not [be] matched with anyone'.)

**Setting:** lab

**Stimuli:** Faces from the Chicago Face Database matched to participant gender; dark- and light-colored roulette wheels (blue and orange sets); shock/no-shock lightning bolt icons; a composite aversive auditory stimulus; a 1-9 morality rating scale

### Main results and effect sizes

- Participants learned both dimensions above chance in this version (intention prediction accuracy M = 0.61, SD = 0.07, t(29) = 9.11, Cohen's d = 1.66; outcome prediction accuracy M = 0.55, SD = 0.05, t(29) = 5.89, Cohen's d = 1.08)
- In the pooled 2 x 2 x 2 ANOVA, presentation order had no main effect on intention learning and did not interact with intention or outcome there, but outcome had a stronger effect on outcome learning in this outcome-first version (outcome x order F(1,29) = 4.73, partial eta-squared = 0.14), and intention had a stronger effect on partner choice in this version (intention x order F(1,29) = 5.58, partial eta-squared = 0.16)
- The main text reports Model 6 as the best-fitting model for this version, meaning intention biases outcome prediction, outcome updates the belief about intention, and first impression modulates prediction; simulations reproduced the learning effects in 100% of simulations and parameter recovery correlations were all r > 0.90 (supplement Figure S6)
- However, supplement Table S2 gives the highest average AIC weight in this condition to Model 14 (0.365), with Model 16 second (0.173) and Model 6 only third (0.124). Models 14 and 16 belong to the outcome-first learning framework (beliefs about outcome formed first, intention belief represented conditionally on the outcome); Model 14 has the same interplay structure as Model 6 (intention biases outcome prediction, outcome updates intention belief, first impression included) but under that outcome-first framework. This is a direct inconsistency between the main text and the supplement and needs a human ruling.
- Model fit to moral evaluations: mean R-squared = 0.47 (SD = 0.28); the permutation test produced no random value exceeding the observed one
- The intention-outcome parameter exceeded 0.5 (M = 0.75, SD = 0.31, t(29) = 4.44, Cohen's d = 0.81) and did not differ from the intention-first version (t(29) = -0.84, Cohen's d = -0.15, BF10 = 0.27)
- Outcome learning rates were higher in this version than in the intention-first version for both the dark wheel (t(29) = -2.546, Cohen's d = -0.46) and the light wheel (t(29) = -2.90, Cohen's d = -0.53); intention learning rates did not differ (t(29) = -0.395, Cohen's d = -0.07)
- A testing-sequence confound was detected specifically in this version: participants weighted intention more when this outcome-first version was run first (t(28) = -3.88, Cohen's d = -1.42), which motivated Experiment 3b

**Effect sizes:**

- Partial eta-squared (pooled two-version ANOVA): 0.75 and 0.59 (intention and outcome on intention learning), 0.83 and 0.53 (intention and outcome on outcome learning), 0.14 (outcome x presentation order), 0.68 and 0.49 (intention and outcome on moral evaluation), 0.83 and 0.30 (intention and outcome on partner choice), 0.16 (intention x order on partner choice). Cohen's d: 1.66 and 1.08 (prediction accuracies vs chance), 0.81 (intention-outcome parameter vs 0.5), -0.15 (versions compared, BF10 = 0.27), -0.46 and -0.53 (outcome learning rates higher in this version), -0.07 (intention learning rates), -1.42 (testing-sequence effect on omega in this version), -0.13 (testing-sequence effect in the intention-first version). Model fit to ratings: mean R-squared = 0.47 (SD = 0.28). Model comparison: main text names Model 6; supplement Table S2 gives Model 14 the highest AIC weight (0.365) with Model 6 at 0.124. Parameter recovery: all r > 0.90.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four agents presented as previous participants) [social] |
| Source content | outcome (shock or no shock, presented first) **and** action/policy (the agent's roulette wheel choice, presented second) [**joint**] |
| Target type | other (the agent) [social] |
| Target content | outcome (probability of harm from this agent) **and** state (mental state; the agent's intention, in the outcome-first model framework represented conditionally as the belief IE^S or IE^NS that the agent chose the dark wheel given that a shock did or did not occur), integrated into a moral trait evaluation weighted by omega [**joint**] |

## Algorithmic level

**Winning model:** Disputed within the paper. The main text names Model 6, identical in form to the Experiment 1 winner: intention biases outcome prediction with a first-impression term, outcome updates intention belief via IE(i, t+1) = IE(i, t+1) + lambda2*(S_obs - IE(i, t+1)), and V(i, t) = omega*IE + (1-omega)*[IE*OE^DW + (1-IE)*OE^LW]. Supplement Table S2 instead gives the highest AIC weight (0.365) to Model 14, which has the same interplay structure but under the outcome-first learning framework: OE(i, t+1) = OE(i, t) + gamma*(S_obs - OE(i, t)); IE(i, t+1)^O = IE(i, t)^O + alpha*delta(O, S_obs)*(C_chosen - IE(i, t)^O); P_DW^O(t) = exp([IE^O + S_obs*(lambda2*OE(i, t+1) + kappa)]/beta) / (exp([...]/beta) + exp([1 - IE^O + (1-S_obs)*(lambda2*(1-OE(i, t+1)) + kappa)]/beta)); IE(i, t+1) = OE(i, t+1)*IE(i, t+1)^S + (1-OE(i, t+1))*IE(i, t+1)^NS; V(i, t) = omega*IE(i, t+1) + (1-omega)*OE(i, t+1). Eight free parameters (beta, alpha, kappa, gamma1, gamma2, lambda1, lambda2, omega) in either case. Fitted omega M = 0.75 (SD = 0.31).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with softmax choice, extended with cross-dimension prediction bias and belief updating terms; the disputed winner differs in whether beliefs are organized intention-first or outcome-first (with intention belief held conditionally on the observed outcome)

**Class:** belief updating about a partner's mental state and about harm probability, with weighted integration into a trait evaluation

**MB / MF / Bayesian:** MF (model-free delta-rule belief updating; no state-transition model or forward simulation)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - intention learning rate (0-1). gamma1 - outcome learning rate for the negative-outcome (blue) wheel set. gamma2 - outcome learning rate for the positive-outcome (orange) wheel set. beta - softmax temperature (0 < beta < 1). [S] lambda1 - intention effect parameter (0 < lambda1 < 1). [S] lambda2 - outcome effect parameter (0 < lambda2 < 1). kappa - first impression parameter (0 < kappa < 1). [S] omega - intention-outcome parameter; fitted M = 0.75, SD = 0.31. Only the direction of the between-version difference is reported for gamma1 and gamma2 (higher in this version) and alpha (no difference); no absolute fitted values are given for any learning parameter.

**Social parameter(s):** omega, the relative weight of the inferred intention over the produced harm in a moral evaluation of another person; it remained above 0.5 here even though the outcome was the first thing the participant learned on each trial, which is the paper's strongest evidence for the privileged status of intention. lambda1 and lambda2 carry the two directions of cross-dimension influence.

**Social parameter, fitted value:** omega, lambda1, lambda2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.006 |
| Model 2 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.005 |
| Model 3 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.009 |
| Model 4 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.007 |
| Model 5 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.010 |
| Model 6 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.124; the main text names Model 6 as the best-fitting model for Experiment 3a OIV, which conflicts with Table S2 |
| Model 7 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.007 |
| Model 8 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.007 |
| Model 9 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.048 |
| Model 10 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.079 |
| Model 11 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.045 |
| Model 12 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.053 |
| Model 13 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.015 |
| Model 14 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.365 (highest weight in supplement Table S2 for Experiment 3a OIV) |
| Model 15 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.048 |
| Model 16 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.173 |

**Comparison metric:** Akaike information criterion weights (AICw), computed per participant and averaged

**Fitting method:** individual-level-fit, stepwise: maximum likelihood for the learning parameters (fmincon, 100 restarts), then omega estimated by maximizing the Pearson correlation between the model's expected morality value and the moral ratings. The sixteen models were fitted to this version separately from the intention-first version.

**Fitted data:** choice behavior (outcome and intention predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega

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

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (laboratory, Psychtoolbox 3 on MATLAB 2020b)

**Population:** Healthy adults; university students (18-23 years (M = 19.27, SD = 1.17))

**Sample size:** N=30 (16 female), aged 18-23, mean age 19.27 (SD = 1.17), university students; remunerated 45 yuan. This is the SAME 30 participants as the Experiment 3a intention-first row; the two rows must not be counted as 60 people.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- It is worth noting that testing sequence may be a potential confound, in which participants assigned greater weight to intention in moral evaluations under the OIV condition when the OIV task was conducted before the IOV task. However, the testing sequence effect was only observed in OIV condition, but not in the IOV condition
- while effective for capturing general learning patterns, reinforcement learning models may oversimplify the process of intention and outcome learning. Further research is needed to evaluate more complex models to account for these learning processes better
- our findings demonstrated that presentation order may asymmetrically influence outcome learning and partner choice (vs. intention learning and moral evaluations). Future research should explore this asymmetry, extending beyond current computational models focused on interplay between intention and outcome learning to further clarify how presentation order selectively influence moral learning

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model - LOW: the main text names Model 6 while supplement Table S2 gives the highest AIC weight to Model 14. Both are recorded above and the discrepancy is flagged for a human ruling; the two models share an interplay structure but differ in belief organization, which is the theoretical point at issue. all_models_tested - HIGH for the Table S2 values as printed. sample_size - HIGH on the numbers but flagged because the sample is shared with the Experiment 3a intention-first row. main_result/effect_size - MEDIUM: most ANOVA effects are from the pooled two-version design. wc_rule3 - MEDIUM: simulation followed fitting. model_params - LOW: no fitted values for any learning parameter. wc_rule2 and wc_rule7 - scored Yes on the sixteen-model comparison, but see wc_rule6 for the absence of identifiability checks across a model space that large.

---

Study ID `2e660c439c2520746_s4` · [Open this study on the review website](../index.html#paper/huang2026d)
