# Stanley (2025), Study 2 of 2

**Social Rationality: Social Preference and Strategic Reasoning in Social Contexts**

Stanley, G. N. (2025). Social rationality: Social preference and strategic reasoning in social contexts [Doctoral dissertation, University of Michigan]. Doctoral Committee: R. Lewis & J. Zhang (co-chairs), A. Molnar, & M. Zhang. No DOI is printed anywhere in the document.

2025 · thesis (doctoral dissertation, PhD in Psychology, University of Michigan, 2025)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](stanley2025a.md) · Study 2

Tags: EEG / stimulation / hyperscanning · neural, Healthy adults, Behavioral economics / Economics, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do participants learn and represent their human counterparts' social preferences across iterated binary dictator games with randomized payoffs, and what utility function and parameter distributions best characterize the learned preferences and the Utility-Bayesian Model's belief updating.

**Study focus (LLM generated):** Social preference learning and social preference representation. This row is Experiment 2 (Chapter 3), the human-human iterated binary dictator game: identifying which utility functional form observers and choosers actually use, via an information-criterion comparison of 283 candidate utility functions, and then reporting the population distributions of the resulting five social-preference parameters (self-interest, altruism, envy, guilt, nonlinear payoff sensitivity) separately for participants acting as choosers and as predictors of others' choices.

**Task description:** Participants played in simultaneous groups of 4 to 8, alternating between the chooser role (selecting one of two allocations of points between self and counterpart in a binary dictator game) and the predictor role (privately predicting the matched counterpart's choice, then seeing that counterpart's actual choice). Payoffs for both positions were fully randomized over the integers 1 to 5, yielding 625 possible payoff combinations, participants were told the probability of being rematched with each counterpart, and every response had to be made within 8 seconds.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (live human counterpart); the counterpart's observed binary dictator choices, revealed after each prediction |
| Target (learns about) | other (the counterpart); latent social-preference parameters (self-interest, altruism, envy, guilt, payoff nonlinearity) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | V_ii (self-interest), V_ij (altruism), envy_ij, guilt_ij, γ (payoff exponent), τ (SoftMax temperature) |
| Y, fit to | choice behavior in both roles: participants' own binary allocation choices (fitted as chooser parameters, interpreted as genuine social preferences) and participants' binary predictions of the matched counterpart's choice (fitted as predictor parameters, interpreted as beliefs about others' preferences). Only one data type was collected per round, by design, to avoid confounding the two. |

## Computational level

**Players:** Multi-agent (groups of 4 to 8 human participants playing simultaneously and rematched probabilistically), role-alternating: each participant acts as both chooser and predictor across rounds. Dyadic within a round (one chooser, one predictor).

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Preference learning; Belief and knowledge inference; Fairness and inequity

**Agent goal:**

- Prediction: Predicting, in the predictor role, which of two randomized payoff allocations the matched counterpart will choose, before seeing that counterpart's actual choice.
- Inference: Inferring the counterpart's latent social-preference parameters (self-interest, altruism, envy, guilt, payoff exponent) from their observed dictator choices across repeated encounters, modeled as Bayesian updating from a population prior (fit with a static version for the 283-function comparison).

**Partner type:** human (Live human participants playing simultaneously in groups of 4 to 8, alternating chooser and predictor roles, rematched probabilistically with explicit re-encounter probabilities; predictions were private.)

**Setting:** online

**Stimuli:** Numeric integer payoffs (1-5) for self and counterpart shown as two options with directional arrows; colored participant/counterpart avatars; a thermometer icon whose green level indicates the probability of being rematched with the current counterpart (exact probability revealed on hover); audiovisual confirmation of the submitted choice or prediction; an 8-second countdown.

### Main results and effect sizes

- Across 283 candidate utility functional forms, the best-fitting model by BIC was a five-parameter form: U_i(A) = V_ii(pi_i^A)^gamma + V_ij(pi_j^A)^gamma - envy x max(pi_j^A - pi_i^A, 0)^gamma - guilt x max(pi_i^A - pi_j^A, 0)^gamma, i.e. self-interest, altruism, envy, guilt and one shared nonlinear exponent, computed over single payoffs rather than payoff differences.
- The winning form beat the second-best form by a large margin relative to the rest of the field (delta-BIC = 189.23 for a k = 6 runner-up; the mean BIC gap between consecutively ranked models was -14.06 with SD 34.05, making this gap 5.56 SD from the norm). Note: Figure 3.1's caption gives the same gap as 188.25, an internal inconsistency of about 1 BIC point.
- Pairwise delta-BIC analysis of individual utility settings: exponential parameters (mean delta-BIC = -694.08), fixing self-interest (-673.82), single payoffs rather than differences (-624.41) and separate envy/guilt terms (-342.59) strongly improved fit, while payoff ratios (+859.21) and min-max Rawlsian/Leontief forms (+1203.26) strongly worsened it. Fehr-Schmidt inequality aversion emerges as a nested special case of the winning form; Rawlsian and reference-dependent forms were outperformed.
- Choosers weighted their own payoff about three times more than their counterpart's: mean absolute ratio |V_ii|/|V_ij| = 3.05 (SD = 1.54), computed after excluding the 27.4% of participants with negative altruism. Predictors expected an even more self-interested counterpart than choosers actually were.
- Negative-preference minorities were substantial: 27.4% of participants had negative altruism (sadistic/spiteful), 16.4% negative self-interest (masochistic), 43.84% of choosers negative guilt (competitive) and 15.07% negative envy; among predictors, 50.68% negative guilt and 21.29% negative envy.
- Inequality sensitivity was asymmetric: mean absolute guilt-to-envy ratio |guilt|/|envy| = 2.01 (SD = 2.37) for choosers and 1.64 (SD = 0.24) for predictors, after excluding incompatible parameter signs.
- The nonlinear exponent exceeded 1 in both roles (chooser mean gamma = 1.254, SD = 0.189; predictor mean gamma = 1.226, SD = 0.588), indicating super-linear rather than diminishing sensitivity to payoff magnitude - the opposite of the standard concave-utility assumption.
- Chooser parameter correlations (n = 73): self-interest with altruism r = 0.451, with envy r = 0.415, with guilt r = -0.337, with the exponent r = 0.761; guilt with altruism r = 0.230 and with envy r = 0.321; SoftMax temperature correlated negatively with self-interest (r = -0.804), altruism (r = -0.551), envy (r = -0.381) and the exponent (r = -0.773).
- Cross-role consistency was modest (mean r = 0.225): altruism r = 0.300, guilt r = 0.260, self-interest r = 0.243 reached significance, while envy (r = 0.200), the exponent (r = 0.224) and temperature (r = 0.121) did not - partial but incomplete projection of one's own preferences onto counterparts.

**Effect sizes:**

- Model selection is reported as BIC/AIC and delta-BIC only: winning five-parameter form beats the runner-up by delta-BIC = 189.23 (given as 188.25 in the Figure 3.1 caption), which is 5.56 SD above the mean consecutive-model gap (mean -14.06, SD 34.05). Pairwise setting effects (mean delta-BIC): exponential parameters -694.08, fix self-interest -673.82, single payoffs -624.41, envy/guilt terms -342.59, single exponent -172.26, conditional welfare -145.41, altruism term -130.28, reference-dependent altruism -1.37, include social comparison +126.03, reference-dependent utility +159.55, general negativity +223.26, payoff ratios +859.21, min-max forms +1203.26. Parameter ratios: self-interest/altruism 3.05 (SD 1.54); guilt/envy 2.01 (SD 2.37) choosers, 1.64 (SD 0.24) predictors. Pearson r values as listed in main_result (chooser: 0.451, 0.415, -0.337, 0.230, 0.321, 0.761, -0.804, -0.551, -0.381, -0.773; predictor: 0.452, 0.736, -0.749, -0.864, -0.349; cross-role: 0.243, 0.300, 0.200, 0.260, 0.224, 0.121). No Cohen's d, eta-squared, Bayes factor, odds ratio or R-squared is reported for this experiment.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a live human counterpart, a fellow participant in a group of 4 to 8 playing simultaneously). [social] |
| Source content | action/policy - which of two payoff allocations the counterpart selected, revealed to the predictor after the prediction was submitted. Because each option is an allocation over both players, the observed action carries outcome information for self and other. [social] |
| Target type | other (the same human counterpart). [social] |
| Target content | state (mental state; latent social-preference parameters - self-interest V_ii, altruism V_ij, envy, guilt, and nonlinear payoff sensitivity gamma). [social] |

## Algorithmic level

**Winning model:** Five-parameter social utility function, U_i(A) = V_ii(pi_i^A)^gamma + V_ij(pi_j^A)^gamma - envy_ij x max(pi_j^A - pi_i^A, 0)^gamma - guilt_ij x max(pi_i^A - pi_j^A, 0)^gamma, with a SoftMax choice rule (temperature tau). Fitted chooser means: V_ii = 0.238, V_ij = 0.098, envy = 0.109, guilt = 0.019, gamma = 1.254, tau = 1.113. Fitted predictor means (initial priors): V_ii = 0.407, V_ij = 0.234, envy = 0.178, guilt = 0.001, gamma = 1.226, tau = 1.371.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Utility/value function - a power-transformed social utility with separate self, other and signed-inequality terms - embedded in a SoftMax (logit) choice rule; selected within the Utility-Bayesian framework of Chapter 2, although the 283-model information-criterion comparison itself was run with a static, non-updating variant for computational tractability.

**Class:** Utility maximization / representation of social preferences, serving as the likelihood term for inference about another agent's motives

**MB / MF / Bayesian:** N/A - not a reinforcement-learning model. The utility form is a descriptive value function; the surrounding inference framework is Bayesian.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- V_ii, self-interest (chooser mean 0.23847, SD 0.20584; predictor 0.40696, SD 0.42376). V_ij [S], altruism, the weight on the counterpart's payoff (chooser 0.09813, SD 0.12422; predictor 0.23351, SD 0.34594). envy_ij [S], aversion to disadvantageous inequality (chooser 0.10938, SD 0.10153; predictor 0.17791, SD 0.34465). guilt_ij [S], aversion to advantageous inequality (chooser 0.01919, SD 0.11303; predictor 0.00123, SD 0.32334). gamma, nonlinear payoff sensitivity, one exponent shared across terms (chooser 1.25394, SD 0.18850; predictor 1.22584, SD 0.58824). tau, SoftMax temperature (chooser 1.11264, SD 0.13711; predictor 1.37100, SD 0.42095). Values are population averages of individual-level mean parameters, n = 73 per role, from Table 3.3. Bounds: means in [-1, 1], gamma in [0.02, 2], tau in [0.02, 4]. NOTE a sign inconsistency: the prose in section 3.4.1 writes the chooser guilt and envy means with minus signs (mu(guilt) = -0.0192, mu(envy) = -0.1094) whereas Table 3.3 lists them as positive (0.01919, 0.10938); the utility function subtracts these terms, so a positive parameter means aversion, and the Table 3.3 values are reported here as authoritative. Flagged.

**Update rule (LLM generated):**

```text
p(θ | choice) ∝ p(choice | θ) × p(θ) (Section 2.5.4, reused for Chapter 3 by embedding the optimal utility into the Bayesian framework, Section 3.3.5/3.4); likelihood: p(choose option A | θ) = e^{U(A, θ)/τ} / (e^{U(A, θ)/τ} + e^{U(B, θ)/τ}) (Section 2.5.3)
```

**Social term (LLM generated):**

```text
U_i(A) = V_ii(π_i^A)^γ + V_ij(π_j^A)^γ − Ê_ij × max(π_j^A − π_i^A, 0)^γ − Ĝ_ij × max(π_i^A − π_j^A, 0)^γ, the optimal five-parameter utility function (Section 3.3.4, 'Optimal Utility Functions and Nesting'; envy and guilt symbols rendered as Ƹ and Ʒ in the PDF); V_ij is altruism, the envy term penalizes disadvantageous and the guilt term advantageous inequality
```

**Social parameter(s):** V_ij [S], altruism: the direct positive weight placed on the counterpart's payoff, decoupled by design from social comparison. envy_ij [S]: the penalty for disadvantageous inequality (the counterpart doing better). guilt_ij [S]: the penalty for advantageous inequality (doing better than the counterpart). The central theoretical claim of the chapter is that these three are separable and that collapsing them, as two-dimensional social value orientation frameworks do, conflates altruism with social comparison. The predictor-role versions of the same parameters constitute beliefs about the counterpart's social preferences rather than the participant's own.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Optimal five-parameter utility form (winner) | Power-transformed social utility over single payoffs with separate envy and guilt terms and one shared exponent | 5 | lowest BIC of 283 candidates; delta-BIC = 189.23 over the second-best form |
| Second-best form (k = 6) | Six-parameter variant within the same systematically generated space | 6 | delta-BIC = 189.23 worse than the winner (188.25 per the Figure 3.1 caption); its exact functional form is given only in Table 3.2, which does not survive text extraction |
| 283 systematically generated utility forms (full space) | Crossed combinations of 13 Boolean utility settings: conditional welfare mode, reference-dependent altruism, min-max Rawlsian and Leontief forms, exponential parameters, single vs per-term exponents, single payoffs vs differences vs ratios, reference-dependent utility, general negativity (loss aversion) parameters, envy/guilt negativity in social comparison, variable vs fixed self-interest, and inclusion of altruism and of social comparison terms | 9 | AIC and BIC; ranked by BIC. Nine best-fitting forms tabulated by parameter count in Table 3.2 with a nesting structure (models 1-3 nested, 4-5, 6-7, 8-9). n_params listed as 9 is the maximum count spanned by the tabulated top forms; the space spans roughly 2 to 9 parameters and the paper gives no full per-model list. |
| Fehr-Schmidt inequality aversion | Canonical two-sided inequity-aversion utility | 2 | Not scored as a separate entry; the author states it emerges as a nested special case within the winning model space |
| Rawlsian / Leontief min-max forms | Min-max fairness utility with external (Rawlsian) or internal (Leontief) preference weights | 2 | mean delta-BIC = +1203.26 (worst setting in the pairwise analysis; only 3 pairs available) |
| Reference-dependent (Prospect-Theory-style) forms | Utility evaluated against an artificial reference point R = 3, with optional loss-aversion (negativity) parameters | 3 | mean delta-BIC = +159.55 (reference-dependent utility) and +223.26 (general negativity parameters) |
| Payoff-ratio (ERC/Bolton-Ockenfels-style) forms | Utility computed from each player's share of the total rather than payoff differences | 2 | mean delta-BIC = +859.21 |

**Comparison metric:** AIC and BIC (AIC = 2k + 2 x NLL; BIC = k x ln(n) + 2 x NLL), with BIC used for ranking because it penalizes complexity more strongly. Supplemented by a pairwise delta-BIC analysis in which pairs of models differing by exactly one utility setting were compared, adopted in place of regression to avoid multicollinearity among logically interdependent settings. No cross-validation, exceedance probability, likelihood-ratio test or out-of-sample validation was performed.

**Fitting method:** Mixed and not fully disambiguated in the text. The 283-model information-criterion comparison is explicitly stated to have been fitted at the population level (section 3.3.5) and to have used a static, non-updating variant of the cognitive model for computational tractability (section 3.3.2), with utility functions fitted separately to chooser decisions and to predictor decisions. The parameter distributions in section 3.4 are nonetheless reported as individual-level mean parameters across 73 participants per role, with predictor standard-deviation parameters described as priors reflecting uncertainty about others. The document does not state clearly whether the Table 3.3 values come from the static model or from the dynamic Utility-Bayesian Model. Optimization used simulated annealing followed by L-BFGS-B on summed NLL. Flagged as LOW confidence.

**Fitted data:** choice behavior in both roles: participants' own binary allocation choices (fitted as chooser parameters, interpreted as genuine social preferences) and participants' binary predictions of the matched counterpart's choice (fitted as predictor parameters, interpreted as beliefs about others' preferences). Only one data type was collected per round, by design, to avoid confounding the two.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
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

**Method:** behavioural / online multiplayer (remote web platform, moralitygame.com). No neuroimaging, EEG, TMS or hyperscanning.

**Population:** Healthy adult undergraduates recruited through a university participant pool and compensated with course credit; the author explicitly characterizes the sample as WEIRD. No clinical, developmental or cross-cultural group. (Not reported (undergraduate students; no ages given anywhere in the document))

**Sample size:** N=73 (human-human Experiment 2), undergraduates recruited via a university participant pool and compensated with course credit; played simultaneously in groups of 4 to 8; approximately 120 responses per participant. Age range, gender breakdown and exclusion counts are not reported.

**Publication type:** thesis (doctoral dissertation, PhD in Psychology, University of Michigan, 2025)

**Preregistered:** Not reported. No preregistration statement appears anywhere in the dissertation. The only research-governance statement is the Chapter 4 IRB exemption (University of Michigan HSBS, Exemption 3(i)(A)/(B), eResearch ID HUM00243214, issued 11/22/2023) for the Morality Game platform. OSF appears only as a planned future feature of the platform.

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample consisted of unpaid undergraduate participants from WEIRD (Western, Educated, Industrialized, Rich, and Democratic) backgrounds, potentially constraining the generalizability of our findings
- our payoff structures did not include negative values, restricting the investigation of social preferences involving loss scenarios
- computational constraints necessitated using a simplified, non-updating variant of our Bayesian model in Information Criterion (IC) analyses, potentially affecting the generalizability of the identified utility function
- the current model did not capture dynamic evolution of social preferences or interactions between chooser and predictor parameters
- our IC analysis fits utility functions at the population level, potentially masking individual-level heterogeneity
- payoff ratios, min-max Rawlsian or Leontief forms, general negativity parameters and especially reference-dependent utilities should be interpreted cautiously, since their weaker performance in our dataset may largely reflect the lack of negative payoffs
- choices were likely influenced by the expectation that players would be matched in subsequent rounds, making these repeated games less of a pure index of altruism than one-shot dictator games
- the restriction to single-choice games points toward extensions involving dynamic reciprocity, non-outcome based social preferences, and more complex game structures.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- how_model_fit - LOW: the document does not disambiguate whether Table 3.3's parameter values come from the static non-updating model used for the 283-model IC comparison or from the dynamic Utility-Bayesian Model, and it reports both a population-level fitting statement (3.3.5) and individual-level parameter distributions (3.4). model_params sign convention - MEDIUM: section 3.4.1 prose gives chooser guilt and envy means as negative while Table 3.3 gives them as positive; Table 3.3 is used here because the utility function subtracts these terms. all_models_tested n_params - LOW: the 283-model space is described by its 13 crossed Boolean settings rather than enumerated, and Table 3.2's nine top forms did not survive text extraction cleanly, so per-model formulas and parameter counts for the runners-up could not be read. effect_size delta-BIC - MEDIUM: 189.23 in text versus 188.25 in the figure caption. wc_rule3 - MEDIUM: scored Partial because the Chapter 2 simulation validates the two-parameter Utility-Bayesian Model, not the five-parameter static model fitted here. wc_rule5 - MEDIUM: scored Partial for the same reason; recovery (r = 0.755) was demonstrated for the Chapter 2 model on simulated agents, not for this experiment's model. sample_size - HIGH for N=73; age genuinely absent. All reported parameter means, SDs, ratios, percentages and correlations - HIGH, taken verbatim from Tables 3.1, 3.3, 3.4, 3.5 and section 3.4.1.

---

Study ID `403260e7c8702aba1_s2` · [Open this study on the review website](../index.html#paper/stanley2025b)
