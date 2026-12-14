# Allidina et al. (2021), Study 2 of 5

**Avoidance begets avoidance: A computational account of negative stereotype persistence**

Allidina, S., & Cunningham, W. A. (2021). Avoidance begets avoidance: A computational account of negative stereotype persistence. *Journal of Experimental Psychology: General*, *150*(10), 2078–2099. https://doi.org/10.1037/xge0001037

2021 · peer-reviewed journal · [DOI: 10.1037/xge0001037](https://doi.org/10.1037/xge0001037)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](allidina2021a.md) · Study 2 · [Study 3](allidina2021c.md) · [Study 4](allidina2021d.md) · [Study 5](allidina2021e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The effect replicated closely, which matters because the account rests on an added term, the value accruing to avoidance itself, of a kind that is easy to overfit within a single dataset.

**Research question (LLM generated):** Whether the persistence of group impressions under approach-contingent feedback replicates in an independent sample.

**Study focus (LLM generated):** Replication of the approach-contingent stereotype-persistence effect

**Task description:** Participants repeatedly chose to approach or avoid individual aliens from two visually distinct species; approaching yielded +1 or -1 point probabilistically while avoiding yielded no information, so belief updating was contingent on approach. Replication of Study 1; the authors report the two together because results were highly similar.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary outcomes from approaching aliens (reward/loss feedback) |
| Target (learns about) | Group (novel alien species); group-level cooperativeness/trait |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), initial value V0, h (avoidance parameter, shared across groups) |
| θ, social parameter | h |
| Y, fit to | choice behavior (approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (two alien groups with multiple individual members per group)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a given alien will give or take a point if approached, based on its species membership.
- Inference: Inferring the cooperativeness of each alien species and generalizing it to unseen new members, including members of a never-encountered third species at rating.
- Evaluation: Updating a group-level value that drives approach, with an avoidance parameter testing whether avoidance makes an already-negative group value more negative.
- Action / policy: Choosing approach versus avoidance for each alien encountered.

**Partner type:** artificial (Fictional computer-controlled alien characters; two of three skin colors seen during the task, the third only in the post-task rating phase.)

**Setting:** online

**Stimuli:** Alien faces (color-coded species: green, blue, yellow), binary monetary outcomes (+1/-1 points)

**Keywords:** avoidance, stereotypes, reinforcement learning, social learning

### Main results and effect sizes

- Study 2 (N = 100) replicated Study 1 with three visually distinct alien species rather than two, only two of which were encountered during the task, so that a never-encountered third group could be rated afterwards
- The behavioral pattern was highly similar to Study 1 and the authors report the two studies' approach analyses together (initial learning b = -1.01, chi2(1) = 3934.82; generalization to new equal-cooperating members b = -1.07, chi2(1) = 618.92, R2 = .145)
- The single-avoidance-parameter model again gave the best fit (DIC 13,513.78 vs 13,678.08 for the null and 13,585.13 for separate parameters), with the 95% HDI of the avoidance parameter excluding zero (-0.11 [-0.21, -0.03]), independently confirming that avoided groups are negatively updated
- As in Study 1, explicit cooperativeness ratings were best predicted by the model without avoidance reinforcement

**Effect sizes:**

- initial learning b = -1.01, chi2(1) = 3934.82; generalization to new equal-cooperating members b = -1.07, chi2(1) = 618.92, R2 = .145

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/loss from alien cooperation/defection) [non-social] |
| Target type | group (novel alien species as social group proxy) [social] |
| Target content | state (group cooperativeness / trait inference about group) [social] |

## Algorithmic level

**Winning model:** RW group-value learning with a single avoidance-reinforcement parameter for both groups (alpha, beta, prior/initial-belief, eta): V(t+1)=V(t)+alpha*(R(t)-V(t)) on approach; V(t+1)=V(t)+alpha*eta on avoidance when V(t)<0; softmax choice. Winner on DIC in both samples (Study 1: 12,355.46 vs 12,506.29 null and 12,557.70 two-parameter; Study 2: 13,513.78 vs 13,678.08 and 13,585.13). Explicit ratings were nevertheless best predicted by the NULL (no-avoidance-reinforcement) model.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): Studies 1-5 fitted values range 0.04-0.13
- beta (inverse temperature): Studies 1-5 fitted values range 4.26-5.83
- Starting value (initial belief about cooperation): Studies 1-5 fitted values range 0.16-0.31
- h (avoidance reinforcement parameter) [S]: Studies 1-5 fitted values range -0.06 to -0.25 for bad group; 95% HDI excludes 0 in Studies 1-3, 5
- kappa (avoidance update modifier in full feedback condition, Studies 4-5): governs degree of value updating after avoidance when feedback is provided

**Update rule (LLM generated):**

```text
V_{t+1} = V_t + a(R_t - V_t) [approach trials; Method, Study 1, 'Reinforcement Learning Models', p. 2083: 'V tþ1 ¼V t þaðR t (cid:1)V t Þ', where V_t is the value at time t, R_t the outcome (-1 or 1) and a the learning rate]; after avoidance when the group value is negative: V_{t+1} = V_t + a*h [p. 2084: 'V tþ1 ¼V t þ ah', h = avoidance parameter]; choice: p(approach) = 1/(1 + e^{-b V_t}) [p. 2083]
```

**Social term (LLM generated):**

$$
V_{t+1} = V_t + a*h
$$

**Social parameter(s):** h (avoidance reinforcement parameter) — governs the degree to which value representations of a social group are negatively updated after avoidance; a negative value indicates self-reinforcing avoidance (avoiding makes the group seem more negative)

**Social parameter, fitted value:** h (range -0.06–-0.25)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| No avoidance parameter (null) | Rescorla-Wagner | 3 | DIC |
| One avoidance parameter (both groups) | Rescorla-Wagner | 4 | DIC |
| Two avoidance parameters (separate per group) | Rescorla-Wagner | 5 | DIC |

**Comparison metric:** DIC (deviance information criterion); also 95% HDI estimation approach; AIC/BIC for predicting explicit ratings

**Fitting method:** individual-level-fit (hierarchical Bayesian parameter estimation via JAGS, 3 chains x 200,000 samples, 20,000 burn-in)

**Fitted data:** choice behavior (approach/avoid decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 100 (Amazon Mechanical Turk; 54 female, 46 male; M_age = 39.1).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The social world is very complex and our behavioral paradigm is necessarily simple to isolate the processes of interest"
- "to better generalize these processes to the real world, it will be necessary to consider a variety of more complex factors such as different numbers and types of groups, varied behaviors that go beyond a simple approach/avoid or positive/negative dichotomy, and historical and systemic power differentials between groups"
- "another critical way in which these processes may differ in the social and nonsocial domains is the reciprocal nature of impression formation"
- authors acknowledge they "cannot conclusively distinguish" whether avoidance reinforcement operates at the level of stimulus-response associations vs explicit representations

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `wc_guidelines` rule 3: MEDIUM confidence — parameter recovery is mentioned as being in supplement (Figure 2), but simulation before fitting is not explicitly described in main text
- `wc_guidelines` rule 8: MEDIUM confidence — model validation is indirect (predicting ratings from model values) rather than formal posterior predictive check
- Supplement not available in papers folder — some details may be missing

---

Study ID `a1cf8e25627c14bde_s2` · [Open this study on the review website](../index.html#paper/allidina2021b)
