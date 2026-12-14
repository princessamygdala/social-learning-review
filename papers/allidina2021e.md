# Allidina et al. (2021), Study 5 of 5

**Avoidance begets avoidance: A computational account of negative stereotype persistence**

Allidina, S., & Cunningham, W. A. (2021). Avoidance begets avoidance: A computational account of negative stereotype persistence. *Journal of Experimental Psychology: General*, *150*(10), 2078–2099. https://doi.org/10.1037/xge0001037

2021 · peer-reviewed journal · [DOI: 10.1037/xge0001037](https://doi.org/10.1037/xge0001037)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](allidina2021a.md) · [Study 2](allidina2021b.md) · [Study 3](allidina2021c.md) · [Study 4](allidina2021d.md) · Study 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Under approach-contingent feedback even a large improvement in a previously uncooperative group was slow to register, and the two groups required separate avoidance terms. How much a group would have to change to be noticed depends on how often people are willing to sample it, which sets a practical limit on correcting stereotypes through contact.

**Research question (LLM generated):** Whether the size of a group's change in behavior determines whether people notice it when feedback depends on approaching.

**Study focus (LLM generated):** Ignorance-based avoidance under large versus small changes in group behavior

**Task description:** Participants played a 150-trial, 38-alien approach/avoid game in which the initially cooperative group stayed at .9 throughout while the initially uncooperative group (starting at .1) ended either extremely cooperative (.8) or merely neutral (.45). Feedback was independently manipulated between subjects as full or approach-contingent, giving a 2 (change magnitude) x 2 (feedback) design.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own monetary outcomes from approaching aliens (reward/loss feedback) |
| Target (learns about) | Group (novel alien species); group-level cooperativeness/trait |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), initial value V0, h_group1, h_group2 (separate avoidance parameters per group) |
| θ, social parameter | h |
| Y, fit to | choice behavior (approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (two alien groups with multiple individual members per group)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Active versus passive learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether an alien of a given species will cooperate on this trial.
- Inference: Inferring how cooperative the initially uncooperative species has become after a moderate or an extreme change, and generalizing to the last twelve aliens encountered.
- Evaluation: Updating group values with separate avoidance reinforcement parameters for the two groups (the best-fitting model in this study), testing whether avoidance drives already-negative values further negative.
- Action / policy: Choosing approach versus avoidance for each alien, which under approach-contingent feedback also determines information gain.

**Partner type:** artificial (Fictional computer-controlled aliens; the initially cooperative group held at .9 throughout, the initially uncooperative group ending at .8 (extreme change) or .45 (moderate change).)

**Setting:** online

**Stimuli:** Alien faces (color-coded species: green, blue, yellow), binary monetary outcomes (+1/-1 points)

**Keywords:** avoidance, stereotypes, reinforcement learning, social learning

### Main results and effect sizes

- Study 5 (N = 405) crossed the feedback manipulation with the size of the change, making the initially uncooperative group end either extremely cooperative or only moderately so, on the reasoning that Study 4's change had been too subtle
- Initial learning was again accurate in all conditions (b = -1.57, chi2(1) = 1124.52; approach-contingent participants approached more overall, b = -.16, chi2(1) = 22.70; no group by feedback interaction, b = .007, chi2(1) = .022, p = .88)
- The predicted three-way interaction of group, feedback condition and change size emerged over the last 12 aliens (b = .17, chi2(1) = 5.43, p = .020, model R2 = .232), alongside a main effect of group (b = -1.66, chi2(1) = 514.54), a group by change-size interaction (b = .16, chi2(1) = 4.740, p = .029) and a group by feedback interaction (b = .23, chi2(1) = 10.25, p = .001): full feedback improved belief-updating only when the initially uncooperative group had changed drastically
- Unlike the earlier studies, separate avoidance parameters per group fit better here, with the 95% HDI excluding zero for the initially uncooperative group but spanning a wide range including zero for the initially cooperative group, which the authors attribute to there being few avoidance behaviors toward a group that stayed cooperative throughout
- Ratings were once more best predicted by the model without avoidance reinforcement

**Effect sizes:**

- b = -1.57, chi2(1) = 1124.52; approach-contingent participants approached more overall, b = -.16, chi2(1) = 22.70; no group by feedback interaction, b = .007, chi2(1) = .022, p = .88; b = .17, chi2(1) = 5.43, p = .020, model R2 = .232; b = -1.66, chi2(1) = 514.54; b = .16, chi2(1) = 4.740, p = .029; b = .23, chi2(1) = 10.25, p = .001

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/loss from alien cooperation/defection) [non-social] |
| Target type | group (novel alien species as social group proxy) [social] |
| Target content | state (group cooperativeness / trait inference about group) [social] |

## Algorithmic level

**Winning model:** RW avoidance-reinforcement model with SEPARATE avoidance parameters for the two groups - the only study in the paper where this variant wins (DIC 51,790.29 vs 51,928.32 one-parameter and 52,126.14 null). Ratings again best predicted by the null model.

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
V_{t+1} = V_t + a(R_t - V_t) [approach trials; Method, Study 1, 'Reinforcement Learning Models', p. 2083: 'V tþ1 ¼V t þaðR t (cid:1)V t Þ', where V_t is the value at time t, R_t the outcome (-1 or 1) and a the learning rate]; after avoidance when the group value is negative: V_{t+1} = V_t + a*h [p. 2084: 'V tþ1 ¼V t þ ah', h = avoidance parameter]; choice: p(approach) = 1/(1 + e^{-b V_t}) [p. 2083]; full-feedback condition, after avoidance: V_{t+1} = V_t + a*k*(R_t - V_t) [Study 4 equation, p. 2091; Study 5: 'Reinforcement learning models were then applied to the data as in Study 4', p. 2092]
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

**Sample size:** N=405 MTurk (200F, 201M, 1 other, 3 unspecified; Mage=35.2); 2x2 between-subjects.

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

Study ID `a1cf8e25627c14bde_s5` · [Open this study on the review website](../index.html#paper/allidina2021e)
