# Garcia-Arch et al. (2025), Study 1 of 2

**How the self-concept structures social role learning: insights from computational models**

Garcia-Arch, J., Sabio-Albert, M., Korn, C. W., & Fuentemilla, L. (2025). How the self-concept structures social role learning: Insights from computational models. Royal Society Open Science, 12, 250590. https://doi.org/10.1098/rsos.250590

2025 · peer-reviewed journal · [DOI: 10.1098/rsos.250590](https://doi.org/10.1098/rsos.250590)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](garciaarch2025b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How individuals at the onset of a life transition (first-year psychology students) use their self-concept to modulate self-role dissonances while learning, from reference-group feedback, the trait profile of a well-adapted occupant of their forthcoming social role, compared with learning a non-self-relevant role.

**Study focus (LLM generated):** Social role learning: how individuals learn the trait profile of a well-adapted occupant of an upcoming social role from reference-group feedback, and how the current self-concept modulates that learning to limit self-role dissonance. Experiment 1 tests first-year undergraduates learning about a self-relevant role (well-adapted psychology student) versus a non-self-relevant role (well-adapted police officer).

**Task description:** On each of 50 trials participants first rated how much a trait adjective (e.g. 'Sociable') described themselves on a 1-100 slider, then rated how much the same trait applies to a person well adapted to a specified role, and immediately received the average rating of that trait for that role from a reference group (3 s). Participants in the self-relevant group learned about a 'well-adapted psychology student' and those in the non-self-relevant group about a 'well-adapted police officer'; participants were not instructed to learn.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; reference group's average trait rating for a well-adapted role occupant (numeric social feedback generating a prediction error) |
| Target (learns about) | social structure / generalized other; the trait profile of a well-adapted occupant of a social role (self-relevant: psychology student; non-self-relevant: police officer) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), γ (self-concept weight), E (initial feedback expectation for the first trait) |
| Y, fit to | self-report ratings (trial-by-trial 1-100 role-attribute estimations) |

## Computational level

**Players:** Single agent (participant), learning about an abstract generalized role occupant; feedback from a non-interactive reference group (163 fourth-grade psychology undergraduates for the student role; 70 diverse individuals for the police officer role)

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Self in the social world; Norms, conformity and collective influence; Advice, instruction and communicated information; Trait and impression learning; Social identity; Norm learning; Social cue integration [medium confidence]

**Agent goal:**

- Prediction: Predicting, trait by trait, the reference group's average rating of how much each of 50 trait adjectives applies to a well-adapted psychology student or police officer, with prediction errors spread to related traits via a similarity matrix.
- Inference: Inferring the trait profile of a well-adapted occupant of the forthcoming social role (a generalized other) from group feedback, balanced against the participant's own self-ratings.

**Partner type:** human (Feedback consisted of the real average ratings of independent reference samples (163 fourth-year psychology undergraduates for the student role; 70 diverse individuals for the police officer role), presented as an aggregate score; no interaction.)

**Setting:** lab

**Stimuli:** 50 trait adjectives (25 positive, 25 negative) drawn from established personality-descriptor lists (HEXACO-type dimensions plus additional traits); 1-100 slider ratings; numeric reference-group feedback scores (1-100) presented as text

### Main results and effect sizes

- Prediction errors decreased across trials in both groups (generalized additive model, significant smooth effect of trial number; no effect size reported, p < 0.001)
- Model-free mixed-effects test: self-rating x role-relevance interaction on trial-wise role ratings (standardized beta = 0.169, SE = 0.019, t = 8.741); simple slopes self-relevant beta = 0.292, SE = 0.013, 95% CI [0.266, 0.318] vs non-self-relevant beta = 0.123, SE = 0.014, 95% CI [0.094, 0.151]
- Within-participant correlation between self-ratings and role ratings higher for the self-relevant role (M = 0.438, s.d. = 0.219) than the non-self-relevant role (M = 0.158, s.d. = 0.204), d = 1.32
- Model 4 (self-adjusted fine granularity) won in both groups: self-relevant model frequency 89.72%, PXP = 1; non-self-relevant model frequency 97.33%, PXP = 1
- Gamma (weight on the self-concept) higher for the self-relevant than the non-self-relevant role (M = 0.336, s.d. = 0.134 vs M = 0.237, s.d. = 0.130), d = 0.685, 90% CI [0.369, 0.999]
- Learning rate alpha did not differ by role relevance (M = 0.377, s.d. = 0.281 vs M = 0.318, s.d. = 0.251), d = 0.226, 90% CI [-0.076, 0.529]
- Control analysis (empirical vs optimal parameters x role relevance mixed ANOVA): significant interaction for gamma, F(1,119) = 14.077, eta-squared = 0.105, 90% CI [0.033, 0.204], with a larger empirical-minus-optimal gamma in the self-relevant condition (Mdiff = 0.101, SE = 0.026, d = 0.687); no interaction for the learning rate, F(1,119) = 0.548, eta-squared < 0.001, 90% CI [0, 0.045]
- Posterior predictive checks: simulated trajectories from model 4 encompassed the observed mean trajectory within 95% credible bands in both groups (supplementary figure S6)

**Effect sizes:**

- d = 1.32 (self-role rating correlation, self-relevant vs non-self-relevant); standardized beta = 0.169 (self-rating x role-relevance interaction); d = 0.685 (gamma difference); d = 0.226 (alpha difference, not significant); eta-squared = 0.105 (gamma empirical-vs-optimal x role-relevance interaction); eta-squared < 0.001 (same interaction for alpha); d = 0.687 (post hoc empirical-minus-optimal gamma difference); model frequencies 89.72% and 97.33% with PXP = 1 for model 4

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (reference group; senior psychology undergraduates for the self-relevant role, a diverse cohort of non-police-officers for the non-self-relevant role) [social] |
| Source content | state (mental state; the reference group's shared beliefs/normative evaluations about which traits characterize a well-adapted role occupant), delivered as a numeric rating that generates a prediction error [social] |
| Target type | social structure (a social role; an abstract, generalized well-adapted role exemplar rather than an identified individual) [social] |
| Target content | state (trait attributes/personality profile deemed adaptive for the role) [social] |

## Algorithmic level

**Winning model:** Model 4, self-adjusted fine granularity: similarity-weighted prediction error learning combined with self-ratings via a self-weighting parameter (alpha, gamma, plus a free initial expectation). P_m(t+1) = E(t) + sum_i alpha * PE(i) * SIM(i, t+1); P(t) = S(t)*gamma + (1-gamma)*P_m(t). Fitted means (Experiment 1): alpha = 0.377 (self-relevant) / 0.318 (non-self-relevant); gamma = 0.336 (self-relevant) / 0.237 (non-self-relevant).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner-type delta-rule prediction error learning with similarity-matrix-weighted generalization across traits, linearly combined with self-ratings as a weighted average

**Class:** prediction error learning with structured generalization across a trait knowledge structure, plus self-anchored regulation of belief updating

**MB / MF / Bayesian:** MF (model-free prediction error learning; the similarity matrix supplies fixed structured generalization rather than a learned internal model). The authors do not themselves classify the models as MB or MF.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] = learning rate on similarity-weighted social prediction errors (Exp 1 fitted means: 0.377 self-relevant, 0.318 non-self-relevant); gamma [S] = weight of the self-concept relative to feedback-driven learning, bounded (0,1) (Exp 1 fitted means: 0.336 self-relevant, 0.237 non-self-relevant); E = initial feedback expectation for the first trait, estimated as a free parameter (fitted values not reported). Model 1 uses beta0 (intercept) and beta1 (slope on self-ratings). Model 3 and 5 use alpha+ and alpha- in place of alpha.

**Update rule (LLM generated):**

$$
P_m(t+1) = E(t) + \Sigma _{i=2}^{t-1} \alpha  \cdot  PE(i) \cdot  SIM(i, t+1); P(t) = S(t) \cdot  \gamma  + (1 - \gamma ) \cdot  P_m(t)
$$

**Social term (LLM generated):**

```text
The PE is a social prediction error (reference-group feedback about the role minus the participant's role estimate), spread across traits by the similarity matrix SIM(i, t+1) with learning rate α; the self-concept enters as P(t) = S(t) · γ + (1 − γ) · P_m(t), where S(t) is the participant's own self-rating of the trait and γ (bounded (0,1)) is the self-weight (Section 2.2.4)
```

**Social parameter(s):** gamma [S]: the self-weighting (self-adjustment) parameter, determining how strongly role estimates are shrunk toward the participant's own self-ratings rather than toward feedback-driven learning; higher gamma indicates stronger use of the self-concept to regulate the impact of social feedback and to avoid self-role dissonance. alpha [S]: sensitivity to social prediction errors generated by reference-group feedback, spread across traits by the empirical inter-trait similarity matrix.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: no learning | linear regression (descriptive) | 2 | HBI model frequency / protected exceedance probability |
| Model 2: fine granularity | Rescorla-Wagner-type PE learning with similarity-weighted spreading | 2 | HBI model frequency / PXP |
| Model 3: fine granularity, 2 learning rates | Rescorla-Wagner-type PE learning, asymmetric (dissonance-valenced) learning rates | 3 | HBI model frequency / PXP |
| Model 4: self-adjusted fine granularity (WINNER) | Rescorla-Wagner-type PE learning with similarity weighting + self-anchoring weighted average | 3 | HBI model frequency / PXP |
| Model 5: self-adjusted fine granularity, 2 learning rates | Rescorla-Wagner-type PE learning, asymmetric learning rates + self-anchoring | 4 | HBI model frequency / PXP |

**Comparison metric:** Hierarchical Bayesian inference (HBI; Piray et al. 2019, cbm toolbox) with model identity as a random effect; model frequency and protected exceedance probability (PXP). No BIC/AIC/LOOIC reported.

**Fitting method:** group-level-fit with individual-level parameter estimates (hierarchical Bayesian inference, cbm toolbox in MATLAB 2021a, wide Gaussian priors); fitted separately for each of the two role-relevance groups

**Fitted data:** self-report ratings (trial-by-trial 1-100 role-attribute estimations)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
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

**Method:** behavioural (in-lab, computerized rating task; University of Barcelona lab panel)

**Population:** Healthy young adults; first-year university undergraduates at the onset of the transition to higher education; no self-reported history of psychiatric disorders (Self-relevant group mean age 18.58 (s.d. = 0.99); non-self-relevant group mean age 18.93 (s.d. = 1.56); inclusion criterion age 18 or above. Exact range not reported.)

**Sample size:** N=130 recruited (65 self-relevant 'psychology student' role, 65 non-self-relevant 'police officer' role), randomly assigned; final N=121 (self-relevant: 62 participants, 53 female, mean age 18.58, s.d. = 0.99; non-self-relevant: 59 participants, 49 female, mean age 18.93, s.d. = 1.56). Recruited via the University of Barcelona lab panel, January-March 2024. Feedback-providing reference samples (independent, not part of the analyzed N): 163 fourth-year psychology undergraduates (student role) and 70 diverse individuals (police officer role).

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Code / repository:** not reported

**Limitations (from the paper):**

- Participants in both experiments were healthy adults undergoing specific life transitions: first-year university students transitioning into a new academic role and pregnant women transitioning into motherhood, so findings specifically target individuals experiencing normative, anticipated life transitions with clearly defined forthcoming social roles
- future research is needed to assess the robustness of these findings in diverse populations, including those facing atypical or involuntary transitions
- the direct comparison of computational parameters between cohorts needs to be interpreted with caution, since it is based on a null effect (lack of statistical significance of the cohort x role relevance interaction)
- the framework primarily addressed learning about personality characteristics, and future research could investigate how individuals learn about other role-relevant aspects such as values or expected behaviours
- the drive to learn about future environments and the motivation to avoid self-role dissonances were treated as fundamental motives based on prior research, but participants' subjective motivation to align with feedback or to preserve their self-views was not directly measured
- participants' need for adaptation or for self-stability was not experimentally manipulated, and future studies should incorporate explicit motivational assays (e.g. self-report scales, incentive manipulations)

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

- model_mb_mf: MEDIUM. The authors never classify their models as model-based or model-free; the MF label is my inference from the delta-rule form with a fixed externally supplied similarity matrix. all_models_tested (n_params): MEDIUM. Parameter counts are inferred from the model equations plus the statement that the first trait's expectation is a free parameter; the paper never states n_params for any model. model_params (E): MEDIUM. The free initial-expectation parameter is described but never given a fitted value. learning_mode_description (source content): MEDIUM. Feedback is a numeric group-average trait rating; I coded it as the group's shared belief/normative evaluation (a mental state), but it could alternatively be coded as an evaluative outcome. learning_mode_description (target type): MEDIUM. I coded the target as a social structure (social role / generalized exemplar) rather than 'other', because the target is an abstract well-adapted role occupant, not an identified individual. wc_rule3: MEDIUM (see other_notes). sample_size: HIGH for the analyzed N, but see concerns for the exclusion arithmetic discrepancy in the non-self-relevant group. main_result (GAM): HIGH that the effect is reported, but the paper gives only a p-value for the smooth term, no effect size.

---

Study ID `adfaa4fce298c43d1_s1` · [Open this study on the review website](../index.html#paper/garciaarch2025a)
