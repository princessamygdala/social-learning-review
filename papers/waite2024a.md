# Waite et al. (2024)

**Borderline personality disorder and learning: The influences of emotional state and social versus nonsocial feedback**

Waite, E. E., Savalia, T., Cohen, A. L., Haliczer, L. A., Huffman, S., & Dixon-Gordon, K. L. (2024). Borderline personality disorder and learning: The influences of emotional state and social versus nonsocial feedback. *Journal of Affective Disorders, 363*, 474-482. https://doi.org/10.1016/j.jad.2024.07.072

2024 · peer-reviewed journal · [DOI: 10.1016/j.jad.2024.07.072](https://doi.org/10.1016/j.jad.2024.07.072)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Negative mood made choices less consistent in proportion to borderline severity, and feedback presented as a face rather than as text further impaired learning from bad outcomes in those individuals. The social form of feedback can affect learning even when nothing social is being learned about.

**Research question (LLM generated):** Whether borderline personality features alter reinforcement learning under negative mood, and whether it matters that feedback is delivered as a facial expression rather than as words.

**Study focus (LLM generated):** Probabilistic reinforcement learning under neutral vs negative mood in BPD, with feedback signaled by facial expressions (social framing) vs written text; no social agent or social learning target

**Task description:** Participants completed a forced-choice probabilistic learning task (Frank et al., 2005) after neutral and negative mood inductions. They chose between pairs of Japanese characters with stochastic reward probabilities (80/20%, 70/30%, 60/40%), receiving either social feedback (happy/angry facial expressions) or nonsocial feedback (written "correct"/"incorrect"), then completed a test phase with all possible stimulus pairings and no feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social condition: other (stranger's facial expression -- happy/angry); Nonsocial condition: world (written correct/incorrect feedback). Source: other (social) or world (nonsocial). |
| Target (learns about) | World; stimulus-reward contingencies (reward probabilities of abstract stimuli). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_G, α_L, β |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner. Between-subjects assignment to social vs. nonsocial feedback condition. Within-subjects emotion manipulation (neutral then negative).

**Agent constellation:** Individual (Social feedback consists of preprogrammed happy/angry facial expressions delivered by the task software itself; no live social partner is present or responsive.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Evaluative feedback from an agent; Stress and threat inductions [medium confidence]

**Agent goal:**

- Prediction: Predicting which Japanese character within each pair (AB 80/20, CD 70/30, EF 60/40) is more likely to yield 'correct' feedback.
- Evaluation: Updating the value Q of each of the six stimuli separately from better-than-expected and worse-than-expected outcomes (gain learning rate a_G, loss learning rate a_L).
- Action / policy: Choosing which stimulus to select, trading off exploiting the highest-valued character against random exploration (softmax stochasticity parameter beta).

**Partner type:** none (No social counterpart of any kind. The 'social' condition used static photographs of facial expressions as feedback stimuli; no partner, adviser or observer was present or implied.)

**Setting:** lab

**Stimuli:** Japanese characters (abstract stimuli), facial expressions from NimStim set (happy/angry, matched to participant gender and race) for social condition, written words "correct"/"incorrect" for nonsocial condition.

**Keywords:** Borderline personality disorder, Reinforcement learning, Social feedback, Emotion dysregulation

### Main results and effect sizes

- Main Results:
- BPD x Emotion interaction on stochasticity (beta): negative emotion increased exploration, amplified by BPD severity (95% of posterior samples for Emotion > 0; 90% of BPD x Emotion samples > 0)
- BPD severity associated with poorer loss-learning accuracy (95% HDI [-0.212, 0.017], 95% probability coefficient < 0)
- BPD x Emotion interaction on loss-learning accuracy: improved loss accuracy post-negative induction for higher BPD (95% HDI [0.018, 0.336], 98% probability coefficient > 0)
- BPD x Emotion x Feedback (social) 3-way interaction on loss-learning accuracy: social feedback under negative emotion further impaired loss-learning for higher BPD (95% HDI [-0.436, 0.009], 97% probability coefficient < 0)
- No effects of any factor on gain learning rates, loss learning rates, gain-learning accuracy, or high-conflict gain-learning accuracy

**Effect sizes:**

- Stochasticity (beta) -- Emotion effect: Median = 0.24, 95% HDI [-0.029, 0.52], proportion > 0 = 0.957
- Stochasticity (beta) -- BPD x Emotion: Median = 0.071, 95% HDI [-0.029, 0.19], proportion > 0 = 0.898
- Loss-learning accuracy -- BPD: 95% HDI [-0.212, 0.017], 95% probability < 0
- Loss-learning accuracy -- BPD x Emotion: 95% HDI [0.018, 0.336], 98% probability > 0
- Loss-learning accuracy -- BPD x Emotion x Feedback: 95% HDI [-0.436, 0.009], 97% probability < 0
- BPD and suicide risk correlation: r = 0.65, p < .001

### Source and target

| Role | Coded value |
|---|---|
| Source type | social condition -- other (stranger face displaying emotion); non-social condition -- world (written text feedback) [social or non-social, between-subjects] |
| Source content | outcome (correct/incorrect feedback on chosen stimulus) [non-social] |
| Target type | world (stimulus-reward contingencies) [non-social] |
| Target content | stimulus (value/reward probability of Japanese character stimuli) [non-social] |

## Algorithmic level

**Winning model:** Q-learning (2 LRs: alpha_G, alpha_L; 1 beta) with Bayesian hierarchical estimation via HDDM

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_G (gain learning rate): proportion of gain prediction error incorporated into value update; 0 <= alpha_G <= 1; Mean neutral = 0.31 (SD = 0.35), Mean negative = 0.38 (SD = 0.38) [training phase]- alpha_L (loss learning rate): proportion of loss prediction error incorporated into value update; 0 <= alpha_L <= 1; Mean neutral = 0.30 (SD = 0.32), Mean negative = 0.27 (SD = 0.30) [training phase]- beta (stochasticity/exploration parameter): controls exploitation vs. exploration in softmax choice rule; 0 < beta; Mean neutral = 0.58 (SD = 1.37), Mean negative = 0.51 (SD = 1.35) [training phase, raw values]

**Update rule (LLM generated):**

```text
Methods 2.5 (p. 4), Eqs. (1a)–(1b): Q_i(t+1) = Q_i(t) + α_G [r(t) − Q_i(t)], if r(t) > Q_i(t) (1a); Q_i(t+1) = Q_i(t) + α_L [r(t) − Q_i(t)], if r(t) < Q_i(t) (1b); Eq. (2): P_i(t) = e^{Q_i(t)/β} / (e^{Q_i(t)/β} + e^{Q_j(t)/β})
```

**Social parameter(s):** No explicitly social parameter in the computational model. The social manipulation (facial expression feedback) was a between-subjects experimental condition, not a model parameter.

### Model comparison

- [{"name": "Q-learning with separate gain/loss learning rates", "family": "Q-learning", "n_params": 3, "metric": "N/A -- single model used"}]
- Note: Only one computational model was tested. Model comparison was performed across five Bayesian multilevel regression specifications (varying random effects structures) using estimated log pointwise predictive density (ELPD), but these are statistical models, not competing computational/cognitive models.

**Comparison metric:** Estimated log pointwise predictive density (ELPD) for Bayesian multilevel regression model selection (via Arviz). No formal model comparison for the Q-learning model itself (single model used).

**Fitting method:** Individual-level fit using Bayesian estimation via HDDM package; 10,000 posterior samples, burn-in of 4,000, thinning of 6, yielding 1,000 posterior samples per parameter per participant.

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A -- behavioral study only

**Key regions:** N/A -- no neuroimaging

### Peak coordinates (MNI)

N/A -- no neuroimaging

## Study methodology, limitations and future directions

**Study design:** mixed (negative vs neutral emotion induction (within-subject) and social vs nonsocial feedback (randomized between-subject), with BPD symptom severity as a measured dimensional predictor)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical

**Sample size:** N = 131 (81.7% female; M_age = 22.90, SD = 6.44); 66 no BPD, 28 subthreshold BPD, 37 BPD diagnosis. N = 21 excluded for not meeting learning threshold (>50% accuracy on A vs. B), leaving N = 110 for analyses.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (RL parameters were analyzed against emotion, feedback, and BPD: negative emotion increased exploration (beta), amplified in higher-BPD participants; learning rates were not significantly affected by any factor.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample was relatively homogeneous regarding race and ethnicity, limiting the generalizability of these results"
- "given the high rates of co-occurrence of BPD with other psychological disorders, some of the findings associated with BPD may be due to co-occurring conditions"
- "we examined BPD continuously... but in so doing we did not have a healthy control comparison per se, potentially reducing our ability to detect group differences"
- "given that our neutral and stressful mood inductions involved a personally-relevant social interaction, it is possible that all participants, regardless of instruction condition, may have been primed to think about social feedback to some degree"
- "we used a learning task with relatively few trials to reduce participant burden and careless responding, but it may also reduce the reliability of the learning parameter estimates and power in our study"
- "although we intentionally used a fixed order of mood inductions to reduce carry over effects, it is still possible that we may see a fatigue or practice effect on the second administration of the learning task"
- "there are other theories of dynamic decision-making processes... It is possible that different participants may rely on different processes of decision-making"

**Future directions (from the paper):**

- It is still possible that we may see a fatigue or practice effect on the second administration of the learning task
- future research should consider other methodological ways to address this issue.
- Further work in this area may inform more effective ways to help those with BPD learn, particularly in the context of skill building within psychotherapy.
- We used a learning task with relatively few trials to reduce participant burden and careless responding, but it may also reduce the reliability of the learning parameter estimates and power in our study.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM -- No social parameter in the model itself; social is a between-subjects experimental manipulation. This is accurate but may be unexpected.
- ecological_validity: MEDIUM -- Assessment of ecological validity is interpretive
- Data overlap with Dixon-Gordon et al. (2022): HIGH -- explicitly stated in paper ("data derived from the same sample")

## Task figure

![Task figure](../task_figures/a391be02b620399e0.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a391be02b620399e0_s1` · [Open this study on the review website](../index.html#paper/waite2024a)
