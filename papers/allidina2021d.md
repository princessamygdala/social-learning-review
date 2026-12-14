# Allidina et al. (2021), Study 4 of 5

**Avoidance begets avoidance: A computational account of negative stereotype persistence**

Allidina, S., & Cunningham, W. A. (2021). Avoidance begets avoidance: A computational account of negative stereotype persistence. *Journal of Experimental Psychology: General*, *150*(10), 2078–2099. https://doi.org/10.1037/xge0001037

2021 · peer-reviewed journal · [DOI: 10.1037/xge0001037](https://doi.org/10.1037/xge0001037)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](allidina2021a.md) · [Study 2](allidina2021b.md) · [Study 3](allidina2021c.md) · Study 4 · [Study 5](allidina2021e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When feedback no longer depended on approaching, the extra value attached to avoidance disappeared and beliefs followed the groups' actual behavior. This isolates restricted sampling, rather than biased weighting of the evidence people do see, as the cause of the persistence.

**Research question (LLM generated):** Whether showing outcomes regardless of choice removes the persistence of negative group impressions.

**Study focus (LLM generated):** Isolating ignorance-based avoidance: whether removing the approach-contingency of feedback restores belief updating about an initially uncooperative group

**Task description:** Participants played a three-stage approach/avoid alien game (160 trials, 40 aliens) in which the two groups started at .9 and .1 cooperation and converged to a common rate of .6 as members were replaced. Feedback was manipulated between subjects: outcomes were revealed only after approach (approach-contingent) or on every trial regardless of choice (full feedback).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary outcomes from approaching aliens (reward/loss feedback) |
| Target (learns about) | Group (novel alien species); group-level cooperativeness/trait |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), initial value V0, h (avoidance parameter, shared across groups); κ replaces h in the full-feedback arm |
| θ, social parameter | h |
| Y, fit to | choice behavior (approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (two alien groups with multiple individual members per group)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Active versus passive learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether a given alien will give or take a point, from its species membership.
- Inference: Inferring each species' current cooperativeness as the two groups converge to a common rate of .6, and extending it to the final twelve equally cooperative aliens.
- Evaluation: Updating group value after approach, plus (approach-contingent condition) an avoidance reinforcement parameter and (full-feedback condition) a kappa parameter scaling how much value is updated from feedback received after avoiding.
- Action / policy: Choosing approach versus avoidance, which under approach-contingent feedback simultaneously determines whether information is obtained.

**Partner type:** artificial (Fictional computer-controlled aliens from two species, cooperation probabilities set by the experimenters (.9 vs .1 converging to .6).)

**Setting:** online

**Stimuli:** Alien faces (color-coded species: green, blue, yellow), binary monetary outcomes (+1/-1 points)

**Keywords:** avoidance, stereotypes, reinforcement learning, social learning

### Main results and effect sizes

- Study 4 (N = 173) manipulated between subjects whether feedback about an alien's behavior arrived only on approach or on every trial regardless of choice, directly testing the ignorance-based account that approach-contingent feedback is what prevents belief revision
- Initial learning was accurate (b = -1.84, chi2(1) = 555.44) and participants in the approach-contingent condition approached more overall, as expected since approach is necessary for learning there (b = -.19, chi2(1) = 16.99)
- Contrary to the ignorance-based prediction, full feedback did not improve updating: group bias persisted over the final 12 equally cooperating aliens (b = -1.09, chi2(1) = 169.87, model R2 = .159) and the group by condition interaction was not significant and trended the wrong way (b = -.14, chi2(1) = 2.75, p = .097)
- Modeling suggested why: participants receiving full feedback held more negative expectations of the initially uncooperative group even before it changed (t(171) = -4.20), because its uncooperativeness had been continually reinforced on roughly 80% of trials, so a moderate change was too small to overcome that larger barrier
- Support for avoidance reinforcement was mixed here, with the single-avoidance-parameter model best by DIC but its 95% HDI including zero

**Effect sizes:**

- b = -1.84, chi2(1) = 555.44; b = -.19, chi2(1) = 16.99; b = -1.09, chi2(1) = 169.87, model R2 = .159; b = -.14, chi2(1) = 2.75, p = .097; t(171) = -4.20

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/loss from alien cooperation/defection) [non-social] |
| Target type | group (novel alien species as social group proxy) [social] |
| Target content | state (group cooperativeness / trait inference about group) [social] |

## Algorithmic level

**Winning model:** RW avoidance-reinforcement model with one avoidance parameter (DIC 24,051.99 vs 24,262.77 null and 24,062.92 two-parameter) for the approach-contingent arm; for the full-feedback arm avoidance reinforcement is not modeled and instead an extra parameter kappa scales updating from observed-but-forgone outcomes: V(t+1)=V(t)+alpha*kappa*(R(t)-V(t)).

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
V_{t+1} = V_t + a(R_t - V_t) [approach trials; Method, Study 1, 'Reinforcement Learning Models', p. 2083: 'V tþ1 ¼V t þaðR t (cid:1)V t Þ', where V_t is the value at time t, R_t the outcome (-1 or 1) and a the learning rate]; after avoidance when the group value is negative: V_{t+1} = V_t + a*h [p. 2084: 'V tþ1 ¼V t þ ah', h = avoidance parameter]; choice: p(approach) = 1/(1 + e^{-b V_t}) [p. 2083]; full-feedback condition, after avoidance: V_{t+1} = V_t + a*k*(R_t - V_t) [Study 4, 'Reinforcement Learning Models', p. 2091: 'V tþ1 ¼ V t þ akðR t (cid:1) V t Þ where k governs the degree to which values are updated after avoidance (with k = 1 being updating equal to that after approach)']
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

**Sample size:** N=173 MTurk (78F, 94M, 1 unspecified; Mage=36.1); two between-subjects feedback conditions.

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
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `wc_guidelines` rule 3: MEDIUM confidence — parameter recovery is mentioned as being in supplement (Figure 2), but simulation before fitting is not explicitly described in main text
- `wc_guidelines` rule 8: MEDIUM confidence — model validation is indirect (predicting ratings from model values) rather than formal posterior predictive check
- Supplement not available in papers folder — some details may be missing

---

Study ID `a1cf8e25627c14bde_s4` · [Open this study on the review website](../index.html#paper/allidina2021d)
