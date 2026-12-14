# Nong et al. (2024)

**Computational mechanisms underlying the emergence of theory of mind in children**

Nong, T.-T. A., Li, Y., Qu, C., Woo, J. H., Wang, Y., Miao, C., Liu, X., Liu, Q., Van der Henst, J.-B., Derrington, E., Soltani, A., & Dreher, J.-C. (2024). Computational mechanisms underlying the emergence of theory of mind in children. *Preprint (HAL)*, hal-04288677. (Submitted 16 Nov 2023)

2024 · preprint · [code/repository](https://osf.io/nf2ma/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, code available, behavioral, Children, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Younger children's play was best described by tracking the statistics of the partner's moves, while older children's play required a model that infers whether the partner is currently cooperating or competing and adapts accordingly. Representing others as agents with changeable intentions emerges gradually over the early school years rather than being available from the start of strategic interaction.

**Research question (LLM generated):** When during childhood children begin to model a partner's shifting cooperative or competitive intentions rather than only the partner's sequence of actions.

**Study focus (LLM generated):** Mentalizing learning / learning to adapt to fluctuating cooperative vs. competitive intentions of others; developmental emergence of theory of mind computations in children.

**Task description:** Children (ages 3-9) played a card-matching game on tablets, believing they were interacting with a same-gender peer. They chose one of two colored cards, scoring points if their card matched the card "chosen" by the other player. Unbeknownst to participants, they played against an artificial agent that alternated between cooperative blocks (20 trials, matching the child's likely choice) and competitive blocks (10 trials, opposing the child's likely choice) without warning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (artificial agent); cooperative/competitive actions and outcomes of the other player |
| Target (learns about) | Other (artificial agent); cooperative vs. competitive intention/strategy of the other player |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η_coop, η_comp, λ_coop, λ_comp, β_other_coop, β_other_comp, β (softmax) [MIIL; winner for 8-9-year-olds]; BSL0 (winner for 3-7-year-olds) has no learning parameters listed |
| θ, social parameter | η_coop |
| Y, fit to | Choice behavior (trial-by-trial card choices) |

## Computational level

**Players:** Single agent (participant child), dyadic (believed peer child, actually artificial agent)

**Agent constellation:** Dyadic-interactive [medium confidence] (Child participants play a card-matching game believed to be against a same-gender peer; the artificial agent (AA) algorithmically adapts/exploits the participant's choice history trial-by-trial within cooperative/competitive blocks, producing a genuine bidirectional interactive dynamic, though the partner is in fact a computer program rather than a live peer.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Intention and goal inference; Strategic and recursive reasoning; Cooperation, collaboration and coordination; Competition

**Agent goal:**

- Prediction: Predicting which of two cards the other player will choose on the current trial, in order to match it.
- Inference: Inferring whether the other player is currently in a cooperative or a competitive mode, from the sequence of their stay/switch actions and win/loss outcomes (the 'cooperativity signature').
- Simulation / planning: Simulating one's own influence on the other player's next choice, the influence-learning component that the mixed-intentions influence learning model adds and that most 8-9 year olds, but not kindergarteners, deploy.

**Partner type:** artificial (An artificial agent alternating between cooperative (20-trial) and competitive (10-trial) modes; children were led to believe they were playing the same-gender child seated opposite them on a linked tablet.)

**Setting:** lab

**Stimuli:** Colored cards (two options), binary feedback (match/no match), point rewards displayed as jewel images

### Main results and effect sizes

- Older children (MPS, 8-9 yo) exploited cooperativity signatures better than younger children; age x cooperativity signature interaction on reward: estimate = 0.047, z = 2.40, and on stay: estimate = 0.041, z = 1.48 (GLM); GLME: estimate = 0.051, z = 2.58
- Age x AA mode interaction on stay behavior: estimate = 0.033, z = 2.28 (GLM); GLME: estimate = 0.038, z = 2.63
- Performance correlated negatively with entropy H(Str) during cooperative blocks (Spearman r = -0.718)
- H(Str) correlated with ERDS (r = 0.852)
- MIRS increase from cooperative to competitive blocks was significant only in MPS group (mean increase = 0.079, Wilcoxon signed-rank p = .00127); KG and EPS showed no significant change
- BMS: KG best fit by BSL0 (Ef = 0.605, pEP = 0.999); EPS best fit by BSL0 (Ef = 0.530, pEP = 0.986); MPS best fit by MIIL (Ef = 0.483, pEP = 0.956)
- Posterior probability that KG and MPS have same model frequencies: p = 6.7e-3

**Effect sizes:**

- Older children (MPS, 8-9 yo) exploited cooperativity signatures better than younger children; age x cooperativity signature interaction on reward: estimate = 0.047, z = 2.40, and on stay: estimate = 0.041, z = 1.48 (GLM); GLME: estimate = 0.051, z = 2.58
- Age x AA mode interaction on stay behavior: estimate = 0.033, z = 2.28 (GLM); GLME: estimate = 0.038, z = 2.63
- Performance correlated negatively with entropy H(Str) during cooperative blocks (Spearman r = -0.718)
- H(Str) correlated with ERDS (r = 0.852)
- MIRS increase from cooperative to competitive blocks was significant only in MPS group (mean increase = 0.079, Wilcoxon signed-rank p = .00127); KG and EPS showed no significant change
- BMS: KG best fit by BSL0 (Ef = 0.605, pEP = 0.999); EPS best fit by BSL0 (Ef = 0.530, pEP = 0.986); MPS best fit by MIIL (Ef = 0.483, pEP = 0.956)
- Posterior probability that KG and MPS have same model frequencies: p = 6.7e-3

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (artificial agent posing as peer child) [social] |
| Source content | action/policy (other's card choices, stay/switch behavior, cooperative vs. competitive strategy) [social] |
| Target type | other (artificial agent posing as peer child) [social] |
| Target content | state (mental state; cooperative vs. competitive intention) [social] |

## Algorithmic level

**Winning model:** Age-dependent: BSL0 (Bayesian Sequence Learner, depth 0; 0 free parameters beyond Bayesian updating) for KG (3-5 yo) and EPS (6-7 yo); MIIL (Mixed-Intentions Influence Learning; 7 parameters: η_coop, η_comp, λ_coop, λ_comp, β_other_coop, β_other_comp, softmax β) for MPS (8-9 yo). The MIIL model arbitrates between cooperative and competitive influence learning experts using a reliability-weighted controller.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (BSL0); prediction error learning with mentalizing and intention arbitration (MIIL)

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- η_coop [S]: learning rate for cooperative influence model (weight of agent's prediction error in cooperative mode)
- η_comp [S]: learning rate for competitive influence model (weight of agent's prediction error in competitive mode)
- λ_coop [S]: weight of other's prediction error in cooperative mode
- λ_comp [S]: weight of other's prediction error in competitive mode
- β_other_coop [S]: other's temperature (explore/exploit) in cooperative mode
- β_other_comp [S]: other's temperature (explore/exploit) in competitive mode
- β: softmax inverse temperature for decision  Mean fitted values: Not reported for individual parameters.

**Update rule (LLM generated):**

$$
p_{n+1} = p_n + \eta   (o - p_n) - \lambda   k_1  p_n  (1 - p_n)  (a - (\beta   x_n - k_2)/k_1)
$$

**Social term (LLM generated):**

```text
− λ ∗ k_1 ∗ p_n ∗ (1 − p_n) ∗ (a − (β ∗ x_n − k_2)/k_1) in Eq. 1 (the influence of the agent's own action a on the other's prediction, i.e. the other's prediction error); in the MIIL model a controller 'uses the difference between the absolute value of the value of each expert (called reliability) to compute a probability that the other is cooperating' and weights the cooperative and competitive experts' values by it (Supplementary Methods 'Mixed-Intentions Influence Learning (MIIL) model' and Supp. Fig. 1; the arbitration weight w_MIIL is described in words only, no equation given)
```

**Social parameter(s):** The arbitration weight (w_MIIL) — the probability that the participant attempts to cooperate, derived from the relative reliability of cooperative vs. competitive experts. Also, λ parameters [S] capture the influence of one's own choice on the other's decision (mentalizing component).

**Social parameter, fitted value:** η_coop

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| BSL0 | Bayesian Sequence Learner (depth 0) | 0 | Free Energy (BMS) |
| BSL1 | Bayesian Sequence Learner (depth 1) | 0 | Free Energy (BMS) |
| WSLS | Heuristic (Win-Stay/Lose-Switch) | 0 | Free Energy (BMS) |
| QL | Q-learning (reinforcement learning) | 3 | Free Energy (BMS) |
| MIIL | Mixed-Intentions Influence Learning | 7 | Free Energy (BMS) |

**Comparison metric:** Random-effects Bayesian Model Selection (BMS) using Free Energy criterion; reported as Estimated Frequency (Ef) and protected Exceedance Probability (pEP).

**Fitting method:** Individual-level fit (Variational Bayes Approximation using VBA toolbox in MATLAB)

**Fitted data:** Choice behavior (trial-by-trial card choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (artificial agent alternated unsignaled cooperative vs competitive blocks in a card-matching game; age-group comparison (KG 3-5, EPS 6-7, MPS 8-9))

**Field of study:** Psychology

**Method:** Behavioral

**Population:** children (6–7)

**Sample size:** N = 192 (100 females; ages 3.4-9, M = 6.5, SD = 1.5). Subgroups: KG (n = 78, ages 3.4-6, M = 5.0, SD = 0.8, 40 females); EPS (n = 58, ages 6-7, M = 6.5, SD = 0.3, 30 females); MPS (n = 56, ages 8-9, M = 8.5, SD = 0.3, 28 females). Recruited from schools in Nanjing and Guangzhou, China.

**Publication type:** preprint

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Best-fitting model shifted from BSL0 in younger children to MIIL from age 8, and the MIIL arbitration weight differentiated cooperative vs competitive blocks better with increasing age.)

**Code / repository:** [https://osf.io/nf2ma/](https://osf.io/nf2ma/)

**Limitations (from the paper):**

- Not explicitly listed in a dedicated limitations section. However, discussion notes: competitive bias may have been fostered by the experimental setup placing children facing each other
- the overrepresentation of BSL0 in younger groups might hide cooperative/competitive influence models
- parameter recovery showed underestimation of parameters.

**Future directions (from the paper):**

- Understanding the computational mechanisms underlying components of the AToM during childhood has practical relevance to optimize educational and social environments, especially for e-learning applications modeling children as computational agents, and may also help identify children at risk.
- The competitive bias might also have been fostered by the experimental setup in which children were placed facing each other, which might encourage a competitive, rather than a neutral context, suggesting a need to disentangle setup-induced bias.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- DOI: LOW confidence — no standard DOI found; HAL preprint identifier used
- Model parameters (mean fitted values): cannot_find — individual parameter means not reported, only arbitration weight dynamics shown in Fig. 4c
- Parameter recovery: MEDIUM — only partial (2 of 7 parameters recovered)
- n_params for BSL0/BSL1/WSLS: MEDIUM — described as having no free "learning" parameters but Bayesian models have implicit hyperparameters updated via Laplace-Kalman filter; WSLS is deterministic

---

Study ID `a95ecd2364102e984_s1` · [Open this study on the review website](../index.html#paper/nong2024a)
