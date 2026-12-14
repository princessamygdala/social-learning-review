# Allidina & Cunningham (2021), Study 1 of 5

**Avoidance begets avoidance: A computational account of negative stereotype persistence**

Allidina, S., & Cunningham, W. A. (2021). Avoidance begets avoidance: A computational account of negative stereotype persistence. *Journal of Experimental Psychology: General*, *150*(10), 2078–2099. https://doi.org/10.1037/xge0001037

2021 · peer-reviewed journal · [DOI: 10.1037/xge0001037](https://doi.org/10.1037/xge0001037)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](allidina2021b.md) · [Study 3](allidina2021c.md) · [Study 4](allidina2021d.md) · [Study 5](allidina2021e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Avoidance is self-reinforcing: staying away from a group both prevents disconfirming experience and acquires value in its own right, so an initially poor impression outlives the behavior that produced it. Prejudice can persist through the sampling consequences of one's own choices without any motivated reasoning.

**Research question (LLM generated):** Why negative beliefs about a group persist when avoiding that group prevents any corrective experience.

**Study focus (LLM generated):** Stereotype persistence under approach-contingent feedback: generalization of initial group-based learning to new group members, and whether avoidance is self-reinforcing

**Task description:** Participants repeatedly chose to approach or avoid individual aliens from two visually distinct species; approaching yielded +1 or -1 point probabilistically while avoiding yielded no information, so belief updating was contingent on approach.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary outcomes from approaching aliens (reward/loss feedback) |
| Target (learns about) | Group (novel alien species); group-level cooperativeness/trait |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), starting value (initial belief), h (avoidance reinforcement parameter, shared across groups) |
| θ, social parameter | h |
| Y, fit to | choice behavior (approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (two alien groups with multiple individual members per group)

**Agent constellation:** Group (Participants approach/avoid many individual alien members belonging to two groups simultaneously (multi-target exposure), not a single partner or a graph/hierarchy structure.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether the alien shown on this trial will give a point or take a point if approached, on the basis of its species.
- Inference: Inferring each alien species' overall cooperativeness from the outcomes of approached members and extending it to new members never previously encountered.
- Evaluation: Maintaining and updating a cached value V for each alien group (Rescorla-Wagner update after approach; an additional avoidance parameter eta that makes negative values more negative after avoidance).
- Action / policy: Choosing to approach or avoid each alien (softmax on the group value), where only approach yields feedback.

**Partner type:** artificial (Fictional computer-controlled alien characters (green/blue skinned faces) presented as members of two 'alien species'; their cooperation was drawn from experimenter-set probabilities, not from real people.)

**Setting:** online

**Stimuli:** Alien faces (color-coded species: green, blue, yellow), binary monetary outcomes (+1/-1 points)

**Keywords:** avoidance, stereotypes, reinforcement learning, social learning

### Main results and effect sizes

- Study 1 (N = 88 after exclusions) established the basic effect: participants approached members of the initially cooperative alien group far more than the initially uncooperative group during the first five rounds (b = -1.01, chi2(1) = 3934.82), and continued to do so for new members introduced in rounds 6-9 who cooperated at equal rates (b = -1.07, chi2(1) = 618.92, R2 = .145), so initial group-based beliefs persisted against individuals whose behavior no longer justified them
- Note that Studies 1 and 2 were an initial study and its replication and the authors report their behavioral analyses together because the results were highly similar; the model fits are reported separately
- Model comparison favored a single avoidance parameter shared across both groups over a null model with no updating after avoidance and over separate parameters per group (DIC 12,355.46 vs 12,506.29 and 12,557.70), and the 95% HDI of the avoidance parameter excluded zero (-0.19 [-0.34, -0.08]), meaning values became more negative after avoiding rather than merely not updating
- Explicit ratings of each alien's cooperativeness were nonetheless best predicted by the null model without avoidance reinforcement, suggesting avoidance strengthens stimulus-response associations without changing stated beliefs

**Effect sizes:**

- b = -1.01, chi2(1) = 3934.82; b = -1.07, chi2(1) = 618.92, R2 = .145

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
Approach: V_{t+1} = V_t + α(R_t − V_t), 'where V_t represents the value at time t, R_t represents the outcome (−1 or 1) at time t, and α represents the learning rate'; p(approach) = 1/(1 + e^{−βV_t}); avoidance (winning single-avoidance-parameter model): V_{t+1} = V_t + αh, 'where h is the avoidance parameter', applied 'only if the current value associated with the group is negative'; null model after avoidance: V_{t+1} = V_t [Study 1 Method, 'Reinforcement Learning Models', J Pers Soc Psychol 121(2): 2083-2084]
```

**Social term (LLM generated):**

```text
V_t is the value of the alien social group ('participants track some value associated with each group as a whole'), R_t ∈ {−1, 1} is the group member's cooperation outcome, and V_{t+1} = V_t + αh updates the group value after avoiding a member [p. 2083-2084]; an initial-belief parameter sets prior expected cooperativeness of people in general
```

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

**Study design:** experiment (approach-contingent vs full feedback; alien-group cooperation rates changed over rounds (initially cooperative vs initially uncooperative group))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 88 analyzed of 98 recruited (Amazon Mechanical Turk; 10 excluded for having taken part in a pilot of a similar study); 36 female, 52 male; M_age = 36.7.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (the avoidance parameter was significantly negative (group values became more negative after avoidance), demonstrating self-reinforced avoidance underlying stereotype persistence; models with the avoidance parameter fit better; effect tested under approach-contingent vs full feedback)

**Code / repository:** not reported

**Limitations (from the paper):**

- The social world is very complex and our behavioral paradigm is necessarily simple to isolate the processes of interest"
- "to better generalize these processes to the real world, it will be necessary to consider a variety of more complex factors such as different numbers and types of groups, varied behaviors that go beyond a simple approach/avoid or positive/negative dichotomy, and historical and systemic power differentials between groups"
- "another critical way in which these processes may differ in the social and nonsocial domains is the reciprocal nature of impression formation"
- authors acknowledge they "cannot conclusively distinguish" whether avoidance reinforcement operates at the level of stimulus-response associations vs explicit representations

**Future directions (from the paper):**

- determine whether self-reinforced avoidance occurs at S-R vs explicit representation level
- redesign task so groups change more to examine how participants update behavior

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

Study ID `a1cf8e25627c14bde_s1` · [Open this study on the review website](../index.html#paper/allidina2021a)
