# Huang et al. (2026), Study 5 of 5

**Intention-Outcome Trade-Off in Moral Character Learning (Experiment 3b)**

Huang, G., Xu, Y., Derrington, E., Dreher, J.-C., & Qu, C. (2026). Intention-outcome trade-off in moral character learning. Annals of the New York Academy of Sciences, 1557, e70233. https://doi.org/10.1111/nyas.70233

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70233](https://doi.org/10.1111/nyas.70233)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](huang2026a.md) · [Study 2](huang2026b.md) · [Study 3](huang2026c.md) · [Study 4](huang2026d.md) · Study 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral character learning in the outcome-first task only, in a fresh sample, to remove the testing-sequence confound and test whether intention still dominates moral evaluation when the harm outcome is always learned before the agent's choice

**Task description:** A new sample of 30 participants completed only the outcome-first version of the moral character learning task, exactly as in Experiment 3a: on each of 120 trials they predicted whether they would receive an auditory shock and received feedback, then predicted which roulette wheel the agent had chosen and received feedback, then rated the agent's moral character. Their intention-outcome parameter was compared against the intention-first results from Experiment 3a, free of any within-subject testing-sequence effect.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the shock/no-shock outcome received (presented first) and then the agent's roulette wheel choice |
| Target (learns about) | other; the agent's intention, the harm they produce, and their overall moral character |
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

- Participants learned both dimensions above chance (intention prediction accuracy M = 0.61, SD = 0.05, t(29) = 13.72, Cohen's d = 2.51; outcome prediction accuracy M = 0.54, SD = 0.05, t(29) = 4.22, Cohen's d = 0.77)
- Intention learning was influenced by intention (F(1,29) = 63.39, partial eta-squared = 0.69) and outcome (F(1,29) = 49.17, partial eta-squared = 0.63), with no interaction (F(1,29) = 0.02, partial eta-squared < 0.01)
- Outcome learning was influenced by outcome (F(1,29) = 17.96, partial eta-squared = 0.38) and intention (F(1,29) = 45.58, partial eta-squared = 0.61), with no interaction (F(1,29) = 1.22, partial eta-squared = 0.04)
- Moral evaluations were shaped by intention (F(1,29) = 74.20, partial eta-squared = 0.72) and outcome (F(1,29) = 23.49, partial eta-squared = 0.45), with no interaction (F(1,29) = 1.03, partial eta-squared = 0.03)
- Partner choices were shaped by intention (F(1,29) = 10.39, partial eta-squared = 0.26) but not reliably by outcome (F(1,29) = 2.23, partial eta-squared = 0.071), with no interaction (F(1,29) = 2.61, partial eta-squared = 0.08)
- The main text and supplement both state that Model 6 was again the best-fitting model; however supplement Table S2 gives the highest average AIC weight to Model 14 (0.264), with Model 16 second (0.239) and Model 6 fifth (0.078), the same main-text-versus-supplement discrepancy as in Experiment 3a OIV
- Simulations reproduced the intention and outcome effects on both learning measures in 100% of simulations; parameter recovery correlations all r > 0.65 (supplement Figure S7)
- Model fit to moral evaluations: mean R-squared = 0.42 (SD = 0.25), validated by a permutation test
- The intention-outcome parameter exceeded 0.5 (M = 0.81, SD = 0.29, t(29) = 5.90, Cohen's d = 1.077), the largest intention weighting of any condition in the paper
- Comparing this outcome-first sample against the Experiment 3a intention-first condition (independent-samples t-test, free of testing-sequence contamination) gave only a borderline difference, t(58) = -2.005, Cohen's d = -0.52, with a Bayesian independent-samples test providing only anecdotal evidence (BF10 = 1.38); the authors conclude there is no meaningful difference in intention weighting between the two presentation orders

**Effect sizes:**

- Partial eta-squared: 0.69 and 0.63 (intention and outcome on intention learning), 0.61 and 0.38 (intention and outcome on outcome learning), 0.72 and 0.45 (intention and outcome on moral evaluation), 0.26 and 0.071 (intention and outcome on partner choice), 0.03-0.08 for non-significant interactions. Cohen's d: 2.51 and 0.77 (prediction accuracies vs chance), 1.077 (intention-outcome parameter vs 0.5), -0.52 (this outcome-first sample vs the Experiment 3a intention-first condition, BF10 = 1.38). Model fit to ratings: mean R-squared = 0.42 (SD = 0.25). Model comparison: main text names Model 6; supplement Table S2 gives Model 14 the highest AIC weight (0.264), Model 16 0.239, Model 6 0.078. Parameter recovery: all r > 0.65.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four agents presented as previous participants) [social] |
| Source content | outcome (shock or no shock, presented first) **and** action/policy (the agent's roulette wheel choice, presented second) [**joint**] |
| Target type | other (the agent) [social] |
| Target content | outcome (probability of harm from this agent) **and** state (mental state; the agent's intention, represented conditionally on the observed outcome in the outcome-first model framework), integrated into a moral trait evaluation weighted by omega [**joint**] |

## Algorithmic level

**Winning model:** Disputed within the paper, exactly as in the Experiment 3a outcome-first condition. The main text and supplementary results both name Model 6 (intention-first belief framework; intention biases outcome prediction, outcome updates intention belief, first-impression parameter kappa included). Supplement Table S2 instead gives the highest average AIC weight to Model 14 (0.264), the outcome-first-framework model with the same interplay structure: OE(i, t+1) = OE(i, t) + gamma*(S_obs - OE(i, t)); IE(i, t+1)^O = IE(i, t)^O + alpha*delta(O, S_obs)*(C_chosen - IE(i, t)^O); P_DW^O(t) = exp([IE^O + S_obs*(lambda2*OE(i, t+1) + kappa)]/beta) / (exp([...]/beta) + exp([1 - IE^O + (1-S_obs)*(lambda2*(1-OE(i, t+1)) + kappa)]/beta)); IE(i, t+1) = OE(i, t+1)*IE(i, t+1)^S + (1-OE(i, t+1))*IE(i, t+1)^NS; V(i, t) = omega*IE(i, t+1) + (1-omega)*OE(i, t+1). Eight free parameters either way. Fitted omega M = 0.81 (SD = 0.29).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with softmax choice, extended with cross-dimension prediction bias and belief updating terms; the disputed winner differs in whether beliefs are organized intention-first or outcome-first

**Class:** belief updating about a partner's mental state and about harm probability, with weighted integration into a trait evaluation

**MB / MF / Bayesian:** MF (model-free delta-rule belief updating; no state-transition model or forward simulation)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - intention learning rate (0-1). gamma1 - outcome learning rate for the negative-outcome (blue) wheel set. gamma2 - outcome learning rate for the positive-outcome (orange) wheel set. beta - softmax temperature (0 < beta < 1). [S] lambda1 - intention effect parameter (0 < lambda1 < 1). [S] lambda2 - outcome effect parameter (0 < lambda2 < 1). kappa - first impression parameter (0 < kappa < 1). [S] omega - intention-outcome parameter; fitted M = 0.81, SD = 0.29. No fitted values are reported for any parameter other than omega.

**Social parameter(s):** omega, the relative weight of the inferred intention over the produced harm in a moral evaluation of another person. At M = 0.81 this is the paper's highest intention weighting, obtained in the condition where the harm was always learned first and where no within-subject sequence confound applies, which is the paper's cleanest evidence for the privileged status of intention.

**Social parameter, fitted value:** omega, lambda1, lambda2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.022 |
| Model 2 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.023 |
| Model 3 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.012 |
| Model 4 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.017 |
| Model 5 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.053 |
| Model 6 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.078; the main text names Model 6 as the best-fitting model for Experiment 3b, which conflicts with Table S2 |
| Model 7 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.035 |
| Model 8 (intention-first belief framework, as in Experiment 1; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.028 |
| Model 9 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.012 |
| Model 10 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.042 |
| Model 11 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.038 |
| Model 12 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa absent) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 7 | average AIC weight = 0.040 |
| Model 13 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.035 |
| Model 14 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via prediction bias; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.264 (highest weight in supplement Table S2 for Experiment 3b) |
| Model 15 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via prediction bias; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.065 |
| Model 16 (outcome-first belief framework, outcome belief formed first and intention belief held conditionally on the observed outcome; intention onto outcome learning via belief updating; outcome onto intention learning via belief updating; first-impression parameter kappa included) | Rescorla-Wagner + softmax with cross-dimension prediction bias and/or belief updating terms | 8 | average AIC weight = 0.239 |

**Comparison metric:** Akaike information criterion weights (AICw), computed per participant and averaged; plus a Bayesian independent-samples t-test (BF10 = 1.38) for the between-condition comparison of omega

**Fitting method:** individual-level-fit, stepwise: maximum likelihood for the learning parameters (fmincon, 100 restarts), then omega estimated by maximizing the Pearson correlation between the model's expected morality value and the moral ratings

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

**Population:** Healthy adults; university students (18-23 years (M = 19.8, SD = 1.84))

**Sample size:** N=30 (16 female), aged 18-23, mean age 19.8 (SD = 1.84), university students who had not taken part in any earlier experiment in the series; remunerated 20 yuan. The between-condition comparison used an independent-samples t-test against the 30 Experiment 3a intention-first participants, t(58).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- While effective for capturing general learning patterns, reinforcement learning models may oversimplify the process of intention and outcome learning. Further research is needed to evaluate more complex models to account for these learning processes better
- our findings demonstrated that presentation order may asymmetrically influence outcome learning and partner choice (vs. intention learning and moral evaluations). Future research should explore this asymmetry, extending beyond current computational models focused on interplay between intention and outcome learning to further clarify how presentation order selectively influence moral learning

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

- winning_model - LOW: main text and supplementary narrative say Model 6, supplement Table S2 ranks Model 14 first and Model 6 fifth. Both are recorded above and the discrepancy is flagged for a human ruling. all_models_tested - HIGH for the Table S2 values as printed. wc_rule3 - MEDIUM: simulation followed fitting. model_params - LOW: no fitted values for any learning parameter. main_result partner choice - HIGH as printed, but note the outcome effect is non-significant here and unlike every other condition. effect_size for the between-condition comparison - HIGH as printed (d = -0.52, BF10 = 1.38), but the interpretation offered by the authors ('no meaningful difference') goes beyond anecdotal evidence in either direction. wc_rule7 - scored Yes on the sixteen-model comparison, but the comparison is weak; see concerns.

---

Study ID `2e660c439c2520746_s5` · [Open this study on the review website](../index.html#paper/huang2026e)
