# Schmid & Braun (2025)

**Human intergroup coordination in a hierarchical multi-agent sensorimotor task arises from concurrent co-optimization**

Schmid, G., & Braun, D. A. (2025). Human intergroup coordination in a hierarchical multi-agent sensorimotor task arises from concurrent co-optimization. *Scientific Reports*, *15*, 14849. https://doi.org/10.1038/s41598-025-97574-3

2025 · peer-reviewed journal · [DOI: 10.1038/s41598-025-97574-3](https://doi.org/10.1038/s41598-025-97574-3)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Coordination and an implicit division of labor emerged from individuals each solving their own exploration problem, with no explicit negotiation, and models with directed exploration reproduced this while model-free hierarchical learning did not. Group-level structure can arise as a byproduct of concurrent individual learning rather than requiring a representation of the group.

**Research question (LLM generated):** How groups whose members hold complementary but incomplete information learn to coordinate when nobody can solve the task alone.

**Study focus (LLM generated):** Joint action learning / intergroup sensorimotor coordination / division of labor and specialization in multi-agent coordination

**Task description:** Groups of 8 participants are split into a sensor group (4 players who observe cursor and target but cannot act) and an actor group (4 players who control the cursor but cannot see it). Each player has an unknown movement direction activated by a push-button; the ensemble must learn to coordinate so that the sensor group communicates target information to the actor group, which steers a cursor to the target.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (own subgroup); joint sensorimotor outcomes (cursor/target displacement from combined actions of all group members) |
| Target (learns about) | World; own assigned movement direction and optimal policy for button-press responses |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ρ (sigmoid activation), ε (ε-greedy), α(t) weights on A_t, A_t−1, A_t−2 (0.51, 1.03, 0.89) |
| Y, fit to | choice behavior (button-press timing and patterns) |

## Computational level

**Players:** Multi-agent (8 participants in 2 groups of 4), hierarchical (sensor group leads, actor group follows); 4 independent groups of 8 tested.

**Agent constellation:** Group [medium confidence] (8 players split into two functionally-connected subgroups (sensor group, actor group) coupled by a fixed bipartite information-flow topology; the paper explicitly frames and studies this as a 'hierarchical' two-layer network and extends it via evolutionary simulation to multi-layer network structures. Borderline with Group (within each subgroup, members share a common signal) and with Social structure/hierarchy (paper uses 'hierarchical' throughout, but this is a functional/informational hierarchy of roles, not rank/status), so Network was judged the closest fit given the explicit topology-of-connections framing.)

**Topic (LLM generated):** Social exchange; Sensorimotor coordination; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Predicting the consequence of one's own button press on the shared display (Bayesian belief about one's assigned movement direction) despite noise introduced by other players pressing concurrently and delayed feedback through the other subgroup.
- Action / policy: Deciding on each time step whether to press the button given the current screen state, so that the ensemble's combined presses steer the cursor onto the target.
- Rule acquisition: Acquiring the unknown mapping between one's own button press and its effect (a fixed movement direction of the cursor for actors, of the target sprite for sensors), re-randomized every six trials, plus the higher-level structure of how the sensor and actor groups are coupled, which players were never told.

**Partner type:** human (Seven other real human players (Ulm University students) in the same room, each with a hidden push-button; auditory and visual cues to each other's actions were deliberately removed (headphones, concealed buttons) so partners were known only through their effects on the shared display.)

**Setting:** lab

**Stimuli:** Computer screen displaying cursor sprite and target sprite; push-buttons (binary action); no verbal communication allowed.

### Main results and effect sizes

- Group improvement rate increased significantly over time for both actor and sensor groups (Mann-Kendall: Z = 33.88, p < 10^-50 for actors; Z = 40.71, p < 10^-50 for sensors; Kendall's tau: τ = 0.827 and τ = 0.993 respectively)
- Individual correct response rate showed significant monotonic increase (actors: τ = 0.192; sensors: τ = 0.943)
- Mutual information between target angle and actor decisions increased significantly over time (Z = 39.38, τ = 0.961)
- Action time correlations showed neighborhood relationships: players with similar displacement directions acted more in unison (actors: p = 2.488 × 10^-4; sensors: p = 1.067 × 10^-6)
- Thompson sampling (Bayesian) model and bounded rationality model successfully replicated human behavior; model-free hierarchical RL failed
- Cross-correlation lag between sensor-to-actor responses: 4–5 time steps (500–625 ms) for humans

**Effect sizes:**

- Kendall's τ = 0.827 (actor improvement), τ = 0.993 (sensor improvement), τ = 0.192 (actor individual correct response), τ = 0.943 (sensor individual correct response), τ = 0.961 (mutual information increase). No Cohen's d, r², or β values reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (own subgroup — sensor or actor group of 4 players) [social] |
| Source content | outcome (cursor/target displacement resulting from combined button presses) [non-social] |
| Target type | world (one's own assigned movement direction / displacement contribution) [non-social] |
| Target content | action/policy (mapping from target difference vector angle to optimal button-press policy) [non-social] |

## Algorithmic level

**Winning model:** Thompson sampling (Bayesian); von Mises belief over displacement direction, time-dependent learning rate α(t) = 0.51A_t + 1.03A_{t-1} + 0.89A_{t-2}; sigmoid activation ρ = 2.73; ε-greedy ε = 0.23

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning / Bayesian inference for sensorimotor credit assignment

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- ρ = 2.73 (sigmoid activation function parameter, controls action stochasticity)
- ε = 0.23 (ε-greedy exploration parameter)
- α(t) = time-dependent learning rate: 0.51A_t + 1.03A_{t-1} + 0.89A_{t-2} (weights observations after button press)
- θ_i^g = (μ̂, κ̂) — von Mises mean direction and concentration for each player (updated online)
- R, Θ — resultant vector parameters of Bayesian posterior (updated each trial)
- For bounded rational model: β = 2.3 (inverse temperature / rationality parameter); decision network depth = 4

**Update rule (LLM generated):**

```text
Thompson sampler with von Mises belief over displacement angles: p_{θ_i^g}(ν) = (1/(2π I_0(κ))) e^{κ̂_i^g cos(ν − μ̂_i^g)}; posterior p(μ, κ | R, Θ, T) = e^{κ R cos(Θ − μ)} / (K(R, T) I_0(κ)^T); update of the sufficient statistics from the resultant vector of observations {ψ_t}: a + bi = Σ_{t=1}^{T} α(t) e^{iψ_t}, R = |a + bi|, Θ = atan2(b, a) mod 2π; α(t) = 0.51 A_t + 1.03 A_{t−1} + 0.89 A_{t−2}, A_t ∈ {0,1} the action of the corresponding player at time t [Methods, 'Model details, Model 1: Bayes model', Sci Rep 15:14849, pp. 17-18]
```

**Social term (LLM generated):**

```text
No explicit social term. The observations ψ_t (target-difference angle after the cursor moves) are produced jointly by all group members' button presses, and α(t) = 0.51 A_t + 1.03 A_{t−1} + 0.89 A_{t−2} weights observations by the unit's own recent actions to solve the credit-assignment problem among players [p. 18]
```

**Social parameter(s):** No explicitly designated "social" parameter. The learning rate function α(t) implicitly handles the social credit assignment problem (disentangling own contribution from others' actions), but is not labeled as social by the authors.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Thompson sampling (Bayesian) | Bayesian belief updating | 3 | grid search matching human performance metrics (trajectory length, improvement rate, mutual information) |
| Bounded rational decision network | Information-theoretic bounded rationality | 2 | grid search matching human performance metrics |
| Reinforcement learning (model-free) | Reinforcement learning | not specified | task completion (failed) |
| Perceptron learning (ANN) | Artificial neural network | not specified | task completion (failed) |
| Feudal RL (hierarchical) | Hierarchical reinforcement learning | not specified | task completion (failed without pretraining) |

**Comparison metric:** unavailable; models were compared qualitatively, by a hyperparameter grid search matching simulated to human trajectory length, improvement rate and mutual information. No BIC, AIC or exceedance probability is reported.

**Fitting method:** simulate-and-compare (hyperparameters tuned via grid search to match human performance metrics; parameters θ updated online within simulation)

**Fitted data:** choice behavior (button-press timing and patterns)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (role assignment (sensor vs actor group); movement directions randomized every 6 trials)

**Field of study:** Psychology

**Method:** behavioral

**Population:** undergraduates

**Sample size:** N = 32 (11 female, 21 male); Ulm University students; split into 4 groups of 8 (each group: 4 sensors + 4 actors); ages not reported; compensated 40€ (~4 hours)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization

**Code / repository:** not reported

**Limitations (from the paper):**

- Compared to the number of individual neurons in the brain, the number of players in our game is certainly limited, and it would be great in the future to test much larger groups, possibly in an online setting"
- "we cannot conclude that there may not be more complex models that would allow for concurrent co-optimization as observed in our experiment"
- "Another open question for the future is, whether our setup could generalize to more complex motor coordination tasks and whether groups of humans could solve such tasks beyond simple target reaching

**Future directions (from the paper):**

- Compared to the number of individual neurons in the brain, the number of players in our game is limited, and it would be great in the future to test much larger groups, possibly in an online setting.
- While hierarchical reinforcement learning models failed to complete the task, we cannot conclude that there may not be more complex models that would allow for concurrent co-optimization as observed in our experiment.
- Another open question for the future is whether our setup could generalize to more complex motor coordination tasks and whether groups of humans could solve such tasks beyond simple target reaching.
- A stricter temporal separation between the signals sent by the sensor group and the actions of the actor group might allow hierarchical reinforcement learning algorithms to succeed in our task.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `eligibility_flag`: MEDIUM — borderline social learning; could be classified as sensorimotor joint action coordination rather than social learning
- `model_comparison_metric`: LOW — no formal metric; qualitative comparison only
- `winning_model`: MEDIUM — no formal "winning" designation; Thompson sampling preferred narratively as process model that generalizes
- `social_param`: MEDIUM — no explicit social parameter; the multi-agent credit assignment is handled implicitly
- `effect_size`: MEDIUM — only Kendall's τ values reported; no standardized effect sizes (d, r², β)
- `sample_size` (age): LOW — ages not reported in main text

---

Study ID `a161e0ddcef2f9a88_s1` · [Open this study on the review website](../index.html#paper/schmid2025a)
