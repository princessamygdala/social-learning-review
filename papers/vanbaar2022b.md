# van Baar et al. (2022), Study 2 of 3

**Latent motives guide structure learning during adaptive social choice [Study 2]**

van Baar, J. M., Nassar, M. R., Deng, W., & FeldmanHall, O. (2022). Latent motives guide structure learning during adaptive social choice. Nature Human Behaviour, 6(3), 404-414. https://doi.org/10.1038/s41562-021-01207-4

2022 · peer-reviewed journal · [DOI: 10.1038/s41562-021-01207-4](https://doi.org/10.1038/s41562-021-01207-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: [Study 1](vanbaar2022a.md) · Study 2 · [Study 3](vanbaar2022c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), eye tracking, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning a Player's latent motives (social structure learning) progressively focuses visual attention on the payoff information diagnostic of those motives (T for a Greedy Player, S for a Risk-Averse Player), as measured with concurrent eye-tracking.

**Study focus (LLM generated):** Social structure learning with concurrent eye-tracking: whether learning another's latent motives reallocates visual attention toward the payoff information diagnostic of the inferred motive (T for a Greedy Player, S for a Risk-Averse Player), and whether the motive-based reinforcement learning model fitted to choices can predict gaze out of sample.

**Task description:** The same Social Prediction Game as study 1, run in the laboratory with concurrent eye-tracking: participants observed Players play 16 single-shot 2x2 economic games each and predicted cooperate versus defect with a confidence rating on every trial. Each participant completed eight blocks, two per Player strategy (Greedy, Risk-Averse, Inverse Greedy, Inverse Risk-Averse) in pseudorandom order with each Player labeled by a unique set of initials, giving 128 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (the observed Player): their cooperate/defect actions relative to the current S and T payoffs, plus own correct/incorrect prediction feedback. |
| Target (learns about) | Other (the observed Player): their latent motive(s), and hence their next choice; the inferred motive in turn determines which payoff cell the participant attends to. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | subject-specific subset of motive prior weights (w_Cooperativeness, w_Greed, w_RiskAversion, w_ExpectedValue), α (learning rate), β (inverse temperature) |
| Y, fit to | choice behavior (cooperate/defect predictions) weighted by self-report confidence ratings. Eye-tracking gaze data were NOT fitted; they served as an out-of-sample test of the model. |

## Computational level

**Players:** Single agent (participant, observer/predictor), multi-target (8 blocks covering 4 Player strategies, each Player facing a different anonymous Opponent per trial). No interaction with the Players.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Preference learning; Intention and goal inference; Structure learning and generalization

**Agent goal:**

- Prediction: Predicting on each of 128 trials whether the observed Player will cooperate or defect in the current game, with confidence ratings and trial-wise feedback.
- Inference: Inferring the Player's latent motive(s) from their choices relative to the S and T payoffs; the fitted motive weights are used to predict which payoff cell (S versus T) the participant attends to.
- Rule acquisition: Acquiring the motive-based structure that maps game incentives onto the Player's choices, which the model and gaze data show narrows attention to motive-relevant payoff information over trials.

**Partner type:** artificial (Same deterministically programmed Players as Study 1, two blocks per strategy, each labeled with unique initials; no indication participants were told the Players were real.)

**Setting:** lab

**Stimuli:** Identical 2x2 numeric payoff matrices to study 1 (S from {0,3,7,10}, T from {5,8,12,15}; 10,10 for mutual cooperation and 5,5 for mutual defection), Player initials, color-word choice labels, an 11-point confidence scale, and correct/incorrect feedback. Payoff matrices are visually identical across Player types, so gaze differences cannot be driven by the display.

### Main results and effect sizes

- Prediction accuracy exceeded chance, replicating study 1: 62.7% +/- 9.25% (one-sample t-test reported as t(49) = 47.5, d = 1.37)
- Accuracy was higher for human than artificial strategies (paired t(49) = 16.9, d = 2.42)
- The motive-based structure model beat the no-structure model (delta BIC = -90.7 +/- 38.9, W = 0, d = -2.33) and the game-type-based structure model (delta BIC = -15.6 +/- 13.9, W = 13, d = -1.12)
- A subset of the four motives fitted better than the full four-motive model for 49 of 50 participants (delta BIC = -11.7 +/- 9.69, W = 0, d = -1.21)
- Motive prevalence in study 2: Greed 82%, Risk Aversion 58%, Expected Value 56%, Cooperativeness 26%
- Participants looked proportionally more at T than at S during Greedy blocks compared with Risk-Averse blocks (paired t(49) = 5.11, d = 0.73), even though the matrices were visually identical, so the difference must reflect learning within the block
- This attentional split developed over trials: a mixed-effects regression with random subject intercepts showed a Player strategy x mini-block interaction on relative gaze (F(1,347) = 16.9), with the largest shift in the first four to eight trials
- Individual differences: participants whose winning model included the Risk Aversion motive looked more at S relative to T than those whose model did not (two-sample test reported as t(49) = 2.04, d = 0.58)
- Gaze related to performance in the Risk-Averse block (correlation between relative gaze to S versus T and accuracy, r(48) = 0.37); the Greedy block was at ceiling (on average 14 of 16 trials correct)
- Out-of-sample model validation: a trial-wise value-of-information index derived from the model (KL divergence between the conditional distribution P(cooperate|S, T) and the marginals over S or T, VOI_T-S = D_KL(T) - D_KL(S)) predicted observed trial-by-trial relative gaze, with correlation coefficients significantly positive across the 50 participants (Wilcoxon signed-rank W = 186). The model was fitted only to predictions and confidence ratings, never to gaze, and neither Model 2 nor Model 3 can produce this effect because they assign equal information value to S and T on every trial

**Effect sizes:**

- d = 1.37 (accuracy vs chance, reported alongside t(49) = 47.5); d = 2.42 (human vs artificial strategies); delta BIC = -90.7 +/- 38.9, d = -2.33 (motives vs no structure); delta BIC = -15.6 +/- 13.9, d = -1.12 (motives vs game types); delta BIC = -11.7 +/- 9.69, d = -1.21 (best subset vs all motives); d = 0.73 (relative gaze to T vs S, Greedy vs Risk-Averse block); d = 0.58 (gaze to S, participants considering Risk Aversion vs not); r(48) = 0.37 (relative gaze to S and accuracy in the Risk-Averse block); F(1,347) = 16.9 for the strategy x mini-block interaction and W = 186 for the model-predicted gaze correlation are test statistics only, with no accompanying standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the observed Player) [social] |
| Source content | action/policy (the Player's cooperate vs defect choice, interpreted relative to the current game's incentives). Secondary non-social source content: stimulus (the S and T payoff values defining the current game) and outcome (own trial-wise correct/incorrect prediction feedback plus a \$0.01 bonus per hit), which is what actually drives the prediction-error weight update. [social] |
| Target type | other (the observed Player) [social] |
| Target content | state (mental state; the Player's latent stable motives - cooperativeness, greed, risk aversion, expected-value maximization), and thereby action/policy (the Player's forthcoming choice) [social] |

## Algorithmic level

**Winning model:** Per-subject reduced motive-based structure model, identical in form to study 1: feature-based RL over a subject-specific subset of Cooperativeness, Greed, Risk Aversion and Expected Value. V_cooperate = sum_i w_i*f_i(S, T); P_cooperate = exp(beta*V)/(1+exp(beta*V)); PE = Choice - P_cooperate; w_i, t+1 = w_i, t + alpha*PE*f_i(S, T). It beat the full four-motive model for 49 of 50 participants. Fitted parameter values are not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Feature-based reinforcement learning: delta-rule (Rescorla-Wagner style) updating of weights on latent features, with a logistic/softmax choice rule. V_cooperate = sum_i w_i * f_i(S, T); P_cooperate = exp(beta*V)/(1+exp(beta*V)); PE = Choice - P_cooperate; w_i, t+1 = w_i, t + alpha * PE * f_i(S, T), where f_i(S, T) is +1 if feature i predicts cooperate and -1 if it predicts defect.

**Class:** Structure learning / latent-cause credit assignment supporting selective generalization: prediction-error-driven credit assignment to unobservable motive features that lets what is learned in one game transfer (or deliberately not transfer) to structurally different games; social trait / mental-state inference in the service of behavioral prediction. In study 2 the same model additionally generates an attentional prediction via the KL-divergence value-of-information between the conditional and marginal choice distributions.

**MB / MF / Bayesian:** MF - delta-rule updating with a scalar prediction error and no transition model or forward simulation, though the features encode latent motives, which is structured content about the other agent.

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

**Social parameter(s):** The four motive feature weights (w_Cooperativeness, w_Greed, w_RiskAversion, w_ExpectedValue) are the social parameters: each is the current evidential weight the participant places on one candidate latent motive as the driver of the observed Player's behavior, and each is updated by the social prediction error. The per-subject set of motives retained in the winning reduced model is itself treated as a social individual-difference measure (which motives a person is willing to attribute to others). Fitted values are not reported. In study 2 the retained motive set is validated against gaze: participants whose fitted model retained Risk Aversion looked more at the sucker's payoff S.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: motive-based structure (four canonical motives: Cooperativeness, Greed, Risk Aversion, Expected Value) | feature-based reinforcement learning (delta-rule over latent features + logistic choice rule) | 6 | BIC (and SSE) |
| Model 2: no structure (one feature per unique (S, T) game + intercept) | feature-based reinforcement learning | 19 | BIC (and SSE) |
| Model 3: game-type-based structure (one feature per game type quadrant + intercept) | feature-based reinforcement learning | 7 | BIC (and SSE) |
| Reduced motive models: every subset of the four canonical motives, compared within subject (winning model) | feature-based reinforcement learning | 3-5 (1-3 motive weights + alpha + beta; up to 6 for the full four-motive set) | BIC (and SSE without complexity penalty) |

**Comparison metric:** BIC (as in study 1, computed as -2LL + (k+2)*log(n) with n = 128 trials in study 2), compared with two-tailed Wilcoxon signed-rank tests; SSE reported as the unpenalized criterion. The binomial likelihood re-fit in Supplementary Results 4 was performed for study 1 only, not study 2.

**Fitting method:** individual-level fit; least-squares minimization of SSE between P_cooperate and the confidence-weighted prediction using Matlab fmincon, with feature weights reset to fitted prior values at the start of each block. The paper states the computational model used in study 2 was identical to study 1.

**Fitted data:** choice behavior (cooperate/defect predictions) weighted by self-report confidence ratings. Eye-tracking gaze data were NOT fitted; they served as an out-of-sample test of the model.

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

- N/A (no neuroimaging
- the imaging-adjacent measure here is eye-tracking gaze proportion to S versus T regions of interest)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural + eye-tracking (laboratory; SensoMotoric Instruments iView X RED, Psychophysics Toolbox for Matlab) with computational modeling

**Population:** healthy undergraduate students (university SONA participant pool), laboratory (mean 22.2 +/- 7.3 years; exact range not reported)

**Sample size:** N = 50 undergraduates (12 male, 38 female; mean age 22.2 +/- 7.3 years), tested in the laboratory. Sample size was set by finding the smallest subsets of study 1 data in which all important effects could still be reliably observed. No data were excluded. Exact age range is not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "we cannot rule out the possibility that increasingly appropriate attention is an epiphenomenon of making correct choices, and other measurements during the decision process (for example, mouse-tracking) would be needed to tease this apart"
- "ceiling effect in Greedy block with on average 14 of 16 trials correct"
- "we did not exhaustively explore the space of all possible models, and thus it is certainly possible that other algorithms (if equipped with appropriate motive representations) could do so as well"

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

- wc_rule6: MEDIUM, scored Partial. A full confusion and inversion matrix exists (Supplementary Results 2), but it was generated from the trial orders and fitted parameters of study 1 participants, not from study 2's eight-block design. The models are identical and the task is the same, so the recovery result plausibly transfers, but it was not demonstrated on this design.
- main_result: LOW confidence in the printed t(49) = 47.5 paired with d = 1.37, which are mutually inconsistent for n = 50. Reproduced as printed rather than corrected.
- main_result, gaze individual-difference test: LOW confidence in the printed df. A two-sample t-test on 50 participants should have df = 48, but the paper reports t(49) = 2.04.
- model_params: HIGH for the list, but no fitted values exist to report.
- model_mb_mf: MEDIUM, my classification rather than the authors'.
- all_models_tested: MEDIUM. The 5,000 pseudo-motive comparison was run on study 1 data only and is therefore excluded from this row's list.

---

Study ID `d7924927d1a13ebe0_s2` · [Open this study on the review website](../index.html#paper/vanbaar2022b)
