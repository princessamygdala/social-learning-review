# Haruno & Kawato (2009)

**Activity in the superior temporal sulcus highlights learning competence in an interaction game**

Haruno, M., & Kawato, M. (2009). Activity in the superior temporal sulcus highlights learning competence in an interaction game. *The Journal of Neuroscience*, *29*(14), 4542-4547.

2009 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.2707-08.2009](https://doi.org/10.1523/JNEUROSCI.2707-08.2009)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants split into those who worked out that one opponent was responding to them and those who did not, and the difference was expressed in superior temporal sulcus responses rather than in reward-related regions, which were engaged similarly by both. Recognizing that an interaction partner is contingent on you appears to be a specific competence that ordinary reward learning does not supply.

**Research question (LLM generated):** Why some people learn to exploit an opponent whose behavior depends on their own actions while others do not.

**Study focus (LLM generated):** Interactive reinforcement learning; individual differences in learning competence during a prisoner's dilemma game with computer agents -- specifically whether subjects use mentalizing (model-based prediction of opponent strategy) versus simple action-reward association.

**Task description:** Subjects played a repeated prisoner's dilemma game against two computer agents in an fMRI scanner: agent A (tit-for-tat, repeats subject's previous action) and agent B (stochastic cooperator, 70% cooperation probability regardless of subject's behavior). Subjects chose to cooperate or defect on each trial to maximize monetary reward.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (computer agent's action/strategy); source: other agent's cooperation/defection behavior |
| Target (learns about) | Action-reward associations; optimal behavioral strategy (cooperate/defect) for each agent; target: other (agent's strategy) and world (reward outcomes) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | none fitted per participant (learning rate alpha_t set by recursive least squares with initial value 100; penalty κ fixed at 5.0) |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 computer agents: tit-for-tat agent A, stochastic agent B)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant plays repeated prisoner's dilemma against two separate computer agents (tit-for-tat agent A responds contingently to the subject's prior action; stochastic agent B does not respond to the subject) presented in interleaved trials within one session. Each encounter is a dyadic exchange, but there are two distinct non-simultaneous targets in the same study, so the single-category fit is imperfect; coded as Dyadic-interactive because at least one of the two agents (A) genuinely reacts to the subject's behavior.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Reciprocity; Competition; Strategic and recursive reasoning; Strategy arbitration and selection [medium confidence]

**Agent goal:**

- Prediction: Predicting the reward that will follow the coming choice against a given agent (the reward prediction signal used as the fMRI parametric modulator), which for agent A requires anticipating that its next action mirrors one's own previous action.
- Inference: Working out each agent's action strategy, i.e. that agent A repeats the subject's previous action while agent B cooperates randomly and is unaffected by the subject's behavior.
- Evaluation: Updating Q-values over the joint space of agent identity, own previous action and current action via a recursive least-squares learning rate.
- Action / policy: Learning the optimal policy against each agent: cooperate with the tit-for-tat agent A and defect against the stochastic agent B.

**Partner type:** artificial (Two non-human computer agents, each symbolized by a different neutral human face (agent A tit-for-tat; agent B a stochastic cooperator with p = 0.7 whose actions were unaffected by the subject). Subjects were explicitly informed that their opponents were computer agents with time-invariant strategies.)

**Setting:** lab

**Stimuli:** Neutral human faces (different for each agent, randomized across subjects), binary choice (cooperate/defect), monetary outcomes

### Main results and effect sizes

- Main Results:
- Group I (learned optimally for both agents) showed significantly greater STS activity correlated with reward prediction than Group II (learned only for agent B), for both agent A and agent B (p < 0.001, uncorrected, cluster > 10 voxels)
- STS activity in Group I increased over learning (later > earlier trials; p < 0.05, t test at peak voxel)
- Individual STS activity predicted learning performance (average reward) in Group I: agent A (r, p = 0.024) and agent B (r, p = 0.025); not significant in Group II
- Reward for agent A significantly larger in Group I than II (p = 0.000064, t test)
- Reward-related brain structures (striatum, prefrontal, ACC, posterior cortices) similarly recruited by both groups
- Effect sizes: not reported as Cohen's d, r, eta-squared, or beta; only p-values and T-maps provided

**Effect sizes:**

- Main Results:
- Group I (learned optimally for both agents) showed significantly greater STS activity correlated with reward prediction than Group II (learned only for agent B), for both agent A and agent B (p < 0.001, uncorrected, cluster > 10 voxels)
- STS activity in Group I increased over learning (later > earlier trials; p < 0.05, t test at peak voxel)
- Individual STS activity predicted learning performance (average reward) in Group I: agent A (r, p = 0.024) and agent B (r, p = 0.025); not significant in Group II
- Reward for agent A significantly larger in Group I than II (p = 0.000064, t test)
- Reward-related brain structures (striatum, prefrontal, ACC, posterior cortices) similarly recruited by both groups
- Effect sizes: not reported as Cohen's d, r, eta-squared, or beta; only p-values and T-maps provided

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer agent representing social partner) [social] |
| Source content | action/policy (agent's cooperation/defection contingent on subject's previous action) [social] |
| Target type | other (agent's strategy) [social] |
| Target content | outcome (monetary reward) [non-social] |

## Algorithmic level

**Winning model:** Q-learning Model I: Q_t(ag, a^s_{t-1}, a^s_t) with learning rate alpha_t determined by recursive least squares. Considers agent identity, subject's previous action, and current action.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** Prediction error learning

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_t: learning rate, determined by recursive least-square procedure (initial value = 100). Not a fixed fitted value -- adapts trial-by-trial.
- kappa (fixed = 5.0): penalty parameter applied when model cannot predict subject's action correctly
- Mean accuracy (Model I): Group I agent A = 0.87 (SD 0.11), agent B = 0.93 (SD 0.10); Group II agent A = 0.67 (SD 0.19), agent B = 0.87 (SD 0.13)

**Update rule (LLM generated):**

```text
Materials and Methods, Model I (p. 4543): if the model correctly selects the subject's action by taking a larger RP (Q), Q_t(ag, a^s_{t−1}, a^s_t) = Q_t(ag, a^s_{t−1}, a^s_t) + α_t(r_t − Q_t(ag, a^s_{t−1}, a^s_t)), else Q_t(ag, a^s_{t−1}, a^s_t) = Q_t(ag, a^s_{t−1}, a^s_t) + α_t(r_t − Q_t(ag, a^s_{t−1}, a^s_t)), Q_t(ag, a^s_{t−1}, ā^s_t) = Q_t(ag, a^s_{t−1}, ā^s_t) − Δ, end. 'Learning rate α_t ... was determined by a standard recursive least-square procedure with an initial value of 100'; Δ = 5.0
```

**Social term (LLM generated):**

```text
No explicit social parameter; the agent identity ag (tit-for-tat agent A vs stochastic agent B) and the subject's previous action a^s_{t−1} index the Q table, Q_t(ag, a^s_{t−1}, a^s_t), 'because this information is essential for predicting and learning against agent A (tit-for-tat)'; the reward r_t depends on the agent's action (payoff matrix, Fig. 1B)
```

**Social parameter(s):** No explicitly social parameter. The inclusion of a^s_{t-1} (subject's previous action) implicitly captures mentalizing about the opponent's strategy for agent A, but it is not a dedicated social parameter.

### Model comparison

- Model I: Q-learning with previous action -- Q_t(ag, a^s_{t-1}, a^s_t)
- considers agent identity, subject's previous and current action. Learning rate via recursive least squares. Also includes penalty term (kappa = 5.0) for incorrect action prediction.
- n_params: 1 (learning rate alpha, determined by recursive least squares
- kappa fixed at 5.0)
- metric: % choice explained (behavioral prediction accuracy)
- Model II: Simpler Q-learning without previous action -- Q_t(ag, a^s_t)
- does not consider subject's previous action.
- n_params: 1 (learning rate alpha)
- metric: % choice explained

**Comparison metric:** Percentage of subject choices correctly predicted (% choice explained); comparison via t test on prediction accuracy between models

**Fitting method:** individual-level-fit (recursive least-squares for each subject)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- reward prediction (RP) from Q-learning model used as parametric modulator at agent presentation event in GLM

**Analysis type:** whole-brain (group contrast at p < 0.001 uncorrected, cluster > 10), with subsequent ROI-based signal extraction from peak voxels using MarsBar. Classification: both (whole-brain for discovery, ROI for signal extraction/correlation).

**Contrasts:**

- Group I > Group II: correlation of BOLD with RP, for agent A and agent B separately
- Common activation (Groups I and II): correlation of BOLD with RP
- Group II > Group III: caudate nucleus correlation with RP (moderate threshold p < 0.005)

**Key regions:** striatum, lPFC, ACC, STS, parietal

**Regions, atlas parcels of the reported peaks (LLM generated):** STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right STS (agent A) | 48 | -30 | 0 |
| Right STS (agent B) | 48 | -32 | 2 |

## Study methodology, limitations and future directions

**Study design:** experiment (opponent strategy: tit-for-tat agent A vs stochastic cooperator agent B in a prisoner's dilemma)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (23–30)

**Sample size:** N = 32 (21 males, 11 females; ages 23-30, mean 25.3, SD 2.51). Group I: n = 12 (8M, 4F); Group II: n = 12 (8M, 4F); Group III: n = 8 (5M, 3F). All postgraduate students.

**Publication type:** peer-reviewed journal

**Preregistered:** No / Not reported

**Role of modeling:** mediator / correlate (Model-derived reward prediction (RP), used as an fMRI parametric regressor, correlated with STS activity that differed between the optimally-learning group I and the less-competent group II for both agents, and predicted individual learning performance.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: future experiment incorporating explicit modeling of mentalizing and reward processing might help extend results
- computer agents used rather than humans
- STS location slightly anterior to typical "theory of mind" area.

**Future directions (from the paper):**

- A future experiment that incorporates explicit modeling of mentalizing and reward processing might help extend our results.
- The Q-learning model approximates each subject's trial-based learning curve, and we do not claim that it is in the brain in exactly the same form.
- An intriguing question here is whether STS activity can evaluate a subject's learning performance in comparison with other subjects.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | structural; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: LOW -- no standard effect sizes reported; only p-values and T-maps
- model_params (fitted values): MEDIUM -- learning rate is adaptive (recursive least squares), not a single fitted value; only accuracy reported
- social_param: MEDIUM -- no explicitly social parameter; social component is implicit in task structure
- model_mb_mf: MEDIUM -- authors interpret Group I as using model-based strategy but the Q-learning model itself is technically model-free; the previous-action conditioning approximates model-based reasoning
- coordinates_peak (common regions): LOW -- exact MNI coordinates for common activation regions (PFC, ACC, striatum, parietal) not individually reported

## Task figure

![Task figure](../task_figures/a8e4cc32c4fb15890.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a8e4cc32c4fb15890_s1` · [Open this study on the review website](../index.html#paper/haruno2009a)
