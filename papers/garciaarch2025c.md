# García-Arch et al. (2025)

**Self-utility distance as a computational approach to understanding self-concept clarity**

García-Arch, J., Korn, C. W., & Fuentemilla, L. (2025). Self-utility distance as a computational approach to understanding self-concept clarity. Communications Psychology, 3, 50. https://doi.org/10.1038/s44271-025-00231-8

2025 · peer-reviewed journal · [DOI: 10.1038/s44271-025-00231-8](https://doi.org/10.1038/s44271-025-00231-8)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How individuals adjust their estimates of the utility of personality traits in response to social feedback from a reference group, and whether they use their current self-concept to constrain this learning so as to avoid maximizing Self-Utility Distance.

**Study focus (LLM generated):** Study 3. Computational mechanisms of trait-utility learning from social feedback: how people update their estimates of how useful personality traits are when shown the average utility ratings of a peer reference group, and whether their own self-concept constrains that updating so as to avoid maximizing Self-Utility Distance. Topics: social norm learning, social influence learning, self-concept and self-referential learning.

**Task description:** In a first block participants rated how well each of 50 trait adjectives described them (1-100); in a second block they estimated how useful each trait is (1-100) and, immediately after each estimate, saw the average utility rating for that trait given by a reference group of 232 demographically similar peers, displayed for 3 s. Participants were not told to learn from the feedback, and afterwards completed the Self-Concept Clarity and Self-Esteem scales.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; the average trait-utility rating of a 232-person peer reference group (trial-wise social feedback), combined with the participant's own trait self-ratings as an internal reference point |
| Target (learns about) | group/world; the socially shared utility value of personality traits, i.e. how useful a trait is judged to be by peers |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), γ (weight on own self-rating); P(1) fixed at 80 |
| Y, fit to | self-report ratings - trial-by-trial continuous trait-utility estimates (1-100 slider) across 50 trials |

## Computational level

**Players:** Single agent (participant), learning from one aggregated social source (a reference group of 232 peers presented only as an average score per trait). No interaction, no reciprocal influence, no identified individual partner.

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Norm learning; Social cue integration [medium confidence]

**Agent goal:**

- Prediction: Predicting, trait by trait, the reference group's average utility rating for each of 50 trait adjectives, with prediction errors spread to related traits via an inter-trait similarity matrix and a single learning rate.
- Evaluation: Evaluating how useful each personality trait is (its expected utility value) by combining feedback-driven learning with the participant's own self-ratings as a reference point (gamma-weighted).

**Partner type:** human (Feedback was the real average utility rating of a separately recruited reference group of 232 individuals with similar age and educational background (psychology undergraduates), presented as an aggregate score; no interaction.)

**Setting:** lab

**Stimuli:** The same 50 personality trait adjectives as Studies 1 and 2 (25 positive, 25 negative); 1-100 slider scales; trial-wise textual feedback 'Others think the utility of this trait is:' followed by a score from 1 to 100, shown for 3 s; inter-trial interval 500 ms; response window 15 s for the utility estimate. Feedback values and the inter-trait similarity matrix were derived from the ratings of a separate group of 232 individuals.

### Main results and effect sizes

- Participants learned: a generalized additive model of absolute prediction error over trial number showed a significant reduction in prediction error across the task (F(8.383) = 7.519); no effect size is reported for this test
- Hierarchical Bayesian Inference across five models selected Model 4, the self-adjusted fine-granularity model, as the winning model (model frequency 89.53%; protected exceedance probability PXP = 1)
- The self-weighting parameter gamma of the winning model averaged 0.253 (SD = 0.142), indicating that feedback predominantly drove updating but self-concept made a non-trivial contribution
- Parameter recovery for the winning model was high (learning rate r = 0.948; gamma r = 0.996)
- gamma correlated positively with Self-Concept Clarity (r(81) = 0.345, 95% CI [0.139, 0.521]) and marginally with Self-Esteem (r(81) = 0.198, 95% CI [-0.018, 0.396])
- The learning rate alpha showed no correlation with Self-Concept Clarity or Self-Esteem; the paper reports no coefficients for these null tests
- A control analysis initializing Models 2 and 3 with participants' own self-ratings left the results unchanged (Supplementary Note 3, not accessible)

**Effect sizes:**

- Model frequency 89.53%; PXP = 1 (model comparison). gamma mean = 0.253, SD = 0.142 (fitted parameter, not an effect size). Parameter recovery correlations: alpha r = 0.948, gamma r = 0.996. gamma-Self-Concept Clarity r(81) = 0.345, 95% CI [0.139, 0.521]; gamma-Self-Esteem r(81) = 0.198, 95% CI [-0.018, 0.396]. The learning test is reported only as a GAM test statistic (F(8.383) = 7.519) with no effect size. No effect sizes are reported for the null alpha correlations.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (a reference group of 232 demographically similar peers, presented as an aggregate average) AND (non-social, internal) self (the participant's own trait self-ratings, used as a reference point in the winning model) - marked **joint**: the winning model combines a social source and the self [social] |
| Source content | outcome/feedback (the group's numerical utility evaluation of the trait, 1-100, generating a trial-wise prediction error) - **joint** with the non-social/internal self-rating content (stimulus/state: the participant's own trait self-view) [social] |
| Target type | group (the socially shared valuation held by the reference group), applied to the trait domain [social] |
| Target content | state (an evaluative/normative state: how useful a given personality trait is judged to be); this is neither an action nor a material outcome but a socially held value estimate [social] |

## Algorithmic level

**Winning model:** Model 4, self-adjusted fine granularity: Pm(t+1) = P(1) + sum_{i=2}^{t-1} alpha * PE(i) * SIM(i, t+1); P(t) = S(t) * gamma + (1 - gamma) * Pm(t). Two free parameters, alpha (learning rate) and gamma (weight on own self-rating, bounded 0-1, fitted mean 0.253, SD 0.142). P(1) initialized at 80 on the 1-100 scale. PE(i) is the difference between the participant's utility estimate and the reference group's average; SIM is the inter-trait similarity matrix computed from the 232-person reference sample. The fitted mean of alpha is not reported in the main text.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule updating with similarity-weighted generalization across traits, combined with a linear self-rating anchor

**Class:** prediction error learning with structured generalization and self-referential value anchoring

**MB / MF / Bayesian:** MF (model-free delta-rule prediction error learning). The similarity matrix imposes a fixed, externally supplied structure over traits rather than a learned internal model, and no transition or outcome model is estimated, so this is not an MB/MF hybrid in the usual sense. The authors describe Models 2-5 as 'hybrid Rescorla-Wagner models', where 'hybrid' refers to combining Rescorla-Wagner updating with the fine-granularity generalization mechanism, not to model-based/model-free arbitration.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - learning rate governing the update from the reference group's feedback (prediction error), spread across upcoming traits by the similarity matrix; fitted mean not reported in the main text. gamma [S] - weight placed on the participant's own self-rating relative to the feedback-driven estimate when producing the utility judgment, bounded 0-1; fitted mean 0.253, SD 0.142. In Models 3 and 5 the learning rate is split into alpha+ (feedback that reduces the self-utility distance) and alpha- (feedback that increases it); these are not parameters of the winning model. Model 1 uses beta0 and beta1 of a linear regression of utility on self-ratings.

**Update rule (LLM generated):**

$$
P_m(t+1) = P(1) + \Sigma _{i=2}^{t-1} \alpha  \cdot  PE(i) \cdot  SIM(i, t+1); P(t) = S(t) \cdot  \gamma  + (1 - \gamma ) \cdot  P_m(t)
$$

**Social term (LLM generated):**

```text
PE(i) is the difference between the participant's utility estimate and the reference group's average rating (social feedback), spread across traits by SIM(i, t+1) with learning rate α; the self-concept enters as P(t) = S(t) · γ + (1 − γ) · P_m(t) with γ the weight on the participant's own self-rating (Methods, Model 4)
```

**Social parameter(s):** alpha [S]: sensitivity to social feedback - the rate at which trait-utility estimates are updated toward the reference group's average rating, generalized across traits by inter-trait similarity. gamma [S]: self-concept anchoring - the weight given to one's own trait self-view rather than the socially learned estimate when reporting utility; higher gamma means social feedback is absorbed less and Self-Utility Distance is kept lower. gamma is the parameter the authors treat as the theoretically central one, and it is the only one that correlates with Self-Concept Clarity (r(81) = 0.345).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: No learning | linear regression (no updating) | 2 | HBI model frequency / PXP |
| Model 2: Fine granularity | Rescorla-Wagner with similarity-based generalization | 1 | HBI model frequency / PXP |
| Model 3: Fine granularity, 2 learning rates | Rescorla-Wagner with similarity-based generalization and valence-asymmetric learning rates | 2 | HBI model frequency / PXP |
| Model 4: Self-adjusted fine granularity (WINNER) | Rescorla-Wagner with similarity-based generalization plus self-rating anchor | 2 | HBI model frequency 89.53%, PXP = 1 |
| Model 5: Self-adjusted fine granularity, 2 learning rates | Rescorla-Wagner with similarity-based generalization, asymmetric learning rates and self-rating anchor | 3 | HBI model frequency / PXP |

**Comparison metric:** Hierarchical Bayesian Inference (Piray et al., 2019) implemented in the CBM toolbox: model frequency and protected exceedance probability (PXP). Model identity is treated as a random effect; all models fitted with wide Gaussian priors.

**Fitting method:** group-level-fit with individual-level parameter estimates: Hierarchical Bayesian Inference estimates the population parameter distribution and each individual's parameters given that distribution, regularizing individual estimates. Implemented in the CBM toolbox (https://payampiray.github.io/cbm) in MATLAB 2021a with wide Gaussian priors; initial predictions P(0) for Models 2-5 set at 80 on the 1-100 scale.

**Fitted data:** self-report ratings - trial-by-trial continuous trait-utility estimates (1-100 slider) across 50 trials

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (lab, computerized learning task)

**Population:** healthy adults (university undergraduates, Spain) (18-41 years (M = 20.97, SD = 3.96))

**Sample size:** N = 85 analysed (92 undergraduates recruited via the University of Barcelona lab panel; 7 excluded for missing more than 20% of responses). 59 women, 26 men; M_age = 20.97, SD = 3.96, range 18-41. Data collected March-June 2024. Feedback values came from a separate reference sample of 232 individuals of similar age and educational background, who were not participants in the learning task. Note: correlations involving model parameters are reported with df = 81 (n = 83), two fewer than the stated analysed sample of 85; the paper does not explain the discrepancy.

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Code / repository:** not reported

**Limitations (from the paper):**

- Building on prior research, we focused on both the content of Self-Utility Distance (studies 1 and 2) and the updating of trait utilities (Study 3) on personal adjectives. However, the self-concept encompasses a wide range of self-representations, including social roles and group memberships. Future studies should explore how the current findings apply to these other aspects of the self-concept
- Moreover, we want to highlight methodological consideration (Study 3). Given that feedback ratings were derived from a demographically similar sample and were not manipulated, combined with the low incidence of credibility issues reported in similar studies using manipulated feedback, we did not assess feedback believability to screen participants. However, this assessment has virtually no cost and might have provided additional information. Future research should include it to ensure best data quality
- In this research, centrality measures were not included in the computational models as part of the learning generalization mechanism... we included traits' interconnectedness directly into our equations, albeit without centrality measures
- None of the studies were preregistered

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params, alpha fitted value (LOW - not reported in the main text and the supplement is not in the local corpus); all_models_tested n_params (MEDIUM - counted from the printed equations; the paper does not state whether the CBM fitting added a noise or scaling parameter per model); model_mb_mf (MEDIUM - the authors' word 'hybrid' refers to Rescorla-Wagner plus similarity generalization, not to model-based/model-free arbitration; classified here as MF on the reasoning given in that field); wc_rule3 (MEDIUM - scored Partial because simulation is described only in the service of the recovery analyses, with no report of simulating model behavior before fitting); wc_rule6 (MEDIUM - the confusion-matrix analysis is asserted in the main text but the supporting material, Supplementary Note 2, is not present locally and could not be checked, so it is scored Partial per the contract's unverifiable-claim rule); learning_mode_description target coding (MEDIUM - the estimated quantity is the socially shared utility of traits in general, so the target is coded as group/normative state rather than self, even though the winning model makes the update depend on self-ratings); sample_size df discrepancy (MEDIUM - correlations reported with df = 81 against a stated N of 85, unexplained in the paper); main_result GAM bullet (MEDIUM - reported only as F(8.383) = 7.519 with no effect size, as printed)

---

Study ID `b7538e0e3b601a8c7_s3` · [Open this study on the review website](../index.html#paper/garciaarch2025c)
