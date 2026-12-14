# Hackel & Zaki (2018), Study 2 of 2

**Propagation of economic inequality through reciprocity and reputation**

Hackel, L. M., & Zaki, J. (2018). Propagation of economic inequality through reciprocity and reputation. *Psychological Science, 29*(4), 604–613. https://doi.org/10.1177/0956797617741720

2018 · peer-reviewed journal · [DOI: 10.1177/0956797617741720](https://doi.org/10.1177/0956797617741720)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](hackel2018a.md) · Study 2

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Publicly communicated reputations track generosity but remain colored by the absolute amounts a giver handed over. Because third parties act on those ratings, a bias formed in one person's learning is transmitted onward and advantages already advantaged partners.

**Research question (LLM generated):** Whether the same learned impressions shape the reputations people communicate to third parties, and whether those reputations then steer others' decisions.

**Study focus (LLM generated):** Reputation learning; how reinforcement learning about givers' generosity and reward value shapes reputation ratings and investment decisions in a social marketplace.

**Task description:** Participants ("recipients") learned about givers through repeated partner choices (identical to Study 1), then rated each giver on a 1–5 star scale for a trust game to be played by a third wave of participants ("investors"), who chose one giver to invest with based on these ratings.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (givers); monetary reward outcomes and generosity proportion |
| Target (learns about) | Other (givers); trustworthiness/reputation |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, w, β |
| θ, social parameter | w |
| Y, fit to | Choice behavior (learning phase partner selection choices) |

## Computational level

**Players:** Multi-agent (3 waves: givers, recipients, investors); recipients rate 4 givers (2 higher-wealth, 2 lower-wealth); investors choose 1 giver

**Agent constellation:** Cascade (Design explicitly forms a 3-generation sequential chain: Wave 1 givers' behavior is learned by Wave 2 recipients, whose star ratings are then passed to Wave 3 investors who choose a giver based on that reputational information — a fixed-order transmission chain across 3+ agent roles, distinct from the underlying multi-target learning phase (which alone would be Group).)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Reputation; Trait and impression learning; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the points each giver will share and whether they will pick the generous allocation, generating reward and generosity prediction errors.
- Inference: Inferring each giver's generosity (probability of sharing 50%) as a trait distinct from the raw reward they provided.
- Evaluation: Integrating generosity value and reward value into an expected value that drives partner choice and the subsequent one-to-five-star recommendation of each giver for a trust game.

**Partner type:** human (Givers (Wave 1) and investors (Wave 3) were real MTurk participants; the coded learner is the Wave 2 recipient, whose ratings determined real investments and payouts.)

**Setting:** online

**Stimuli:** Face avatars, binary monetary feedback, 1-to-5 star reputation ratings

**Keywords:** social behavior, rewards, reciprocity, inequality, open data, open materials

### Main results and effect sizes

- Main Results:
- Effect of giver wealth on star ratings (b = 0.35, SE = 0.06, t(82.75) = 6.39, p < .001, 95% CI [0.24, 0.47])
- Effect of giver generosity on star ratings (b = 1.11, SE = 0.05, t(235) = 22.42, p < .001, 95% CI [1.01, 1.21])
- Total variance explained: R²_m = .59, R²_c = .69
- Difference of generosity vs. wealth coefficients (difference = 0.75, SE = 0.08, chi-sq(1) = 95.10, p < .001)
- Investors chose highest-rated giver 93% of the time
- Investments in higher-wealth givers: 755 cents vs. lower-wealth: 379 cents (chi-sq(1, N=82) = 9.56, p = .002)
- Correlation between w and preferential reputation for higher-wealth givers: r(83) = −.41, p < .001, 95% CI [−0.57, −0.22]

**Effect sizes:**

- Main Results:
- Effect of giver wealth on star ratings (b = 0.35, SE = 0.06, t(82.75) = 6.39, p < .001, 95% CI [0.24, 0.47])
- Effect of giver generosity on star ratings (b = 1.11, SE = 0.05, t(235) = 22.42, p < .001, 95% CI [1.01, 1.21])
- Total variance explained: R²_m = .59, R²_c = .69
- Difference of generosity vs. wealth coefficients (difference = 0.75, SE = 0.08, chi-sq(1) = 95.10, p < .001)
- Investors chose highest-rated giver 93% of the time
- Investments in higher-wealth givers: 755 cents vs. lower-wealth: 379 cents (chi-sq(1, N=82) = 9.56, p = .002)
- Correlation between w and preferential reputation for higher-wealth givers: r(83) = −.41, p < .001, 95% CI [−0.57, −0.22]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (givers) [social] |
| Source content | outcome (points shared = reward value) and (social): action/policy (proportion shared = generosity) [non-social] |
| Target type | other (givers) [social] |
| Target content | state (mental state; traits — trustworthiness/reputation) [social] |

## Algorithmic level

**Winning model:** Same model as Study 1. Reward-Generosity RL model (α, w, β). Study 2 fitted params: α mean = 0.38, median = 0.28; w mean = 0.41, median = 0.37; β mean = 0.34, median = 0.14.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): Study 2 mean = 0.38, median = 0.28
- w (weighting parameter) [S]: Study 2 mean = 0.41, median = 0.37
- β (exploration/inverse temperature): Study 2 mean = 0.34, median = 0.14

**Update rule (LLM generated):**

```text
Q_t = Q_{t−1} + α δR_t (1); G_t = G_{t−1} + α δG_t (2); δR_t = reward_t − Q_{t−1} (3); δG_t = generosity_t − G_{t−1} (4) (Study 1, 'Model', p. 611; the same model is applied to Study 2, 'Model' p. 612 and Fig. 3b)
```

**Social term (LLM generated):**

$$
EV = w (GV) + (1 - w) Q
$$

**Social parameter(s):** w (weighting parameter) — same as Study 1

**Social parameter, fitted value:** w = 0.41

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Reward-Generosity RL model | Rescorla-Wagner | 3 | MAP estimation |

**Comparison metric:** N/A — only one model tested

**Fitting method:** Individual-level fit (MAP estimation, same priors as Study 1)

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

**Population:** healthy adults (19–70)

**Sample size:** Study 2: Wave 1 (givers) N = 101 (45F, 56M; ages 19–70, M = 34.92); Wave 2 (recipients) N = 85 after exclusions (46F, 54M; ages 18–65, M = 34.22; 15 excluded); Wave 3 (investors) N = 82 (40F, 41M, 1 undisclosed; ages 20–66, M = 34.21)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Participants with lower w (learning more from reward than generosity) reciprocated with and gave higher reputation to wealthier givers (r=-.33 Study 1, r=-.41 Study 2).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Same paper-level limitations as Study 1.

**Future directions (from the paper):**

- When people are cued to focus on a given form of value, they can tune their attention toward relevant features of the environment
- this suggests that cuing people to focus on others' generosity might tune social marketplaces in a manner that mitigates their effect on wealth disparities.
- Reward-based reinforcement learning most strongly influences people who directly gain from others, not those who merely observe those gains from a distance
- observers might more impartially assign positive reputations to generous givers, minimizing the effects of wealth.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `all_models_tested`: LOW confidence — only one model described; paper states it was "validated in previous work" but no alternative models compared in this paper
- `model_comparison_metric`: N/A — no model comparison performed (only 1 model)
- `preregistered`: MEDIUM — not mentioned in paper; marked "Not reported"
- `limitations_reported`: MEDIUM — authors discuss limitations in Discussion but do not have a formal limitations section

---

Study ID `a95f701fd9e24ed4f_s2` · [Open this study on the review website](../index.html#paper/hackel2018b)
