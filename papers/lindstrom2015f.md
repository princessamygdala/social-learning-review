# Lindström et al. (2015), Study 2 of 4

**Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans**

Lindström, B., & Olsson, A. (2015). Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans. *Journal of Experimental Psychology: General*, *144*(3), 688-703. http://dx.doi.org/10.1037/xge0000071

2015 · peer-reviewed journal · [DOI: 10.1037/xge0000071](https://doi.org/10.1037/xge0000071)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2015e.md) · Study 2 · [Study 3](lindstrom2015g.md) · [Study 4](lindstrom2015h.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When the expected outcome was a reward that never arrived, copying did not take hold, so the phenomenon is specific to threat rather than a general consequence of observing another's choice under uncertainty. Aversive and appetitive contexts support social copying to different degrees because the omission of the outcome has opposite reinforcing consequences.

**Research question (LLM generated):** Whether the same faithful copying occurs when what is at stake is a missing reward rather than an avoided harm.

**Study focus (LLM generated):** Control for the reinforcer type: whether copying under omission is specific to threat of punishment rather than to absent reward

**Task description:** Identical observation-then-choice fractal task, except that participants wore no shock electrodes and were told their choices could be rewarded with points (signaled by a '\$' symbol) increasing their chance in a movie-voucher lottery. The '\$' symbol was never shown, making this a reward-omission analogue of Experiment 1.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed action choices (no outcome information visible). |
| Target (learns about) | World; which action to select to avoid punishment. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_I (individual learning rate), alpha_O (social/observational learning rate), Omega (psychological impact of outcome omission; also scales the softmax) |
| θ, social parameter | alpha_O |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single demonstrator (computerized in Exp 1-3; real prior participant in Exp 4). Experiment 4: multi-agent transmission chain (5 generations x 10 chains, N=50).

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Imitation; Copy strategies

**Agent goal:**

- Evaluation: Updating the action value of each fractal when an expected reward ('\$' symbol) fails to appear, which produces negative prediction errors and drives exploration rather than persistence.
- Action / policy: Choosing between the two fractals across 20 trials in the hope of earning points toward a movie-voucher lottery.

**Partner type:** artificial (Computer-controlled Demonstrator choosing option A on all 20 observation trials, described to participants as a previous participant.)

**Setting:** lab

**Stimuli:** Abstract fractals (red/green color hue), mild electric shocks (100 ms DC-pulse), "\$" symbol for reward condition (Exp 2).

**Keywords:** Social learning, reinforcement learning, punishment, avoidance, traditions

### Main results and effect sizes

- Experiment 2 (N = 20) was identical to Experiment 1 except that no shock electrodes were attached and participants believed their choices could earn points toward a lottery, with a "\$" symbol standing in for the omitted reward exactly as omitted punishment had been unsignalled in Experiment 1
- This rules out the possibility that copying in Experiment 1 reflected the absence of any external reinforcer, or retarded individual learning, rather than the threat of punishment specifically
- Choices were distributed at random with no social influence (beta = 0.35, SE = 0.42, p = .41, 95% CI [-0.48, 1.17], or [0.38, 0.73] on the probability scale)
- A general tendency to repeat previous actions remained (beta = 1.84, SE = 0.67, z = 2.71, p = .007) but was far weaker than under threat of punishment (Experiment 1 vs 2: beta = 5.30, SE = 1.71, z = 4.09; Experiment 4 vs 2: beta = 4.63, SE = 1.44, z = 3.22), and the conditional probabilities were correspondingly exploratory (P(A|A) = 0.6, P(A|B) = 0.37)
- Omission of an expected reward therefore produces exploration, whereas omission of an expected punishment produces highly imitative and non-exploratory behavior

**Effect sizes:**

- beta = 0.35, SE = 0.42, p = .41, 95% CI [-0.48, 1.17], or [0.38, 0.73] on the probability scale; beta = 1.84, SE = 0.67, z = 2.71, p = .007; Experiment 1 vs 2: beta = 5.30, SE = 1.71, z = 4.09; Experiment 4 vs 2: beta = 4.63, SE = 1.44, z = 3.22

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (observed action choices between two options) [social] |
| Target type | world (which action is safe vs. punished) [non-social] |
| Target content | action/policy (which action to choose to avoid punishment) [non-social] |

## Algorithmic level

**Winning model:** Same individual-level RL model with behavior copying and outcome-omission updating, fitted per participant by maximum likelihood; here reward omission produced negative prediction errors and hence exploratory rather than imitative behavior.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_I (individual/asocial learning rate): regulates sensitivity to prediction errors from own experience. [Fitted values reported in Supplemental Table 1, not accessible.]
- alpha_O [S] (social/observational learning rate): regulates how strongly observed actions of demonstrator affect expected action values. [Fitted values reported in Supplemental Table 1, not accessible.]
- gamma (inverse temperature / RPO sensitivity): scales reinforcement value of successfully avoiding punishment; lower values = stronger RPO influence, more exploitative behavior. [Fitted values reported in Supplemental Table 1, not accessible.]

**Update rule (LLM generated):**

$$
Q_i(t + 1) = Q_i(t) + \alpha I * \delta (t)
$$

**Social term (LLM generated):**

```text
Observational learning: Q_i(t + 1) = Q_i(t) + αO * δ(t) (Eq. 3); δ(t) = 1 − Q_i(t) (Eq. 4) (Appendix, p. 703): the observed action of the Demonstrator is assumed to have a positive action value R = 1, scaled by the social learning rate αO
```

**Social parameter(s):** alpha_O [S]: social learning rate determining the strength of behavior copying from the demonstrator's observed actions.

**Social parameter, fitted value:** alpha_O

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL with BC + RPO (individual-level model) | Rescorla-Wagner | 3 | MLE |

**Comparison metric:** MLE (maximum-likelihood estimation for individual parameter fitting); no formal model comparison between competing models reported.

**Fitting method:** individual-level-fit (maximum-likelihood optimization, fit individually to each participant's trial-by-trial choices)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 20 (9 women); separate sample, no overlap with the other experiments.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The experimental investigation is limited to a specific timescale (brief) and a punishment currency (electric shocks)
- the discrepancy between theoretical scope and experimental investigations is acknowledged
- the model represents the simplest computational implementation and alternative representational accounts (model-based RL) could produce identical behavioral predictions
- the agent-based model did not include heritable traits or strategic interaction
- network-based transmission biases were not modeled
- the focus on direct observation excludes verbal/symbolic social learning
- results may not generalize to situations with external rewards.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence -- mean fitted values referenced in Supplemental Table 1 which is not accessible from the main text
- winning_model formula: HIGH confidence -- equations explicitly provided in the Appendix (Equations 1-5)
- wc_guidelines Rule 8: MEDIUM confidence -- qualitative model validation performed but no formal posterior predictive check
- learning_mode target_type: MEDIUM confidence -- categorized as "world" (which action is safe) but could also be interpreted as learning about the demonstrator's policy; the paper frames it as learning which action avoids punishment rather than learning about the demonstrator per se

---

Study ID `ad3e6a3d753e0ec06_s2` · [Open this study on the review website](../index.html#paper/lindstrom2015f)
