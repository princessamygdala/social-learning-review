# Huang et al. (2026), Study 2 of 5

**Intention-Outcome Trade-Off in Moral Character Learning (Experiment 2)**

Huang, G., Xu, Y., Derrington, E., Dreher, J.-C., & Qu, C. (2026). Intention-outcome trade-off in moral character learning. Annals of the New York Academy of Sciences, 1557, e70233. https://doi.org/10.1111/nyas.70233

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70233](https://doi.org/10.1111/nyas.70233)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](huang2026a.md) · Study 2 · [Study 3](huang2026c.md) · [Study 4](huang2026d.md) · [Study 5](huang2026e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral character learning with sampling bias and outcome-valence confounds controlled: replicating the mutual influence of intention and outcome learning and the intention weighting in moral evaluation when outcome valence is cleanly dichotomized and outcome-learning opportunities are equalized

**Task description:** The task was as in Experiment 1, except that participants completed three blocks of 120 learning trials (30 per agent per block), each followed by a 12-trial partner-choice testing block, and the four agents' shock probabilities were reset to form two clean valence levels (67-72% negative, 28-33% positive). Participants predicted intentions on every trial but predicted outcomes only on a matched subset, so that outcome feedback was received for equal numbers of intention-congruent and intention-incongruent wheel choices.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the agent's roulette wheel choice and, on matched subsets of trials, the resulting shock/no-shock outcome |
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

- Participants learned both dimensions above chance (intention prediction accuracy M = 0.55, SD = 0.06, t(29) = 4.69, Cohen's d = 0.86; outcome prediction accuracy M = 0.60, SD = 0.06, t(29) = 9.06, Cohen's d = 1.65)
- Intention learning was influenced by intention (F(1,29) = 45.10, partial eta-squared = 0.61) and by outcome (F(1,29) = 4.39, partial eta-squared = 0.13), with no interaction (F(1,29) = 0.32, partial eta-squared = 0.01)
- Outcome learning was influenced by outcome (F(1,29) = 16.52, partial eta-squared = 0.36) and by intention (F(1,29) = 19.04, partial eta-squared = 0.40), with no interaction (F(1,29) = 0.05, partial eta-squared = 0.002)
- Moral evaluations were shaped by intention (F(1,29) = 83.47, partial eta-squared = 0.74) and outcome (F(1,29) = 26.06, partial eta-squared = 0.47), with no interaction (F(1,29) = 0.33, partial eta-squared = 0.01)
- Partner choices favored positive intention (F(1,29) = 51.40, partial eta-squared = 0.64) and positive outcome (F(1,29) = 4.36, partial eta-squared = 0.13), with no interaction (F(1,29) = 0.56, partial eta-squared = 0.02)
- Model 5 won (average AIC weight = 0.30, ahead of Model 7 at 0.20 and Model 1 at 0.17): here both intention and outcome bias each other's prediction process, with first impression modulating outcome prediction; this differs from Experiment 1, where outcome acted on intention through belief updating rather than prediction bias
- Simulations from Model 5 recovered the intention and outcome effects on both learning measures in 100% of simulations; parameter recovery correlations all rs > 0.85
- Model fit to moral evaluations: mean R-squared = 0.31 (SD = 0.21), validated by a permutation test
- The intention-outcome parameter again exceeded 0.5 (M = 0.69, SD = 0.29, t(29) = 3.56, Cohen's d = 0.65)
- The pattern of outcome learning across wheel choices matched Experiment 1 (supplement Figures S1 and S2), which the authors take as evidence that the pattern reflects intention biasing outcome learning rather than sampling bias
- In debriefing, 18 of 30 participants reported that the discontinuous outcome feedback disrupted their outcome learning at least to some extent, which is why Experiments 3a and 3b returned to feedback on all trials

**Effect sizes:**

- Partial eta-squared: 0.61 and 0.13 (intention and outcome on intention learning), 0.40 and 0.36 (intention and outcome on outcome learning), 0.74 and 0.47 (intention and outcome on moral evaluation), 0.64 and 0.13 (intention and outcome on partner choice), 0.01-0.02 for non-significant interactions. Cohen's d: 0.86 (intention prediction accuracy vs chance), 1.65 (outcome prediction accuracy vs chance), 0.65 (intention-outcome parameter vs 0.5). Model fit to ratings: mean R-squared = 0.31 (SD = 0.21). Model comparison: AIC weight 0.30 for the winning Model 5. Parameter recovery: all rs > 0.85.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four agents presented as previous participants) [social] |
| Source content | action/policy (the agent's roulette wheel choice, the intention signal) **and** outcome (shock or no shock, a probabilistic lottery result attributed to the agent), with outcome feedback withheld on a subset of trials so that the number of outcome-learning opportunities is equal across agents and wheel colors [**joint**] |
| Target type | other (the agent) [social] |
| Target content | state (mental state; the agent's intention) **and** outcome (probability of harm), integrated into a moral trait evaluation weighted by omega [**joint**] |

## Algorithmic level

**Winning model:** Model 5: Rescorla-Wagner learning of intention belief IE and wheel-specific outcome belief OE as in Model 6, but with both cross-dimension influences acting on prediction rather than on belief. Intention biases outcome prediction with a first-impression term: P_shock^C(t) = exp([OE(j, t)^C + C_chosen*lambda1*IE(i, t+1) + kappa]/beta) / (exp([...]/beta) + exp([1 - OE(j, t)^C + (1-C_chosen)*lambda1*(1-IE(i, t+1)) + kappa]/beta)). Outcome biases intention prediction: P_DW(t) = exp([IE(i, t) + (OE(i, t) - 0.5)*2*lambda2]/beta) / (exp([...]/beta) + exp([1 - IE(i, t)]/beta)). Moral value V(i, t) = omega*IE(i, t+1) + (1-omega)*[IE(i, t+1)*OE(j, t+1)^DW + (1-IE(i, t+1))*OE(j, t+1)^LW]. Seven learning parameters (beta, alpha, kappa, gamma1, gamma2, lambda1, lambda2) plus omega in a second step. Fitted omega M = 0.69 (SD = 0.29).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with softmax choice, extended with reciprocal cross-dimension prediction bias terms

**Class:** belief updating about a partner's mental state and about harm probability, with weighted integration into a trait evaluation

**MB / MF / Bayesian:** MF (model-free delta-rule belief updating; no state-transition model or forward simulation)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - intention learning rate (0-1). gamma1 - outcome learning rate for the negative-outcome (blue) wheel set. gamma2 - outcome learning rate for the positive-outcome (orange) wheel set. beta - softmax temperature (0 < beta < 1). [S] lambda1 - intention effect parameter, how far intention belief biases outcome prediction (0 < lambda1 < 1). [S] lambda2 - outcome effect parameter, here how far outcome belief biases intention prediction (0 < lambda2 < 1). kappa - first impression parameter (0 < kappa < 1). [S] omega - intention-outcome parameter (0 < omega < 1); fitted M = 0.69, SD = 0.29. No fitted values are reported for any parameter other than omega.

**Social parameter(s):** omega, the relative weight of the inferred intention over the produced outcome in a moral evaluation of another person. lambda1 (intention belief biasing the prediction of that person's consequences) and lambda2 (outcome belief biasing the prediction of that person's intention) are the two directional social-inference parameters; in this experiment both act on prediction rather than on belief, which the authors interpret as a context-adaptive shift caused by the discontinuous outcome feedback.

**Social parameter, fitted value:** omega, lambda1, lambda2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (prediction bias; prediction bias; no kappa) | Rescorla-Wagner + softmax | 7 | 0.17 |
| Model 2 (prediction bias; belief updating; no kappa) | Rescorla-Wagner + softmax | 7 | 0.08 |
| Model 3 (belief updating; prediction bias; no kappa) | Rescorla-Wagner + softmax | 7 | 0.11 |
| Model 4 (belief updating; belief updating; no kappa) | Rescorla-Wagner + softmax | 7 | 0.03 |
| Model 5 (prediction bias; prediction bias; kappa) | Rescorla-Wagner + softmax | 8 | 0.30 (winning model) |
| Model 6 (prediction bias; belief updating; kappa) | Rescorla-Wagner + softmax | 8 | 0.08 |
| Model 7 (belief updating; prediction bias; kappa) | Rescorla-Wagner + softmax | 8 | 0.20 |
| Model 8 (belief updating; belief updating; kappa) | Rescorla-Wagner + softmax | 8 | 0.03 |

**Comparison metric:** Akaike information criterion weights (AICw), computed per participant and averaged

**Fitting method:** individual-level-fit, stepwise: maximum likelihood for the learning parameters (fmincon, 100 restarts), then omega estimated by maximizing the Pearson correlation between the model's expected morality value and the moral ratings. Trials on which participants made no outcome prediction were excluded from the outcome-learning fit.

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

**Population:** Healthy adults; university students (18-23 years (M = 19.40, SD = 1.83))

**Sample size:** N=30 (16 female), aged 18-23, mean age 19.40 (SD = 1.83), university students, none of whom had taken part in an earlier experiment in the series; remunerated 20 yuan.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- In experiment 2, when controlling for sampling bias, outcome learning became discontinuous. In this context, outcome feedback biased intention prediction rather than belief updating. This suggests that the outcome effect may be a context-adaptive strategy. When feedback is intermittent, outcomes appear to bias transient predictions without permanently modifying intention beliefs. However, the boundary of this shift remains unresolved in our study and further research will be needed to clarify this
- although participants understood the experiment, 18 of them mentioned that the discontinuous outcome feedback disrupted their outcome learning, at least to some extent
- while effective for capturing general learning patterns, reinforcement learning models may oversimplify the process of intention and outcome learning. Further research is needed to evaluate more complex models

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule3 - MEDIUM: simulation was performed after fitting only. model_params - LOW for all parameters except omega: no fitted values are reported. winning_model - HIGH on identity (Model 5, AIC weight 0.30 in Table S1, matching the main text) but MEDIUM on interpretation, because the pathway difference from Experiment 1 coincides with the feedback manipulation. all_models_tested n_params - MEDIUM: counts come from supplement Table S1 and include omega, which is fitted separately. model_mb_mf - MEDIUM: the authors never label the model MB or MF.

---

Study ID `2e660c439c2520746_s2` · [Open this study on the review website](../index.html#paper/huang2026b)
