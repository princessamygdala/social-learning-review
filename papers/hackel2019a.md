# Hackel et al. (2019)

**Model-based and model-free social cognition: Investigating the role of habit in social attitude formation and choice**

Hackel, L. M., Berg, J. J., Lindström, B. R., & Amodio, D. M. (2019). Model-based and model-free social cognition: Investigating the role of habit in social attitude formation and choice. *Frontiers in Psychology*, *10*, 2592. https://doi.org/10.3389/fpsyg.2019.02592

2019 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2019.02592](https://doi.org/10.3389/fpsyg.2019.02592)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People mostly reasoned through the task structure when choosing between partners, yet the habitual component of learning still colored how much they liked them, and it did so most in those who relied on it more. Attitudes toward others can inherit value from a system that is indifferent to what the person was actually responsible for.

**Research question (LLM generated):** Whether impressions of interaction partners are built from goal-directed reasoning about what the partner actually caused, or from habitual reinforcement.

**Study focus (LLM generated):** Social attitude formation through instrumental reinforcement learning; role of model-based vs. model-free (habitual) learning in forming social impressions of interaction partners

**Task description:** Participants played the role of "Client" and chose between pairs of financial advisors (represented by cartoon avatars) who each deterministically led to one of two stocks; participants then received a reward (0-9 points) based on the stock's fluctuating performance over 150 trials in a two-step sequential decision task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (financial advisors); reward outcomes from stock performance following advisor choice |
| Target (learns about) | Other (financial advisors); reward value and likeability/attitude toward advisors |
| f, model | hybrid model-based and model-free |
| θ, parameters | w (MB/MF weight) plus learning rate(s) and softmax temperature; full set in Supplementary Table S1, not available |
| θ, social parameter | w |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 advisors in 2 pairs)

**Agent constellation:** Dyadic-interactive (Participant repeatedly chooses between pairs drawn from 4 distinct financial advisors (deterministic, non-responsive targets) across a two-step sequential task; multiple simultaneous learning targets without an explicit network/graph structure, matching Group (same underlying partner-choice paradigm family as Hackel & Zaki 2018 and Hackel et al. 2020).)

**Topic (LLM generated):** Mentalizing and social inference; Learning strategies, modalities and selection; Affective, moral and prosocial learning; Trait and impression learning; Strategy arbitration and selection; Social affiliation and relational value

**Agent goal:**

- Prediction: Anticipating the payout that will follow a given advisor, by combining knowledge of which stock that advisor always invests in with the currently expected value of that stock.
- Evaluation: Forming an evaluation of each advisor, expressed both in cached model-free values that drive repeat choices and in post-task self-reported liking of each avatar on a 7-point scale.
- Action / policy: Choosing which of the two presented advisors to hire on each of 150 rounds.
- Simulation / planning: Model-based control: prospectively planning through the learned advisor-to-stock transition structure to select the advisor who leads to the stock that is currently paying well, including generalizing across the two equivalent advisor pairs.

**Partner type:** artificial (Four cartoon avatars presented under a cover story as previous Amazon Mechanical Turk workers who had been assigned the Financial Advisor role; in fact each advisor's stock allocation was a fixed deterministic transition set by the experimenters and payouts came from Gaussian random walks.)

**Setting:** online

**Stimuli:** Cartoon avatars (advisors), abstract stocks ("Axiom" and "Zephyr"), monetary point outcomes (0-9)

**Keywords:** social, cognition, attitude, learning, habit, model-free, model-based, computational

### Main results and effect sizes

- Main Results:
- Model-based learning in social choice: main effect of reward on staying with same stock (b = 1.47, SE = 0.07, z = 19.80)
- Model-free learning in social choice: Reward x Start State interaction (b = 0.22, SE = 0.03, z = 6.45)
- Model-based values predicted post-task liking of advisors (b = 0.30, SE = 0.14, t(71.46) = 2.17)
- Model-free values marginally predicted post-task liking (b = 0.16, SE = 0.09, t(162.97) = 1.82)
- w parameter x model-free values interaction on liking (b = -0.24, SE = 0.08, t(148.01) = -2.97): participants with greater model-free learning showed stronger model-free influence on attitudes
- Simple effect for high model-free learners (w at 25th percentile = 0.70): model-free values predicted attitudes (b = 0.31, SE = 0.10, t(155.32) = 3.11)
- Simple effect for high model-based learners (w at 75th percentile = 1.0): model-free values did not predict attitudes (b = -0.03, SE = 0.11, t(162.01) = -0.31)

**Effect sizes:**

- Standardized regression coefficients (b values from mixed-effects models) reported above; no Cohen's d, r-squared, or other traditional effect sizes reported. Mean w parameter = 0.83.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (financial advisor) [social] |
| Source content | outcome (monetary reward from stock performance) [non-social] |
| Target type | other (financial advisor) [social] |
| Target content | state (mental state; likeability/attitude toward advisor) and outcome (reward value of choosing that advisor) [social] |

## Algorithmic level

**Winning model:** Hybrid MB/MF RL (w weighting parameter; model-free Q-values at stage 1 and stage 2; model-based forward planning; w = 0.83 mean)

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Hybrid MB/MF

**Class:** Prediction error learning (hybrid MB/MF arbitration)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- w: weighting parameter for relative influence of MB vs. MF learning (0 = purely MF, 1 = purely MB); mean = 0.83 [S — indexes balance of social learning strategies]
- Additional parameters (learning rates, softmax temperature) referenced in Supplementary Table S1 but not reported in main text. Cannot verify exact parameter names/values without supplement.

**Update rule (LLM generated):**

```text
Q2(s2_t, a2_t) = Q2(s2_t, a2_t) + α δ_{2, t}, δ_{2, t} = r_t − Q2(s2_t, a2_t); Q_MF(s1_t, a1_t) = Q_MF(s1_t, a1_t) + α δ_{1, t}, δ_{1, t} = Q2(s2_t, a2_t) − Q_MF(s1_t, a1_t); Q_MF(s1_t, a1_t) = Q_MF(s1_t, a1_t) + λ α δ_{2, t}; Q_MB(s1_t, a1_t) = Q2(S(s1_t, a1_t), A(s1_t, a1_t)); Q_net(s1_t, a1_t) = w Q_MB(s1_t, a1_t) + (1 − w) Q_MF(s1_t, a1_t) (Supplementary Material 'Computational model', Word equation objects read from the docx XML)
```

**Social term (LLM generated):**

```text
No separate social term: the first-stage state/action (s1, a1) is the choice of an advisor, so Q_MF(s1, a1) and Q_MB(s1, a1) are 'values for choosing each advisor' (Supplementary Material); w indexes model-based versus model-free advisor choice; choice P(a_{i, t} = a | s_{i, t}) = exp(β(Q_net(s_{i, t}, a) + π·rep(a) + ρ·resp(a))) / Σ_{a'} exp(β(Q_net(s_{i, t}, a') + π·rep(a') + ρ·resp(a')))
```

**Social parameter(s):** w (weighting parameter) — indicates the relative reliance on model-based (goal-directed, prospective) vs. model-free (habitual, retrospective) learning during social partner choice. Mean fitted value = 0.83.

**Social parameter, fitted value:** w = 0.83

### Model comparison

- [{"name": "Hybrid MB/MF RL", "family": "Hybrid MB/MF Q-learning", "n_params": "not specified in main text", "metric": "MAP estimation with empirical priors"}]
- Note: Only one computational model is described as fitted. The paper also reports a lagged regression (model-agnostic) analysis but this is a statistical test, not a competing computational model.

**Comparison metric:** MAP estimation with empirical priors (Gershman, 2016; Kool et al., 2017). No formal model comparison across competing models reported (only one hybrid model fitted).

**Fitting method:** individual-level-fit (MAP estimation per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (Two-step sequential RL task (deterministic first-to-second-stage transitions, drifting stock rewards); single social-framed condition, no between-condition manipulation)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 65 (69 recruited; 4 excluded for missed trials >20%); 42 male, 27 female; recruited via Amazon Mechanical Turk. Age not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Individual w indexed reliance on model-free vs model-based learning; participants weighting model-free learning more strongly showed model-free values more predictive of post-task advisor liking (individual-difference correlation, no manipulation).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Questions have been raised as to whether additional strategies may contribute to observed effects of model-free learning in sequential decision tasks"
- "people may use learning and choice strategies not encapsulated by our task and analyses, moving beyond the two approaches studied here"
- "there is some debate on whether — and to what extent — model-free learning maps on to traditional definitions of habitual control"
- "participants might have generated unexpected task representations (e.g., grouping advisors under abstract action representations or representing four end states) that would yield different inferences about MB vs. MF learning

**Future directions (from the paper):**

- An important goal of future research will be to explore how these tradeoffs are managed and prioritized across situations.
- The familiarity of concepts used in our task framing may have facilitated model-based choices, an interesting possibility for future research.
- Future work should consider tasks traditionally employed to test for this kind of habitual persistence, such as the slips-of-action paradigm or outcome devaluation/revaluation procedures.
- Do people form habits to interact with specific partners in specific contexts, or do they form habits to approach or avoid social interaction in general, and are there benefits to forming such social habits?
- Future work could test whether people generate unexpected task representations and whether these contribute to learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: LOW confidence — only w parameter reported in main text; learning rate(s), inverse temperature, and other parameters referenced as being in Supplementary Table S1, which was not accessible
- effect_size: MEDIUM confidence — regression coefficients (b) reported but no standardized effect sizes (d, r-squared, etc.)
- wc_guidelines rule 3 (simulate): MEDIUM confidence — simulated predictions shown in figures but unclear if this constitutes pre-fitting simulation
- wc_guidelines rule 5 (parameter recovery): LOW confidence — may be in supplement, but cannot verify

## Task figure

![Task figure](../task_figures/a9b9f1c6d36ab97ce.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9b9f1c6d36ab97ce_s1` · [Open this study on the review website](../index.html#paper/hackel2019a)
