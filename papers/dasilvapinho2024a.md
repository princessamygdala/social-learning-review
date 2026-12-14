# Pinho et al. (2024), Study 1 of 2

**Youths' sensitivity to social media feedback: A computational account**

da Silva Pinho, A., Céspedes Izquierdo, V., Lindström, B., & van den Bos, W. (2024). Youths' sensitivity to social media feedback: A computational account. *Science Advances*, *10*, eadp8775. https://doi.org/10.1126/sciadv.adp8775

2024 · peer-reviewed journal · [DOI: 10.1126/sciadv.adp8775](https://doi.org/10.1126/sciadv.adp8775) · [code/repository](https://osf.io/mt2nv/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](dasilvapinho2024b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, behavioral, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Everyday social media use fits the form of reward learning, with how soon someone posts again shaped by how much approval the previous post attracted. Adolescents were more sensitive to this feedback than adults, though the difference between age groups was small, so the developmental claim is supported in direction rather than magnitude. The main contribution is showing that a learning account can be fitted to behavior recorded outside the laboratory.

**Research question (LLM generated):** Whether real posting behavior on a social media platform can be described as reinforcement learning driven by the likes a post receives, and whether adolescents are more sensitive to that feedback than adults.

**Study focus (LLM generated):** Social media feedback learning; sensitivity to social feedback (likes) on Instagram across developmental groups (adolescents vs. adults).

**Task description:** Participants' real Instagram posting behavior was modeled from trace data. The RL model estimated how the number of likes received on each post influenced the latency until the next post, capturing sensitivity to social feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group (anonymous audience); social feedback (likes on Instagram posts) |
| Target (learns about) | self; own posting policy/engagement behavior |
| f, model | actor-critic |
| θ, parameters | α (learning rate), C (effort cost sensitivity), ρ (initial policy) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (posting latencies / inter-post intervals) |

## Computational level

**Players:** Single agent (Instagram user), multi-target (anonymous social media audience)

**Agent constellation:** Group (Real Instagram trace data: feedback (likes) comes from an anonymous, aggregate social media audience (crowd feedback) with no explicit network/graph structure modeled, matching the Group definition.)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Evaluative feedback from an agent; Social approval as reinforcement

**Agent goal:**

- Prediction: Predicting the reward available from posting, formalized as the average net reward rate against which each post's likes generate a net reward prediction error.
- Evaluation: Weighing the reward rate from likes against the effort cost of posting (parameter C) and the opportunity cost of waiting.
- Action / policy: Setting the latency until the next post, drawn from an exponential policy that is updated after each post's likes.

**Partner type:** human (The likes came from the real, unspecified Instagram audiences of 16,613 account holders; the audience members are genuine people but are anonymous and never individuated in the data.)

**Setting:** digital platform

**Stimuli:** Real Instagram posts and likes (trace data); number of likes per post, posting timestamps

### Main results and effect sizes

- Adolescents showed a significantly higher learning rate (sensitivity to likes) than adults (M alpha = 0.0009 vs. M alpha = 0.0006; d = 0.08)
- No significant age difference in effort cost parameter (M C = 81 vs. M C = 78; d ~ 0)
- Results survived robustness checks (outlier removal, non-parametric tests)
- RL model with diminishing utility (RLd) fit best (AIC comparison; Table S1)

**Effect sizes:**

- d = 0.08 (learning rate age difference); r = -0.12 (non-parametric test)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (anonymous social media audience) [social] |
| Source content | outcome (number of likes received on posts) [social] |
| Target type | self [non-social] |
| Target content | action/policy (posting latency / engagement policy) [non-social] |

## Algorithmic level

**Winning model:** RL foraging model (3 params: alpha, C, rho); RLd variant with utility exponent d also tested and fit better but main results reported for basic RL model.

**Family:** actor-critic

**Family, as the paper names it (from the paper):** EWA

**Class:** prediction error learning (reward rate optimization)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) [S]: sensitivity to social media feedback (likes). Adolescents M = 0.0009; Adults M = 0.0006
- C (effort cost sensitivity): effort associated with posting. Adolescents M = 81; Adults M = 78
- rho (initial policy): initial posting latency
- d (utility exponent; RLd model only): diminishing marginal utility of likes (0 <= d <= infinity)

**Update rule (LLM generated):**

```text
Policy^{t+1} = Policy^t + α*Δτ_Post^t*δ^t (Fig. 1A 'Policy update', p. 2); δ^t = R^t − C/τ_Post^t − R̄^t * τ_Post^t (Fig. 1A 'Prediction error'); τ_Post^t = e^{Policy^t} (Fig. 1A 'Posting rate'); equations printed only inside Figure 1A
```

**Social term (LLM generated):**

```text
R^t = number of likes received for the current post; δ^t = R^t − C/τ_Post^t − R̄^t * τ_Post^t, 'the difference between the reward received and the average net reward rate (R̄) which considers both the effort cost associated with quick responses and the opportunity cost … of slow responding' (Fig. 1 caption, p. 2)
```

**Social parameter(s):** alpha (learning rate) [S] — captures sensitivity to social feedback (likes); the key developmental difference parameter. Higher alpha = greater sensitivity to social media likes.

**Social parameter, fitted value:** alpha = 0.0009

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Null model (fixed posting strategy) | null/baseline | 1 | AIC |
| RL model | Rescorla-Wagner (average reward rate) | 3 | AIC |
| RLd model (exponential utility) | Rescorla-Wagner (average reward rate) | 4 | AIC |

**Comparison metric:** AIC (Akaike Information Criterion)

**Fitting method:** individual-level-fit (MLE per user)

**Fitted data:** choice behavior (posting latencies / inter-post intervals)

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
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** mixed (amount of likes received on posts (high-reward vs low-reward condition, Study 2))

**Field of study:** Neuroscience

**Method:** behavioral (computational analysis of Instagram trace data)

**Population:** mixed (13–19)

**Sample size:** N = 16,613 (7,718 adolescents aged 13-19; 8,895 adults aged 30-39); 1,724,926 total Instagram posts

**Publication type:** peer-reviewed journal

**Preregistered:** Yes

**Role of modeling:** outcome / biomarker (The RL learning rate (alpha) was fit to Instagram trace data and compared across naturally occurring age groups, being ~44% higher in adolescents than adults; individual alpha was also linked to subcortical brain volumes. The experimental like manipulation in Study 2 was analyzed model-free, not via the RL parameters.)

**Code / repository:** [https://osf.io/mt2nv/](https://osf.io/mt2nv/)

**Limitations (from the paper):**

- Adults may be less responsive to likes compared to adolescents if their social media audience is smaller and less reflective of their broader social group outside social media"
- the study focuses only on likes as a social feedback metric, which is only one of many social media affordances
- self-reported screen time measures are unreliable
- the study cannot establish causation.

**Future directions (from the paper):**

- Future research could benefit from examining the relative weights of different sources of likes. For instance, a like from a friend may carry more weight than a like from a random stranger.
- Future empirical work could investigate sex differences in mood responses to social media feedback as well as in the context of reward learning in social media behavior.
- Future research should include fine-grained developmental windows and longitudinal data to investigate how youths' sensitivity to online social feedback is associated with the development of subcortical valuation regions.
- A logical next step would be to focus on comments, which are among the most common affordances of social media... Combining automated sentiment analysis could enable the extension of computational analysis to integrate the impact of comments, including their valence and effect.
- It is crucial to further investigate the cumulative effects of feedback... Our results underscore the urgency of acquiring more comprehensive data and methods, such as data donation and ecological momentary assessment.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- Study 2 eligibility: MEDIUM confidence — model was used for simulations only, not fit to Study 2 data
- Study 3 coordinates: LOW confidence — no MNI coordinates available (structural volumetric analysis, not voxel-based)
- Study 1 age estimates: MEDIUM confidence — participant ages estimated via automated heuristics, not self-reported
- Effect sizes for Study 3: LOW confidence — random forest importance coefficients reported but not standard effect sizes
- Model formula: MEDIUM confidence — exact mathematical formula not written out in full in the paper; described verbally and in Figure 1 caption (policy update based on alpha, delta, and change in posting latency)

---

Study ID `a87df681de092cd6d_s1` · [Open this study on the review website](../index.html#paper/dasilvapinho2024a)
