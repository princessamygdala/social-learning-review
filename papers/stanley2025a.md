# Stanley (2025), Study 1 of 2

**Social Rationality: Social Preference and Strategic Reasoning in Social Contexts**

Stanley, G. N. (2025). Social rationality: Social preference and strategic reasoning in social contexts [Doctoral dissertation, University of Michigan]. Doctoral Committee: R. Lewis & J. Zhang (co-chairs), A. Molnar, & M. Zhang. No DOI is printed anywhere in the document.

2025 · thesis (doctoral dissertation, PhD in Psychology, University of Michigan, 2025)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](stanley2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), EEG / stimulation / hyperscanning · neural, Healthy adults, Behavioral economics / Economics, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do participants update beliefs about others' social preferences from repeated observation of their dictator-game choices, and whether a Utility-Bayesian Model with continuous preference representations describes this learning better than no-learning, no-memory, and discrete typological alternatives (validated first against preprogrammed avatars).

**Study focus (LLM generated):** Social preference learning / trait inference about others' hidden motives. This row is Experiment 1 (Chapter 2), the human-bot 'Social Preference Prediction Game': how observers form and update beliefs about a counterpart's latent social-preference parameters (self-interest and altruism) from that counterpart's observed binary dictator-game choices, and whether those beliefs are best described as a continuous (high-resolution) parameter space or as a small set of discrete social 'types'.

**Task description:** On each trial participants watched one of four identifiable computer-controlled avatars choose between two payoff allocations in a binary dictator game (observation phase), then privately predicted the same avatar's choice in a new binary dictator game with a different payoff structure (response phase). Predictions were never shown to the avatar, no accuracy feedback was given, payoffs were displayed as abstract dots, and there was no time limit.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (automated avatar-agent); the avatar's observed binary dictator choices |
| Target (learns about) | other (the avatar); its latent social-preference parameters (self-interest, altruism) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | μ(V_ii), σ(V_ii), μ(V_ij), σ(V_ij), τ (SoftMax temperature) |
| Y, fit to | choice behavior - specifically participants' binary predictions of the avatar's next choice. Participants made no allocation choices of their own in this experiment, so no self-generated choice data were fitted. |

## Computational level

**Players:** Single agent (participant, always in the predictor role), multi-target (4 computer-programmed chooser avatars encountered repeatedly: Utilitarian, Selfish, Competitive, Masochistic). No live human counterparts.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Preference learning; Belief and knowledge inference; Fairness and inequity

**Agent goal:**

- Prediction: Predicting, in the response phase of each trial, which of two payoff allocations the same avatar will choose in a new binary dictator game, using the posterior over its preference parameters.
- Inference: Inferring the avatar's latent social-preference parameters (self-interest V_ii and altruism V_ij, with a SoftMax temperature) by Bayesian updating of a Gaussian population prior after each observed dictator choice.

**Partner type:** artificial (Four identifiable computer-programmed chooser avatars (Utilitarian, Selfish, Competitive, Masochistic) with fixed two-parameter utility functions; Appendix A states participants were asked to treat the digital avatars as human.)

**Setting:** online

**Stimuli:** Abstract dot arrays representing payoffs for the avatar and for the participant (deliberately scrubbed of value-laden terms such as money or points); four visually distinct avatar icons, with the avatar-appearance to preference-profile mapping randomized across participants; binary choice between two allocations per game.

### Main results and effect sizes

- The Utility-Bayesian Model (UBM), a continuous grid-based Bayesian belief-updating model, fitted participants' predictions far better than every alternative tested (total NLL = 5811.11 on a 21x21 grid, versus >10,000 for all six competitors).
- Non-Bayesian baselines were all substantially worse: No Learning (frozen priors) NLL = 10683.99; No Memory (predict from last observed choice only) NLL = 12057.90; Stochastic (equiprobable, mean of 1000 runs) NLL = 13272.42. The author concludes that both cumulative learning and prior integration contribute to predictive accuracy.
- Discrete typological Bayesian models were worse still, including one given a deliberately advantaged prior: Good versus Evil NLL = 14639.59; Canonical SVO NLL = 16904.92; Perfect Oracle (prior exactly matched to the true avatar distribution) NLL = 17381.06.
- An exhaustive search over more than 15,000 typological Bayesian models (all 2,300 three-type and 12,650 four-type subsets of a 5x5 parameter grid, plus random samples of five- and six-type subsets) found no discrete model that approached the UBM: the best had population-level NLL slightly above 8,500, improving only to about 8,470 when priors were fitted participant by participant.
- Simulation validation (945 simulated dyads, not human data): the optimizer recovered simulated predictors' true altruism mean with r = 0.755; the correlation between the predictor's fitted altruism and the chooser's true altruism rose near-linearly across 25 rounds (linear fit slope = 0.024, R-squared = 0.958; the figure caption gives slope = 0.023, reaching r of about 0.30 by round 23).
- Simulation: belief-update speed was predicted by fitted prior variance (beta = -0.0677, i.e. wider priors update faster) but not reliably by SoftMax temperature (beta = +0.0241, non-significant); overall model R-squared = 0.139.
- Belief trajectories fitted from participant data converged toward each avatar's programmed parameters - Utilitarian (1, 1), Selfish (1, 0), Competitive (1, -1), Masochistic (-1, 0) - with movement scaled by fitted prior variance (Figure 2.7, qualitative, no statistic given).

**Effect sizes:**

- Model comparison is reported as total negative log-likelihood only, with no AIC, BIC, BF, exceedance probability or per-participant statistic: UBM 5811.111; No Learning 10683.986; No Memory 12057.898; Stochastic 13272.419; Good versus Evil 14639.593; Canonical SVO 16904.924; Perfect Oracle 17381.055; best typological model out of >15,000 approximately 8,500 (population-level) and approximately 8,470 (individualized priors). Simulation-derived effect sizes (simulated agents, not humans): parameter recovery r = 0.755; round-by-round convergence linear fit R-squared = 0.958, slope = 0.024; update-speed regression R-squared = 0.139, prior-variance beta = -0.0677, temperature beta = +0.0241. No Cohen's d, eta-squared, odds ratio or Bayes factor is reported anywhere in this experiment.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of four computer-programmed avatar-agents; participants were instructed to treat avatars as if human, and the paper frames them as social counterparts). [social, but automated] |
| Source content | action/policy - which of two payoff allocations the avatar selected. Because each option is an allocation over self and other, the observed action carries outcome information, but what is observed is the choice, not a realized reward to the participant. [social] |
| Target type | other (the same avatar). [social, but automated] |
| Target content | state (mental state; latent trait-like social-preference parameters, specifically self-interest V_ii and altruism V_ij). [social] |

## Algorithmic level

**Winning model:** Utility-Bayesian Model (UBM), continuous/high-resolution version: Gaussian population prior over (V_ii, V_ij) discretized on a 21x21 grid; SoftMax likelihood p(choice A | theta) = exp(U(A, theta)/tau) / (exp(U(A, theta)/tau) + exp(U(B, theta)/tau)); posterior proportional to likelihood x prior, with the posterior carried forward as the next prior. Utility form used in Chapter 2: U_i(A) = V_ii(pi_i^A - pi_i^B) + V_ij(pi_j^A - pi_j^B).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (sequential grid-approximated Bayesian inference over a parameter space, with a SoftMax/logit choice likelihood built on a social utility function)

**Class:** Inverse decision-making: inferring another agent's latent preference parameters from that agent's observed choices, and generating trial-by-trial predictions of the agent's next choice

**MB / MF / Bayesian:** Bayesian (not a reinforcement-learning model; no model-free or model-based RL component, and the paper makes no MB/MF claim)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Free parameters of the winning UBM in Chapter 2: mu(V_ii) and sigma(V_ii) (mean and SD of the prior on the chooser's self-interest); mu(V_ij) and sigma(V_ij) [S] (mean and SD of the prior on the chooser's altruism); tau (SoftMax temperature in the likelihood, capturing how random the observer believes the chooser to be). Bounds: means truncated to [-1, 1]; tau in [0.02, 4]; the exponent gamma, bounded [0.02, 2], belongs to the five-parameter utility form of Chapter 3 and is not part of the two-parameter Chapter 2 utility. A separate response temperature was fixed arbitrarily at 1.5 for generating model responses and was not fitted. NO FITTED MEAN VALUES ARE REPORTED FOR THIS EXPERIMENT: the parameter tables (Table 3.3) report fitted means only for the human-human Experiment 2. Listed in cannot_find.

**Update rule (LLM generated):**

```text
p(θ | choice) ∝ p(choice | θ) × p(θ) (Section 2.5.4, 'Grid-Based Approximation and Posterior Updating'; the posterior PMF over the 21×21 parameter grid serves as the prior for the next belief update); likelihood: p(choose option A | θ) = e^{U(A, θ)/τ} / (e^{U(A, θ)/τ} + e^{U(B, θ)/τ}) (Section 2.5.3, 'Likelihood Function and SoftMax Choice Rule')
```

**Social term (LLM generated):**

```text
U_i(A) = V_ii(π_i^A − π_i^B) + V_ij(π_j^A − π_j^B), the chooser's two-parameter utility inferred by the observer, with V_ii self-interest and V_ij altruism (Chapter 2, Figure 2.1 caption and Section 2.6); the general example utility function is U_i(A) = V_ii(π_i^A)^γ + V_ij(π_j^A)^γ − Ê_ij × max(π_j^A − π_i^A, 0)^γ − Ĝ_ij × max(π_i^A − π_j^A, 0)^γ (Section 2.5.2; envy and guilt symbols are rendered as Ƹ and Ʒ in the PDF)
```

**Social parameter(s):** mu(V_ij) [S], altruism: the weight the observed chooser is believed to place on the counterpart's payoff, and the primary quantity whose belief trajectory is tracked. sigma(V_ij) [S], the prior standard deviation on altruism, is the social-uncertainty parameter that governs how fast beliefs about the other person move (simulation: wider priors update faster, beta = -0.0677). mu(V_ii) is self-interest, i.e. how strongly the other is believed to weight their own payoff.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Utility Bayesian (UBM), high-resolution continuous | Bayesian belief updating over a continuous (21x21 grid) parameter space with SoftMax likelihood | 5 | total NLL = 5811.111 (winning model) |
| No Learning | Same utility + SoftMax as UBM but prior standard deviations constrained to near zero, so beliefs cannot update | 5 | total NLL = 10683.986 |
| No Memory | Heuristic: predict from the immediately preceding observed choice only, no priors, no fitting | 0 | total NLL = 12057.898 |
| Stochastic | Equal probability over both options (minimal baseline) | 0 | total NLL = 13272.419 (mean of 1000 runs) |
| Good versus Evil (typological Bayesian) | Discrete Bayesian: two types, altruism positive vs negative, fixed uniform prior | 0 | total NLL = 14639.593 |
| Canonical SVO (typological Bayesian) | Discrete Bayesian: standard social value orientation categories (altruistic, selfish, competitive), fixed prior | 0 | total NLL = 16904.924 |
| Perfect Oracle (typological Bayesian) | Discrete Bayesian with prior exactly matched to the true distribution of avatar types in the experiment | 0 | total NLL = 17381.055 |
| Exhaustive typological search (>15,000 models) | Discrete Bayesian models formed from every 3-type (2,300) and 4-type (12,650) subset of a 5x5 (V_ii, V_ij) grid, plus random samples of 5- and 6-type subsets; prior probabilities fitted | 3 | best population-level total NLL slightly above 8,500; approximately 8,470 with participant-level priors for the single best model. n_params listed as 3 is the minimum (number of type weights) and varies from 3 to 6 across the search; the paper gives no per-model parameter count. |

**Comparison metric:** Total negative log-likelihood (NLL) of participants' predictions, summed across all participants. No AIC, BIC, LOOIC, exceedance probability, cross-validation or likelihood-ratio test was used for this comparison, and no per-participant or per-model uncertainty is reported. Flagged as a weakness in concerns.

**Fitting method:** individual-level-fit: initial prior parameters were fitted per participant by simulated annealing followed by L-BFGS-B, minimizing summed NLL of that participant's predictions, with a quadratic penalty (weight 0.05) on mean parameters to break the scale invariance of the utility function (penalty subtracted from reported loss; the author notes it biases estimates toward zero). Priors were fitted across all four of a participant's counterparts rather than dyad by dyad. In the typological search, priors were fitted at the population level for all models and individually only for the single best-performing model.

**Fitted data:** choice behavior - specifically participants' binary predictions of the avatar's next choice. Participants made no allocation choices of their own in this experiment, so no self-generated choice data were fitted.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics, Neuroscience

**Method:** behavioural / online (remote web platform, m3labexperiment.com). No neuroimaging, EEG, TMS or hyperscanning.

**Population:** Healthy adult undergraduates recruited through a university participant pool and compensated with course credit; the author explicitly characterizes the sample as WEIRD. No clinical, developmental or cross-cultural group. (Not reported (undergraduate students; no ages given anywhere in the document))

**Sample size:** N=83 (human-bot Experiment 1), undergraduates from the University of Michigan psychology subject pool, unpaid, compensated with course credit; 160 responses per participant (four avatars: Utilitarian 96 games, Selfish 96, Competitive 96, Masochistic 32, i.e. 320 games in 160 two-game trials). Age range, gender breakdown and exclusion counts for Experiment 1 are not reported. Separately, non-analyzed 'Experiment 0' sub-studies (0a-0d) involved 456 participants with 70 excluded for failing comprehension or catch trials; those data are explicitly reserved and were not used here.

**Publication type:** thesis (doctoral dissertation, PhD in Psychology, University of Michigan, 2025)

**Preregistered:** Not reported. No preregistration statement appears anywhere in the dissertation. The only research-governance statement is in Chapter 4, reporting IRB exemption (University of Michigan HSBS, Exemption 3(i)(A)/(B), eResearch ID HUM00243214, issued 11/22/2023) for the Morality Game platform study. OSF is mentioned only as a planned future integration for the Morality Game platform, not as a repository used for these data.

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample consisted of unpaid undergraduate participants from WEIRD (Western, Educated, Industrialized, Rich, and Democratic) backgrounds, potentially constraining the generalizability of our findings
- our payoff structures did not include negative values, restricting the investigation of social preferences involving loss scenarios
- computational constraints necessitated using a simplified, non-updating variant of our Bayesian model in Information Criterion (IC) analyses, potentially affecting the generalizability of the identified utility function
- the current model did not capture dynamic evolution of social preferences or interactions between chooser and predictor parameters
- our analysis is a functional-level description (Marr, 1982), characterizing input-output relationships (choices and predictions) without specifying the cognitive algorithms observers employ
- our conclusions about discrete versus continuous representations depend on the two parameters (self-interest and altruism) and the utility function we used
- the experimental context provided participants with clear, repeated feedback, which likely facilitated fine-grained belief representation and updating, and future research may address whether participants maintain such granular representations in more information-poor or cognitively demanding environments
- we could have tested discrete models with types (bins) at irregular intervals within the parameter space
- future research is needed to analyze social preferences, like reciprocity, that occur between games.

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

- model_params - LOW: no fitted parameter values are reported for Experiment 1 anywhere in the main text or appendices; only the parameter names, bounds and the model structure are given. wc_rule8 - MEDIUM: scored Partial rather than No because Figure 2.7 shows participant-fitted UBM belief trajectories converging toward the avatars' programmed ground-truth parameters, which is a validation of the winning model against known truth, but it is not a posterior predictive check on the prediction data and no statistic accompanies it. wc_rule3/wc_rule5 - MEDIUM: the simulation (945 dyads) and the parameter recovery (r = 0.755) were run on the two-parameter utility form used in Chapter 2, which is the form used in this experiment, so both are scored Yes; note that recovery was demonstrated only for mu(V_ij). n_params in all_models_tested - MEDIUM: parameter counts are inferred from the model descriptions (the paper states which models required no fitting and which fitted priors) rather than tabulated by the author. sample_size - HIGH for N=83 and 160 responses; the age range is genuinely absent. method - HIGH. all main_result numbers - HIGH, taken verbatim from Table 2.4 and section 2.5.6.

---

Study ID `403260e7c8702aba1_s1` · [Open this study on the review website](../index.html#paper/stanley2025a)
