# Konovalov et al. (2026)

**Neural Dynamics of Belief and Value Computations Guiding Strategic Social Decisions**

Konovalov, A., Hu, J., & Ruff, C. C. (2026). Neural dynamics of belief and value computations guiding strategic social decisions. bioRxiv. https://doi.org/10.64898/2026.05.08.723744

2026 · preprint · [DOI: 10.64898/2026.05.08.723744](https://doi.org/10.64898/2026.05.08.723744)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preprint, EEG / eye tracking · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How the belief and value computations assumed by strategic learning models unfold in time in the brain: whether first- and second-order belief updating and value comparison occur simultaneously or sequentially, and how learned action values are converted into choices.

**Study focus (LLM generated):** strategic learning / mentalizing learning: first-order (fictitious play) and second-order (influence) belief updating about a human opponent in a repeated competitive Inspection game, combined with drift-diffusion evidence accumulation for choice; EEG timing of belief updates, value comparison and accumulation

**Task description:** Each EEG participant played 400 trials (8 blocks of 50) of the Inspection game against a real human opponent seated in another room and choosing simultaneously over LAN: the participant chose H or T, the opponent UP or DOWN, and the payoff matrix was mismatched so that the participant won 50 points on H-UP or T-DOWN and 0 otherwise (the opponent won 100 or 25 in the complementary cells). After each choice the opponent's action and the participant's payoff were shown as feedback, points were converted to CHF, and option positions were randomized on every trial.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (human opponent's revealed UP/DOWN choice) and self (own H/T choice history); joint win/loss outcome in points |
| Target (learns about) | other: opponent's next action probability (first-order belief) and the opponent's belief about one's own play (second-order belief) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (first-order/fictitious-play belief update weight), κ (second-order/influence update weight), d (drift-rate scaling), a (boundary separation), τ (non-decision time); starting point fixed at 0.5 |
| Y, fit to | choice behavior and response times (joint likelihood); fitted latent variables then regressed on EEG amplitude |

## Computational level

**Players:** Multi-agent (dyad), asymmetric payoffs (participant vs. human opponent; EEG recorded from one player only; each player's data analyzed as single agent learning about the other)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Strategic and recursive reasoning; Belief and knowledge inference; Competition

**Agent goal:**

- Prediction: Predicting whether the opponent will play UP or DOWN on the next trial (first-order belief P_t+1(UP), updated by the fictitious play update 1{UP} minus P_t(UP) weighted by eta)
- Inference: Inferring the opponent's belief about one's own play (second-order belief Q_t, computed as the inverse of the opponent's assumed choice rule applied to the participant's own choice frequency, with the influence update 1{H} minus Q_t weighted by kappa)
- Evaluation: Evaluating the expected values of options H and T from the current beliefs and payoffs and comparing them (value difference enters the DDM drift rate; chosen value and value difference signals located in the EEG)
- Action / policy: Selecting H or T on each trial via drift-diffusion evidence accumulation on the value difference, producing both the choice and the response time

**Partner type:** human (A real human opponent (another recruited participant) playing simultaneously in a different room over LAN, paid according to performance; participants were assured they faced a real opponent and did not communicate beforehand)

**Setting:** lab

**Stimuli:** abstract letter options (H/T; opponent UP/DOWN), payoff matrix on screen, points feedback (0 vs 50) highlighted in blue

### Main results and effect sizes

- The influence-learning model with a drift-diffusion choice rule (learning-DDM) captured both choices and RTs: in-sample balanced choice prediction accuracy 64% (SD = 9%) per participant; RTs followed the DDM-predicted inverted-U in value difference; posterior predictive simulations matched the data (Fig. 1D).
- Competing models (Q-learning-DDM, fictitious play DDM with kappa = 0, DDM with value difference on the starting point) fit worse by joint choice-RT likelihood and BIC; a softmax influence model gave similar mean choice prediction accuracy (Supplementary Figure 1, not accessible).
- Feedback stage: win vs. loss ERP difference ~200-400 ms after feedback (central positive, parietal negative clusters); the fictitious play update (first-order) showed a negatively signed centroparietal cluster ~100-300 ms peaking ~250 ms; the influence update (second-order) a partially overlapping centroparietal cluster ~250-500 ms (lasting up to ~600 ms); the two updates were temporally distinct from each other and from reward.
- Choice stage (stimulus-locked): signed value difference encoded in a central cluster ~250 ms after option onset; the previous trial's influence update re-emerged in a frontal cluster from ~150 ms; no signal for the previous fictitious play update and no next-trial value signals during feedback (p > 0.05).
- Response-locked: chosen-option value encoded in a central cluster with an accumulation-to-bound pattern (values diverging ~-400 to -200 ms and converging at response); DDM-simulated accumulation traces correlated positively with a centroparietal cluster and negatively with a centrofrontal cluster on odd trials, and the regression trained on odd trials predicted the even-trial EEG trace in the 5 peak centroparietal electrodes.
- Gamma-band (30-60 Hz) dWPLI coherence between the central chosen-value cluster and the parietal accumulation cluster ~100-400 ms before response was significant across participants and correlated negatively with individual winning rate (r = -0.41) and with the influence parameter kappa (r = -0.32), not with eta (r = 0.14); the authors call this analysis exploratory and underpowered.

**Effect sizes:**

- r = -0.41 (dWPLI coherence vs. individual performance, t(37) = -2.7); r = -0.32 (coherence vs. influence parameter kappa, t(37) = -2.1); r = 0.14 (coherence vs. fictitious play parameter eta, n.s.); model in-sample balanced choice accuracy 64% (SD 9%). No effect sizes reported for the EEG cluster GLMs (cluster-permutation p values only) or for the BIC model comparison (numbers only in an inaccessible supplementary figure).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (human opponent, choice revealed at feedback) and self (own choice history); the win/loss outcome each trial is jointly produced (**joint**) by both players' choices [social] |
| Source content | action/policy (opponent's UP/DOWN choice; own H/T choice); outcome (non-social: 0 or 50 points) [social] |
| Target type | other (opponent) [social] |
| Target content | action/policy (subjective probability that the opponent plays UP next trial) and state (mental state: second-order belief, i.e. the opponent's belief about the participant's play) [social] |

## Algorithmic level

**Winning model:** Influence model + DDM (learning-DDM): 5 participant-level parameters (eta, kappa, d, a, tau). Reconstructed from the Methods prose because the equations were lost in text conversion: P_{t+1}(UP) = P_t(UP) + eta * (1{UP} - P_t(UP)) [fictitious play update] combined with kappa * (1{H} - Q_t) [influence update; sign/scaling of this term not verifiable], truncated to [0,1]; Q_t = second-order belief = inverse of the opponent's assumed DDM choice rule with the same drift scaling d; V_H and V_T = expected values of H and T under P_{t+1}(UP) (participant earns 50 on H-UP or T-DOWN, 0 otherwise); drift rate v_t = d * (V_H - V_T); DDM with boundary separation a, fixed unbiased starting point (0.5), non-decision time tau; fitted by MLE on joint choice-RT likelihood (RWiener). Mean fitted parameter values not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Influence learning model (Hampton et al., 2008; delta-rule updating of first- and second-order beliefs) coupled to a drift-diffusion model (RL-DDM style)

**Class:** strategic belief updating / mentalizing-based learning about an opponent with an evidence-accumulation choice rule

**MB / MF / Bayesian:** MB (belief-based influence learning over the opponent's policy, i.e. model-based mentalizing; DDM choice rule)

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- eta [S]: weight of the first-order (fictitious play) belief update, 1{UP} - P_t(UP); kappa [S]: weight of the second-order (influence) belief update, 1{H} - Q_t; d: drift-rate scaling multiplying the H-T value difference, also used in the inverse choice function that yields the second-order belief Q_t; a: DDM boundary separation; tau: DDM non-decision time; starting point fixed at 0.5. Fitted individually by MLE (random grid of 250,000 parameter sets, top 10 as starting points for gradient optimization with optim in R). Mean fitted values: not reported in the main text; no supplement accessible.

**Update rule (LLM generated):**

```text
The display equations are images that were dropped from the local .txt (no PDF of this preprint is in papers/), so only the inline verbatim terms are available: '(1 {UP} − P (UP)) as the fictitious play update on trial t, (1 {H} − Q_t) as the influence update on trial t' (Methods, 'Computational model'). The prose defines the update as: 'P_{t+1}(UP) is the subjective probability (belief) that the opponent will play UP on the subsequent trial; P_t(UP) is the same (cached) belief for the current trial; 1 {UP} is an indicator function that is equal to 1 if the opponent played UP on the current trial and 0 otherwise; 1 {H} is the indicator for the participant's choice on the current trial (= 1 if H, 0 otherwise); η is the participant-level parameter that reflects the strength of the first-order (fictitious play) belief update; κ is the participant-level parameter that reflects the strength of the second-order (influence) belief update. P_t is truncated to [0,1]'; 'Q_t is the second-order belief computed as an inverse of the opponent's assumed DDM-based choice rule', with drift-rate scaling d.
```

**Social term (LLM generated):**

```text
The social (mentalizing) term is the influence update (1 {H} − Q_t) weighted by κ, where Q_t is the second-order belief about what the opponent believes the participant will do, 'computed as an inverse of the opponent's assumed DDM-based choice rule' (Methods, 'Computational model'); the first-order term is (1 {UP} − P_t(UP)) weighted by η. Mean fitted values are not reported; κ correlated with centroparietal gamma coherence (r = −0.32).
```

**Social parameter(s):** kappa: weight of the influence (second-order) update, i.e. how strongly the participant assumes that their own choice frequency shifts the opponent's belief and therefore the opponent's next action; eta: weight of the first-order update tracking the opponent's choice frequency. kappa correlated negatively with central-parietal gamma coherence (r = -0.32).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Influence model + DDM (drift rate = d * value difference); winning | influence learning (first- and second-order belief update) + DDM | 5 | joint choice-RT likelihood, BIC; posterior predictive checks; 64% balanced choice accuracy |
| Fictitious play + DDM (kappa = 0) | first-order belief update + DDM | 4 | joint choice-RT likelihood, BIC (worse fit; numbers in inaccessible Supplementary Figure 1) |
| Q-learning + DDM | Q-learning + DDM | not reported | joint choice-RT likelihood, BIC (worse fit; numbers in inaccessible Supplementary Figure 1) |
| Influence model + DDM with value difference modulating starting point instead of drift rate | influence learning + DDM (starting-point bias) | not reported (presumably 5) | joint choice-RT likelihood, BIC (worse fit) |
| Influence model + softmax choice rule (standard Hampton/Hill model) | influence learning + softmax | not reported | choice prediction accuracy only (similar to winning model); not compared by likelihood because likelihoods condition on different data |

**Comparison metric:** BIC and joint choice-RT likelihood among DDM-based models; choice prediction accuracy (in-sample, balanced) for the comparison with the softmax influence model

**Fitting method:** individual-level-fit (MLE per participant)

**Fitted data:** choice behavior and response times (joint likelihood); fitted latent variables then regressed on EEG amplitude

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no fMRI). EEG: model-based full-map sensor-level GLM with trial-by-trial model regressors (value difference, chosen value, fictitious and influence updates) and cluster-based permutation correction; win vs. loss permutation t-test; regression of EEG on DDM-simulated accumulation traces with odd/even-trial cross-validation; dWPLI gamma-band phase-coupling between electrode clusters

**Analysis type:** both (whole-scalp sensor-level cluster-permutation GLMs; coherence and out-of-sample accumulation analyses restricted to peak electrode clusters selected from the whole-scalp results)

**Contrasts:**

- Win (50) vs. loss (0) at feedback: central positive / parietal negative clusters ~200-400 ms
- Fictitious play update (first-order) at feedback: negative centroparietal cluster ~100-300 ms, peak ~250 ms
- Influence update (second-order) at feedback: separate centroparietal cluster ~250-500 ms
- Signed value difference (H-T) at option onset: central cluster ~250 ms
- Previous-trial influence update at option onset: frontal cluster from ~150 ms
- Chosen-option value, response-locked: central cluster, accumulation-to-bound from ~-400 ms
- DDM-simulated accumulation trace, response-locked: positive centroparietal cluster (CPP-like), negative centrofrontal cluster
- Gamma (30-60 Hz) dWPLI between central and parietal clusters, -400 to -100 ms: negative correlation with winning rate (r = -0.41) and kappa (r = -0.32)

**Key regions:** Sensor-level EEG only, no source localization: centroparietal electrodes for first- and second-order belief updates at feedback (sequential timing); central electrodes for reward outcome, value difference and chosen value; frontal electrodes for re-activation of the previous influence update at choice; centroparietal positive cluster (CPP-like) tracking DDM accumulation; central-parietal gamma coherence related to performance and kappa. The authors relate these to dmPFC (fictitious play), TPJ (influence) and vmPFC/nucleus accumbens (reward/value) only by reference to prior fMRI work.

### Peak coordinates (MNI)

N/A (no neuroimaging coordinates: EEG sensor-level analysis without source localization; electrode clusters shown only as topographic maps in Figures 2-5)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** EEG (128-channel, 500 Hz) with eye tracking; behavioral (choices and response times)

**Population:** healthy adults (mean 25 years (SD 2.7); range not reported)

**Sample size:** N = 84 recruited (42 EEG participants, 42 human opponents in a separate room); EEG participants 17 female, mean age 25 years (SD 2.7), right-handed; 2 pairs excluded for a data encoding error and 1 EEG participant for artifacts; N = 39 in the EEG analyses (behavioral N after exclusions presumably 40, not stated explicitly)

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Although we could not directly link our activations to specific brain areas
- we cannot localize this activity to specific cortical areas (sensor-level EEG)
- we acknowledge that this [coherence] analysis is somewhat underpowered and therefore consider these results exploratory
- a notable difference is the sign of the correlation, higher coherence is associated with lower individual performance
- this [accumulation] signal may partly reflect amplitude changes associated with motor responses
- these findings are consistent with functional coupling between the selected electrode clusters but do not establish directionality or causal information transfer and require further research

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- winning_model (MEDIUM: exact belief-update equation, especially the sign and any extra scaling of the kappa influence term, and the exact inverse-DDM form of Q_t could not be read; equations dropped by text conversion, no PDF or supplement available); all_models_tested n_params (LOW for Q-learning, starting-point and softmax variants: not stated); model_comparison results (MEDIUM: BIC numbers only in inaccessible Supplementary Figure 1); model_params fitted means (cannot_find); sample_size behavioral N (MEDIUM: 40 inferred from 42 minus 2 excluded pairs, not stated); analysis_type (MEDIUM: 'both' chosen because whole-scalp GLMs are followed by cluster-restricted coherence and cross-validation analyses); model_mb_mf (MEDIUM: influence learning is not RL in the strict MB/MF sense; classed MB because it learns a model of the opponent's policy); wc_rule3 (MEDIUM: simulations reported only post-fit for posterior predictive checks and accumulation traces, none before fitting); wc_rule10 (MEDIUM: OSF link https://osf.io/rfaej given but contents not verified); learning_mode source type (MEDIUM: both other and self are sources because the influence update uses the participant's own choice)

---

Study ID `a7804c989bc00ab79_s1` · [Open this study on the review website](../index.html#paper/konovalov2026a)
