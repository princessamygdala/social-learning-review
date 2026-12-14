# Blanchard et al. (2020)

**Remembering happy times instead of sticking to negative memories after social exclusion**

Blanchard, M. A., Belmans, E., Takano, K., & Raes, F. (2020). Remembering happy times instead of sticking to negative memories after social exclusion. *Journal of Behavior Therapy and Experimental Psychiatry*, *68*, 101570. https://doi.org/10.1016/j.jbtep.2020.101570

2020 · peer-reviewed journal · [DOI: 10.1016/j.jbtep.2020.101570](https://doi.org/10.1016/j.jbtep.2020.101570) · [code/repository](https://osf.io/jc2u9/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: preregistered, code available, behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The prediction that exclusion would make people learn more readily from punishment of negative self-referential choices was not supported. An exploratory pattern pointed the other way, with excluded participants picking up the rewarded positive option somewhat faster, which fits a mood repair account rather than a negative bias account, though this was not the planned test.

**Research question (LLM generated):** Whether being socially excluded changes how people learn to select positive versus negative memories about themselves when those choices are rewarded and punished.

**Study focus (LLM generated):** Emotional reversal learning about self-referential memory valence (positive vs negative autobiographical memories) reinforced with points, following a Cyberball social-exclusion vs inclusion induction; negative self-referential processing and mood repair

**Task description:** After random assignment to social inclusion or exclusion via Cyberball, participants completed an Emotional Reversal Learning Task (ERLT) where they chose between retrieving positive or negative autobiographical memories and received probabilistic reward/punishment feedback (80/20) across three phases with contingency reversals.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic reward/punishment feedback (point tokens) on valence choices |
| Target (learns about) | Self; which emotional valence choice (positive vs. negative memory) maximizes reward |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_neg-pun, α_neg-rew, α_pos-pun, α_pos-rew, β |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social partner during learning task; Cyberball manipulation involves 2 computer-controlled co-players

**Agent constellation:** Individual (The modeled Emotional Reversal Learning Task itself is a purely individual memory-retrieval/reward-punishment task with no social partner or target. The Cyberball social exclusion/inclusion manipulation (involving 2 computer-controlled co-players) is a separate mood-induction procedure that precedes the task and is not part of the modeled learning process itself, so the study is coded as Individual rather than Group/Dyadic-interactive.)

**Topic (LLM generated):** Modulators and contexts of learning; Uncertainty and change; Social exclusion and isolation; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting whether choosing to retrieve a positive or a negative autobiographical memory will be rewarded on this trial, across three phases with 80/20 contingencies reversed twice.
- Evaluation: Updating reward expectancy for the positive and negative valence options via Q-learning learning rates, tested for a difference between excluded and included participants.

**Partner type:** artificial (Two Cyberball co-players described to participants as other people on an online platform but in fact computer-controlled and pre-programmed; no partner at all during the learning task.)

**Setting:** lab

**Stimuli:** Emotional valence labels (positive/negative), memory prompts (matched antonyms, e.g. "calm"/"agitated"), point token feedback (e.g. +/-5 points)

**Keywords:** Depression, Social exclusion, Reinforcement learning, Q-learning

### Main results and effect sizes

- No evidence that social exclusion affected negative-punished learning rate (t(126.45) = -1.80, p = .07, d = 0.32)
- Cyberball manipulation check: excluded participants had lower NTS scores (d = 3.06) and lower mood (d = 1.71)
- ERLT manipulation check: significant effect of phase on negative choice frequency (F(2,384) = 14.88, p < .001, eta_p2 = 0.095)
- Exploratory: excluded participants learned positive-rewarded association faster than included participants (t(125.87) = -2.33, p = .01, d = 0.41)
- No moderation by IDS or CTQ subscales on negative-punished learning rate
- No significant correlation between depressive symptoms and learning rates

**Effect sizes:**

- d = 0.32 (exclusion effect on negative-punished alpha, NS); d = 3.06 (NTS Cyberball manipulation check); d = 1.71 (mood Cyberball check); eta_p2 = 0.095 (ERLT phase effect); d = 0.41 (exclusion effect on positive-rewarded alpha); d = 0.95 (acquisition to reversal 1 negative choice shift); d = 0.90 (reversal 1 to reversal 2 negative choice shift)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (computerized probabilistic feedback) [non-social] |
| Source content | outcomes (reward or punishment tokens) [non-social] |
| Target type | self (own action-outcome contingency) [non-social] |
| Target content | action/policy (which valence choice to make to maximize reward) [non-social] |

## Algorithmic level

**Winning model:** Q-learning with 4 learning rates (alpha_neg-pun, alpha_neg-rew, alpha_pos-pun, alpha_pos-rew; 1 beta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_neg-pun: learning rate for negative-punished trials (M = 0.82, SD = 0.10)
- alpha_pos-pun: learning rate for positive-punished trials (M = 0.64, SD = 0.20)
- alpha_neg-rew: learning rate for negative-rewarded trials (M = 0.25, SD = 0.15)
- alpha_pos-rew: learning rate for positive-rewarded trials (M = 0.49, SD = 0.15)
- beta (inverse temperature): not reported separately (flagged)

**Update rule (LLM generated):**

$$
Q_v(t + 1) = Q_v(t) + \alpha _{v.r}(R(t) - Q_v(t))
$$

**Social parameter(s):** None. No explicitly social parameter in the Q-learning model. The social manipulation (exclusion) is an external between-subjects factor, not a model parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1-alpha model (single learning rate) | Q-learning | 2 | RMSE |
| 2-alpha model (rewarded vs. punished; did not converge) | Q-learning | 3 | N/A |
| 2-alpha model (negative vs. positive; did not converge) | Q-learning | 3 | N/A |
| 4-alpha model (neg-pun, neg-rew, pos-pun, pos-rew; winning) | Q-learning | 5 | RMSE |

**Comparison metric:** RMSE (Root Mean Square Error for observed vs. model-predicted choice responses); 4-alpha RMSE = 0.66 [95% CI: 0.64, 0.67] vs. 1-alpha RMSE = 0.70 [95% CI: 0.69, 0.71]

**Fitting method:** hierarchical Bayesian (RStan); individual-level parameters drawn from group-level distribution

**Fitted data:** choice behavior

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

**Study design:** experiment (Cyberball social exclusion vs inclusion (random assignment))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** undergraduates (M=18.7 (SD=1.68))

**Sample size:** N = 130 (116 women, 14 men; M_age = 18.7, SD = 1.68; 65 excluded, 65 included); mostly university students

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF: https://osf.io/jc2u9/, registered November 5, 2018)

**Role of modeling:** outcome / biomarker (Q-learning learning rates were compared between excluded and included groups; no difference on the negative-punished rate, but excluded participants showed a higher positive-rewarded learning rate.)

**Code / repository:** [https://osf.io/jc2u9/](https://osf.io/jc2u9/)

**Limitations (from the paper):**

- Doubts remain regarding whether participants fully understood action-outcome contingencies
- did not explicitly check whether participants truly retrieved memories which could have affected results
- did not measure rejection sensitivity
- physical neglect and physical abuse CTQ subscales had very poor internal consistency (alpha = 0.46 and 0.24 respectively)
- negative choice frequency during acquisition was close to chance level unlike previous studies

**Future directions (from the paper):**

- Improving ERLT methodology can focus on enhancing instructions... and methods to check participants' understanding of the task.
- Also important is to explicitly gauge whether participants truly retrieved a memory, such by randomly asking them to report the memory they retrieved.
- Future studies could use an alternative operationalization of a depressive risk factor, such as a learned helplessness manipulation, to further investigate the validity of the ERLT.
- The ERLT has potential not only to measure difficulty disengaging from NSP, but also to model the acquisition of NSP... how depressive symptoms develop and worsen, as well as how treatments affect the tendency to engage in NSP.
- Future research should replicate and further investigate participants' mood repair strategies after experiencing social exclusion.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM): social context is in the Cyberball manipulation, not in the learning task itself -- borderline inclusion
- social_param (HIGH): no social parameter exists in the model
- beta parameter (MEDIUM): inverse temperature not reported with fitted values
- model_comparison (MEDIUM): only 2 of 4 models converged; RMSE used instead of information criteria
- winning_model n_params (MEDIUM): paper lists 4 alphas but does not clarify beta or other params explicitly; assumed 5 total (4 alpha + 1 beta)

## Task figure

![Task figure](../task_figures/a6e960f86a4bc326f.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a6e960f86a4bc326f_s1` · [Open this study on the review website](../index.html#paper/blanchard2020a)
