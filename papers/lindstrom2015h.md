# Lindström et al. (2015), Study 4 of 4

**Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans**

Lindström, B., & Olsson, A. (2015). Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans. *Journal of Experimental Psychology: General*, *144*(3), 688-703. http://dx.doi.org/10.1037/xge0000071

2015 · peer-reviewed journal · [DOI: 10.1037/xge0000071](https://doi.org/10.1037/xge0000071)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2015e.md) · [Study 2](lindstrom2015f.md) · [Study 3](lindstrom2015g.md) · Study 4

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** An arbitrary choice introduced at the start of a chain was still preferred several transmission steps later, so the individual-level mechanism of reinforcing threat omission is sufficient to sustain a group-level tradition. Cultural persistence of protective customs need not require anyone in the chain to believe the custom works.

**Research question (LLM generated):** Whether an arbitrary avoidance behavior can persist across a chain of people who each only see the previous person's choices.

**Study focus (LLM generated):** Social transmission / emergence of behavioral traditions: cross-generational transmission of avoidance behavior in a diffusion chain

**Task description:** Ten independent five-generation transmission chains: the first generation observed the computerized demonstrator choosing option A on all 20 observation trials, and every later generation observed the 20 choices (but not the consequences) of the previous real participant in their chain before making their own 20 choices under threat of shock. Choice A remained above chance across all generations and each generation's P(A) predicted the next generation's P(A) (r(48) = .35).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed action choices (no outcome information visible). |
| Target (learns about) | World; which action to select to avoid punishment. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_I (individual learning rate), alpha_O (social/observational learning rate), Omega (psychological impact of punishment omission; also scales the softmax) |
| θ, social parameter | alpha_O |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single demonstrator (computerized in Exp 1-3; real prior participant in Exp 4). Experiment 4: multi-agent transmission chain (5 generations x 10 chains, N=50).

**Agent constellation:** Cascade

**Topic (LLM generated):** Learning strategies, modalities and selection; Norms, conformity and collective influence; Groups, identity and social structure; Affective, moral and prosocial learning; Imitation; Social transmission and cascades; Cultural transmission; Social threat and fear

**Agent goal:**

- Evaluation: Assigning an action value to the fractal chosen by the preceding generation and maintaining it through the internal reward of avoiding a threatened but never delivered shock.
- Action / policy: Choosing which fractal to select across 20 trials under threat of shock, with that choice sequence becoming the social information shown to the next generation.

**Partner type:** mixed (The first generation in each of the ten chains observed the computer-controlled Demonstrator; generations two to five observed the 20 real choices of the actual preceding participant in their chain.)

**Setting:** lab

**Stimuli:** Abstract fractals (red/green color hue), mild electric shocks (100 ms DC-pulse), "\$" symbol for reward condition (Exp 2).

**Keywords:** Social learning, reinforcement learning, punishment, avoidance, traditions

### Main results and effect sizes

- Experiment 4 (N = 50) tested the second prediction, that behavior transmits across individuals to form a tradition, using ten independent five-generation transmission chains in which each participant observed only the choices of the previous participant and the first generation observed the computerized demonstrator
- Choice of the demonstrated option stayed above chance across all generations (beta = 3.22, SE = 1.1, p = .003, 95% CI [1.06, 5.36]) and the proportion of A choices in one generation predicted the proportion in the next (r(48) = .35, p = .01), which is the paper's direct evidence for a transmitted tradition in the absence of any actual punishment
- Transmission was not monotonic: a quadratic effect of generation (beta = 17.74, SE = 5.37) captured a dip in the third generation followed by recovery, and by the fifth generation individual participants had converged on either all-A or all-B, consistent with the two attractor states the model produces at the individual level
- Within-generation reinforcement matched Experiment 1 (choice t-1 beta = 9.99, SE = 1.34, z = 7.44; P(A|A) = 0.97, P(A|B) = 0.17), so an arbitrary tradition can be lost and regained while the group-level majority persists
- Reading the four experiments together, the paper's argument is that faithful copying under threat plus reinforcement from successfully avoiding punishment jointly generate traditions, matching the agent-based simulations in which avoidance traditions emerge at punishment probabilities below 1% and even at zero

**Effect sizes:**

- beta = 3.22, SE = 1.1, p = .003, 95% CI [1.06, 5.36]; r(48) = .35, p = .01; beta = 17.74, SE = 5.37; choice t-1 beta = 9.99, SE = 1.34, z = 7.44; P(A|A) = 0.97, P(A|B) = 0.17

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (observed action choices between two options) [social] |
| Target type | world (which action is safe vs. punished) [non-social] |
| Target content | action/policy (which action to choose to avoid punishment) [non-social] |

## Algorithmic level

**Winning model:** Same individual-level RL model with behavior copying and rewarding punishment omission, fitted per participant by maximum likelihood; generation-level dynamics (including the dip in generation 3) were interpreted via high estimates of the omission/punishment-value parameter and the two-attractor structure identified in the agent-based simulation.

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

**Sample size:** N = 50 (25 women) = 10 chains x 5 generations; separate sample.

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
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence -- mean fitted values referenced in Supplemental Table 1 which is not accessible from the main text
- winning_model formula: HIGH confidence -- equations explicitly provided in the Appendix (Equations 1-5)
- wc_guidelines Rule 8: MEDIUM confidence -- qualitative model validation performed but no formal posterior predictive check
- learning_mode target_type: MEDIUM confidence -- categorized as "world" (which action is safe) but could also be interpreted as learning about the demonstrator's policy; the paper frames it as learning which action avoids punishment rather than learning about the demonstrator per se

---

Study ID `ad3e6a3d753e0ec06_s4` · [Open this study on the review website](../index.html#paper/lindstrom2015h)
