# Huang et al. (2026), Study 3 of 5

**Intention-Outcome Trade-Off in Moral Character Learning (Experiment 3a, Intention-Outcome version)**

Huang, G., Xu, Y., Derrington, E., Dreher, J.-C., & Qu, C. (2026). Intention-outcome trade-off in moral character learning. Annals of the New York Academy of Sciences, 1557, e70233. https://doi.org/10.1111/nyas.70233

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70233](https://doi.org/10.1111/nyas.70233)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](huang2026a.md) · [Study 2](huang2026b.md) · Study 3 · [Study 4](huang2026d.md) · [Study 5](huang2026e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral character learning when the agent's intention is presented before the outcome: replication of the Experiment 1 interplay pattern and intention weighting within a within-subject presentation-order design

**Task description:** Participants completed 120 trials (three blocks of 40, each agent appearing 10 times per block) of the Experiment 1 task, predicting the agent's wheel choice and receiving feedback before predicting and receiving feedback on the shock outcome, then rating the agent's moral character. Each participant also completed an outcome-first version of the same task in counterbalanced order (reported as a separate row).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the agent's roulette wheel choice (presented first) and then the resulting shock/no-shock outcome |
| Target (learns about) | other; the agent's intention, the harm their choices produce, and their overall moral character |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | omega, lambda1, lambda2 |
| Y, fit to | choice behavior (intention and outcome predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega |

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

- Participants learned both dimensions above chance in this version (intention prediction accuracy M = 0.57, SD = 0.06, t(29) = 5.86, Cohen's d = 1.07; outcome prediction accuracy M = 0.61, SD = 0.04, t(29) = 14.61, Cohen's d = 2.67)
- In the 2 x 2 x 2 ANOVA pooling both versions, intention learning was driven by intention (F(1,29) = 87.75, partial eta-squared = 0.75) and outcome (F(1,29) = 41.34, partial eta-squared = 0.59), with no effect of presentation order and no order interactions
- Outcome learning was driven by outcome (F(1,29) = 32.10, partial eta-squared = 0.53) and intention (F(1,29) = 143.95, partial eta-squared = 0.83), with an outcome x presentation order interaction (F(1,29) = 4.73, partial eta-squared = 0.14) such that outcome mattered more in the outcome-first version
- Moral evaluations were shaped by intention (F(1,29) = 61.83, partial eta-squared = 0.68) and outcome (F(1,29) = 28.21, partial eta-squared = 0.49), with no effect of presentation order
- Partner choices were shaped by intention (F(1,29) = 142.66, partial eta-squared = 0.83) and outcome (F(1,29) = 12.56, partial eta-squared = 0.30), with an intention x order interaction (F(1,29) = 5.58, partial eta-squared = 0.16)
- Model 6 won for this version (average AIC weight = 0.31, ahead of Model 5 at 0.24 and Model 1 at 0.17), replicating Experiment 1: intention biases outcome prediction, outcome updates the belief about intention, first impression modulates outcome prediction
- Simulations from Model 6 recovered the learning effects in 100% of simulations; parameter recovery correlations all rs > 0.5 (supplement Figure S5)
- Model fit to moral evaluations: mean R-squared = 0.46 (SD = 0.23); permutation test with 8 of 1000 permutations exceeding the observed value
- The intention-outcome parameter exceeded 0.5 (M = 0.68, SD = 0.36, t(29) = 2.72, Cohen's d = 0.50) and did not differ from the outcome-first version (t(29) = -0.84, Cohen's d = -0.15, BF10 = 0.27)
- Outcome learning rates were lower in this intention-first version than in the outcome-first version for both the dark wheel (t(29) = -2.546, Cohen's d = -0.46) and the light wheel (t(29) = -2.90, Cohen's d = -0.53), while intention learning rates did not differ (t(29) = -0.395, Cohen's d = -0.07)

**Effect sizes:**

- Partial eta-squared (from the pooled 2 x 2 x 2 ANOVA covering both versions): 0.75 and 0.59 (intention and outcome on intention learning), 0.83 and 0.53 (intention and outcome on outcome learning), 0.14 (outcome x presentation order on outcome learning), 0.68 and 0.49 (intention and outcome on moral evaluation), 0.83 and 0.30 (intention and outcome on partner choice), 0.16 (intention x order on partner choice). Cohen's d: 1.07 and 2.67 (prediction accuracies vs chance), 0.50 (intention-outcome parameter vs 0.5), -0.15 (IOV vs OIV omega, BF10 = 0.27), -0.46 and -0.53 (outcome learning rates lower in IOV than OIV), -0.07 (intention learning rates, no difference). Model fit to ratings: mean R-squared = 0.46 (SD = 0.23). Model comparison: AIC weight 0.31 for the winning Model 6. Parameter recovery: all rs > 0.5.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four agents presented as previous participants) [social] |
| Source content | action/policy (the agent's roulette wheel choice, presented first) **and** outcome (shock or no shock, presented second) [**joint**] |
| Target type | other (the agent) [social] |
| Target content | state (mental state; the agent's intention) **and** outcome (probability of harm), integrated into a moral trait evaluation weighted by omega [**joint**] |

## Algorithmic level

**Winning model:** Model 6, identical in form to the Experiment 1 winner: IE(i, t+1) = IE(i, t) + alpha*(C_chosen - IE(i, t)); OE(j, t+1)^C = OE(j, t)^C + gamma_j*delta(C, C_chosen)*(S_obs - OE(j, t)^C); intention biases outcome prediction with a first-impression term kappa in the softmax; outcome updates intention belief via IE(i, t+1) = IE(i, t+1) + lambda2*(S_obs - IE(i, t+1)); V(i, t) = omega*IE(i, t+1) + (1-omega)*[IE(i, t+1)*OE(j, t+1)^DW + (1-IE(i, t+1))*OE(j, t+1)^LW]. Seven learning parameters (beta, alpha, kappa, gamma1, gamma2, lambda1, lambda2) plus omega in a second step. Fitted omega M = 0.68 (SD = 0.36).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with softmax choice, extended with cross-dimension prediction bias and belief updating terms

**Class:** belief updating about a partner's mental state and about harm probability, with weighted integration into a trait evaluation

**MB / MF / Bayesian:** MF (model-free delta-rule belief updating; no state-transition model or forward simulation)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - intention learning rate (0-1). gamma1 - outcome learning rate for the negative-outcome (blue) wheel set. gamma2 - outcome learning rate for the positive-outcome (orange) wheel set. beta - softmax temperature (0 < beta < 1). [S] lambda1 - intention effect parameter (0 < lambda1 < 1). [S] lambda2 - outcome effect parameter (0 < lambda2 < 1). kappa - first impression parameter (0 < kappa < 1). [S] omega - intention-outcome parameter; fitted M = 0.68, SD = 0.36. The paper reports no fitted numerical values for the learning parameters themselves, only the direction of their difference between the two versions (gamma1 and gamma2 significantly lower in this version than in the outcome-first version; alpha not different).

**Social parameter(s):** omega, the relative weight of the inferred intention over the produced outcome in a moral evaluation of another person. lambda1 and lambda2 carry the two directions of cross-dimension influence: intention belief biasing prediction of the partner's consequences, and observed consequences revising the belief about the partner's intention.

**Social parameter, fitted value:** omega, lambda1, lambda2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 | Rescorla-Wagner + softmax | 7 | 0.17 |
| Model 2 | Rescorla-Wagner + softmax | 7 | 0.15 |
| Model 3 | Rescorla-Wagner + softmax | 7 | 0.06 |
| Model 4 | Rescorla-Wagner + softmax | 7 | 0.02 |
| Model 5 | Rescorla-Wagner + softmax | 8 | 0.24 (printed as '0,24' in Table S1, evidently a comma-for-decimal typographical error) |
| Model 6 | Rescorla-Wagner + softmax | 8 | 0.31 (winning model) |
| Model 7 | Rescorla-Wagner + softmax | 8 | 0.03 |
| Model 8 | Rescorla-Wagner + softmax | 8 | 0.03 |

**Comparison metric:** Akaike information criterion weights (AICw), computed per participant and averaged

**Fitting method:** individual-level-fit, stepwise: maximum likelihood for the learning parameters (fmincon, 100 restarts), then omega estimated by maximizing the Pearson correlation between the model's expected morality value and the moral ratings. Models were fitted separately to the intention-first and outcome-first data.

**Fitted data:** choice behavior (intention and outcome predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega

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

**Sample size:** N=30 (16 female), aged 18-23, mean age 19.27 (SD = 1.17), university students; remunerated 45 yuan for the longer session. This is the SAME 30 participants as the Experiment 3a outcome-first row; the two rows must not be counted as 60 people.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- It is worth noting that testing sequence may be a potential confound, in which participants assigned greater weight to intention in moral evaluations under the OIV condition when the OIV task was conducted before the IOV task
- while effective for capturing general learning patterns, reinforcement learning models may oversimplify the process of intention and outcome learning. Further research is needed to evaluate more complex models to account for these learning processes better
- our findings demonstrated that presentation order may asymmetrically influence outcome learning and partner choice (vs. intention learning and moral evaluations). Future research should explore this asymmetry, extending beyond current computational models focused on interplay between intention and outcome learning

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- sample_size - HIGH on the numbers but flagged because the sample is shared with the Experiment 3a outcome-first row. main_result/effect_size - MEDIUM: most ANOVA effects are reported for the pooled two-version design rather than for this version alone, so partial eta-squared values are not specific to this row. wc_rule3 - MEDIUM: simulation followed fitting. model_params - LOW: no fitted values for any learning parameter. all_models_tested - HIGH for the values, but note the '0,24' typographical error in Table S1 for Model 5. winning_model - HIGH on identity (Model 6 in both main text and Table S1) but MEDIUM on the margin over Model 5.

---

Study ID `2e660c439c2520746_s3` · [Open this study on the review website](../index.html#paper/huang2026c)
