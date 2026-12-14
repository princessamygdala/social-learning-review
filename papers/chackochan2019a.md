# Chackochan & Sanguineti (2019)

**Incomplete information about the partner affects the development of collaborative strategies in joint action**

Chackochan, V. T., & Sanguineti, V. (2019). Incomplete information about the partner affects the development of collaborative strategies in joint action. *PLoS Computational Biology*, *15*(12), e1006385. https://doi.org/10.1371/journal.pcbi.1006385

2019 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1006385](https://doi.org/10.1371/journal.pcbi.1006385)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Pairs converge on stable joint strategies even with minimal information, but what they converge on depends on what they can observe: limited information leads to taking turns leading and following, while richer information supports simultaneous mutual adjustment closer to the jointly optimal solution. Collaboration failures may reflect the observability of the partner rather than any unwillingness to cooperate.

**Research question (LLM generated):** Whether the amount of information partners have about each other determines which collaborative strategy a pair settles into.

**Study focus (LLM generated):** Joint action learning / collaboration learning — how dyads develop collaborative movement strategies when information about the partner is incomplete, using a motor version of a battle-of-sexes game.

**Task description:** Two participants (a dyad) were mechanically connected via a virtual spring and performed reaching movements from the same start to the same target, but through different via-points. They could not see or communicate with each other; information about the partner was manipulated across three groups (haptic only, visuo-haptic, partner visible), and participants learned to collaborate over 120 training trials to minimize interaction forces while reaching their own via-point.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner); joint interaction forces and (depending on group) partner cursor position. Source: other / joint. |
| Target (learns about) | Other (partner); partner's motor control strategy/actions. Target: other. |
| f, model | Kalman filter |
| θ, parameters | none fitted to participant data (all model parameters set a priori or hand-tuned to the H group: k, m, b, τ, r, sigma2_x, sigma2_xd, sigma2_f, A_u, Sigma_eps, Sigma_u) |
| θ, social parameter | σ²_f = 4 N² |
| Y, fit to | choice behavior (movement trajectories, interaction forces, leadership indices — qualitative comparison only) |

## Computational level

**Players:** Multi-agent (dyad), symmetric (Player 1 and Player 2 with equivalent but conflicting goals)

**Agent constellation:** Dyadic-interactive (Two real human participants (a dyad) are physically coupled via a virtual spring and jointly, simultaneously control shared movement dynamics with partly conflicting goals; no visual or verbal contact but continuous live mechanical interaction and mutual influence on outcomes.)

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Uncertainty and change; Cooperation, collaboration and coordination; Sensorimotor coordination; Uncertainty and change

**Agent goal:**

- Prediction: Anticipating the partner's forthcoming movement/force contribution on the next trial in order to plan one's own trajectory.
- Inference: Bayesian estimation of the partner's control action and state from haptic interaction force and (depending on group) visual display of the force vector or partner cursor; the model estimates partner actions but not partner goals.
- Action / policy: Learning one's own motor control policy (best response), which converges either on the synchronous Nash-equilibrium strategy or on a sub-optimal alternating leader-follower strategy that minimizes the need to account for the partner.

**Partner type:** human (Real human dyads mechanically connected through a virtual spring; partners could not see each other or communicate, and in the partner-visible group the partner's cursor was continuously displayed.)

**Setting:** lab

**Stimuli:** Haptic interface cursors, via-point circles on screen, interaction force display (VH group) or partner cursor display (PV group), numerical score feedback (0–100)

### Main results and effect sizes

- All dyads converged to stable collaboration strategies over training (significant Time effect on score: F(2,24) = 51, P < 10⁻⁴)
- Dyads with more partner information (PV group) converged faster and closer to optimal Nash equilibrium strategies (significant Group effect on score: F(2,12) = 12, P = 0.0015)
- Less information led to leader-follower role alternation (sub-optimal no-partner strategy); more information led to synchronous behavior (Nash-like; significant Group effect on ΔLI at VP2: F(2,12) = 5.84, P = 0.016)
- Fictitious play model with Bayesian state estimation reproduced experimental patterns across all three information conditions

**Effect sizes:**

- Score: Time effect F(2,24) = 51, Group effect F(2,12) = 12
- Interaction force: Time effect F(2,24) = 37.4
- Min distance from partner VP (Player 1): Time F(2,24) = 40, Group F(2,12) = 7.8, Group×Time F(4,24) = 5.21
- Min distance from partner VP (Player 2): Time F(2,24) = 36.4, Group F(2,12) = 8.9, Group×Time F(4,24) = 4.32
- ΔLI at VP2: Group F(2,12) = 5.84; H vs VH t(7.75) = 2.63, P = 0.03; H vs PV t(7.31) = 3.29, P = 0.01
- (Note: only F-statistics and t-values reported; no standardized effect sizes such as Cohen's d, η², or r² were provided)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (partner in dyad) [social] |
| Source content | action/policy (partner's motor commands inferred through haptic/visual coupling) [social] |
| Target type | other (partner in dyad) [social] |
| Target content | action/policy (partner's control strategy / motor plan) [social] |

## Algorithmic level

**Winning model:** Differential game theory (Nash equilibrium) + Bayesian state estimation (Kalman filter) + fictitious play learning. Linear-quadratic differential game with quadratic cost functionals; state observer extended to estimate partner's control input; iterative fictitious play updates partner model trial-by-trial. Key parameters: spring stiffness k = 150 N/m, mass m = 2 kg, activation time constant τ = 40 ms, effort weight r = 1, sensory noise variances σ²_x = 1.72 mm², σ²_xd = 352 mm²/s², σ²_f = 2² N² (H) or 0.05² N² (VH/PV), Aᵤ = 1, Σε = 1 N².

**Family:** Kalman filter

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Multi-agent optimal control with belief updating (game-theoretic learning)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- k = 150 N/m (spring stiffness)
- m = 2 kg (point mass per player)
- b = 10 N·s/m (viscous damping)
- τ = 40 ms (muscle activation time constant)
- r = 1 (effort-accuracy trade-off weight; only free parameter)
- σ²_x = 1.72 mm² (position sensory noise)
- σ²_xd = 352 mm²/s² (velocity sensory noise)
- σ²_f = 4 N² (force sensory noise, H group) / 0.0025 N² (VH group) [S] — the key social parameter; determines reliability of partner information
- Aᵤ = 1 (partner input smoothness prior)
- Σε = 1 N² (partner input noise prior)
- Σu = 1 N² (motor noise variance)
- Qᵢ(t): state cost matrices (derived from task weights wₚ, wᵥ, wᵥₚ, w_f)
- Rᵢ(t): effort cost matrices (scaled by r)
- Lᵢ(t): feedback controller gains (computed, not fitted)
- Kᵢ(t): Kalman gains (computed, not fitted)

**Update rule (LLM generated):**

```text
Methods, 'State observer and partner model', Eq. 10 (p. 18): x̂⁺_i(t+1) = x̂⁻_i(t+1) + K_i(t+1)·[y_i(t+1) − H_i·x̂⁻_i(t+1)], with prediction Eq. 11: x̂⁻_i(t+1) = A·x̂⁺_i(t) + B_i·u_i(t); applied to the augmented state X_i(t) = [x(t), u_{−i}(t−1)]^T with dynamics Eq. 13: X_i(t+1) = [[A, B_{−i}·A_u], [0, A_u]]·X_i(t) + [[B_i], [0]]·u_i(t) + w_i(t); learning across trials by fictitious play, Eq. 14 (p. 20): [x(t+1); 1] = [[A, B_{−i}·û_{−i}(t)], [0, 1]]·[x(t); 1] + [[B_i], [0]]·[u_i(t) + η_i(t)], 'where û_{−i}(t) is the contribution of the partner, estimated at the previous trial. This augmented dynamics can be used to calculate the optimal control policy by using the LQG algorithm'
```

**Social term (LLM generated):**

```text
Eq. 12 (p. 19): u_{−i}(t+1) = A_u·u_{−i}(t) + ε_{−i}(t), 0 < A_u < 1, ε_{−i}(t) ~ N(0, Σε_{−i}), 'the prior belief that the partner's input is a low-pass filtered Gaussian noise'; the partner's input u_{−i} is estimated by the 'partner' portion of the Kalman gain in Eq. 10 and enters the next trial's controller through û_{−i}(t) in Eq. 14
```

**Social parameter(s):** σ²_f (force sensory noise variance) [S] — determines the reliability of haptic information about the partner's actions; lower values mean more reliable partner information, leading to Nash-like (synchronous) collaboration; higher values lead to sub-optimal leader-follower strategies. Also, the partner model portion of the Kalman filter (Aᵤ, Σε) governs the prior belief about partner's control input smoothness.

**Social parameter, fitted value:** σ²_f = 4 N² = 4

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Nash equilibrium (optimal non-cooperative) | Differential game theory (LQ) | ~10 (physical + noise params; no free cognitive params except r) | qualitative comparison to empirical data |
| No-partner strategy (LQG independent) | Optimal control (LQG) | same physical params | qualitative comparison to empirical data |
| Fictitious play with Bayesian estimation (H condition) | Game theory + Kalman filter | same + sensory noise σ²_f = 4 N² | qualitative comparison |
| Fictitious play with Bayesian estimation (VH condition) | Game theory + Kalman filter | same + sensory noise σ²_f = 0.0025 N² | qualitative comparison |
| Fictitious play with Bayesian estimation (PV condition) | Game theory + Kalman filter | same + partner position visible | qualitative comparison |

**Comparison metric:** Qualitative comparison of simulated vs empirical trajectories, interaction forces, minimum via-point distances, and leadership indices across the three information conditions. No formal quantitative model comparison metric (e.g., BIC, AIC) was used.

**Fitting method:** simulate-and-compare (model parameters were set from physical measurements or biologically motivated values; the model was simulated and qualitatively compared to empirical data patterns; no parameter fitting to behavioral data)

**Fitted data:** choice behavior (movement trajectories, interaction forces, leadership indices — qualitative comparison only)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging). Authors speculatively discuss cerebellum (internal model of dynamics) and superior temporal sulcus (action observation) but provide no neural data.

### Peak coordinates (MNI)

N/A — no neuroimaging conducted

## Study methodology, limitations and future directions

**Study design:** experiment (amount/reliability of information about the partner (Haptic vs Visuo-Haptic vs Partner-Visible groups))

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 30 (15 dyads; 5 dyads per group: H group 25 ± 5 y, 9M + 1F; VH group 24 ± 3 y, 8M + 2F; PV group 24 ± 3 y, 6M + 4F). All right-handed, naive to task, no neurological or motor impairment.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (A differential-game-theory plus Bayesian fictitious-play model predicted that more reliable partner information yields near-optimal (Nash) synchronous collaboration while limited information yields sub-optimal alternating leader-follower roles; simulations across the three information conditions reproduced the observed leadership-index gradient.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Each experimental group involved a total of ten participants, i.e. five dyads. Dyads performance was quite consistent within each group. Nevertheless, due to the limited sample size, the generalizability of the above findings must be taken cautiously."
- "To keep the model simple, as in related studies we only included a large, additive Gaussian noise term. This may have underestimated the between-trial variability."
- "our implementation of fictitious play only uses the most recent estimate of partner's input. This is less robust than estimating the distribution of partner inputs over multiple repetitions"
- "the cost functional used in simulation can be considered as functionally equivalent to the score function used in the experiments" (acknowledging differences between model cost and experimental score)

**Future directions (from the paper):**

- Future experiments, possibly involving generalization to other tasks or interacting with a virtual partner, will be necessary to clarify whether players estimate their partner's goals in more complex forms of interaction.
- Due to the limited sample size, the generalizability of the above findings must be taken cautiously.
- The model can be extended where necessary by using results in differential game theory in which multiplicative noise is used in differential games with both finite and infinite horizon.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — only F-statistics and t-values reported; no standardized effect sizes (Cohen's d, η², etc.)
- model_comparison_metric: LOW — no formal quantitative comparison; purely qualitative
- how_model_fit: MEDIUM — described as simulate-and-compare, but no formal fitting procedure
- data_type_fit_to: MEDIUM — qualitative comparison only, not formal model fitting

---

Study ID `a8a8de79a9824ebef_s1` · [Open this study on the review website](../index.html#paper/chackochan2019a)
