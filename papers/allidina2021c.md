# Allidina et al. (2021), Study 3 of 5

**Avoidance begets avoidance: A computational account of negative stereotype persistence**

Allidina, S., & Cunningham, W. A. (2021). Avoidance begets avoidance: A computational account of negative stereotype persistence. *Journal of Experimental Psychology: General*, *150*(10), 2078–2099. https://doi.org/10.1037/xge0001037

2021 · peer-reviewed journal · [DOI: 10.1037/xge0001037](https://doi.org/10.1037/xge0001037)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](allidina2021a.md) · [Study 2](allidina2021b.md) · Study 3 · [Study 4](allidina2021d.md) · [Study 5](allidina2021e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Seeing one group change made participants revise their treatment of the other, unchanged group, which implies they hold a belief about how mutable groups in general are. Learning about groups includes learning how stable group differences are, not only what those differences are.

**Research question (LLM generated):** Whether observing that one group's behavior has changed alters how people treat a second group that has not changed.

**Study focus (LLM generated):** Higher-order beliefs about group dynamics: whether a change in one group's behavior is generalized as a signal about the stability of another, unchanged group

**Task description:** Same approach/avoid alien game under approach-contingent feedback (nine rounds, 144 trials, initial cooperation .8 vs .2), but with a 2x2 between-subjects manipulation of whether the newcomers to each group independently kept or switched their group's cooperation rate. This creates conditions in which one group changes while the other does not, as well as fully stable and fully switched conditions.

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

- Prediction: Predicting whether a newly introduced alien of a given species will cooperate, including predicting change in a group that has not itself changed.
- Inference: Inferring the current cooperativeness of each alien species from approached members after the groups' composition changes.
- Evaluation: Updating group values (learning rate and inverse temperature fitted separately per condition) plus an avoidance parameter shared across conditions.
- Action / policy: Choosing approach versus avoidance for each alien, with only approach yielding feedback.
- Rule acquisition: Acquiring a higher-order, 'global' belief about how stable or diagnostic groups are in general, such that observing one group change leads participants to expect the other, unchanged group to change too.

**Partner type:** artificial (Fictional computer-controlled aliens from two species with experimenter-set cooperation probabilities.)

**Setting:** online

**Stimuli:** Alien faces (color-coded species: green, blue, yellow), binary monetary outcomes (+1/-1 points)

**Keywords:** avoidance, stereotypes, reinforcement learning, social learning

### Main results and effect sizes

- Study 3 (N = 299) independently varied whether each group ended cooperative or uncooperative in a 2 x 2 between-subjects design, so that a change in one group could be tested as a signal about the other
- Initial learning replicated (b = -.78, chi2(1) = 2350.67) and participants did partially track the changes: over the last 16 aliens they approached the initially cooperative group more overall (b = -.52, chi2(1) = 121.63, model R2 = .074), approached new members of the initially uncooperative group more when that group became cooperative (b = -.25, chi2(1) = 28.79) and approached new members of the initially cooperative group more when it stayed cooperative (b = .29, chi2(1) = 37.63)
- Critically, a change in one group altered behavior toward the group that had not changed: participants reduced approach to the initially cooperative group when the other group's new members became more cooperative (trial x change interaction b = .13, chi2(1) = 14.82) and avoided the initially cooperative group less when the other group's new members were less cooperative (b = .108, chi2(1) = 9.58, p = .002), evidence for global belief-updating about how consistent groups are in general
- The single-avoidance-parameter model again fit best and its 95% HDI excluded zero, while ratings were again best predicted by the model without avoidance reinforcement

**Effect sizes:**

- b = -.78, chi2(1) = 2350.67; b = -.52, chi2(1) = 121.63, model R2 = .074; b = -.25, chi2(1) = 28.79; b = .29, chi2(1) = 37.63; trial x change interaction b = .13, chi2(1) = 14.82; b = .108, chi2(1) = 9.58, p = .002

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/loss from alien cooperation/defection) [non-social] |
| Target type | group (novel alien species as social group proxy) [social] |
| Target content | state (group cooperativeness / trait inference about group) [social] |

## Algorithmic level

**Winning model:** Same RW avoidance-reinforcement model, refitted 'exactly as in Study 1, except that we assumed separate group learning rate and temperature parameters for each condition'. Single-avoidance-parameter model wins on DIC (46,825.89 vs 47,579.81 null and 46,858.15 two-parameter).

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

**Sample size:** N=299 MTurk (149F, 150M; Mage=36.8); 2x2 between-subjects, ~75 per cell.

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

Study ID `a1cf8e25627c14bde_s3` · [Open this study on the review website](../index.html#paper/allidina2021c)
