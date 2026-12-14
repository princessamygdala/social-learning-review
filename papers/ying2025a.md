# Ying et al. (2025)

**Adaptive social learning using theory of mind**

Ying, L., Truong, R., Tenenbaum, J. B., & Gershman, S. J. (2025). Adaptive social learning using theory of mind. *Proceedings of the Annual Meeting of the Cognitive Science Society (CogSci 2025)*.

2025 · conference paper (peer-reviewed conference proceedings — cogsci 2025)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Choosing between observing someone else and working things out alone is itself a decision guided by inferences about the other's mind. Accounts in which the observer treats the demonstrator as a goal-directed planner track when people choose to watch, while accounts that copy without inferring intent do not.

**Research question (LLM generated):** Whether people decide when to learn from another agent by reasoning about what that agent knows and wants, weighing the expected benefit of watching against its cost.

**Study focus (LLM generated):** Adaptive social learning — how humans balance social learning (observing others) vs. non-social learning (self-exploration) using Theory of Mind to estimate the relative utility of each strategy.

**Task description:** In a two-player treasure hunt game, participants (red agent) must find a hidden object (amulet from a wizard) to pass a barrier and reach a goal treasure chest. At each step, participants choose to either observe an expert NPC (blue agent) for one step at low cost, or move themselves at higher cost.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (expert NPC agent); observed goal-directed actions/trajectory |
| Target (learns about) | World; environmental state (which wizard has the amulet) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | β (policy temperature / action optimality); observation cap fixed at 15 steps |
| θ, social parameter | Bayesian ToM inference over other agent's goal P |
| Y, fit to | Choice behavior (number of observation steps per trial) |

## Computational level

**Players:** Single agent (participant), single target (NPC expert agent)

**Agent constellation:** Dyadic-observation (Participant (red agent) can choose to passively observe a single NPC 'expert' agent (blue) moving in the shared environment; the NPC's behavior is not affected by and does not respond to the participant's actions/observations (explicitly stated that one agent's actions do not affect the other's game state).)

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Individual versus social learning trade-off; Copy strategies; Intention and goal inference

**Agent goal:**

- Inference: Inferring which of the three treasure chests the NPC is heading for, and hence which wizard holds the amulet, by inverting a rational-planning model of its observed trajectory.
- Evaluation: Comparing the expected utility of observing for one more step (low cost, uncertain information gain) against the utility of moving oneself (higher cost, direct progress).
- Action / policy: Choosing at each timestep between the observe action and one of four movement actions.
- Simulation / planning: Simulating the NPC's future path under each candidate goal to estimate how informative further observation will be, and A*-planning one's own remaining route under the resulting beliefs.

**Partner type:** artificial (The blue agent is a scripted NPC expert (A* planner with full knowledge of the amulet location); participants know it is an in-game agent, not another person.)

**Setting:** online

**Stimuli:** Grid-world maze with treasure chests (A, B, C), colored barriers (red, blue), wizards; 54 stimuli (27 maps x 2 goal variants)

**Keywords:** social learning, Theory of Mind, decision making, social cognition, utility maximization

### Main results and effect sizes

- Rational Mentalizing model correlated strongly with human observing behavior (r = 0.83, 95% CI [0.68, 0.98])
- Social Mentalizing model: r = 0.28, 95% CI [0.02, 0.54]
- Rational Non-Mentalizing model: r = 0.20, 95% CI [-0.06, 0.47]
- Naive Observer model: r = -0.16, 95% CI [-0.42, 0.11]
- Rational Mentalizing model matched human average steps (37.24 vs 37.89) and cost (76.72 vs 77.43)

**Effect sizes:**

- r = 0.83 (95% CI [0.68, 0.98]) for Rational Mentalizing model vs. human behavior; split-half human reliability r = 0.80

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (NPC agent / expert blue agent) [social] |
| Source content | action/policy (observed navigation trajectory) [social] |
| Target type | world (environmental state — which wizard holds the amulet) [non-social] |
| Target content | state (world state — amulet location) [non-social] |

## Algorithmic level

**Winning model:** Rational Mentalizing model (Bayesian ToM + utility maximization; β temperature parameter; A* planner)

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / inverse planning / utility maximization

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- β (action optimality / softmax temperature) — no fitted value reported
- Observation cap: 15 steps per trial (fixed, not fitted)
- Cost function C(Obs) vs C(Act) — not explicitly parameterized beyond game design

**Update rule (LLM generated):**

```text
P(g_i, b_i^{0:T} | a_i^{1:T}) ∝ Σ_{s_{0:T}} P(g_i) P(s_0) P(b_i^0 | s_0) ∏_{t=1}^{T} P(a_t^i | b_{t−1}^i, g) P(s_t | s_{t−1}, a_t^i) P(b_t^i | s_t) [Eq. 7, 'Modeling agent's planning and inference']; agent policy P(a_t^i | b_{t−1}^i, g) = exp(−β Q̂_g(b_{t−1}^i, a_i)) / Σ_{a'} exp(−β Q̂_g(b_{t−1}^i, a')) [Eq. 6]; belief update b_t^i ∼ P(b_t^i | o_t) [Eq. 3]; U(Obs, b_t^m, g_m) = Σ_{g_o ∈ G} P(g_o) U(Obs, b_t^m, g_m | g_o) [Eq. 8]; U(Obs, b_t^m, g_m | g_o) = Σ_{b_t^o} P(b_t^o) max_T [−T × C(Obs) − Σ_{a^m ∈ π(g_m, b_t^{m'})} C(a^m)] [Eq. 9]; U(Act, b_t^m, g_m) = −Σ C(a^m) [Eq. 10]; observe iff U(Obs, b_t^m, g_m) > U(Act, b_t^m, g_m) [Eq. 11]
```

**Social term (LLM generated):**

```text
Inferred posterior over the other agent's goal P(g_o) (from Eq. 7) weighting the utility of observing: U(Obs, b_t^m, g_m) = Σ_{g_o ∈ G} P(g_o) U(Obs, b_t^m, g_m | g_o) [Eq. 8]
```

**Social parameter(s):** Bayesian ToM inference over other agent's goal P(g_o) — the mentalizing component that infers the other agent's goals and beliefs from observed actions (Eq. 7), enabling estimation of the utility of social learning.

**Social parameter, fitted value:** Bayesian ToM inference over other agent's goal P

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rational Mentalizing | Bayesian ToM + utility maximization | 1 (β) | correlation with human behavior (r) |
| Social Mentalizing | Bayesian ToM (no utility comparison) | 1 (β) | r |
| Rational Non-Mentalizing | Utility maximization (no ToM) | 1 (β) | r |
| Naive Observer | Heuristic (observe until interaction) | 0 | r |

**Comparison metric:** Pearson correlation (r) between model predictions and human observing behavior (number of observe steps per game level); also average steps and average cost comparison.

**Fitting method:** simulate-and-compare (model simulations compared to human behavior at the aggregate level per game map)

**Fitted data:** Choice behavior (number of observation steps per trial)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (game-map layout (number/placement of wizards, other agent's goal and path) creating different social-vs-nonsocial learning trade-offs)

**Field of study:** Psychology

**Method:** Behavioral (online)

**Population:** healthy adults (M=37.32)

**Sample size:** N = 222 recruited (16 excluded for score below 0), final N = 206; mean age = 37.32; 119 female, 99 male, 2 non-binary, 2 others. Online (Prolific).

**Publication type:** conference paper (peer-reviewed conference proceedings — cogsci 2025)

**Preregistered:** Not reported

**Role of modeling:** characterization (The rational mentalizing (BToM + utility maximization) model and ablation baselines were compared to human observing behavior across designed maps; the full model matched human choices (r=0.83) but no fitted parameter was contrasted across conditions or groups (model used to characterize behavior).)

**Code / repository:** not reported

**Limitations (from the paper):**

- (1) Game setup is quite simple
- real-world decisions to engage in social vs non-social learning may be influenced by contextual and idiosyncratic factors such as individual propensity to observe
- (2) Observed agent has full knowledge of the maze, which is often not true in human social learning
- (3) Only one expert agent included
- real social environments involve multiple agents or groups with diverging interests, expertise, and goals.

**Future directions (from the paper):**

- enrich rational mentalizing model to capture propensity to observe (sociality)
- model how humans learn from others who may not have perfect information
- scale model to crowds of players with diverging interests, expertise, goals
- in the real world the decision to engage in social vs non-social learning has many contextual factors

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- β fitted value: not reported (LOW confidence — parameter value not given)
- n_params: Only β mentioned explicitly; cost function details unclear (MEDIUM)
- Model comparison: No formal statistical model comparison (BIC/AIC/etc.) — only correlation reported (MEDIUM)

---

Study ID `a2aa67f2e9f38a8a5_s1` · [Open this study on the review website](../index.html#paper/ying2025a)
