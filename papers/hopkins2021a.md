# Hopkins (2021)

**The neuro-computational role of uncertainty in anxiety (Doctoral thesis, University College London). Chapter 5: Computational phenotyping of anxiety**

Hopkins, A. K. (2021). The neuro-computational role of uncertainty in anxiety (Doctoral thesis, University College London). Chapter 5: Computational phenotyping of anxiety.

2021 · thesis · [code/repository](https://osf.io/hx6p9/forpre-registration)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preregistered, code available, online, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning about oneself from negative social feedback, and a low prior positivity about the self, tracked a general cognitive distress dimension rather than social anxiety specifically once shared variance across dimensions was removed, and parameters indexing uncertainty were unrelated to any dimension. This cautions against reading social evaluation learning biases as markers of social anxiety in particular.

**Research question (LLM generated):** Whether computational parameters from several tasks, including learning about oneself from social evaluation, map onto separable dimensions of anxiety.

**Study focus (LLM generated):** Computational phenotyping of anxiety; cross-task relationships between threat bias, social evaluation learning, aversive learning, and avoidance; relationships between computational parameters and anxiety symptom dimensions

**Task description:** Participants completed four cognitive tasks assessing threat bias, social evaluation learning, aversive learning, and avoidance, plus extensive anxiety/mood questionnaires. The social evaluation task was identical to Chapter 4 (Button et al., 2015 paradigm). Relationships between computational parameters from all tasks and anxiety symptom dimensions (cognitive, social, somatic) were assessed.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (a computer persona); probabilistic positive/negative social evaluation feedback |
| Target (learns about) | Self (own social attributes/likeability) and other (another person's attributes) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α_self, β_self, α_other, β_other, α_init, β_init, mem, τ |
| θ, social parameter | lambda_self_neg [S] |
| Y, fit to | choice behavior (all tasks); response times (DDM/threat bias)<br>- Confidence: HIGH |

## Computational level

**Players:** Single agent (participant), multi-target (6 computer personas for social evaluation task)

**Agent constellation:** Group

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Social approval and self-esteem; Evaluative feedback from an agent; Trait and impression learning; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting whether a given computer persona would endorse a positive or a negative word about the participant (self blocks) or about an unknown other person (other blocks).
- Inference: Inferring each persona's underlying evaluative disposition (probability of giving positive attributions), represented in the belief-update model as persona-specific alpha/beta beliefs with associated uncertainty.
- Evaluation: Updating beliefs about one's own positive versus negative social attributes (the negative self-bias, indexed by the self-negative learning rate and the trait positive self-belief parameter) from the personas' approval and disapproval.

**Partner type:** artificial (Six computer personas (self-like, self-neutral, self-dislike, other-like, other-neutral, other-dislike) that endorsed positive or negative words with fixed probabilities (0.8/0.5/0.2).)

**Setting:** online

**Stimuli:** Positive/negative attribute words, computer personas (social evaluation); threatening/neutral words (threat bias); spaceship game with asteroid belts (aversive learning); cartoon town environments with cakes/viruses (avoidance)

### Main results and effect sizes

- Trait anxiety associated with higher self-negative learning rate and lower trait self-positivity (replication of Ch4 findings)
- Extended findings: high trait anxiety also associated with lower self-positive learning rate and lower initial bias (new findings not in Ch4)
- Belief-update model: reduced alpha_self and increased beta_self in high anxiety
- Cognitive anxious-depression dimension: higher self-negative learning rates and lower trait self-positivity (95% CI excludes 0)
- Social anxiety dimension: associated with threat drift rate but NOT social evaluation parameters when shared variance removed
- Somatic anxiety dimension: lower self-negative learning rate (opposite direction); reduced threat learning
- Criterion (C) parameter associated with all three anxiety dimensions (general threat classification bias)
- PLS analysis: one 'general distress' component; self-negative learning rate and alpha_self loaded significantly
- No uncertainty parameters associated with any anxiety dimension

**Effect sizes:**

- Social evaluation parameters (from Bayesian regression, independent models):
- lambda_self_neg on Cognitive dimension: beta = 0.14 [CI 0.05, 0.23]
- alpha_self on Cognitive dimension: beta = -0.19 [CI -0.02, -0.29] (note: table is reversed in text extraction)
- lambda_self_neg on Social dimension: beta = 0.13 [CI 0.03, 0.22]
- alpha_self on Social dimension: beta = -0.12 [CI -0.22, -0.04] (approximate from figure/table)
- Note: Exact values difficult to parse from OCR-corrupted Table 5.6; confidence MEDIUM on precise values

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer personas) [social] |
| Source content | outcomes (positive/negative social evaluation feedback) [social] |
| Target type | self (own social attributes) and other (another person's attributes) [social] |
| Target content | state (mental state; self-belief / trait self-positivity) [social] |

## Algorithmic level

**Winning model:** Same models as Ch4 applied to new sample: 1. Associative: Self/other asymmetric valence RW (6 params: lambda_self_pos, lambda_self_neg, lambda_other, init, positivity bias, tau) 2. Belief-update: Self/other BU (8 params: alpha_self, beta_self, alpha_other, beta_other, alpha_init, beta_init, mem, tau) - Additionally for other tasks: SDT + DDM (threat bias); Leaky beta asymmetric (aversive learning, 6 params); Leaky beta valence + sticky (avoidance, 7 params)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Rescorla-Wagner; Bayesian belief updating

**Class:** Prediction error learning (asymmetric valence, self vs other referent); belief updating

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- AL: lambda_self_pos [S], lambda_self_neg [S], lambda_other [S], init, positivity_bias, tau
- BU: alpha_self [S], beta_self [S], alpha_other [S], beta_other [S], alpha_init, beta_init, mem, tau

**Update rule (LLM generated):**

$$
\alpha _{state,t+1} = (1 - \eta ) \alpha _{state,t} + \eta  + o_t ; \beta _{state,t+1} = (1 - \eta ) \beta _{state,t} + \eta  + (1 - o_t), with \alpha _t = \alpha _{trait} + \alpha _{state,t}, \beta _t = \beta _{trait} + \beta _{state,t}
$$

**Social term (LLM generated):**

```text
α_t = α_trait + α_{state, t}; β_t = β_trait + β_{state, t} (Eq. 18, section 4.5.2), where the trait evidence is split by referent: 'Belief-update self/other (BU S/O) models thus contained α_self/β_self and α_other/β_other trait parameters' (section 4.9, p. 165); key parameter α_self (Table 5.1)
```

**Social parameter(s):** lambda_self_neg [S] (AL); alpha_self [S] (BU) -- same as Chapter 4

**Social parameter, fitted value:** lambda_self_neg [S]

### Model comparison

- Social evaluation: same model space as Chapter 4
- Avoidance: 4 AL models + 8 leaky beta models (Tables S5.1, S5.2)
- Threat bias: SDT (2 params) + DDM (8 params)
- Aversive learning: Leaky beta (from Wise & Dolan, 2020)
- Best avoidance model: Leaky beta valence + sticky + apriori + Rloss (7 params, pseudo-r2 = 0.33)

**Comparison metric:** LOO (social evaluation); WAIC (aversive learning); Chi-square (DDM); AIC, BIC, pseudo-r2 (avoidance)

**Fitting method:** individual-level-fit (MLE via fmincon) + group-level-fit (hierarchical MCMC via RStan for social evaluation; variational inference via PyMC3 for aversive learning; fast-DM for DDM)

**Fitted data:** choice behavior (all tasks); response times (DDM/threat bias)
- Confidence: HIGH

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** online / behavioral

**Population:** healthy adults (M=31.16 (SD=10.94))

**Sample size:** N = 451 (404 with complete data across all tasks; 445 for social evaluation after 6 exclusions); mean age 31.16 (SD 10.94); 167 men, 275 women, 9 non-binary; 370 white, 30 Asian, 20 Black, 27 mixed-race, 7 other. Enriched with high trait anxiety (top 80% STAI targeted for 20% of sample). 86% scored above BFNE clinical cutoff.

**Publication type:** thesis

**Preregistered:** Yes (OSF: https://osf.io/z4rgu/)
- Confidence: HIGH

**Code / repository:** [https://osf.io/hx6p9/forpre-registration](https://osf.io/hx6p9/forpre-registration)

**Limitations (from the paper):**

- Tasks modelled separately without utilizing shared information between tasks within individuals
- study conducted during COVID-19 pandemic which may have influenced participant behaviour
- no relationship found between uncertainty parameters and anxiety despite theoretical predictions
- over-representation of socially anxious individuals in online sample
- models that directly incorporate uncertainty into value computation not tested

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

---

Study ID `a9463d098431ad6f7_s2` · [Open this study on the review website](../index.html#paper/hopkins2021a)
