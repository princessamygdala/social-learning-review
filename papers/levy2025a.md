# Levy et al. (2025)

**No Evidence for Cost-Benefit Arbitration Between Social Learning Strategies**

Levy, A., Roberts-Gaal, X., & Cushman, F. (2025). No evidence for cost-benefit arbitration between social learning strategies. Proceedings of the Annual Meeting of the Cognitive Science Society, 47, 4768-4774. https://escholarship.org/uc/item/6gs0v9rs

2025 · peer-reviewed conference proceedings (Proceedings of the Annual Meeting of the Cognitive Science Society, vol. 47; the eScholarship record states 'Peer reviewed'). Not a journal article, preprint, thesis, or book chapter.

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, preprint, EEG / stimulation / hyperscanning · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether people treat goal emulation as costlier than policy imitation and arbitrate between these observational learning strategies by weighing costs and benefits, adopting emulation more when the reward at stake is higher.

**Study focus (LLM generated):** Arbitration between social learning strategies during observational learning: whether people trade off goal emulation (Bayesian inference of the mentor's goal / the currently valuable state) against policy imitation (copying the mentor's action) according to resource-rational cost-benefit considerations, tested by manipulating the reward at stake.

**Task description:** Participants played an observational-learning extension of a two-step bandit, framed as a fishing game in which three boats lead probabilistically to three types of fish and only one fish type is valuable on a given trial, changing every 6-7 trials. On ~65% of trials ('observe' trials) participants watched a virtual mentor, said to always know the valuable fish, choose between two available boats, and on ~35% ('play' trials) they chose a boat themselves without immediate feedback; half the blocks were marked 'festival days' on which the valuable fish was worth ten times as much.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (virtual mentor); the mentor's observed boat choice, interpreted against the set of boats available to the mentor on that trial |
| Target (learns about) | world / other's goal; which fish (end state) is currently valuable, which under the task's stipulation of an always-optimal mentor is equivalent to the mentor's goal |
| f, model | hidden Markov or change-point model |
| θ, parameters | λ (persistence prior), β (shared inverse temperature), ω (emulation weight) |
| Y, fit to | choice behavior (boat choices on play trials). No response times, ratings, or neural data were fitted. A separate logistic mixed-effects model was fitted to the binary emulation-vs-imitation choice on diagnostic critical trials. |

## Computational level

**Players:** Single agent (participant), dyadic observation of one virtual mentor (computer-controlled, scripted always-optimal). No real human partner and no reciprocal interaction; the mentor never responds to the participant.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Uncertainty and change; Strategy arbitration and selection; Emulation; Imitation; Observational learning; Intention and goal inference; Uncertainty and change

**Agent goal:**

- Inference: Inferring which of three fish types is currently valuable (the mentor's goal) from the mentor's boat choices interpreted against the boats available to the mentor on that trial, via sequential Bayesian updating with a change-probability parameter lambda.
- Action / policy: Selecting which available boat to take on play trials, either by planning through the known transition structure toward the inferred valuable fish (emulation) or by copying the mentor's previous boat choice (imitation), with a mixture weight omega (and, in the tested stakes-dependent models, separate weights for high and low stakes).

**Partner type:** artificial (A virtual fishing mentor described as always knowing the valuable fish and always choosing the best available boat; computer-generated and scripted to be optimal, with no reciprocal interaction.)

**Setting:** online

**Stimuli:** Cartoon fishing boats and three types of fish; on-screen transition structure (boat-to-fish probabilities); points/coins with an end-of-block monetary conversion; 'festival day' framing cues (pink decision-screen frame, festival icons, festival information screen) marking high-stakes blocks.

### Main results and effect sizes

- Among single-process models, goal emulation fit participants' choices better than either imitation model (Model 1 emulation iBIC = 15101.56 vs Model 2 RL imitation iBIC = 15961.37 and Model 3 one-step imitation iBIC = 16671.02)
- The stakes-independent mixture of goal emulation and one-step imitation was the best-fitting model overall (Model 6: iBIC = 14670.31, NLL = 6830.86), beating all single-process models and both mixtures involving RL imitation
- Contrary to the hypothesis, stakes-dependent mixtures did not beat stakes-independent ones once parameters were penalized (Model 5 iBIC = 15209.33 > Model 4 iBIC = 15106.47; Model 7 iBIC = 14795.21 > Model 6 iBIC = 14670.31), although Model 7 had the lowest raw negative log-likelihood (6808.98)
- Fitted mixture weights did not differ between high- and low-stakes blocks (Model 5: omega_low = 0.64 +/- 0.11, omega_high = 0.65 +/- 0.11; Model 7: omega_low = 0.64 +/- 0.13, omega_high = 0.63 +/- 0.14)
- On diagnostic critical trials, choices were more consistent with emulation than with imitation (mean proportion emulation-based = 0.62, median = 0.75)
- Logistic mixed model with stakes as sole predictor and by-participant random intercepts and slopes found no effect of stakes on emulation-based choice (unstandardized beta = -0.02, SE = 0.12, z = -0.20)
- A priori simulations (250 runs of a 150-trial study per parameter/volatility/uncertainty cell) showed an inverted-U relation between volatility and the emulation-minus-RL-imitation reward difference, with emulation ahead only at moderate volatility (0.1-0.2), a monotonic negative volatility relation for emulation minus one-step imitation, and a growing emulation advantage as the environment became more deterministic
- Simulations of the critical sequences confirmed that the emulation model predicts the 80% action and both imitation models predict the 20% action, for all values of alpha and all 0.5 < lambda < 1

**Effect sizes:**

- No standardized effect sizes (Cohen's d, r, eta-squared, R-squared, odds ratio, Bayes factor) are reported anywhere in the paper. The quantitative estimates given are: stakes effect on emulation-based choice, unstandardized logistic-regression beta = -0.02, SE = 0.12 (test statistic z = -0.20); mixture weight estimates omega_low = 0.64 +/- 0.11 and omega_high = 0.65 +/- 0.11 (Model 5) and omega_low = 0.64 +/- 0.13 and omega_high = 0.63 +/- 0.14 (Model 7); mean proportion of emulation-based choices on critical trials = 0.62 (median = 0.75); model-fit indices iBIC and NLL for all seven models (see all_models_tested). The central claim is a null, and no equivalence test or Bayes factor quantifying evidence for the null is reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a virtual, computer-controlled 'fishing mentor' who always knows the valuable fish and picks the best available boat) [social] |
| Source content | action/policy (the boat the mentor chooses, evaluated relative to the boats that were available to the mentor on that trial) [social] |
| Target type | world (which of three end states is currently valuable) AND other (the mentor's goal/desire). The formal model updates a posterior over which world state is valuable, but because the mentor is stipulated to always choose optimally, that world state is identical to the mentor's goal, and the authors describe the process as 'inferring and replicating the mentor's intentions'. Coded primarily as world, flagged as jointly a social target. See flagged_fields. [non-social/social; JOINT-AMBIGUOUS] |
| Target content | state (world state: identity of the valuable fish; equivalently the mentor's desired outcome). No learning about the transition structure is required, as it is shown to participants. [non-social/social] |

## Algorithmic level

**Winning model:** Model 6: stakes-independent mixture of Bayesian goal emulation and one-step imitation (lambda, beta, omega; 3 free parameters). P(a) = omega * P_em(a) + (1 - omega) * P_im(a), where P_em comes from softmax over Q_em(a) = P_t' * T(a) with P_t the sequential-Bayesian posterior over which state is valuable under a lambda-weighted persistence prior, and P_im comes from softmax over one-step imitation values (value 1 for the mentor's previous-trial action, 0 otherwise). A single inverse temperature beta is shared across both routes.

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Sequential Bayesian belief updating over a discrete latent state (with a lambda-parameterized state-persistence prior) combined with a memoryless value-assignment imitation rule, mixed as a weighted sum of the two routes' softmax choice probabilities. The rejected mixtures instead paired the Bayesian emulator with a Rescorla-Wagner-style RL imitation updater (learning rate alpha).

**Class:** Goal/intention inference from observed action combined with policy copying, arbitrated by a fixed weighting of the two routes for action selection; i.e. inverse-planning-style inference of another agent's desired outcome pitted against direct behavioral copying.

**MB / MF / Bayesian:** Hybrid, best described as Bayesian model-based emulation mixed with a memoryless imitation heuristic. The authors explicitly frame emulation as the social analogue of model-based control and imitation as the analogue of model-free control, but the winning model's imitation route is a one-step copy rule with no value learning at all, not a model-free RL learner; the model-free RL imitation route (Models 2, 4, 5) lost the comparison. No arbitration/meta-control controller was fitted, only a fixed mixture weight.

**Learning algorithm class (LLM generated):** hybrid RL (Bayesian state inference + copy heuristic)

**Parameters** ([S] marks a social parameter):

- lambda: probability that the valuable state persists from the previous trial (sets the Bayesian prior; free parameter; fitted value NOT reported). beta: softmax inverse temperature, shared across both routes in the mixture models rather than fitted separately (fitted value NOT reported). omega [S]: weight of goal emulation relative to policy imitation in the mixed choice probability (fitted value for the winning Model 6 NOT reported; reported only for the stakes-dependent models: Model 5 omega_low = 0.64 +/- 0.11, omega_high = 0.65 +/- 0.11; Model 7 omega_low = 0.64 +/- 0.13, omega_high = 0.63 +/- 0.14). alpha: RL imitation learning rate, present only in the losing Models 2, 4, 5 (fitted value NOT reported). No fitted parameter means, medians, or distributions are reported for any parameter of the winning model.

**Update rule (LLM generated):**

```text
P_t(s_i = s_v | a) = P(a | s_i = s_v) ⋅ P_t'(s_i = s_v) / Σ_j P(a | s_j = s_v) ⋅ P_t'(s_j = s_v), with prior P_t'(s_i = s_v) = λ ⋅ P_{t−1}(s_i = s_v) + (1 − λ) ⋅ Σ_{j≠i} P_{t−1}(s_j = s_v) / 2; Q_t^em(a) = P⃗_t^⊤ ⋅ T⃗(a); softmax with β (Model 1: Goal Emulation, 'Computational Models'); mixture: P_t(a) = ω ⋅ P_t^em(a) + (1 − ω) ⋅ P_t^im(a) (Mixture Models, Model 4/6)
```

**Social term (LLM generated):**

```text
P(a | s_i = s_v) is the likelihood of the mentor's observed action a given that state s_i is valuable (always 0 or 1, as the mentor is always correct), entering the Bayesian update above; the imitation route P_t^im(a) applies a softmax to values of 1 for the action the mentor chose on the previous trial and 0 otherwise (Model 3); ω weights emulation vs imitation in P_t(a) = ω ⋅ P_t^em(a) + (1 − ω) ⋅ P_t^im(a)
```

**Social parameter(s):** omega [S] - the mixture weight giving the relative contribution of goal emulation (inferring the mentor's goal) over policy imitation (copying the mentor's action) to the participant's choice. In the stakes-dependent variants it splits into omega_high and omega_low, the parameters that would have carried a cost-benefit arbitration effect had one existed; they did not differ. lambda [S, indirect] governs how strongly the participant's belief about the mentor-signalled valuable state persists across trials, but it describes environmental volatility rather than a social process.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Goal Emulation | Sequential Bayesian belief updating over the valuable state, softmax choice | 2 | NLL = 7194.28; iBIC = 15101.56 |
| Model 2: Reinforcement Learning Imitation | Rescorla-Wagner-style value update on the mentor's chosen (+1) and unchosen (-1) actions, softmax choice | 2 | NLL = 7568.10; iBIC = 15961.37 |
| Model 3: One-step Imitation | Memoryless copy rule (previous mentor action = 1, all others = 0), softmax choice | 1 | NLL = 8182.05; iBIC = 16671.02 |
| Model 4: Stakes-independent mixture of goal emulation and RL imitation | Weighted mixture of Bayesian emulation and RL imitation choice probabilities | 4 | NLL = 7049.58; iBIC = 15106.47 |
| Model 5: Stakes-dependent mixture of goal emulation and RL imitation | Weighted mixture of Bayesian emulation and RL imitation, separate weights per stakes level | 5 | NLL = 7043.22; iBIC = 15209.33 |
| Model 6: Stakes-independent mixture of goal emulation and one-step imitation (WINNING MODEL by iBIC) | Weighted mixture of Bayesian emulation and one-step imitation choice probabilities | 3 | NLL = 6830.86; iBIC = 14670.31 (lowest of all seven) |
| Model 7: Stakes-dependent mixture of goal emulation and one-step imitation | Weighted mixture of Bayesian emulation and one-step imitation, separate weights per stakes level | 4 | NLL = 6808.98 (lowest raw NLL); iBIC = 14795.21 |

**Comparison metric:** Integrated Bayesian Information Criterion (iBIC), which integrates over individual-level parameters to penalize group-level complexity (following Charpentier et al., 2020 and Huys et al., 2011). Raw negative log-likelihood is also reported alongside iBIC for all seven models. No exceedance probabilities, protected exceedance probabilities, or cross-validation are reported.

**Fitting method:** Hierarchical Bayesian, individual-level fit with group-level priors: individual parameters modeled as samples from a population-level Gaussian, with group-level parameters estimated by Expectation-Maximization with a Laplace approximation, minimizing negative log-likelihood. Separately, extensive simulate-and-compare work was done before fitting (250 simulations of a 150-trial study per volatility x uncertainty x parameter cell, plus simulations of the diagnostic critical sequences), but that simulation was used for task design and a priori prediction rather than for fitting.

**Fitted data:** choice behavior (boat choices on play trials). No response times, ratings, or neural data were fitted. A separate logistic mixed-effects model was fitted to the binary emulation-vs-imitation choice on diagnostic critical trials.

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The behavioral analogue of a contrast is the high-stakes vs low-stakes comparison of emulation-based choice on diagnostic critical trials (beta = -0.02, SE = 0.12, z = -0.20
- null).

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology, Neuroscience

**Method:** behavioural (online); jsPsych task administered to Prolific participants. No neuroimaging, EEG, TMS, or hyperscanning.

**Population:** Healthy adults from the general online population (US-based Prolific workers). No clinical, developmental, or comparative sample. (18-45 years (M = 31.61, SD = 7.48), reported for the 300 recruited participants)

**Sample size:** N = 300 US-based Prolific participants recruited (39% female; age range 18-45, M_age = 31.61, SD_age = 7.48); final analyzed N = 226 after preregistered exclusions of 25 participants with accuracy < 0.45, 44 who failed comprehension checks more than twice, and 5 whose data were lost to a server malfunction. Sample size was set by a power analysis on a pilot indicating 90% power at N = 240 to detect a stakes effect on critical-trial choice; the realized analyzed sample (226) falls below that target because the preregistered exclusions removed more participants than planned (stated in the paper's footnote 2).

**Publication type:** peer-reviewed conference proceedings (Proceedings of the Annual Meeting of the Cognitive Science Society, vol. 47; the eScholarship record states 'Peer reviewed'). Not a journal article, preprint, thesis, or book chapter.

**Preregistered:** Yes - preregistered at https://aspredicted.org/qyy3-vvfd.pdf, covering sample size, data processing details, exclusion criteria, and the main analysis. The preregistration itself was not retrieved or read during this extraction; only the paper's description of it.

**Code / repository:** not reported

**Limitations (from the paper):**

- One potential reason, though in our view a less plausible one, is that cognitive meta-control only applies to individual learning strategies but not to social learning
- an alternative, plausible explanation for our results is the differences between classic reinforcement learning tasks and the observational learning task used in this study - in the present experiment, the transition structure is simple and transparent to the participants, leaving only the reward structure of the environment to be learned from the choices of others
- considering that people may engage in simple mental state inferences without exerting effort, it is plausible that inferring the mentor's desires from their choices in our task is not sufficiently costly to require arbitration via a meta-control mechanism
- future work can use a two-step task that makes inference of the mentor's goal more cognitively demanding (for example, by introducing a more complex reward structure), or make planning according to this goal more complex (for example, by making the transition structure less obvious), and such conditions might make goal emulation too complex to implement when the stakes are low, enhancing the effectiveness of the stakes manipulation
- the pre-registered exclusion criteria ended up excluding more participants than planned (footnote 2).

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description target type/content (MEDIUM): the emulation model formally updates a posterior over which world state is valuable, but the mentor is stipulated to always choose optimally so that state is identical to the mentor's goal, and the authors describe participants as 'inferring and replicating the mentor's intentions'; coded as world with a joint social reading flagged rather than forced to one side. | model_mb_mf (MEDIUM): the paper draws the model-based/model-free analogy explicitly in prose, but the winning model's imitation route is a memoryless copy rule with no value learning, so 'MF' is the authors' framing rather than a property of the fitted component. | model_params fitted values (HIGH confidence that they are absent, LOW confidence in any characterization of their magnitude): no fitted lambda, beta, or alpha is reported for any model, and no omega is reported for the winning Model 6. | wc_rule8 = Partial (MEDIUM): no posterior predictive check simulating from the fitted winning model is reported; what the paper does instead is generate a priori diagnostic predictions from the model classes via simulation and then test participants' critical-trial behavior against them, which is falsification-oriented validation but not the standard rule-8 procedure. | publication_type (HIGH): conference proceedings, which does not map cleanly onto the schema's four options. | effect_size (HIGH): confirmed that no standardized effect size appears in the text; only unstandardized beta, SE, and z. | doi (HIGH): confirmed absent; the eScholarship permalink is given in its place. | sample_size demographics (MEDIUM): the 39% female figure and age statistics are stated for the 300 recruited participants; the paper does not re-report demographics for the analyzed 226.

---

Study ID `f32a99106dd9015b2_s1` · [Open this study on the review website](../index.html#paper/levy2025a)
