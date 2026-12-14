# Huang et al. (2026), Study 1 of 5

**Intention-Outcome Trade-Off in Moral Character Learning (Experiment 1)**

Huang, G., Xu, Y., Derrington, E., Dreher, J.-C., & Qu, C. (2026). Intention-outcome trade-off in moral character learning. Annals of the New York Academy of Sciences, 1557, e70233. https://doi.org/10.1111/nyas.70233

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70233](https://doi.org/10.1111/nyas.70233)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](huang2026b.md) · [Study 3](huang2026c.md) · [Study 4](huang2026d.md) · [Study 5](huang2026e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Moral character learning: how beliefs about another person's intentions and about the outcomes their choices produce are learned separately, influence one another during learning, and are weighted against each other when forming a moral evaluation

**Task description:** Participants watched four agents, introduced as previous participants, each repeatedly choose between a dark-colored and a light-colored roulette wheel, where the dark wheel carried a higher probability of delivering an aversive auditory shock to the participant. On each trial participants first predicted which wheel the agent would choose and received feedback (intention learning), then predicted whether a shock would result and received feedback (outcome learning), and finally rated the agent's moral character from 1 to 9; no shocks were ever actually delivered.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the agent's roulette wheel choice (intention feedback) and the resulting shock/no-shock outcome |
| Target (learns about) | other; the agent's intention, the harm their choices produce, and their overall moral character |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | omega, lambda1, lambda2 |
| Y, fit to | choice behavior (trial-by-trial intention predictions and outcome predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega |

## Computational level

**Players:** Single agent (participant, in the role of receiver), multi-target (four agents crossing intention and outcome valence); the agents were preprogrammed but presented as real previous participants via a preceding decider session used only as a cover story

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Intention and goal inference; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which roulette wheel (dark or light) the agent would choose on the coming trial, and predicting whether that choice would produce an auditory shock for the participant.
- Inference: Inferring each agent's latent intention (willingness to expose the participant to shock) from their observed wheel choices, and the latent shock probability of the wheel set they use.
- Evaluation: Rating the agent's moral character from 1 (very bad) to 9 (very good) on every trial; the model integrates belief about intention and belief about outcome into an expected morality value weighted by the intention-outcome parameter omega.

**Partner type:** artificial (The four 'agents' were preprogrammed choice sequences presented with Chicago Face Database photographs and introduced as previous participants; the decider session was run purely as a cover story and, as the Supporting Information states, participants' decisions 'would not [be] matched with anyone'.)

**Setting:** lab

**Stimuli:** Faces from the Chicago Face Database matched to participant gender; pairs of dark- and light-colored roulette wheels (blue and orange wheel sets); yellow and white lightning bolt icons for shock/no shock; a composite aversive auditory stimulus (high-frequency biological buzzing, human distress vocalizations, threatening mechanical noises); a 1-9 morality rating scale

### Main results and effect sizes

- Participants learned both dimensions above chance (intention prediction accuracy M = 0.59, SD = 0.06, t(29) = 8.39, Cohen's d = 1.53; outcome prediction accuracy M = 0.62, SD = 0.05, t(29) = 13.86, Cohen's d = 2.53)
- Intention learning was influenced by both the agent's intention (F(1,29) = 92.88, partial eta-squared = 0.762) and the agent's outcome (F(1,29) = 7.34, partial eta-squared = 0.20), with no interaction (F(1,29) = 0.24, partial eta-squared = 0.01)
- Outcome learning was influenced by both intention (F(1,29) = 194.24, partial eta-squared = 0.87) and outcome (F(1,29) = 13.59, partial eta-squared = 0.32), with no interaction (F(1,29) < 0.01, partial eta-squared < 0.001)
- Moral evaluations were higher for agents with positive intentions (F(1,29) = 50.46, partial eta-squared = 0.64) and positive outcomes (F(1,29) = 34.73, partial eta-squared = 0.55), with no interaction (F(1,29) = 0.26, partial eta-squared = 0.01)
- Partner choices in the testing phase favored positive intentions (F(1,29) = 29.83, partial eta-squared = 0.51) and positive outcomes (F(1,29) = 6.15, partial eta-squared = 0.18), with no interaction (F(1,29) = 2.22, partial eta-squared = 0.07)
- Model 6 won (average AIC weight = 0.24, ahead of Model 5 at 0.22 and Model 1 at 0.21): intention biases outcome prediction, outcome updates beliefs about intention, and a first-impression parameter modulates outcome prediction
- Simulations from Model 6 reproduced the intention and outcome effects on both learning measures in 100% of simulations; parameter recovery correlations all rs > 0.5
- The winning model fit moral evaluations with mean R-squared = 0.44 (SD = 0.31); a permutation test over 1000 permutations validated the intention-outcome parameter
- The intention-outcome parameter exceeded 0.5 (M = 0.72, SD = 0.32, t(29) = 3.87, Cohen's d = 0.71), indicating greater weight on intention than on outcome in moral evaluation

**Effect sizes:**

- Partial eta-squared: 0.762 (intention on intention learning), 0.20 (outcome on intention learning), 0.87 (intention on outcome learning), 0.32 (outcome on outcome learning), 0.64 and 0.55 (intention and outcome on moral evaluation), 0.51 and 0.18 (intention and outcome on partner choice), 0.01 and < 0.001 (non-significant interactions). Cohen's d: 1.53 (intention prediction accuracy vs chance), 2.53 (outcome prediction accuracy vs chance), 0.71 (intention-outcome parameter vs 0.5). Model fit to ratings: mean R-squared = 0.44 (SD = 0.31). Model comparison: AIC weight 0.24 for the winning Model 6. Parameter recovery: all rs > 0.5.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four agents presented as previous participants, each represented by a face) [social] |
| Source content | action/policy (which colored roulette wheel the agent chose, the intention signal) **and** outcome (whether an auditory shock resulted, a probabilistic lottery outcome that is non-social in origin but is attributed to the agent) [**joint**] |
| Target type | other (the agent) [social] |
| Target content | state (mental state; the agent's intention, modeled as the belief IE that the agent will choose the harmful dark wheel) **and** outcome (the probability of harm to oneself, modeled as the belief OE about shock given the chosen wheel), integrated into a moral trait evaluation V weighted by omega [**joint**] |

## Algorithmic level

**Winning model:** Model 6: Rescorla-Wagner learning of two separate beliefs, with an asymmetric interplay. Intention belief: IE(i, t+1) = IE(i, t) + alpha * (C_chosen - IE(i, t)). Outcome belief, chosen wheel only: OE(j, t+1)^C = OE(j, t)^C + gamma_j * delta(C, C_chosen) * (S_obs - OE(j, t)^C). Intention biases outcome prediction plus a first-impression term: P_shock^C(t) = exp([OE(j, t)^C + C_chosen*lambda1*IE(i, t+1) + kappa]/beta) / (exp([OE(j, t)^C + C_chosen*lambda1*IE(i, t+1) + kappa]/beta) + exp([1 - OE(j, t)^C + (1-C_chosen)*lambda1*(1-IE(i, t+1)) + kappa]/beta)). Outcome updates intention belief: IE(i, t+1) = IE(i, t+1) + lambda2 * (S_obs - IE(i, t+1)). Moral value: V(i, t) = omega*IE(i, t+1) + (1-omega)*[IE(i, t+1)*OE(j, t+1)^DW + (1-IE(i, t+1))*OE(j, t+1)^LW]. Seven learning parameters (beta, alpha, kappa, gamma1, gamma2, lambda1, lambda2) plus omega fitted in a second step. Fitted omega M = 0.72 (SD = 0.32).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with softmax choice, extended with cross-dimension prediction bias and cross-dimension belief updating terms

**Class:** belief updating about a partner's mental state and about harm probability, with weighted integration into a trait evaluation

**MB / MF / Bayesian:** MF (model-free delta-rule value/belief updating). The cross-dimension terms add structure but no forward simulation of a state-transition model, so this is not model-based in the conventional sense.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - intention learning rate, bounded 0 to 1. gamma1 - outcome learning rate for the negative-outcome (blue) wheel set. gamma2 - outcome learning rate for the positive-outcome (orange) wheel set. beta - softmax temperature, 0 < beta < 1. [S] lambda1 - intention effect parameter, the degree to which belief about the agent's intention biases prediction of the outcome, 0 < lambda1 < 1. [S] lambda2 - outcome effect parameter, the degree to which observed outcome updates the belief about the agent's intention, 0 < lambda2 < 1. kappa - first impression parameter, the degree to which first-presented information biases later-presented information, 0 < kappa < 1. [S] omega - intention-outcome parameter, the relative weight of intention belief in the moral evaluation, 0 < omega < 1; fitted M = 0.72, SD = 0.32. No fitted mean values are reported for alpha, gamma1, gamma2, beta, lambda1, lambda2 or kappa anywhere in the main text or supplement.

**Social parameter(s):** omega, the intention-outcome parameter, which quantifies how much of a moral evaluation of another person rests on the inferred intention behind their action versus the harm the action produced (omega = 1 intention only, omega = 0 outcome only). Secondary social parameters are lambda1, the extent to which a belief about another's intention distorts prediction of the consequences of their action, and lambda2, the extent to which an observed consequence retroactively revises the belief about their intention.

**Social parameter, fitted value:** omega, lambda1, lambda2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (intention->outcome prediction bias; outcome->intention prediction bias; no kappa) | Rescorla-Wagner + softmax | 7 | average AIC weight = 0.21 |
| Model 2 (prediction bias; belief updating; no kappa) | Rescorla-Wagner + softmax | 7 | AIC weight = 0.16 |
| Model 3 (belief updating; prediction bias; no kappa) | Rescorla-Wagner + softmax | 7 | AIC weight = 0.06 |
| Model 4 (belief updating; belief updating; no kappa) | Rescorla-Wagner + softmax | 7 | AIC weight = 0.03 |
| Model 5 (prediction bias; prediction bias; kappa) | Rescorla-Wagner + softmax | 8 | AIC weight = 0.22 |
| Model 6 (prediction bias; belief updating; kappa) | Rescorla-Wagner + softmax | 8 | AIC weight = 0.24 (winning model) |
| Model 7 (belief updating; prediction bias; kappa) | Rescorla-Wagner + softmax | 8 | AIC weight = 0.04 |
| Model 8 (belief updating; belief updating; kappa) | Rescorla-Wagner + softmax | 8 | AIC weight = 0.04 |

**Comparison metric:** Akaike information criterion weights (AICw), computed per participant and averaged across participants; higher is better

**Fitting method:** individual-level-fit, stepwise: maximum likelihood for the learning parameters (negative log-likelihood minimized with fmincon in MATLAB 2020b, 100 restarts from varied initial values), then omega estimated separately by maximizing the Pearson correlation between the model's expected morality value and the participant's moral ratings (again 100 restarts), with R-squared computed from an optimal linear transformation between model predictions and ratings

**Fitted data:** choice behavior (trial-by-trial intention predictions and outcome predictions) for the learning parameters; self-report ratings (1-9 moral evaluations) for omega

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

- N/A (no neuroimaging
- the contrasts are the 2 x 2 intention x outcome ANOVA contrasts on prediction, rating and choice measures)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (laboratory, Psychtoolbox 3 on MATLAB 2020b)

**Population:** Healthy adults; university students (18-23 years (M = 20.33, SD = 1.94))

**Sample size:** N=30 (16 female), aged 18-23, mean age 20.33 (SD = 1.94), university students; remunerated 20 yuan. Exclusion criteria: under 18, history of psychiatric or neurological disorder, participation in an earlier experiment in the series, psychology major.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- In experiment 2, when controlling for sampling bias, outcome learning became discontinuous. In this context, outcome feedback biased intention prediction rather than belief updating. This suggests that the outcome effect may be a context-adaptive strategy. When feedback is intermittent, outcomes appear to bias transient predictions without permanently modifying intention beliefs. However, the boundary of this shift remains unresolved in our study and further research will be needed to clarify this
- while effective for capturing general learning patterns, reinforcement learning models may oversimplify the process of intention and outcome learning. Further research is needed to evaluate more complex models to account for these learning processes better
- our findings demonstrated that presentation order may asymmetrically influence outcome learning and partner choice (vs. intention learning and moral evaluations). Future research should explore this asymmetry
- the interpretation of experiment 1 results was limited by some potential confounds in outcome learning: the outcomes of four agents were 74%, 42%, 58%, and 26%, which resulted in three levels, which were not clear-cut into two levels
- outcome learning of four agents was conditional, potentially introducing sampling errors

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

- wc_rule3 - MEDIUM: simulations are reported, but only after fitting (to reproduce the model-free ANOVA effects and to support parameter recovery); no pre-fitting simulation of the design's ability to dissociate the eight models is described. model_params - LOW for everything except omega: no fitted values are reported for alpha, gamma1, gamma2, beta, lambda1, lambda2 or kappa, and the Greek symbols and equations were recovered by parsing the OMML objects in the .docx supplement because the .txt conversion dropped them. model_mb_mf - MEDIUM: the authors never label the model MB or MF; MF is the extractor's classification of a delta-rule architecture without state transitions. all_models_tested n_params - MEDIUM: the counts come from the free-parameter lists in supplement Table S1, which include omega even though omega is estimated in a separate stage. winning_model AIC weight - HIGH as printed (0.24), but the margin over the runner-up is 0.02. eligibility_flag - HIGH on the facts.

---

Study ID `2e660c439c2520746_s1` · [Open this study on the review website](../index.html#paper/huang2026a)
