# Hackel & Zaki (2018), Study 1 of 2

**Propagation of economic inequality through reciprocity and reputation**

Hackel, L. M., & Zaki, J. (2018). Propagation of economic inequality through reciprocity and reputation. *Psychological Science, 29*(4), 604–613. https://doi.org/10.1177/0956797617741720

2018 · peer-reviewed journal · [DOI: 10.1177/0956797617741720](https://doi.org/10.1177/0956797617741720)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](hackel2018b.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People form a representation of how generous someone was that is distinct from how much money they received, and reciprocity follows generosity more than reward. Reward still exerts an influence, so givers who started out wealthy and could afford larger absolute gifts are repaid more, which is one route by which existing inequality is reinforced through everyday exchange.

**Research question (LLM generated):** Whether people learn about a partner's generosity separately from the reward that partner delivers, and which of the two guides how much they reciprocate.

**Study focus (LLM generated):** Reciprocity learning; how reward-based reinforcement learning about others' generosity and reward value shapes reciprocity behavior and propagates economic inequality.

**Task description:** Participants ("recipients") repeatedly chose between pairs of givers (represented by face avatars) who had been endowed with high or low wealth and made binary generous/stingy allocations in a modified dictator game. After learning, recipients completed a surprise reciprocity task sharing points back with each giver.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (givers); monetary reward outcomes and generosity proportion |
| Target (learns about) | Other (givers); generosity (trait) and reward value |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, w, β |
| θ, social parameter | w |
| Y, fit to | Choice behavior (learning phase partner selection choices) |

## Computational level

**Players:** Single agent (participant as recipient), multi-target (4 givers: 2 higher-wealth, 2 lower-wealth)

**Agent constellation:** Group (Recipient learns from and later reciprocates with 4 distinct givers (2 higher-wealth, 2 lower-wealth) across many trials; givers' choices are pre-recorded (not live/responsive to the recipient), so this is multi-partner exposure without an explicit network or fixed sequential chain.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Fairness and inequity; Trait and impression learning

**Agent goal:**

- Prediction: Predicting how many points each giver will share on the next trial (reward prediction error) and whether they will choose the generous 50% allocation (generosity prediction error).
- Inference: Inferring each giver's generosity, i.e. the probability that they share 50% rather than 20% of their endowment, separately from the raw points they hand over.
- Evaluation: Combining a giver's generosity-based value and reward-based value into a single expected value EV = w(GV) + (1-w)Q used for partner choice and, later, for how much to reciprocate.

**Partner type:** human (Givers were real MTurk participants from an earlier wave whose actual binary 20%/50% allocation choices generated the feedback; they were paid according to recipients' reciprocity.)

**Setting:** online

**Stimuli:** Face avatars, binary monetary feedback (points shared and total pool available)

**Keywords:** social behavior, rewards, reciprocity, inequality, open data, open materials

### Main results and effect sizes

- Main Results:
- Effect of giver generosity on reciprocity (b = 0.09, SE = 0.01, t(65.03) = 9.04, p < .001, 95% CI [0.07, 0.11])
- Effect of giver wealth on reciprocity (b = 0.04, SE = 0.01, t(77.17) = 5.40, p < .001, 95% CI [0.02, 0.05])
- Total variance explained: R²_m = .13, R²_c = .91
- Difference of generosity vs. wealth coefficients (difference = 0.05, SE = 0.01, chi-sq(1) = 22.66, p < .001)
- Correlation between weighting parameter w and preferential reciprocity to higher-wealth givers: r(85) = −.33, p = .002, 95% CI [−0.51, −0.13]

**Effect sizes:**

- Main Results:
- Effect of giver generosity on reciprocity (b = 0.09, SE = 0.01, t(65.03) = 9.04, p < .001, 95% CI [0.07, 0.11])
- Effect of giver wealth on reciprocity (b = 0.04, SE = 0.01, t(77.17) = 5.40, p < .001, 95% CI [0.02, 0.05])
- Total variance explained: R²_m = .13, R²_c = .91
- Difference of generosity vs. wealth coefficients (difference = 0.05, SE = 0.01, chi-sq(1) = 22.66, p < .001)
- Correlation between weighting parameter w and preferential reciprocity to higher-wealth givers: r(85) = −.33, p = .002, 95% CI [−0.51, −0.13]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (givers) [social] |
| Source content | outcome (points shared = reward value) and (social): action/policy (proportion shared = generosity) [non-social] |
| Target type | other (givers) [social] |
| Target content | state (mental state; traits — generosity) and (non-social): outcome (expected reward value) [social] |

## Algorithmic level

**Winning model:** Reward-Generosity Reinforcement Learning model: dual-update RW with weighting parameter (α, w, β). Q_t = Q_{t-1} + α * δ_R; G_t = G_{t-1} + α * δ_G; EV = w * GV + (1-w) * Q; softmax choice.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): single learning rate for both reward and generosity prediction errors. Study 1 mean = 0.32, median = 0.20
- w (weighting parameter) [S]: weight on generosity-based value (w=1) vs. reward-based value (w=0). Study 1 mean = 0.45, median = 0.42
- β (exploration/inverse temperature): controls stochasticity of choice. Study 1 mean = 0.36, median = 0.11

**Update rule (LLM generated):**

```text
Q_t = Q_{t−1} + α δR_t (1); G_t = G_{t−1} + α δG_t (2); δR_t = reward_t − Q_{t−1} (3); δG_t = generosity_t − G_{t−1} (4) (Study 1, 'Model', p. 611)
```

**Social term (LLM generated):**

$$
EV = w (GV) + (1 - w) Q
$$

**Social parameter(s):** w (weighting parameter) — indicates the degree to which a participant relies on generosity-based (social, trait-based) versus reward-based (non-social, outcome-based) learning when choosing interaction partners.

**Social parameter, fitted value:** w = 0.45

### Model comparison

- [{"name": "Reward-Generosity RL model", "family": "Rescorla-Wagner", "n_params": 3, "metric": "MAP estimation"}]
- Note: Only one model is reported as tested. The model was validated in prior work (Hackel et al., 2015).

**Comparison metric:** N/A — only one model tested; MAP estimation used for parameter fitting

**Fitting method:** Individual-level fit (maximum a posteriori estimation with priors: gamma(1.2, scale=5) for β; beta(1.1, 1.1) for α and w)

**Fitted data:** Choice behavior (learning phase partner selection choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (giver wealth (higher vs lower endowment) crossed with giver generosity; direct reciprocity (Study 1) vs reputation/trust-game investment (Study 2))

**Field of study:** Psychology

**Method:** Behavioral (online, MTurk)

**Population:** healthy adults (20–66)

**Sample size:** Study 1: Wave 1 (givers) N = 100 (50F, 50M; ages 20–66, M = 38.84); Wave 2 (recipients) N = 87 after exclusions (42F, 58M; ages 19–65, M = 35.63; 13 excluded). Replication study: N = 95 after exclusions (from 100 recruited).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Participants with lower w (learning more from reward than generosity) reciprocated with and gave higher reputation to wealthier givers (r=-.33 Study 1, r=-.41 Study 2).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: "Although the influence of wealth was smaller than that of generosity"
- "participants gained no advantage here by privileging the wealthy, suggesting that this tendency did not rely on strategic calculation"
- the authors acknowledge the effect might be "exacerbated when people do not know a giver's wealth and, therefore, cannot directly infer a giver's proportional generosity.

**Future directions (from the paper):**

- When people are cued to focus on a given form of value, they can tune their attention toward relevant features of the environment
- this suggests that cuing people to focus on others' generosity might tune social marketplaces in a manner that mitigates their effect on wealth disparities.
- Reward-based reinforcement learning most strongly influences people who directly gain from others, not those who merely observe those gains from a distance
- observers might more impartially assign positive reputations to generous givers, minimizing the effects of wealth.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `all_models_tested`: LOW confidence — only one model described; paper states it was "validated in previous work" but no alternative models compared in this paper
- `model_comparison_metric`: N/A — no model comparison performed (only 1 model)
- `preregistered`: MEDIUM — not mentioned in paper; marked "Not reported"
- `limitations_reported`: MEDIUM — authors discuss limitations in Discussion but do not have a formal limitations section

---

Study ID `a95f701fd9e24ed4f_s1` · [Open this study on the review website](../index.html#paper/hackel2018a)
