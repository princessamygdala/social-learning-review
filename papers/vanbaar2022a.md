# van Baar et al. (2022), Study 1 of 3

**Latent motives guide structure learning during adaptive social choice [Study 1]**

van Baar, J. M., Nassar, M. R., Deng, W., & FeldmanHall, O. (2022). Latent motives guide structure learning during adaptive social choice. Nature Human Behaviour, 6(3), 404-414. https://doi.org/10.1038/s41562-021-01207-4

2022 · peer-reviewed journal · [DOI: 10.1038/s41562-021-01207-4](https://doi.org/10.1038/s41562-021-01207-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: Study 1 · [Study 2](vanbaar2022b.md) · [Study 3](vanbaar2022c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How people learn to predict another person's choices across different economic games, specifically whether a feature-based reinforcement learning mechanism that learns the Player's latent motives (e.g., greed, risk aversion) accounts for social prediction better than models based on observable choices or context cues.

**Study focus (LLM generated):** Social structure learning: inferring another person's latent, stable motives (greed, risk aversion, cooperativeness, expected-value maximization) from their choices across economic games with different incentive structures, and using those motives to predict their future decisions. Study 1 establishes that participants selectively generalize across games and that a feature-based reinforcement learning model over latent motives accounts for their predictions.

**Task description:** Social Prediction Game: participants observed four different Players (each identified only by initials) each play 16 single-shot 2x2 economic games against a different anonymous Opponent, and on every trial predicted whether the Player would cooperate or defect and rated their confidence from 0-100%. The 16 games tile a 4x4 (S, T) payoff space spanning Harmony Game, Snowdrift Game, Stag Hunt and Prisoner's Dilemma; each Player followed one of four deterministic strategies (Greedy, Risk-Averse, and the complexity-matched artificial Inverse Greedy and Inverse Risk-Averse), and participants received correct/incorrect feedback and \$0.01 per correct prediction.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (the observed Player): their cooperate/defect actions interpreted against the current game's S and T payoffs, plus own trial-wise correct/incorrect prediction feedback. |
| Target (learns about) | Other (the observed Player): which latent motive(s) - cooperativeness, greed, risk aversion, expected-value maximization - generate their behavior, and hence what they will choose next. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | subject-specific subset of motive prior weights (w_Cooperativeness, w_Greed, w_RiskAversion, w_ExpectedValue; modal subset = Cooperativeness + Greed), α (learning rate), β (inverse temperature) |
| Y, fit to | choice behavior (binary cooperate/defect predictions) combined with self-report confidence ratings into a single confidence-weighted prediction, x = (1 + confidence)/2 for cooperate predictions and (1 - confidence)/2 for defect predictions; supplement additionally fits choices alone. |

## Computational level

**Players:** Single agent (participant, purely as an observer/predictor), multi-target (4 Players, one per block; each Player faces a different anonymous Opponent on every trial). The participant does not interact with the Player or the Opponents.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Preference learning; Intention and goal inference; Structure learning and generalization

**Agent goal:**

- Prediction: Predicting on each trial whether the observed Player will cooperate or defect in the current (S, T) game, with a confidence rating, followed by correct/incorrect feedback.
- Inference: Inferring which latent motive(s) (Cooperativeness, Greed, Risk Aversion, Expected Value) drive the Player's choices, modeled as feature weights over motives updated by prediction error; self-reported strategy inference at the end of each block.
- Rule acquisition: Acquiring the latent structure that links game incentives (S and T payoffs) to the Player's choices so that learning generalizes selectively across game types (motive-based structure versus game-type-based or no structure).

**Partner type:** artificial (The four observed Players were deterministically programmed strategies (Greedy, Risk-Averse, Inverse Greedy, Inverse Risk-Averse) labeled with initials and playing anonymous Opponents; the paper does not report telling participants the Players were real people.)

**Setting:** online

**Stimuli:** 2x2 numeric payoff matrices (mutual cooperation fixed at 10,10 and mutual defection at 5,5; S drawn from {0,3,7,10} and T from {5,8,12,15}), Player initials, cooperate/defect options labeled by arbitrary color words that were remapped every block, an 11-point confidence scale, and trial-wise correct/incorrect feedback with monetary points.

### Main results and effect sizes

- Overall prediction accuracy exceeded chance: 59.1% +/- 9.1% versus 50% (one-sample t-test, t(149) = 12.2, d = 1.00)
- Accuracy was far higher for the two human-derived strategies (Greedy, Risk-Averse; 71.6% +/- 10.5%) than for the complexity-matched artificial strategies (Inverse Greedy, Inverse Risk-Averse; 46.5% +/- 12.4%) (paired t(149) = 22.0, d = 1.80), ruling out naive statistical learning of an S-to-choice or T-to-choice mapping
- The motive-based structure model beat the no-structure model that treats each game as unique (delta BIC = -55.41 +/- 25.2, Wilcoxon W = 7, d = -2.20)
- The motive-based structure model also beat the game-type-based structure model (delta BIC = -5.95 +/- 10.23, W = 1641, d = -0.58); it won for 113 of 149 modeled participants (Supplementary Results 3)
- Every participant was better fit by a personalized model containing only a SUBSET of the four motives than by the full four-motive model (delta BIC = -14.9 +/- 10.5, W = 0, d = -1.42; and on unpenalized error, delta SSE = -0.33 +/- 0.63, W = 2291, d = -0.53). The most common subset (Cooperativeness + Greed) fitted the group worse than the full model, though not significantly (delta SSE = 0.42 +/- 1.57, W = 4613, d = 0.27)
- Motive subset sizes: 30% of participants considered one motive, 50% two, 20% three; prevalence of individual motives was Greed 87%, Cooperativeness 51%, Expected Value 31%, Risk Aversion 21%
- Accuracy was much higher for the Greedy Player (87.0% +/- 12.9%) than the Risk-Averse Player (56.3% +/- 19.4%) (paired t(149) = 14.7, d = 3.17)
- Self-anchoring: participants who reported a cooperative own-strategy were more likely to attribute Cooperativeness to Players (one-tailed binomial test), and the same held for risk-averse participants and the Risk Aversion motive. Predicting a Player who shared one's own strategy gave 87.0% accuracy; predicting Players with a different strategy still gave 69.4% (t(262) = 14.0, d = 0.86)
- Speed-accuracy trade-off (Supplementary Results 5): accuracy rose with the number of motives considered (F(2,147) = 10.5; three versus two motives 64.8% +/- 9.91% vs 59.0% +/- 8.78%, t(119) = 2.24, d = 0.42; two versus one 59.0% +/- 8.78% vs 55.5% +/- 6.96%, t(104) = 2.93, d = 0.63), while response times were longer on trials 1-8 than 9-16 (W = 1245, d = 0.67) and longer for participants whose motives required sampling both S and T (F(2,147) = 4.64; early-late difference t(147) = 2.10, d = 0.35)
- Model specificity: the four hand-picked canonical motives fitted better (mean SSE = 4.10) than all 5,000 randomly generated pseudo-motive sets, and the best pseudo-motive set recovered the canonical motives with 87.5-100% fidelity per motive (SSE = 4.23 versus 4.11)

**Effect sizes:**

- d = 1.00 (accuracy vs chance); d = 1.80 (human vs artificial strategies); d = 3.17 (Greedy vs Risk-Averse Player accuracy); d = 0.86 (accuracy for non-matching strategies vs chance); delta BIC = -55.41 +/- 25.2, d = -2.20 (motives vs no structure); delta BIC = -5.95 +/- 10.23, d = -0.58 (motives vs game types); delta BIC = -14.9 +/- 10.5, d = -1.42 and delta SSE = -0.33 +/- 0.63, d = -0.53 (best motive subset vs all four motives); delta SSE = 0.42 +/- 1.57, d = 0.27 (Cooperativeness+Greed vs all motives, group level); d = 0.42 and d = 0.63 (accuracy by number of motives); d = 0.67 (RT early vs late trials); d = 0.35 (early-late RT difference by information demand). Model comparisons are Wilcoxon signed-rank tests; W values given above. No p-values reported here per contract.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the observed Player) [social] |
| Source content | action/policy (the Player's cooperate vs defect choice, interpreted relative to the current game's incentives). Secondary non-social source content: stimulus (the S and T payoff values defining the current game) and outcome (own trial-wise correct/incorrect prediction feedback plus a \$0.01 bonus per hit), which is what actually drives the prediction-error weight update. [social] |
| Target type | other (the observed Player) [social] |
| Target content | state (mental state; the Player's latent stable motives - cooperativeness, greed, risk aversion, expected-value maximization), and thereby action/policy (the Player's forthcoming choice) [social] |

## Algorithmic level

**Winning model:** Per-subject reduced motive-based structure model: feature-based RL over a subject-specific SUBSET of the four canonical motives (Cooperativeness, Greed, Risk Aversion, Expected Value). V_cooperate = sum_i w_i*f_i(S, T); P_cooperate = exp(beta*V_cooperate)/(1+exp(beta*V_cooperate)); PE = Choice - P_cooperate; w_i, t+1 = w_i, t + alpha*PE*f_i(S, T). Free parameters: one prior weight per retained motive plus alpha and beta (3-5 parameters for the 1-3 motive subsets that actually won). Fitted parameter values are not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Feature-based reinforcement learning: delta-rule (Rescorla-Wagner style) updating of weights on latent features, with a logistic/softmax choice rule. V_cooperate = sum_i w_i * f_i(S, T); P_cooperate = exp(beta*V)/(1+exp(beta*V)); PE = Choice - P_cooperate; w_i, t+1 = w_i, t + alpha * PE * f_i(S, T), where f_i(S, T) is +1 if feature i predicts cooperate and -1 if it predicts defect.

**Class:** Structure learning / latent-cause credit assignment supporting selective generalization: prediction-error-driven credit assignment to unobservable motive features that lets what is learned in one game transfer (or deliberately not transfer) to structurally different games; social trait / mental-state inference in the service of behavioral prediction.

**MB / MF / Bayesian:** MF - the update is a delta rule with a scalar prediction error and no forward simulation or transition model. Note that the features being weighted are latent motives, i.e. a structured representation of the other agent, so the model is model-free in its algorithm while carrying model-based content in its feature set; the authors call it feature-based reinforcement learning and contrast it with Bayesian and inverse-RL accounts.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Prior feature weights, one per included motive feature, reset to their fitted a priori values at the start of each block: w_Cooperativeness [S], w_Greed [S], w_RiskAversion [S], w_ExpectedValue [S]; alpha (learning rate, non-social); beta (softmax inverse temperature, non-social). Full motive model = 6 free parameters (4 weights + alpha + beta); no-structure model = 19 (16 game features + intercept + alpha + beta); game-type model = 7 (4 game types + intercept + alpha + beta); the winning per-subject reduced model has 3-5 free parameters depending on how many motives it retains. NO FITTED PARAMETER VALUES (no mean alpha, beta, or weight estimates) are reported anywhere in the main text or the supplement.

**Update rule (LLM generated):**

```text
V_co-operate = Σ_{i=1}^{k} w_i f_i(S, T) (Eq. 1); P_co-operate = e^{βV_co-operate} / (1 + e^{βV_co-operate}) (Eq. 2); PE = Choice − P_co-operate (Eq. 3); w_{i, t+1} = w_{i, t} + α × PE × f_i(S, T) (Eq. 4) (Methods, 'Computational modelling', p. 9)
```

**Social term (LLM generated):**

```text
PE = Choice − P_co-operate, where Choice is 1 if the Player co-operated and 0 if the Player defected (Eq. 3), and f_i(S, T) is motive i's prediction (1 co-operate, −1 defect) for the current game's sucker S and temptation T payoffs (Eq. 1, p. 9)
```

**Social parameter(s):** The four motive feature weights (w_Cooperativeness, w_Greed, w_RiskAversion, w_ExpectedValue) are the social parameters: each is the current evidential weight the participant places on one candidate latent motive as the driver of the observed Player's behavior, and each is updated by the social prediction error. The per-subject set of motives retained in the winning reduced model is itself treated as a social individual-difference measure (which motives a person is willing to attribute to others). Fitted values are not reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: motive-based structure (four canonical motives: Cooperativeness, Greed, Risk Aversion, Expected Value) | feature-based reinforcement learning (delta-rule over latent features + logistic choice rule) | 6 | BIC (and SSE) |
| Model 2: no structure (one feature per unique (S, T) game + intercept) | feature-based reinforcement learning | 19 | BIC (and SSE) |
| Model 3: game-type-based structure (one feature per game type quadrant + intercept) | feature-based reinforcement learning | 7 | BIC (and SSE) |
| Reduced motive models: every subset of the four canonical motives, compared within subject (winning model) | feature-based reinforcement learning | 3-5 (1-3 motive weights + alpha + beta; up to 6 for the full four-motive set) | BIC (and SSE without complexity penalty) |
| 5,000 pseudo-motive feature sets (canonical motives shuffled across the 16 (S, T) tiles, matched for spatial/organizing properties) | feature-based reinforcement learning | 6 | SSE |

**Comparison metric:** BIC, computed as BIC = -2LL + (k+2)*log(n) with LL from a Gaussian error model on the residuals between P_cooperate and the confidence-weighted prediction, k = number of feature weights and n = 64 trials; group comparisons by two-tailed Wilcoxon signed-rank tests. Sum of squared error (SSE) is also reported as an unpenalized criterion, and is the criterion used for the 5,000 pseudo-motive comparison. Supplementary Results 4 repeats the study 1 comparison with a binomial log-likelihood on choices only and reproduces the ordering.

**Fitting method:** individual-level fit; least-squares minimization of the sum of squared error between the model's P_cooperate and the participant's confidence-weighted prediction, using Matlab R2019b fmincon (Optimization Toolbox). Feature weights are reset to their fitted prior values at the start of each block. Supplementary Results 4 additionally reports an individual-level maximum-likelihood fit to choices only.

**Fitted data:** choice behavior (binary cooperate/defect predictions) combined with self-report confidence ratings into a single confidence-weighted prediction, x = (1 + confidence)/2 for cooperate predictions and (1 - confidence)/2 for defect predictions; supplement additionally fits choices alone.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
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

**Method:** behavioural (online, Amazon Mechanical Turk; Psiturk 2.3.0) with computational modeling

**Population:** healthy adults, general population, online (Amazon Mechanical Turk, United States) (mean 35.4 +/- 10.0 years; exact range not reported)

**Sample size:** N = 150 (95 male, 52 female, 3 no response; mean age 35.4 +/- 10.0 years), recruited on Amazon Mechanical Turk. Modeling analyses in Supplementary Results 3 are reported over 149 participants after excluding one outlier who always reported 100% confidence. No data were excluded from the behavioral analyses. Exact age range is not reported, only mean and SD.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "while posterior predictive checks from our modelling show that feature-based reinforcement learning provides a sufficient explanation of our data, we did not exhaustively explore the space of all possible models, and thus it is certainly possible that other algorithms (if equipped with appropriate motive representations) could do so as well"
- "our mental models of others effectively constrain what we pay attention to, causing blind spots" is offered as a finding rather than a limitation, and the authors otherwise confine explicit limitations to the modeling scope and (in the study 2 context) the causal status of attention. No limitation specific to study 1's online sample, scripted Players or absence of live interaction is stated by the authors.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: HIGH confidence in the parameter list and count, but NO fitted values exist in the paper or supplement; the field records that absence rather than a value.
- model_mb_mf: MEDIUM. The paper never labels the model model-free or model-based. 'MF' is my reading of the delta-rule update; the latent-motive feature set carries model-based content.
- wc_rule3: MEDIUM. The paper simulates its models (model recovery in Supplementary Results 2, posterior predictive checks, and 5,000 pseudo-motive simulations) but never states that simulation preceded fitting; the model recovery in fact used parameters fitted to study 1 participants.
- main_result / effect_size, self-anchoring line: LOW confidence in the reported t(262) = 14.0 as a study 1 statistic, because study 1 has N = 150. Reproduced as printed.
- learning_mode_description, source content: MEDIUM. The Player's action is the social information, but the quantity that actually enters the update equation is the participant's own prediction error against that action, so both the social action and the non-social feedback are listed.
- ecological_validity: MEDIUM, an inference from the methods rather than an authors' statement.

---

Study ID `d7924927d1a13ebe0_s1` · [Open this study on the review website](../index.html#paper/vanbaar2022a)
