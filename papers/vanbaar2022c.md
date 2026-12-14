# van Baar et al. (2022), Study 3 of 3

**Latent motives guide structure learning during adaptive social choice [Study 3]**

van Baar, J. M., Nassar, M. R., Deng, W., & FeldmanHall, O. (2022). Latent motives guide structure learning during adaptive social choice. Nature Human Behaviour, 6(3), 404-414. https://doi.org/10.1038/s41562-021-01207-4

2022 · peer-reviewed journal · [DOI: 10.1038/s41562-021-01207-4](https://doi.org/10.1038/s41562-021-01207-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: [Study 1](vanbaar2022a.md) · [Study 2](vanbaar2022b.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether motive-based social structure learning and the feature-based RL model generalize to Player types beyond Greedy, i.e. whether participants can accurately predict Co-operative, Risk-Averse and Envious Players drawn from human choice data and whether the model captures this performance.

**Study focus (LLM generated):** Generalizability of motive-based social structure learning across a different set of Player types: whether accurate motive inference and the motive-based model extend beyond the Greedy Player to Cooperative, Risk-Averse and Envious Players, all four of which are strategies observed in real human choice data.

**Task description:** The same Social Prediction Game as study 1, run online, except that all four observed Players now followed strategies found in real human choice data: Cooperative (always cooperates), Greedy, Risk-Averse, and Envious (cooperates only when its own payoff is at least the Opponent's, i.e. only at (S, T) pairs (7,5), (10,5) and (10,8)). Participants predicted each Player's cooperate/defect choice on each of 16 single-shot games and rated their confidence, with correct/incorrect feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (the observed Player): their cooperate/defect actions relative to the current S and T payoffs, plus own correct/incorrect prediction feedback. |
| Target (learns about) | Other (the observed Player): which of four human motives (cooperativeness, greed, risk aversion, envy) drives their behavior, and hence their next choice. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | subject-specific subset of motive prior weights (w_Cooperativeness, w_Greed, w_RiskAversion, w_ExpectedValue), α (learning rate), β (inverse temperature) |
| Y, fit to | choice behavior (cooperate/defect predictions) weighted by self-report confidence ratings. |

## Computational level

**Players:** Single agent (participant, observer/predictor), multi-target (4 Players, one per block, each facing a different anonymous Opponent per trial). No interaction with the Players.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Preference learning; Intention and goal inference; Structure learning and generalization

**Agent goal:**

- Prediction: Predicting on each trial whether the observed Player will cooperate or defect in the current game, with confidence ratings and correct/incorrect feedback.
- Inference: Inferring which of four human motives (cooperativeness, greed, risk aversion, envy) drives the Player's choices across games.
- Rule acquisition: Acquiring the latent structure linking S and T payoffs to the Player's choices so that predictions generalize across game types, including for the Envious strategy whose choices are not consistent within game type.

**Partner type:** artificial (Four deterministically programmed Players (Cooperative, Greedy, Risk-Averse, Envious) labeled with initials; no indication participants were told they were real people.)

**Setting:** online

**Stimuli:** Same 2x2 numeric payoff matrices spanning the 4x4 (S, T) game space, Player initials, color-word choice labels, 11-point confidence scale, trial-wise feedback.

### Main results and effect sizes

- Overall prediction accuracy was well above chance: 73.7% +/- 8.8% (one-sample t-test t(147) = 32.8, d = 2.70)
- Accuracy was above chance for every Player type individually: Cooperative 88.7% +/- 13.2% (t(147) = 35.8, d = 2.95); Greedy 85.0% +/- 16.1% (t(147) = 26.4, d = 2.18); Envious 67.2% +/- 13.3% (t(147) = 15.8, d = 1.30); Risk-Averse 54.1% +/- 18.2% (t(147) = 2.73, d = 0.22), so the Risk-Averse Player remained by far the hardest to predict
- The motive-based structure model again beat the no-structure model (delta BIC = -15.4 +/- 40.7, W = 3027, d = -0.38)
- In contrast to studies 1 and 2, the game-type-based structure model modestly but significantly OUTPERFORMED the full four-motive structure model in study 3 (delta BIC = -8.65 +/- 20.7, W = 2775, d = -0.42)
- Participants were nonetheless best described by a model containing only a subset of motives, which beat both the game-type-based model (delta BIC = -13.7 +/- 18.9, W = 1532, d = -0.72) and the full four-motive model (delta BIC = -22.3 +/- 18.5, W = 0, d = -1.20)
- Posterior predictive checks (Figure S3D) confirmed that each participant's fitted best-motive-subset model reproduced their pattern of predictions across the game space

**Effect sizes:**

- d = 2.70 (overall accuracy vs chance); d = 2.95 (Cooperative), d = 2.18 (Greedy), d = 1.30 (Envious), d = 0.22 (Risk-Averse) for per-Player accuracy vs chance; delta BIC = -15.4 +/- 40.7, d = -0.38 (motives vs no structure); delta BIC = -8.65 +/- 20.7, d = -0.42 (game types vs motives, favoring game types); delta BIC = -13.7 +/- 18.9, d = -0.72 (best motive subset vs game types); delta BIC = -22.3 +/- 18.5, d = -1.20 (best motive subset vs all four motives).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the observed Player) [social] |
| Source content | action/policy (the Player's cooperate vs defect choice, interpreted relative to the current game's incentives). Secondary non-social source content: stimulus (the S and T payoff values defining the current game) and outcome (own trial-wise correct/incorrect prediction feedback plus a \$0.01 bonus per hit), which is what actually drives the prediction-error weight update. [social] |
| Target type | other (the observed Player) [social] |
| Target content | state (mental state; the Player's latent stable motives - cooperativeness, greed, risk aversion, expected-value maximization), and thereby action/policy (the Player's forthcoming choice) [social] |

## Algorithmic level

**Winning model:** Per-subject reduced motive-based structure model, same form as studies 1-2: feature-based RL over a subject-specific subset of the four canonical motive features (Cooperativeness, Greed, Risk Aversion, Expected Value). It beat both the full four-motive model and the game-type-based structure model. Note that in this study the FULL four-motive model lost to the game-type-based model, so the motive account survives study 3 only in its reduced, per-subject form. Fitted parameter values are not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Feature-based reinforcement learning: delta-rule (Rescorla-Wagner style) updating of weights on latent features, with a logistic/softmax choice rule. V_cooperate = sum_i w_i * f_i(S, T); P_cooperate = exp(beta*V)/(1+exp(beta*V)); PE = Choice - P_cooperate; w_i, t+1 = w_i, t + alpha * PE * f_i(S, T), where f_i(S, T) is +1 if feature i predicts cooperate and -1 if it predicts defect.

**Class:** Structure learning / latent-cause credit assignment supporting selective generalization: prediction-error-driven credit assignment to unobservable motive features that lets what is learned in one game transfer (or deliberately not transfer) to structurally different games; social trait / mental-state inference in the service of behavioral prediction.

**MB / MF / Bayesian:** MF - delta-rule updating with a scalar prediction error and no transition model, over latent motive features that themselves constitute structured content about the other agent.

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

**Comparison metric:** BIC (-2LL + (k+2)*log(n), Gaussian-error log-likelihood on residuals between P_cooperate and the confidence-weighted prediction), compared with two-tailed Wilcoxon signed-rank tests. Trial count per participant is not stated for study 3; the Methods give n = 64 for study 1 and n = 128 for study 2 only, and study 3 uses the study 1 structure of four blocks of 16 trials.

**Fitting method:** individual-level fit; least-squares minimization of SSE via Matlab fmincon, as in study 1.

**Fitted data:** choice behavior (cooperate/defect predictions) weighted by self-report confidence ratings.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Partial |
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

**Method:** behavioural (online, Amazon Mechanical Turk) with computational modeling

**Population:** healthy adults, general population, online (Amazon Mechanical Turk, United States) (mean 36.9 +/- 9.7 years; exact range not reported)

**Sample size:** N = 153 consented and participated on Amazon Mechanical Turk; 148 analyzed after 5 participants did not complete the debriefing survey (90 male, 58 female; mean age 36.9 +/- 9.7 years). Exact age range not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors report no limitations specific to study 3. The paper's general limitations apply: "we did not exhaustively explore the space of all possible models, and thus it is certainly possible that other algorithms (if equipped with appropriate motive representations) could do so as well". The authors do not flag the game-type model outperforming the full motive model as a limitation, instead noting only that "participants were again best described by a model that only included a subset of motives as features".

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

- wc_rule6: MEDIUM, scored Partial. The confusion matrix in Supplementary Results 2 was generated from study 1 trial orders and fitted parameters. Study 3 uses a different set of Player strategies, including the Envious strategy, which the Methods note is the one strategy not fully consistent within a game type, so the study 1 recovery result is the least transferable here of the three modeled studies.
- wc_rule9: MEDIUM. Latent-variable analysis in study 3 is limited to posterior predictive checks and the subset comparison; there is no analysis relating study 3 parameters to other measures as there was in study 1 (self-anchoring) and study 2 (gaze).
- model_comparison_metric, trial count: MEDIUM. n = 64 for study 3 is inferred from the statement that participants played the same game as study 1; the Methods state n explicitly only for studies 1 and 2.
- model_params: HIGH for the list, but no fitted values exist.
- model_mb_mf: MEDIUM, my classification rather than the authors'.
- winning_model: HIGH that the best-motive-subset model won on BIC; MEDIUM in characterizing this as support for the motive account given that the full motive model lost to the game-type model in this study.

---

Study ID `d7924927d1a13ebe0_s3` · [Open this study on the review website](../index.html#paper/vanbaar2022c)
