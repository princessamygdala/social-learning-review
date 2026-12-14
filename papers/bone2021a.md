# Bone et al. (2021)

**Computational mechanisms underlying social evaluation learning and associations with depressive symptoms during adolescence**

Bone, J. K., Pike, A. C., Lewis, G., Lewis, G., Blakemore, S.-J., & Roiser, J. P. (2021). Computational mechanisms underlying social evaluation learning and associations with depressive symptoms during adolescence [Preprint]. PsyArXiv. https://doi.org/10.31234/osf.io/9m7vr

2021 · preprint · [DOI: 10.31234/osf.io/9m7vr](https://doi.org/10.31234/osf.io/9m7vr)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, online, Adolescents, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do early and mid-adolescents learn about social evaluation (whether they and others are liked), and are the computational processes underlying this learning (initial expectations, self- vs other-referential learning rates) associated with gender, age and depressive symptoms?

**Study focus (LLM generated):** Learning about social evaluation (whether one is liked or disliked by another person) in early and mid-adolescence, and whether the computational processes underlying this learning are associated with depressive symptoms, gender, and age group

**Task description:** Adolescents completed a probabilistic two-alternative forced-choice social evaluation learning task in which, on each trial, they chose which of a positive and a negative personality adjective (e.g., funny/grumpy) best corresponded to what an on-screen computer character thought about them (self-referential) or about another person called Taylor (other-referential), and received probabilistic tick/cross feedback (80% contingency). There were four 20-trial blocks (self like, self dislike, other like, other dislike), each with a new gender-neutrally named character and ending with a 0-100 sliding-scale global rating of how much the character liked the participant or Taylor.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (computer character); trial-by-trial correct/incorrect social evaluative feedback on the chosen personality word |
| Target (learns about) | self and other; whether the character likes or dislikes the participant (self-referential blocks) or a fictional peer, Taylor (other-referential blocks) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_self, alpha_other (trial-decaying learning rates), β (inverse temperature), start_bias_self, start_bias_other |
| Y, fit to | choice behavior (trial-by-trial binary choice between the positive and negative personality word). Global ratings and questionnaire scores were analyzed model-agnostically or regressed on parameters, not fitted by the model. |

## Computational level

**Players:** Single agent (participant); no real interaction partner. Evaluations are delivered by fictional on-screen computer characters (a new one each block); the evaluated target is either the participant themselves or a fictional third person named Taylor.

**Agent constellation:** Individual

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Advice, instruction and communicated information; Social approval and self-esteem; Self-other distinction; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting whether the current character likes or dislikes the participant (or Taylor), i.e. the value of choosing the positive versus negative word, updated by Rescorla-Wagner learning from tick/cross feedback with separate self and other learning rates and start biases.
- Inference: Inferring the character's global opinion of the participant or of Taylor (0-100 like/dislike rating at the end of each block) from the accumulated feedback.
- Action / policy: Choosing on each trial which of a positive and a negative personality word best matches what the character thinks (softmax with a single inverse temperature).

**Partner type:** artificial (Fictional on-screen 'computer characters' identified by gender-neutral names (a new one per block) whose like/dislike rule and 80% probabilistic tick/cross feedback were programmed; no real person and no interaction.)

**Setting:** lab

**Stimuli:** Paired positive/negative personality adjectives (e.g., cool/boring, funny/grumpy; 20 word pairs for self and 20 for Taylor, matched on age of acquisition and psycholinguistic parameters), gender-neutral character names displayed on screen, green tick / red cross feedback, and a 0-100 like-dislike sliding scale

### Main results and effect sizes

- Model-agnostic: 9.36 more positive responses in like than dislike blocks (95% CI 9.05 to 9.67), indicating acquisition of task contingencies
- Model-agnostic positive self-referential bias: 0.64 more positive responses in self- than other-referential blocks (95% CI 0.33 to 0.95); rule-by-condition interaction, with a smaller like-vs-dislike difference in the self-referential (coef = 8.97, 95% CI 8.52 to 9.42) than other-referential condition (coef = 9.74, 95% CI 9.32 to 10.17)
- Positive responses were negatively associated with depressive symptoms in the self like (coef = -0.24, 95% CI -0.37 to -0.12), self dislike (coef = -0.14, 95% CI -0.25 to -0.03) and other like (coef = -0.20, 95% CI -0.33 to -0.07) blocks; no evidence of association in the other dislike block
- Global ratings were 39.50 points higher in like than dislike blocks (95% CI 37.88 to 41.12) and did not differ between self- and other-referential conditions; the self like global rating was negatively associated with depressive symptoms (coef = -0.05, 95% CI -0.07 to -0.02)
- Winning model parameters: initial self-referential learning rate M = 0.77 (SD 0.17) was smaller than the other-referential learning rate M = 0.82 (SD 0.11); self-referential start bias M = 0.12 (SD 0.07) was larger than other-referential start bias M = 0.06 (SD 0.07); inverse temperature M = 2.43 (SD 0.75)
- Both start bias parameters were negatively associated with depressive symptoms (self-referential adjusted coef = -0.002, 95% CI -0.003 to -0.001; other-referential adjusted coef = -0.001, 95% CI -0.001 to -0.0002); learning rates and inverse temperature were not associated with depressive symptoms (e.g., self-referential learning rate adjusted coef = 0.0002, 95% CI -0.002 to 0.003)
- No evidence of gender differences in any model parameter or in task performance; inverse temperature increased with age group in unadjusted models (coef = 0.19, 95% CI 0.07 to 0.31) but was attenuated after adjustment for confounders (coef = 0.09, 95% CI -0.04 to 0.22)
- Generative performance: the winning model correctly accounted for 68.11% (SD 11.47%) of young adolescents' and 69.89% (SD 10.14%) of mid-adolescents' choices (mean difference 1.79, 95% CI 0.03 to 3.55)
- Sensitivity analysis with separate priors per age group marginally improved model evidence (total BIC 57,928 and AIC 50,805 vs. BIC 57,976 and AIC 50,854 for whole-sample priors); in that implementation mid-adolescents had a higher other-referential learning rate (0.83, SD 0.11 vs. 0.81, SD 0.13; MD = 0.02, 95% CI 0.004 to 0.04), higher inverse temperature (2.58, SD 0.57 vs. 2.33, SD 0.84; MD = 0.25, 95% CI 0.13 to 0.37) and a less positive self-referential start bias (0.10, SD 0.06 vs. 0.13, SD 0.08; MD = 0.03, 95% CI 0.02 to 0.04); the start-bias associations with depressive symptoms held (self-referential adjusted coef = -0.002, 95% CI -0.003 to -0.001; other-referential adjusted coef = -0.001, 95% CI -0.001 to -0.0001)

**Effect sizes:**

- Only unstandardized regression coefficients / mean differences with 95% CIs are reported; no standardized effect sizes (no d, r, eta-squared, R-squared, BF or OR) appear in the main text. Key values: like vs dislike positive responses coef = 9.36 (95% CI 9.05-9.67); self vs other positive responses coef = 0.64 (95% CI 0.33-0.95); like vs dislike global ratings coef = 39.50 (95% CI 37.88-41.12); depressive symptoms on self-referential start bias adjusted coef = -0.002 (95% CI -0.003 to -0.001); depressive symptoms on other-referential start bias adjusted coef = -0.001 (95% CI -0.001 to -0.0002); age group on inverse temperature unadjusted coef = 0.19 (95% CI 0.07-0.31), adjusted 0.09 (95% CI -0.04 to 0.22); model evidence BIC 57,976 vs 57,928 and AIC 50,854 vs 50,805 (whole-sample vs age-group priors)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the computer character delivering evaluative feedback) [social] |
| Source content | outcome (correct/incorrect feedback on the chosen personality adjective, signalling the character's evaluation) [social] |
| Target type | self (self-referential blocks) and other (other-referential blocks; the fictional peer 'Taylor'); the paper models the two block types with separate parameters within a single model [social] |
| Target content | state (mental state; the character's like/dislike opinion of the self or of Taylor) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 5 parameters: separate trial-decaying learning rates for self- and other-referential blocks (alpha_self, alpha_other, applied as alpha^t so the effective learning rate falls across the 20 trials), a single inverse temperature (beta) in a softmax, and separate start-bias parameters for self and other blocks (start_bias_self, start_bias_other). Only the chosen word's value is updated; on trial 1 the positive word is initialized at start_bias and the negative word at -start_bias.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning with trial-dependent (decaying) learning rates and a softmax choice rule

**Class:** prediction error learning with biased value initialization (prior expectation) and stochastic value-based action selection

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_self [S]: self-referential learning rate, bounded 0-1, decreasing across trials via trial number as an exponent; initial value M = 0.77 (SD = 0.17). alpha_other [S]: other-referential learning rate, same form; initial value M = 0.82 (SD = 0.11). beta: single inverse temperature for the softmax across both conditions; M = 2.43 (SD = 0.75). start_bias_self [S]: initial value of the positive word in self-referential blocks (negative word initialized at its negative); M = 0.12 (SD = 0.07). start_bias_other [S]: same for other-referential blocks; M = 0.06 (SD = 0.07). In the separate-age-group-priors sensitivity implementation: alpha_other young M = 0.81 (SD 0.13) vs mid M = 0.83 (SD 0.11); beta young M = 2.33 (SD 0.84) vs mid M = 2.58 (SD 0.57); start_bias_self young M = 0.13 (SD 0.08) vs mid M = 0.10 (SD 0.06); values for alpha_self and start_bias_other in that implementation are not given as means for the whole sample beyond the reported group comparisons.

**Update rule (LLM generated):**

```text
value_self_positive_{t+1} = value_self_positive_t + α_self^t (outcome_t − value_self_positive_t); value_self_negative_{t+1} = value_self_negative_t + α_self^t (outcome_t − value_self_negative_t) (lines 258-259, 'Reinforcement learning model: Winning model', p. 6; written equivalently with α_other for other-referential blocks); on t = 1: value_self_positive_1 = start_bias_self, value_self_negative_1 = −start_bias_self (lines 266-267, p. 7); choice: Probability_self_positive_t = exp(value_self_positive_t·β) / (exp(value_self_positive_t·β) + exp(value_self_negative_t·β)) (line 274, p. 7)
```

**Social term (LLM generated):**

```text
No separate social term: outcome_t is the character's feedback (like/dislike) on the chosen word, and the self vs other distinction enters only through separate parameters α_self vs α_other and start_bias_self vs start_bias_other (pp. 6-7)
```

**Social parameter(s):** start_bias_self and start_bias_other [S]: the value assigned to the positive personality word at the start of a block, formalizing the prior expectation that the character likes the participant (self) or likes Taylor (other); the self-vs-other difference indexes the positive self-referential bias, and both were negatively associated with depressive symptoms. alpha_self and alpha_other [S]: separate learning rates for updating from self-referential versus other-referential social evaluative feedback, indexing how resistant self-relevant expectations are to feedback.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Stage 1: learning-rate variants | Rescorla-Wagner | not reported in main text | information criteria + parameter recovery + generative performance |
| Stage 2: modifications of the stage-1 winner | Rescorla-Wagner | not reported in main text | information criteria + parameter recovery + generative performance |
| Winning model (5 parameters) | Rescorla-Wagner | 5 | information criteria + parameter recovery + generative performance |
| Winning model re-estimated with separate age-group priors (sensitivity analysis) | Rescorla-Wagner | 5 | BIC 57,928 / AIC 50,805 vs BIC 57,976 / AIC 50,854 for whole-sample priors |

**Comparison metric:** Combination of model evidence summarized using information criteria (BIC and AIC; explicit values given only for the whole-sample vs age-group-priors comparison: BIC 57,976 vs 57,928 and AIC 50,854 vs 50,805), parameter recovery from synthetic data, and generative performance (percentage of trials on which simulated choice matched observed choice). Per-model information criteria for the main model space are stated to be in the supplement, which is not available.

**Fitting method:** Hierarchical individual-level fitting: during model selection, hierarchical maximum a posteriori estimation with multiple initial points and 20 iterations; the winning model was then estimated with hierarchical Markov-Chain Monte-Carlo sampling (RStan). Sensitivity analysis refit with young and mid-adolescents as two groups with separate priors.

**Fitted data:** choice behavior (trial-by-trial binary choice between the positive and negative personality word). Global ratings and questionnaire scores were analyzed model-agnostically or regressed on parameters, not fitted by the model.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioural study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (online, delivered via Gorilla on computers/laptops/tablets in school classrooms, groups of 2-31)

**Population:** typically developing community adolescents, school-recruited and unselected for psychopathology, with depressive symptoms measured dimensionally (SMFQ); no restrictions on mental or physical health problems, psychotropic medication or psychological therapy (11-15 years (young adolescents 11-12, M=11.56, SD=0.50, with one participant aged 13; mid-adolescents 13-15, M=14.18, SD=0.51))

**Sample size:** N=598 adolescents from eight London secondary schools (330 young adolescents in Year 7, aged 11-12 except one aged 13, M=11.56, SD=0.50; 268 mid-adolescents in Years 9-10, aged 13-15, M=14.18, SD=0.51). Of those completing all task blocks (Table 1): young 168 boys and 152 girls, mid 129 boys and 138 girls. Gender missing for 11 participants, age for 1, SMFQ score for 4. 1829 eligible, 687 (38%) with parental consent, 606 assented, 8 excluded for incomplete measures. 141 (24%) came from five schools with parental consent under 30% and 457 (76%) from three schools with consent over 60%.

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- poor parental consent rates in several schools was a limitation
- Selection bias may have occurred, as participants had higher non-verbal IQ in schools with low parental consent rates
- Despite the use of decreasing learning rates over trials, the initial learning exhibited by the model was slower than the observed behaviour
- Start biases from the model were smaller than in observed behaviour and, for like blocks, the asymptote of positive choices was a little high
- We used a hierarchical approach to parameter fitting that improves estimates ... but also requires specification of the population structure of the data
- We assumed that young and mid-adolescents represent a single population, which may have led to underestimation of age differences
- simulations were based on diagnostic groups, whose task performance may differ more substantially than adolescents aged 11-12 versus 13-15 years
- In this study, we cannot demonstrate a causal effect of these processes on depressive symptoms
- it is equally possible that changes in depressive symptoms cause changes in the processes underlying learning, or that the association is bidirectional or caused by a third factor
- Longitudinal data is needed to test the hypothesis that adverse experiences lead to less positive beliefs about social evaluation
- non-verbal IQ might be on the causal pathway ... meaning we could be over-adjusting and obscuring the association with age
- the age difference in the inverse temperature parameter might also be due to differences in the extent to which the model accurately described learning
- It is possible that girls have more negative self-schema in adolescence, but this was not captured by performance on our social evaluation learning task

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

- all_models_tested (LOW): the main text describes the model space only in general terms (stage 1 learning-rate variants; stage 2 decay and bias variants) and defers names, parameter counts and per-model fit statistics to a supplement that is not available. model_comparison_metric (MEDIUM): 'information criteria' is stated but per-model BIC/AIC values appear only for the sensitivity comparison. wc_rule3 and wc_rule5 (MEDIUM): the paper explicitly states that simulation from synthetic data, parameter recovery and generative performance were used, but the supporting figures and numbers are in the unavailable supplement, so scored Partial per the contract's unverifiable-claim rule. wc_rule10 (MEDIUM): reporting is detailed but data and code are 'on reasonable request' only. publication_type and citation year (MEDIUM): Crossref lists this as a PsyArXiv preprint posted 2021-10-06 (10.31234/osf.io/9m7vr) with exactly these six authors and this title, while the local PDF is a Word manuscript file named 'Manuscript V2' with a creation date of 2022-03-25; no peer-reviewed journal version was found in a Crossref search in September 2026. effect_size (HIGH for what is reported, but note that only unstandardized coefficients exist). model_params (MEDIUM for the age-group-priors implementation): only some parameter means are given separately by age group. players / n_players (HIGH from text, but note the ambiguity that the evaluating characters are fictional).

---

Study ID `dd374cb7dfa3c562f_s1` · [Open this study on the review website](../index.html#paper/bone2021a)
