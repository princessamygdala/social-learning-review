# Doll et al. (2009)

**Instructional control of reinforcement learning: A behavioral and neurocomputational investigation**

Doll, B. B., Jacobs, W. J., Sanfey, A. G., & Frank, M. J. (2009). Instructional control of reinforcement learning: A behavioral and neurocomputational investigation. Brain Research, 1299, 74-94. https://doi.org/10.1016/j.brainres.2009.07.007

2009 · peer-reviewed journal · [DOI: 10.1016/j.brainres.2009.07.007](https://doi.org/10.1016/j.brainres.2009.07.007)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do inaccurate verbal instructions control choice behaviour in a probabilistic reinforcement learning task despite contrary experience, and which neurocomputational mechanism (instruction representations in PFC/hippocampus training the striatum versus overriding it at decision output) accounts for this instruction-following?

**Study focus (LLM generated):** Instructional control / rule-governance of reinforcement learning: how an inaccurate verbal instruction delivered by the experimenter about one stimulus distorts trial-and-error value learning, and whether instructions bias what the striatal reinforcement system learns (confirmation bias) or override accurate learning at decision output.

**Task description:** Participants performed Frank's probabilistic selection task, choosing between Japanese Hiragana characters in three fixed pairs (AB 80/20, CD 70/30, EF 60/40) and receiving 'correct'/'incorrect' feedback, followed by a no-feedback transfer test with all novel pairings. Sixteen instructed participants were misleadingly told beforehand either that stimulus F would have the highest probability of being correct or that stimulus E would have the lowest, and sixteen uninstructed controls received only the standard instructions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World: probabilistic correct/incorrect feedback on chosen Hiragana stimuli; plus a single misleading verbal instruction from the experimenter naming one stimulus as best (or worst) |
| Target (learns about) | World: the reinforcement probabilities of the six Hiragana stimuli (nothing is learned about the instructor) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_G (gain learning rate), alpha_L (loss learning rate), alpha_I (instruction bias), ζ (softmax inverse gain) |
| Y, fit to | choice behavior (trial-by-trial binary stimulus choices in the training and test phases) |

## Computational level

**Players:** Single agent (participant); no interaction partner; a one-off misleading verbal instruction is delivered by the experimenter, who is not a learning target

**Agent constellation:** Individual

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Instruction and teaching; Social cue integration; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting which of two Hiragana symbols is more likely to yield 'correct' feedback on each training trial and on novel transfer pairs.
- Evaluation: Updating Q-values (or Bayesian beta posteriors) for each of six stimuli from probabilistic correct/incorrect feedback, with the instructed stimulus's value initialized and its updates amplified or diminished according to the instruction (IL model alpha_I).
- Action / policy: Choosing between the two presented symbols on each trial (softmax over Q-values, or Q plus instruction-driven C-values in the override model) during training and no-feedback test.

**Partner type:** human (No interaction partner. The only social counterpart is the human experimenter, who read the (misleading) instruction that stimulus F would be best or stimulus E worst before the task; feedback thereafter came from the task program.)

**Setting:** lab

**Stimuli:** Six Japanese Hiragana characters presented in pairs (chosen to minimize verbal encoding); written/verbal instruction naming one character; text feedback 'correct'/'incorrect'

### Main results and effect sizes

- Instructed participants chose the objectively better stimulus E in the last block of EF training only 36.5% of the time (sd 22.4) versus 53% (sd 19) for uninstructed participants (mixed-model ANOVA effect of instructions F(1,30) = 8.84; effect of stimulus type F(2,30) = 38.91; no interaction F(2,30) = 2.81)
- Planned comparison: instructed participants selected the incorrect instructed stimulus F more often than uninstructed participants (instructed accuracy 34.1%, sd 17.6; uninstructed 51%, sd 16.9; t(30) = 2.78)
- Instructed participants did learn from experience but slowly: EF accuracy rose from 14.4% (sd 15.5) in the first 10 trials to 36.9% (sd 26.3) in the last 10 (t(15) = -2.94), still below uninstructed controls' final-10 accuracy of 52.5% (sd 24.6; t(30) = -1.73, one-tailed)
- Test (transfer) phase: main effect of instruction type F(2,29) = 4.58; no main effect of test measure F(1,29) = 0.8; significant instruction x test-measure interaction F(2,29) = 11.45, driven by failure to avoid F when F was suboptimal F(2,29) = 10.9; choosing E when optimal only approached significance F(2,29) = 3.2
- Model comparison (AIC / pseudo-R2 on test-phase choices): instructed-learning bias model IL best (AIC 58.56, pseudo-R2 = 0.392) and IL-D (AIC 58.82, pseudo-R2 = 0.389), both better than the override C-learning model QC (AIC 61.52, pseudo-R2 = 0.381), the standard gain/loss Q-model LG (AIC 64.59, pseudo-R2 = 0.296) and the amplification-only IL-A (AIC 64.33, pseudo-R2 = 0.323)
- Within the Bayesian family the instructed-learning model B_IL (AIC_Tst 65.29, pseudo-R2 = 0.311) and B_IL_LG (63.30, 0.359) beat the strong-prior model B_SP (69.96, 0.230), the override model B_OR (73.46, 0.189) and the basic Bayesian model B (71.36, 0.190), so a strong prior alone could not reproduce instruction-following
- Fitted Bayesian strong-prior hyperparameters were extreme, indicating strong prior belief in the instruction: choose-F participants mean alpha = 286.5 (sd 441.5); avoid-E participants mean beta = 522.9 (sd 462.2)
- Neural network simulations: both the PFC-BG (bias) and PFC-MC (override) circuits reproduced instruction-driven suboptimal choice, but predicted opposite striatal Go/NoGo receptive fields for the instructed stimulus at test
- No reaction time differences between groups in either phase

**Effect sizes:**

- No standardized effect sizes (d, r, eta-squared, standardized beta) are reported anywhere in the paper; behavioral results are given as group means with standard deviations plus t and F statistics. Model-level fit indices are reported: pseudo-R2 (test phase) IL = 0.392, IL-D = 0.389, QC = 0.381, B_IL_LG = 0.359, IL-A = 0.323, B_IL = 0.311, LG = 0.296, LG_Con = 0.288, B_SP = 0.230, B_Con = 0.193, B = 0.190, B_OR = 0.189; training-phase pseudo-R2 range 0.098-0.235; AIC and log-likelihood values given in Table 1.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (probabilistic task feedback) AND other (experimenter, who delivers a one-off misleading verbal instruction) - marked **joint** [joint; non-social + weakly social] |
| Source content | outcome (correct/incorrect feedback on the chosen stimulus) AND stimulus/rule statement (a verbal proposition asserting which Hiragana character has the highest/lowest probability of being correct) - marked **joint** [joint; non-social + weakly social] |
| Target type | world (the six Hiragana stimuli and their reinforcement contingencies) [non-social] |
| Target content | outcome (probability that choosing a given stimulus yields positive feedback) [non-social] |

## Algorithmic level

**Winning model:** IL (instructed learning) Q-model: Q_F initialized to 1 (choose-F group) or Q_E to 0 (avoid-E group), all others 0.5; Q_i(t+1) = Q_i(t) + alpha_I*alpha_G*delta+ + (alpha_G or alpha_L scaled by 1/alpha_I)*delta-, i.e. value updates consistent with the instruction amplified and inconsistent ones diminished by alpha_I (1 <= alpha_I <= 10), with softmax inverse gain zeta; 4 free parameters (alpha_G, alpha_L, alpha_I, zeta). Best AIC and pseudo-R2 on the test phase (AIC 58.56, pseudo-R2 = 0.392). The IL-D variant (diminishing instruction-inconsistent outcomes only; AIC_Trn 71.95, AIC_Tst 58.82) fit essentially as well and the authors conclude the good fit 'is produced by discounting of outcomes inconsistent with the instructions more than by amplification of consistent outcomes'. Mean fitted values for alpha_G, alpha_L, alpha_I and zeta are NOT reported in the paper.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (dual learning rate for gains and losses) with instruction-set initial values and instruction-scaled update terms; Bayesian beta-binomial belief updating implemented as a comparison family; Leabra rate-coded neural network (basal ganglia Go/NoGo with added PFC/HC layer) for the biological simulations

**Class:** prediction error learning with instruction-biased outcome weighting (a computational instantiation of confirmation bias); comparison models implement belief updating and a choice-level override rule

**MB / MF / Bayesian:** MF (model-free Q-learning with instruction-set initial values and instruction-scaled prediction-error weighting; Bayesian beta-binomial belief-updating models were fit as a comparison family and lost)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- IL winning model (4 free parameters): alpha_G = learning rate for positive outcomes; alpha_L = learning rate for negative outcomes; alpha_I [S?] = instruction bias parameter, 1 <= alpha_I <= 10, amplifying value updates consistent with the instruction and diminishing inconsistent ones (constrained to be less than 1/alpha_G for gains and 1/alpha_L for losses); zeta = softmax inverse gain (exploit/explore). Initial Q-values fixed by the instruction rather than fitted (Q_F = 1 for choose-F, Q_E = 0 for avoid-E, all others 0.5). A separate Q' system with alpha'_G and alpha'_L is fit to test-phase choices, reflecting striatal integration across training. Other models add: alpha_C and initial C_F (0.01 <= C_F <= 5) in the QC override model; gamma (1 >= gamma >= 0, multiplicative decay of beta counts) and zeta in the Bayesian models; free initial beta hyperparameters alpha or beta (bound 0.01-1000) in B_SP/B_IL; omega [S?] (100 >= omega >= 1) scaling instruction-consistent vs inconsistent evidence in B_IL; phi (20 >= phi >= 0, number of SDs of confidence required before abandoning the instruction) in B_OR; gamma_G and gamma_L in B_IL_LG. MEAN FITTED VALUES ARE NOT REPORTED for any Q-family parameter; the only fitted values given are the Bayesian strong-prior hyperparameters (choose-F mean alpha = 286.5, sd 441.5; avoid-E mean beta = 522.9, sd 462.2) and the network learning rate (0.001 baseline, elevated on the single instructed trial).

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha _G [r(t) - Q_i(t)]^+ + \alpha _L [r(t) - Q_i(t)]^-
$$

**Social term (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha _I \alpha _G \delta ^+ + (\alpha _L/\alpha _I) \delta ^-
$$

**Social parameter(s):** alpha_I (instruction bias parameter) in the IL model and its Bayesian counterpart omega: both scale how strongly outcomes consistent versus inconsistent with the experimenter's verbal instruction update stimulus value, indexing a confirmation bias in favour of the instructed proposition. Whether these count as social parameters is debatable and is flagged: they quantify the persistence of a one-off instruction from another person, but they do not represent any property of that person (reliability, expertise, intention), and no parameter tracks a social agent. phi in the Bayesian override model indexes the confidence required before abandoning the instruction. No genuinely social parameter (partner value, trust, advice weight tied to an identified advisor) is estimated.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| LG_Con (gain/loss Q-model fit to uninstructed control subjects) | Q-learning, dual learning rate | 3 | AIC_Trn 75.88; AIC_Tst 94.87; pseudo-R2 Trn 0.16, Tst 0.288; LLE_Trn -34.94, LLE_Tst -44.44 |
| LG (gain/loss Q-model, instructed subjects; baseline standard model) | Q-learning, dual learning rate | 3 | AIC_Trn 71.34; AIC_Tst 64.59; pseudo-R2 0.214/0.296; LLE -32.67/-29.29 |
| IL (instructed learning; instruction-set initial Q-values plus amplified consistent and diminished inconsistent updates) - WINNER | Q-learning with instruction bias | 4 | AIC_Trn 72.07; AIC_Tst 58.56; pseudo-R2 0.23/0.392; LLE -32.04/-25.28 |
| IL-A (amplification of instruction-consistent outcomes only) | Q-learning with instruction bias | 4 | AIC_Trn 73.26; AIC_Tst 64.33; pseudo-R2 0.215/0.323; LLE -32.63/-28.16 |
| IL-D (diminution of instruction-inconsistent outcomes only) | Q-learning with instruction bias | 4 | AIC_Trn 71.95; AIC_Tst 58.82; pseudo-R2 0.231/0.389; LLE -31.97/-25.41 |
| QC (C-learning override model; choice-count C-values summed with Q-values in softmax) | Q-learning plus choice-perseveration term | 5 | AIC_Trn 73.6; AIC_Tst 61.52; pseudo-R2 0.235/0.381; LLE -31.8/-25.76 |
| B_Con (basic Bayesian model fit to uninstructed control subjects) | Bayesian beta-binomial belief updating | 2 | AIC_Trn 73.24; AIC_Tst 104.66; pseudo-R2 0.158/0.193; LLE -34.62/-50.33 |
| B (basic Bayesian model) | Bayesian beta-binomial belief updating | 2 | AIC_Trn 79.04; AIC_Tst 71.36; pseudo-R2 0.098/0.19; LLE -37.52/-33.68 |
| B_OR (Bayesian override; instruction-consistent choice until the reinforcement system is phi SDs confident the instruction is wrong) | Bayesian belief updating with confidence-gated choice rule | 3 | AIC_Trn 74.78; AIC_Tst 73.46; pseudo-R2 0.173/0.189; LLE -34.39/-33.73 |
| B_SP (Bayesian strong prior; free initial hyperparameter on the instructed stimulus, no special learning rule) | Bayesian beta-binomial belief updating | 3 | AIC_Trn 75.06; AIC_Tst 69.96; pseudo-R2 0.17/0.23; LLE -34.53/-31.98 |
| B_IL (Bayesian instructed learning; strong prior plus omega scaling of instructed-stimulus outcomes) | Bayesian belief updating with instruction bias | 4 | AIC_Trn 77.11; AIC_Tst 65.29; pseudo-R2 0.169/0.311; LLE -34.56/-28.65 |
| B_IL_LG (B_IL plus separate decay parameters gamma_G and gamma_L for gains and losses) | Bayesian belief updating with instruction bias | 5 | AIC_Trn 76.34; AIC_Tst 63.3; pseudo-R2 0.202/0.359; LLE -33.17/-26.65 |
| Complete (dual-projection) Leabra neural network: PFC/HC projects to both striatum and motor cortex | biologically constrained neural network (Leabra, BG Go/NoGo with dopaminergic reinforcement) | not fitted; network parameters taken from Frank (2005, 2006), instructed-trial learning rate varied qualitatively, baseline network learning rate 0.001 | qualitative comparison to human learning curves only; not quantitatively fit |
| PFC-BG single-projection network (bias account) | biologically constrained neural network (Leabra) | not fitted | qualitative; predicts striatal Go activation for the instructed stimulus at test |
| PFC-MC single-projection network (override account) | biologically constrained neural network (Leabra) | not fitted | qualitative; predicts enhanced striatal NoGo activation for the instructed stimulus at test |

**Comparison metric:** AIC (Akaike, 1974), pseudo-R2 (Camerer & Ho, 1999) and log-likelihood estimate (LLE), reported separately for training and test phases (Table 1). Training LLEs were divided by the number of training blocks each subject required, to control for unequal trial counts. No BIC, LOOIC, exceedance probability or cross-validation.

**Fitting method:** individual-level-fit: parameters estimated separately for each subject by maximizing trial-by-trial log likelihood using the MATLAB fmincon function with the Simplex (Nelder-Mead) method from multiple starting locations. The Leabra neural network models were NOT fit to subject data; their instructed-trial learning rate was chosen for best qualitative fit to the behavioral curves.

**Fitted data:** choice behavior (trial-by-trial binary stimulus choices in the training and test phases)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none (no human neuroimaging; the only 'neural' modeling is simulated striatal Go/NoGo, PFC/HC and motor-cortex unit activity in Leabra networks)

**Analysis type:** N/A

**Contrasts:**

- N/A (no human neuroimaging, therefore no brain contrasts). The simulated analogue is striatal Go-minus-NoGo unit activation for the instructed stimulus at test, compared across instructed vs uninstructed networks and across the PFC-BG and PFC-MC circuits (Fig. 5): PFC-BG networks show positive (Go) values, PFC-MC and uninstructed networks show negative (NoGo) values.

**Key regions:** N/A (no measured human brain data). Simulated only: striatal Go/NoGo units, an abstracted PFC/hippocampus 'rule' layer, motor/premotor cortex, globus pallidus and subthalamic nucleus within the Leabra basal ganglia model. The paper offers these as predictions for future imaging, not as findings.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** behavioural (plus Leabra neural network simulations and analytic model fitting; no human neuroimaging)

**Population:** healthy adults (undergraduate/community sample; comparison made to historical controls of similar demographic from Frank et al., 2007c) (not reported in the paper)

**Sample size:** N=32 analyzed: 16 instructed (9 told stimulus E would have the lowest probability of being correct, 7 told stimulus F would have the highest) and 16 uninstructed controls. 34 participated in total; 18 were initially run in the instructed condition and 2 were excluded for failing to reach training criterion. The 16 uninstructed controls were collected subsequently because of a change in training criteria (an earlier comparison used historical controls from Frank et al., 2007c). Ages, sex and recruitment details are not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Because of our small sample size and the lack of theoretical biological constraints, strong conclusions about individual differences cannot be drawn
- Though some subjects shifted away from the instructed response in the training phase more quickly than others, the cause of this difference is unclear
- Neither our behavioral experiment nor our network simulations clearly distinguish between the PFC-BG (bias) and PFC-MC (override) accounts
- Though the bias hypothesis is supported by the simulations we described, in absence of further data, we are reluctant to reject the override hypothesis outright
- The number of parameters in these network models, however, prevents us from quantitatively fitting models to individual trial-by-trial subject behavior
- For the purposes of our simulations, we have ignored some biophysical details with respect to how rules are encoded (no recurrent projections or specialized intracellular ionic currents for PFC working memory, no sparse distributed activity for hippocampal episodic encoding)
- Because we remain agnostic about the specific way in which these neural structures drive rule-governance (i.e., the degree to which the PFC or HC is responsible), these abstractions do not detract from the results
- Note that the assumption that the division between training and test choice is binary is likely overly simplistic, and softer choice mechanisms for combining the two systems are possible
- Though the simulations presented here do not provide conclusive answers, they do provide testable predictions

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM - judgement call. The instruction has a human source (experimenter) but no social target and no representation of the instructor in any model; coded as flagged-not-social, consistent with the authors' own contrast between their rule-governance framing and Biele et al.'s (2009) social-advice framing. | winning_model: MEDIUM - IL has the best test-phase AIC (58.56) but IL-D is within 0.26 AIC (58.82) and beats IL in training (71.95 vs 72.07); the authors' mechanistic conclusion actually favours the IL-D mechanism (discounting instruction-inconsistent outcomes) while reporting IL as the headline bias model. Reported here as 'IL family, with IL-D the preferred mechanistic variant'. | model_params fitted values: LOW/absent - no mean fitted alpha_G, alpha_L, alpha_I or zeta reported anywhere in the paper, and there is no supplement. | social_param: LOW - alpha_I and omega index instruction persistence, not any property of a social agent; marked [S?] rather than [S]. | wc_rule3: MEDIUM - the Leabra networks were simulated and qualitatively compared to behavior before the analytic models were built, and a Bayesian simulation is reported showing a strong prior alone cannot reproduce the effect, but the winning Q-family models were not themselves simulated and recovered. | wc_rule8: MEDIUM - Fig. 9 overlays model predictions on individual subject learning curves, but only for the Bayesian override model, not for the winning IL model; scored Partial. | wc_rule9: HIGH-MEDIUM - the IL/IL-A/IL-D decomposition and the Bayesian hyperparameter analysis constitute analysis of the winning model, though no parameter-behavior correlations are reported. | sample_size subgroup split (9 avoid-E, 7 choose-F): MEDIUM - derived from 'nine subjects read the following (misleading) statement' about avoiding E and 'the remaining instructed subjects' being told F was best, after 2 of 18 were excluded; the paper does not state the post-exclusion split per condition explicitly. | effect_size: HIGH that no standardized effect sizes are reported.

---

Study ID `9b428ed741d0b321c_s1` · [Open this study on the review website](../index.html#paper/doll2009a)
