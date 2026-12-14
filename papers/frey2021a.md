# Frey et al. (2021)

**Social reinforcement learning as a predictor of real-life experiences in individuals with high and low depressive symptomatology. Psychological Medicine, 51, 408-415**

Frey, A.-L., Frank, M. J., & McCabe, C. (2021). Social reinforcement learning as a predictor of real-life experiences in individuals with high and low depressive symptomatology. Psychological Medicine, 51, 408-415.

2021 · peer-reviewed journal · [DOI: 10.1017/S0033291719003222](https://doi.org/10.1017/S0033291719003222)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Higher depressive symptoms were linked to slower learning from approval and disapproval but not from money, and this social learning measure predicted more time spent in unpleasant social situations in daily life. A laboratory learning parameter can connect to real social outcomes, which supports treating impaired social feedback learning as more than a task artifact.

**Research question (LLM generated):** Whether reduced learning from social approval is associated with depressive symptoms and with the quality of social experience outside the laboratory.

**Study focus (LLM generated):** Social vs monetary reinforcement learning rates as predictors of real-life social experience, in high vs low depressive symptomatology

**Task description:** Participants chose between pairs of party decoration items and received positive (like), neutral, or negative (dislike) social feedback ostensibly from two co-participants, or monetary outcomes (win/nothing/lose 5p) in a non-social condition; items had probabilistic outcome contingencies (75%/25%).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (two ostensible co-participants); social approval/disapproval feedback (like/neutral/dislike) |
| Target (learns about) | World; stimulus-action-outcome contingencies (which items yield positive vs negative feedback) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (single learning rate), d (outcome valuation), ω (memory decay), τ (temperature) |
| θ, social parameter | alpha [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 ostensible co-participants providing feedback)

**Agent constellation:** Group [medium confidence] (Feedback (like/neutral/dislike) is presented as coming jointly from 'the other two people' with whom the participant is ostensibly completing the task (in reality computer-generated); this is a small collective feedback source rather than one individually-identified partner, so it does not cleanly fit Dyadic-observation (which specifies ONE other agent). No back-and-forth exchange occurs (the co-participants never respond to the learner's choices), so coded as Group (multi-partner/crowd feedback) rather than Dyadic-interactive.)

**Topic (LLM generated):** Advice, instruction and communicated information; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting which of two party decoration items is more likely to elicit a 'like' rather than a 'dislike' from the two ostensible raters (75%/25% contingencies), also probed by explicit feedback-expectancy ratings.
- Evaluation: Updating item values from positive and negative prediction errors with separate gain and loss learning rates (alpha_G, alpha_L) plus choice-bias, decay and outcome-valuation terms.

**Partner type:** artificial (Participants were told the like/neutral/dislike feedback came from two other people completing the task with them; in reality all feedback was computer-generated, and participants were debriefed about the deception.)

**Setting:** lab

**Stimuli:** Party decoration images; social feedback (thumbs up/horizontal/down icons); monetary feedback (coin/circle/crossed-out coin)

**Keywords:** Computational modeling, decision-making, depression, real-life experiences, reinforcement learning, social behavior

### Main results and effect sizes

- HD participants showed significantly lower learning rates than LD subjects in social condition (U = 1277, p = 0.040)
- No group differences in non-social learning parameters
- Reduced social learning rates predicted more time in unpleasant social situations (beta = -0.45, p = 0.046), controlling for BDI
- Higher outcome valuation (d) predicted more time in unpleasant social situations (beta = 0.31, p = 0.016)
- Social anhedonia predicted less time in pleasant social situations (beta = -0.49, p < 0.001)
- HD showed heightened negative feedback expectancy biases across conditions (F(1,88) = 5.33, p = 0.023)
- Overall regression predicting unpleasant social time: L(6) = 16.21, p = 0.013, R2 = 0.19
- Regression predicting pleasant social time: L(5) = 18.06, p = 0.003, R2 = 0.22

**Effect sizes:**

- R2 = 0.19 (unpleasant social situations regression); R2 = 0.22 (pleasant social situations regression); R2 = 0.31 (time spent with friends regression); beta = -0.45 (LR -> unpleasant social); beta = 0.31 (d -> unpleasant social); beta = -0.49 (RSAS -> pleasant social)

### Source and target

- Learning from social feedback (like/neutral/dislike from ostensible co-participants) about which stimulus-action pairs yield positive vs negative outcomes

## Algorithmic level

**Winning model:** Q16: Q-learning with 1 alpha, d (outcome valuation), omega (memory decay), tau (temperature)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): single LR (alpha_G = alpha_L); HD social mean significantly lower than LD (U = 1277, p = 0.040) [fitted values not reported in main text]
- d (outcome valuation): impact of rewards/punishments relative to initial expectation
- omega (memory decay): forgetting during rating periods [social condition only]
- tau (temperature): exploration vs exploitation
- w (choice/sticky bias): tendency to repeat choices [non-social condition only]

**Update rule (LLM generated):**

```text
Q_A(t+1) = Q_A(t) + α_G * max[0, r(t) − Q_A(t)] + α_L * min[0, r(t) − Q_A(t)]; decay at trial 37: Q_i(37) = Q_i(37) + ω * [0 − Q_i(37)]; choice: P_A(t) = e^{[Q_A(t) + c_A(t)*φ]/τ} / (e^{[Q_A(t) + c_A(t)*φ]/τ} + e^{[Q_B(t) + c_B(t)*φ]/τ}), with c_A(t) = γ*c_A(t−1)
```

**Social parameter(s):** alpha [S]: learning rate in the social condition, significantly lower in HD than LD participants; d [S]: outcome valuation parameter in social condition (predicted time in unpleasant social situations)

**Social parameter, fitted value:** alpha [S]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q16 (social winning) | Q-learning | 4 | AICw |
| Q5 (non-social winning) | Q-learning | 4 | AICw |
| Other Q-learning variants (2-7 params) | Q-learning | 2-7 | AICw |

**Comparison metric:** AIC weights (Akaike Information Criterion weights)

**Fitting method:** individual-level-fit (maximum likelihood estimation)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral (part online, part in-lab)

**Population:** clinical (18–45)

**Sample size:** N = 92 (HD = 40, LD = 52; tested at university: 50, online: 42); ages 18-45; 72 female, 20 male. One LD participant excluded from task analyses.

**Publication type:** peer-reviewed journal

**Preregistered:** FALSE

**Code / repository:** not reported

**Limitations (from the paper):**

- Excluding HD individuals based on medication use could have led to a mix of treatment-resistant and newly diagnosed participants
- online vs in-lab testing environments may have differed despite controlling for location
- cross-sectional design precludes causal inference about whether early social learning impairments predict later social withdrawal
- authors note results from similarly well-fitting model for pleasant social situations were "somewhat different" indicating parameter-related findings are not robust and should be interpreted with caution.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested (LOW): Full list of models in Supplementary Table S1, not accessible; only winning models named in main text
- model_params (MEDIUM): Fitted mean parameter values not reported in main text; only group comparison statistics given
- wc_rule3 (MEDIUM): Simulation mentioned but details in inaccessible supplement
- wc_rule5 (MEDIUM): Parameter recovery mentioned but details in inaccessible supplement
- wc_rule8 (MEDIUM): Validation mentioned alongside simulation/recovery but unclear if formal posterior predictive check performed

## Task figure

![Task figure](../task_figures/a6a7eaf0b8cc43d62.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a6a7eaf0b8cc43d62_s1` · [Open this study on the review website](../index.html#paper/frey2021a)
