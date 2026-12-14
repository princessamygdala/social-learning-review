# Duff et al. (2026), Study 2 of 2

**The Role of Reinforcement Learning in Pragmatic Reasoning Tasks: Modeling and Validating the Sources of Individual Differences**

Duff, J., Mayn, A., & Demberg, V. (2026). The role of reinforcement learning in pragmatic reasoning tasks: Modeling and validating the sources of individual differences. Open Mind: Discoveries in Cognitive Science, 10, 336-390. https://doi.org/10.1162/opmi.a.341

2026 · peer-reviewed journal · [DOI: 10.1162/opmi.a.341](https://doi.org/10.1162/opmi.a.341)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](duff2026a.md) · Study 2

Tags: preregistered, online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether independently measured sensitivity to negative feedback and persistence in self-directed strategy search predict how often participants make pragmatic target selections in a reference game and how they adapt over trials.

**Study focus (LLM generated):** Pragmatic (Gricean) inference in a reference game modeled as resource-rational strategy adaptation via reinforcement learning; preregistered individual-differences experiment testing whether independently measured negative-feedback strength (F_NEG, Probabilistic Stimulus Selection task) and persistence (Anagram Persistence task) predict pragmatic target selection and adaptation, with the ACT-R model refitted and compared against RSA alternatives

**Task description:** 149 Prolific participants played a 36-trial pictorial reference game (8 simple, 8 complex critical trials, 20 unambiguous fillers), after a brief pre-training as speaker, choosing which of three shape-color icons a participant 'from an earlier study' had intended with a single-feature icon message drawn from a four-message bank, and received correctness feedback after every trial. They then completed Raven's Matrices, the Probabilistic Stimulus Selection task (F_NEG), a novel Anagram Persistence task, the Short Story Task and the Short Grit Scale, and the ACT-R model's population hyper-parameters were refitted to the new accuracy data and compared against alternatives.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self; success/failure of the attempted interpretive strategy, plus trial-wise correctness feedback on whether the chosen referent was the speaker's intended one |
| Target (learns about) | self; the utility of literal vs first-order vs second-order interpretive strategies (depth of reasoning about the fictional speaker) |
| f, model | cognitive architecture (ACT-R) |
| θ, parameters | mu_F_NEG, sigma_F_NEG, mu_persistence, sigma_persistence (population hyper-parameters; ACT-R mechanism settings fixed) |
| Y, fit to | choice behavior (participant-level log-odds of target selection on simple and complex trials in each quarter of the experiment) |

## Computational level

**Players:** Single agent (participant as comprehender), fictional speaker (no live partner; cover story of a prior participant)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Learning strategies, modalities and selection; Language and communication; Strategic and recursive reasoning; Intention and goal inference; Strategy arbitration and selection

**Agent goal:**

- Inference: Inferring which of three icons the purported speaker intended with an ambiguous single-feature message, by reasoning about the messages a literal or first-order speaker would have chosen
- Evaluation: Evaluating the utility of literal, first-order and second-order interpretive strategies from trial-wise correctness feedback and internal success or failure
- Action / policy: Selecting which interpretive strategy to apply on each trial and when to disengage or guess, with individual differences in F_NEG and persistence

**Partner type:** artificial (Messages were attributed to a participant 'from an earlier study' but were experimenter-generated under a four-message bank; no live partner)

**Setting:** online

**Stimuli:** abstract geometric icons (circle/square/triangle in red/green/blue) as referents; single-feature icons as messages; four-message bank (circle, triangle, red, green); trial-wise correctness feedback; Japanese characters (PSS task); five-letter anagrams; Raven's matrices; a Hemingway short story

### Main results and effect sizes

- Accuracy lower on complex than simple critical trials (59.0% vs 69.7%; logistic beta = -0.40 [-0.56, -0.26]) and lower on critical than unambiguous trials (beta = -1.73 [-2.07, -1.46]); simple-trial accuracy rose from 62.9% (first quarter) to 73.7% (last quarter), complex from 55.8% to 59.2% (marginal trial effects 95% HDPI [0.02, 0.05] simple, [0.00, 0.02] complex)
- Correct-response RT medians: simple 3.13 s, complex 3.67 s, unambiguous fillers 1.71 s (log-normal critical vs unambiguous beta = 0.06 [0.04, 0.08]); participants sped up across trials (beta = -0.02 [-0.02, -0.02])
- Persistence (Anagram) predicted critical-trial accuracy, beta = 0.32 [0.08, 0.58]; F_NEG showed a positive trend only, beta = 0.17 [-0.05, 0.40]; condition x persistence trend beta = -0.15 [-0.32, 0.02]; F_NEG x persistence beta = -0.01 [-0.31, 0.30]; no individual-difference effects on RT
- Individual-difference measures: F_NEG and persistence uncorrelated (r = -0.043); Anagram persistence correlated with impossible-Raven's time (r = 0.22) and negatively with Grit (r = -0.19, driven by two outliers; r = -0.11 without them)
- Raven's score predicted reference-game accuracy, beta = 0.47 [0.27, 0.68], more on simple trials (condition x Raven's = -0.19 [-0.34, -0.04]); Short Story Task (Theory of Mind) beta = 0.00 [-0.20, 0.21]; Raven's was itself predicted by F_NEG (beta = 0.14 [0.03, 0.25]), persistence (beta = 0.34 [0.22, 0.45]) and their interaction (beta = 0.16 [0.02, 0.30]); Raven's still predicted residuals of the F_NEG/persistence model (beta = 0.03 vs 0.04 without those predictors)
- Refitted hyper-parameters (Table 6): mu_F_NEG = 9.13 [7.78, 10.49], sigma_F_NEG = 4.67 [3.70, 5.60], mu_persist = 27.50 [25.73, 29.35], sigma_persist = 6.66 [5.70, 7.62]; simulated sample reproduced adaptation in both conditions but over-estimated overall accuracy (simple trials), adaptation strength and the size of individual-difference effects (simulated F_NEG beta = 0.52, persistence beta = 0.79; Table A.5)
- LOO model comparison (Table 7): full ACT-R ELPD_LOO = -2523.97 (SE 82.02) beat A2 fixed-F_NEG (-2678.35), B1 three-type RSA (-3124.59), B2 flexible RSA (-3128.39) and A3 fully-fixed (-3227.52); A1 not reportable (Pareto-k)
- Post-hoc subset of 92 participants who passed the PSS learning criterion (Appendix D): persistence beta = 0.12 [-0.18, 0.42], F_NEG beta = 0.05 [-0.24, 0.34]; unexpected trial x F_NEG = -0.02 [-0.03, -0.00]

**Effect sizes:**

- Standardized log-odds coefficients with 95% HDPIs from Bayesian mixed-effects regressions: persistence beta = 0.32, F_NEG beta = 0.17, Raven's beta = 0.47, condition beta = -0.40; Pearson r among individual-difference measures (r = 0.22, -0.19, -0.043); ELPD_LOO differences between models. No d, eta-squared or R-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (the outcome of one's own strategy execution; in the ACT-R model the reward is an internal signal, positive when a strategy yields a single referent and negative otherwise) [non-social] |
| Source content | outcome (success/failure of the attempted strategy); in this experiment participants additionally received explicit correctness feedback after each trial (whether their choice was the speaker's intended referent), although the fitted ACT-R model is described as learning from the internal success/failure signal only [non-social] |
| Target type | self (the utility of one's own interpretive strategies); the strategies themselves differ only in how deeply they model the speaker, so what is adapted is the depth of mentalizing applied to a fictional speaker [non-social, with a social element] |
| Target content | action/policy (which interpretive strategy to apply) [non-social] |

## Algorithmic level

**Winning model:** Winning model in both LOO comparisons: the full ACT-R model. Interpretation strategies (A) literal, (B) first-order, (C) second-order are production-rule chains; ACT-R utility learning (a temporal-difference variant of reinforcement learning, Fu & Anderson 2006) updates the utility of the production that launched each strategy with a positive reward when the strategy returns a single referent and a negative reward of magnitude F_NEG otherwise; the highest-utility production (plus logistic noise) is selected; the cycle of strategy selection/rejection repeats until success or until internal time exceeds the persistence threshold, at which point the model guesses. Population-level normal hyper-distributions over F_NEG and persistence were fitted. Exact update equation not written in the paper; standard ACT-R/pyactr utility learning reconstructed (labelled reconstruction): U_i(n) = U_i(n-1) + alpha * [R_i(n) - U_i(n-1)], where R_i(n) = reward magnitude minus the time elapsed between production i firing and the reward (footnote 11: 'the length of the temporal offset between rule selection and reward is subtracted from these to yield the discounted reward'). Fixed settings: alpha = 0.2, utility noise scale 0.6, initial utilities for (A)/(B)/(C) = 5.0/-2.5/-5.0, retrieval threshold -1.0, strength of association 3.2, activation noise 0.15.

**Family:** cognitive architecture (ACT-R)

**Family, as the paper names it (from the paper):** ACT-R cognitive architecture with production-rule utility learning (temporal-difference variant of reinforcement learning; Fu & Anderson 2006), population hyper-parameters as normal distributions; alternatives were Rational Speech Act (Bayesian recursive-reasoning) mixture models

**Class:** resource-rational strategy selection: reinforcement learning of the utility of interpretive strategies (depth of reasoning about a speaker), with a time-based persistence threshold for giving up and guessing

**MB / MF / Bayesian:** MF (ACT-R utility learning is model-free reward-based updating of production utilities; the RSA alternatives are Bayesian)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Free (population hyper-parameters fitted by NUTS in pymc to the new data): mu_F_NEG = 9.13 [95% HDPI 7.78, 10.49]; sigma_F_NEG = 4.67 [3.70, 5.60]; mu_persistence = 27.50 [25.73, 29.35]; sigma_persistence = 6.66 [5.70, 7.62] (Table 6). Fixed: utility learning rate alpha = 0.2; utility noise scale 0.6; initial utilities strategy (A) 5.0, (B) -2.5, (C) -5.0; retrieval threshold -1.0; strength of association 3.2; activation noise 0.15. Strength of positive reward not explicitly stated. Individual F_NEG and persistence were not estimated from reference-game data but measured independently (PSS task: F_NEG mean 0.63, SD 0.25; Anagram persistence ratio mean 4.03, SD 2.81). No parameter is social [S]: none.

**Social parameter(s):** None. The two individually varying parameters, F_NEG (strength of negative feedback / penalty for a failed strategy) and persistence (internal-time threshold before guessing), are explicitly domain-general. The social content lies in the strategy set (A literal, B first-order, C second-order reasoning about the speaker) whose utilities are learned, not in any parameter. In the RSA alternatives, the listener-type weights (L0/L1/L2) and the greediness alpha (Gamma a_alpha, b_alpha) describe depth of speaker modeling.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full ACT-R model (F_NEG and persistence both vary across the population) | ACT-R production-rule utility learning (temporal-difference variant of RL) with normal population hyper-distributions | 4 hyper-parameters (mu, sigma for F_NEG and persistence); inferred | ELPD_LOO = -2523.97 (SE 82.02); best |
| (A1) ACT-R with fixed persistence | ACT-R utility learning, only F_NEG varies | 3; inferred | not reported: LOO estimate failed Pareto-k reliability diagnostics (footnote 26) |
| (A2) ACT-R with fixed F_NEG | ACT-R utility learning, only persistence varies | 3; inferred | ELPD_LOO = -2678.35 (SE 74.93) |
| (A3) Fully-fixed ACT-R | ACT-R utility learning, no meaningful population variation | 2; inferred | ELPD_LOO = -3227.52 (SE 33.14) |
| (B1) Three-type RSA (Franke & Degen 2016) | Rational Speech Act mixture model (L0, L1, L2 listener types) with Gamma-distributed greediness alpha | ~5; inferred | ELPD_LOO = -3124.59 (SE 21.35) |
| (B2) Flexible three-type RSA (type weights vary by experiment quarter) | Rational Speech Act mixture model with quarter-specific type weights | ~11; inferred | ELPD_LOO = -3128.39 (SE 20.86) |

**Comparison metric:** Leave-one-out cross-validation: expected log predictive density (ELPD_LOO, PSIS-LOO via arviz) with standard errors; Pareto-k diagnostics used to judge reliability

**Fitting method:** group-level-fit (population hyper-parameters mu and sigma of F_NEG and persistence fitted by Bayesian NUTS sampling in pymc, 10,000 draws, marginalizing over individual participant values via a mixture over a 200-cell simulation grid; individual parameters are not estimated) combined with simulate-and-compare (ACT-R simulations of samples from the fitted population compared with human data)

**Fitted data:** choice behavior (participant-level log-odds of target selection on simple and complex trials in each quarter of the experiment)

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

**Field of study:** Cognitive science

**Method:** online (Prolific) behavioral; computational modeling

**Population:** healthy adults (Prolific, native English speakers) (not reported)

**Sample size:** N = 149 (target 150; one participant's duplicate second session removed) native English speakers recruited on Prolific with at least 95% approval rate; participants below 80% accuracy on unambiguous trials or skipping more than 5 of 10 simple anagrams were excluded and replaced; n = 92 in the Appendix D subset who passed the PSS learning criterion; age and gender not reported

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF, osf.io/56gnf); deviations: the PSS training-criterion exclusion was not applied, random-effects structures were simplified after divergences, and the RT outlier handling was not preregistered

**Code / repository:** not reported

**Limitations (from the paper):**

- as more than 40% of participants in our sample failed this criterion, we decided that it would not be feasible to apply it
- although this departed from the preregistered analysis plan
- our main measure of persistence, from the Anagram Persistence Task, has not previously been validated for this construct
- this is perhaps not as robust a correlation as we might expect ... due to reduced reliability of our Raven's measure, as it was extracted from only one impossible trial
- the model cannot reproduce the observed speedup in responses across the experiment
- even our idealized model expects these effects to be rather small. It may be that we just cannot detect such effects in the presence of realistic noise
- our model ultimately overestimates the differences in response behavior that can be attributed to F NEG and persistence
- the model may be specifically misguided in the relationship it assumes between population-level success on simple trials and on complex trials
- the available task strategies are restricted to global preferences for literal, first-order, or second-order reasoning
- none of the procedures takes into account any differences in prior probability or salience across the referents
- we kept our focus here to a very simple task, which we assume is novel to our participants
- while limiting ourselves to one task does reduce our ability to accurately assess a general task-independent construct, these relationships were not the primary interest of this study
- we suspect that the power reduction from looking at this smaller sample may place us at risk of both Type I and Type II errors

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description (source/target coding is my inference; whether the model reward reflects the external feedback is not stated; MEDIUM); winning_model equation (reconstructed from standard ACT-R utility learning; not written in the paper; MEDIUM); all_models_tested n_params (hyper-parameter counts inferred from Appendix B; MEDIUM); model_params positive reward magnitude (LOW); wc_rule8 (simulation from fitted population compared with data, Figure 14 and Table A.5, no formal PPC statistic; HIGH under 'or equivalent'); eligibility_flag social-context judgment (borderline; MEDIUM); population_age_range (not reported; HIGH that it is absent); outcome_modality (no performance-contingent payment described; base payment not stated; MEDIUM)

---

Study ID `034979572e0a4bbdc_s2` · [Open this study on the review website](../index.html#paper/duff2026b)
