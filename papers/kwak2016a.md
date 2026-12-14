# Kwak & Huettel (2016)

**Prosocial reward learning in children and adolescents**

Kwak, Y., & Huettel, S. A. (2016). Prosocial reward learning in children and adolescents. *Frontiers in Psychology*, *7*, 1539. https://doi.org/10.3389/fpsyg.2016.01539

2016 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2016.01539](https://doi.org/10.3389/fpsyg.2016.01539)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Adolescents, Developmental psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Younger participants weighted the charity's outcomes relatively more and reported more pleasure at its gains, yet learned the contingencies more slowly than adults. Greater concern for another party does not come packaged with a better ability to learn how to act on it, and the two develop on different timescales.

**Research question (LLM generated):** How children and adolescents differ from adults in learning reward contingencies that affect both themselves and a charity.

**Study focus (LLM generated):** Prosocial learning — developmental differences in how children/adolescents versus adults learn reward contingencies for self and charity in a dynamic social gambling task.

**Task description:** Participants chose among four card decks over 100 trials, each associated with different gain/loss structures for both self and a charity ("Make a Wish!" foundation), in a 2x2 design (self gain/loss x charity gain/loss). After each choice, monetary outcomes for self and charity were displayed, and participants had to learn the reward contingencies over time.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other (charity); monetary reward outcomes for both self and charity from card deck choices. |
| Target (learns about) | World; reward contingencies of card decks affecting self and charity payoffs. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, lambda_S, lambda_C, β |
| θ, social parameter | alpha |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (charity). Cross-sectional comparison: children/adolescents (N=75, ages 8-16) versus adults (N=102, ages 18-36; previously collected sample).

**Agent constellation:** Individual (The charity is a passive monetary beneficiary, not a live agent that acts, observes, or responds; no other live social partner is present in the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Predicting the monetary payoff each of the four decks will yield for oneself and, separately, for the charity, via separate self and charity prediction errors.
- Evaluation: Combining the learned self value and charity value of a deck into a single choice value via the weighting parameter alpha, which indexes how much the participant prioritizes own versus charity reward.

**Partner type:** none (The beneficiary was a charity foundation (Make-A-Wish), receiving a real donation of \$10-16; there was no interacting social counterpart.)

**Setting:** lab

**Stimuli:** Abstract card decks (4 decks), monetary outcomes for self and charity.

**Keywords:** social decision making, adolescence, reward, reinforcement learning, prosociality

### Main results and effect sizes

- Children/adolescents used the WL (self-win, charity-lose) strategy significantly less than adults, indicating greater prosocial sensitivity (age-group-by-strategy-type interaction: F(3,525) = 2.83, p = 0.038)
- Significant age-group-by-block interaction in learning index (F(6.34,1109.01) = 5.55, p < 0.0001), with adults showing steeper learning curves
- Children/adolescents had marginally lower alpha (self vs. charity weighting parameter; t(94) = 1.88, p = 0.064), indicating relatively greater charity sensitivity
- Children/adolescents reported significantly higher altruism on HOQ (t(160) = -3.09, p = 0.002)
- Significant age-group-by-domain interaction in happiness ratings (F(1,175) = 47.95, p < 0.0001): children/adolescents happier winning for charity; adults happier winning for self

**Effect sizes:**

- Age-LI_self correlation within children/adolescents: r = 0.41
- Age-WW strategy correlation within children/adolescents: r = 0.37
- WL strategy-LI_difference correlation: r = -0.24
- Age-model performance correlation within children/adolescents: r = 0.46
- Age-charity mission influence correlation: r = 0.328

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward for self) [non-social] |
| Target type | world (deck reward contingencies for self) [non-social] |
| Target content | outcome (expected value of decks for self) [non-social] |

## Algorithmic level

**Winning model:** Reinforcement learning with dual reward streams: V_ij = alpha * Q_S_ij + (1-alpha) * Q_C_ij; Q updated via separate learning rates lambda_S and lambda_C; softmax choice rule with inverse temperature beta. (4 parameters: alpha, lambda_S, lambda_C, beta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S]: Self vs. charity reward sensitivity weighting (alpha=1 purely selfish, alpha=0 purely charitable). Adults M=0.51 (SD=0.34); Children/adolescents M=0.38 (SD=0.34)
- lambda_S: Learning rate for self rewards. Adults M=0.29 (SD=0.36); Children/adolescents M=0.39 (SD=0.39)
- lambda_C [S]: Learning rate for charity rewards. Adults M=0.28 (SD=0.37); Children/adolescents M=0.25 (SD=0.34)
- beta: Inverse temperature (greediness) parameter. Fitted values not reported.

**Update rule (LLM generated):**

```text
Eqs. (2)-(3), Materials and Methods 'Reinforcement Learning Model' (Front Psychol 7:1539, p. 3): Q_Sij = Q_Si(j−1) + λ_S (R_Sj − Q_Si(j−1)) (2); Q_Cij = Q_Ci(j−1) + λ_C (R_Cj − Q_Ci(j−1)) (3) ['R_S and R_C are the observed reward outcomes for self and charity on the current trial j, λ_S and λ_C are learning rates, and (R_j − Q_j−1) are the reward prediction errors for each reward type']; choice Eq. (4): P(i | β, V_ij) = e^{β V_ij} / Σ_j e^{β V_ij}
```

**Social term (LLM generated):**

```text
Eq. (1) (same section): V_ij = α Q_Sij + (1 − α) Q_Cij ['The parameter α ranges between completely self-interested (α = 1) and completely charity-interested valuation (α = 0)']; and the charity learning rate λ_C in Eq. (3)
```

**Social parameter(s):** alpha — weighting parameter controlling relative sensitivity to self vs. charity rewards (alpha=1 purely selfish, alpha=0 purely charitable); lambda_C — learning rate for charity reward prediction errors.

**Social parameter, fitted value:** alpha = 0.51 (SD = 0.34)

### Model comparison

- [{"name": "Dual-stream RL (self/charity)", "family": "Rescorla-Wagner", "n_params": 4, "metric": "maximum log likelihood"}]
- Note: Only one model was tested/reported.

**Comparison metric:** Maximum log likelihood (no formal model comparison conducted — only one model tested)

**Fitting method:** individual-level-fit (MLE via MATLAB fmincon constrained optimization, fitted individually per subject)

**Fitted data:** choice behavior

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (within-task reward beneficiary: self vs charity (other); plus cross-sectional developmental age-group comparison (children/adolescents vs adults))

**Field of study:** Developmental psychology

**Method:** behavioral

**Population:** mixed (8–16)

**Sample size:** N=177 total (children/adolescents: N=75, 32 males, 43 females, ages 8-16, M=12, SD=3; adults: N=102, 44 men, 58 women, ages 18-36, M=23, SD=4). No Knowledge group excluded from RL analyses: adults N=60, children/adolescents N=35.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Model estimates were compared across age groups and correlated with age/prosocial questionnaires; children/adolescents showed greater weighting of / sensitivity to charity (other) rewards relative to self than adults.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Some participants (in both age groups) failed to choose positive reward decks consistently (No Knowledge group), which may or may not reflect absence of successful learning
- wide age range of children and adolescents used, and future research should narrow the timing of developmental transitions
- prosocial behavior observed could have been influenced by preferences specific to the chosen charitable foundation ("Make a Wish!")
- children and adolescents might give more socially desirable responses, though the implicit RL measure would be more resistant to this than explicit measures.

**Future directions (from the paper):**

- Given the recognized developmental changes in decision making from childhood to adolescence and the correlations with age we observed, future research should narrow down the timing of developmental transitions within this large range.
- It remains possible that some participants do correctly identify the good and bad decks but do not consistently avoid the bad decks, which could be disentangled in future work.
- We cannot completely rule out the possibility that a different pattern of result could be observed with a different social target.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- beta fitted values: LOW — not reported in paper or supplement
- model_comparison_metric: MEDIUM — only MLE mentioned, no formal comparison since single model
- learning_mode target classification: MEDIUM — deck contingencies coded as "world" targets since they represent environment features, though the charity outcomes are social in nature

## Task figure

![Task figure](../task_figures/a5dcc5dc6991a975a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a5dcc5dc6991a975a_s1` · [Open this study on the review website](../index.html#paper/kwak2016a)
