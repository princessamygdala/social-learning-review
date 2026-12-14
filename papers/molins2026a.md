# Molins et al. (2026)

**Acute Stress Impairs Adaptation and Promotes Perseverative Choices in Social Decision-Making during the Ultimatum Game**

Molins, F., Paz, M., & Serrano, M. A. (2026). Acute stress impairs adaptation and promotes perseverative choices in social decision-making during the Ultimatum Game. The Spanish Journal of Psychology, 29, Article e3. https://doi.org/10.1017/SJP.2026.10019

2026 · peer-reviewed journal · [DOI: 10.1017/SJP.2026.10019](https://doi.org/10.1017/SJP.2026.10019)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether acute psychosocial stress impairs the cognitive subprocesses of social decision-making in the Ultimatum Game, specifically inequity aversion, the rate at which the internal fairness norm is adapted to the offers received, and choice perseveration.

**Study focus (LLM generated):** norm learning: adaptation of an internal fairness norm to the stream of offers received in the Ultimatum Game responder role, and how acute psychosocial stress (TSST-VR) changes inequity aversion, norm adaptation rate and choice determinism

**Task description:** Every participant played the responder in a 45-trial Ultimatum Game in which a 20-euro endowment was split by a proposer: offers were predetermined (six each of 1, 2, 3, 4 and 5 euros; three each of 6, 7, 8, 9 and 10 euros) and presented in random order, and on each trial the participant accepted (both parties receive the proposed split) or rejected (both receive nothing). About 15 min before the game, the stress group completed the virtual Trier Social Stress Test (speech to a virtual audience plus mental arithmetic) while the control group watched a neutral documentary of matched duration; the paper does not state who participants were told the proposers were or whether payment depended on their choices.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (proposer; predetermined offers); the sequence of monetary split offers received as responder |
| Target (learns about) | social structure (fairness norm); the internal expectation of a fair offer against which each new offer is evaluated |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (inequity aversion), ε (norm adaptation rate), γ (inverse temperature), f0 (initial internal norm) |
| Y, fit to | choice behavior (accept/reject decisions on 45 offers) |

## Computational level

**Players:** Single agent (participant as responder), dyadic in form (unspecified proposer; offers predetermined by the experimenter)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Norms, conformity and collective influence; Modulators and contexts of learning; Fairness and inequity; Norm learning; Stress and threat inductions

**Agent goal:**

- Prediction: Predicting the fair offer to expect (the internal norm f_i, initialized per participant and updated by a delta rule from each offer received).
- Evaluation: Evaluating each offer's utility against the internal norm, with the norm prediction error penalized by inequity aversion (alpha), to decide acceptance or rejection.

**Partner type:** undisclosed (Offers were predetermined by the experimenter (6 each of 1-5 euros, 3 each of 6-10 euros, randomized); the paper does not state who participants were told the proposers were, or whether pay depended on choices.)

**Setting:** lab

**Stimuli:** monetary split offers of a 20-euro endowment (1-10 euros to the responder), accept/reject choices; TSST-VR virtual audience (3D projection) and arithmetic task as the pre-task stress manipulation; ECG, PANAS and a perceived-stress item as manipulation checks

### Main results and effect sizes

- Stress induction was effective: group x moment interaction on heart rate variability (partial eta squared = .08), perceived stress (partial eta squared = .61) and negative affect (partial eta squared = .41); the stress group had lower HRV during the TSST-VR than controls during the distractor (partial eta squared = .09), higher post-stressor perceived stress (partial eta squared = .61) and higher post-stressor negative mood (partial eta squared = .38); no group difference in positive affect
- H1 not supported: no group difference in the number of accepted offers (stress M = 20.65, SD = 11.9; control M = 21.11, SD = 12.6, of 45; partial eta squared = .02)
- H2 not supported: no group difference in inequity aversion alpha (stress M = 1.57, SD = 1.51; control M = 1.49, SD = 1.39; partial eta squared = .03)
- H3 supported: the stress group had a lower norm adaptation rate epsilon (stress M = .0008, SD = .00008; control M = .0016, SD = .0005; partial eta squared = .31), interpreted as reduced learning from the offers received
- H4 supported: the stress group had a higher inverse temperature gamma, which the authors label perseveration (stress M = 2.99, SD = 1.09; control M = 2.13, SD = 1.38; partial eta squared = .07)
- H5 not supported: neither sex nor HRV, perceived-stress or negative-mood reactivity accounted for significant variance in any UG measure (MANOVA covariates)

**Effect sizes:**

- Partial eta squared only (MANOVA controlling for sex and HRV, perceived-stress and negative-mood reactivities; df = 1, 67): accepted offers .02; inequity aversion alpha .03; norm adaptation rate epsilon .31; inverse temperature gamma .07. Manipulation checks (repeated-measures ANOVA): HRV group x moment .08 (between-group during stressor .09); perceived stress .61; negative affect .41 (between-group post-stressor .38). No Cohen's d, confidence intervals or Bayesian effect measures for the model parameters.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the proposer; offers were predetermined by the experimenter, no cover story described) [social] |
| Source content | action/policy (the proposed split), which is simultaneously the participant's own potential monetary outcome (non-social outcome) carried by the same event [social] |
| Target type | social structure (the prevailing fairness norm across proposers) [social] |
| Target content | state (the expected fair offer, the internal norm f) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (Delta) norm-adaptation model for the UG responder (Gu et al., 2015; hBayesDM implementation): the internal fairness norm f is updated toward each observed offer by a delta rule with rate epsilon; alpha scales aversion to offers falling below the norm (sensitivity to the norm prediction error); gamma is the softmax inverse temperature; the initial norm f0 is fitted individually within [0, 20]. Equations are not reproduced in the paper (the reader is referred to Gu et al., 2015). Posterior means (stress / control): alpha 1.57 / 1.49; epsilon .0008 / .0016; gamma 2.99 / 2.13.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning (norm prediction error updating an internal fairness norm, feeding a norm-referenced utility with softmax choice)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (inequity aversion; sensitivity to the norm prediction error, i.e., unwillingness to accept an offer below the internal norm) [S]: posterior mean stress 1.57 (SD 1.51), control 1.49 (SD 1.39); prior range not stated
- epsilon (norm adaptation rate; learning rate of the delta rule updating the internal norm from the immediately preceding offer) [S]: posterior mean stress .0008 (SD .00008), control .0016 (SD .0005); prior range not stated
- gamma (inverse temperature; the authors call it perseveration, higher = less variable choices): posterior mean stress 2.99 (SD 1.09), control 2.13 (SD 1.38); prior range not stated
- f0 (initial internal norm) [S]: fitted individually within [0, 20]; fitted values not reported
- Fitting: hierarchical Bayesian analysis with hBayesDM (Stan, Hamiltonian Monte Carlo), 3 chains x 40,000 samples after 23,333 burn-in each; maximum R-hat = 1; participant-level posterior means used as MANOVA dependent variables

**Social parameter(s):** epsilon (norm adaptation rate): how much the internal fairness norm shifts toward the offer just received; alpha (inequity aversion): sensitivity to offers below the internal norm. Both concern the participant's representation of the social fairness norm.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner (Delta) norm-adaptation model (Gu et al., 2015; hBayesDM) | Rescorla-Wagner | 3 reported (alpha, epsilon, gamma) plus an individually fitted initial norm f0 | none (single model, no comparison; Gelman-Rubin R-hat reported for convergence only) |

**Comparison metric:** none (single model, no model comparison; only Gelman-Rubin R-hat convergence diagnostics, maximum R-hat = 1, plus visual chain inspection)

**Fitting method:** individual-level-fit within a hierarchical Bayesian estimation (hBayesDM, Stan HMC; participant posterior means extracted); whether the hierarchy pooled both groups or was fitted per group is not stated

**Fitted data:** choice behavior (accept/reject decisions on 45 offers)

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

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (with ECG/heart rate variability, PANAS and perceived-stress measures of the stress manipulation)

**Population:** healthy adults (university students; randomized to acute stress vs control) (M = 21.2, SD = 3.01 (range not reported))

**Sample size:** N = 73 (stress 35, control 38); age M = 21.2, SD = 3.01; 79.5% women; 76 recruited, 3 excluded for registration issues; MANOVA error df = 67; university students of medium/high socioeconomic status

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- it is important to verify their generalizability by expanding the heterogeneity of the study sample
- our data were drawn from healthy university students with medium/high socioeconomic status, prompting the need to investigate if stress affects differently other populations with higher vulnerability
- while our analyses controlled for sex and revealed no differences, our sample was disproportionately skewed, with a significantly higher percentage of women than men, therefore we cannot confirm the absence of differences with certainty
- similar considerations apply to the stressor type used, stressors of different nature elicit diverse psychophysiological responses and may differentially influence social decision-making
- exploring other paradigms of social decision-making beyond mere 'responder' role could shed light on how stress influences the expression of other emotions pertinent to social contexts, such as generosity
- the absence of direct neural and hormonal measurements limits the extent to which our findings can be integrated with broader theoretical frameworks, such as the STARS model
- our study employed an incidental stress manipulation, with the decision-making task administered 15 min after the stressor, and does not encompass contexts in which stress and task demands occur simultaneously

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model (MEDIUM): the functional form is reconstructed from the paper's verbal description of alpha, epsilon, gamma and f0 with reference to Gu et al. (2015); the paper prints no equations. model_params (MEDIUM): prior ranges for alpha, epsilon and gamma and the fitted f0 values are not reported; only f0's range [0, 20] is given. all_models_tested n_params (MEDIUM): paper says three parameters but also fits f0 individually. how_model_fit (MEDIUM): whether the hierarchical prior was shared across groups is not stated. partner_type / players (LOW): no statement about what participants were told regarding the proposer; coded as predetermined offers with no cover story described. task_description payment (LOW): performance-contingent payment not mentioned either way. learning_mode_description source content (MEDIUM): the offer is coded as the proposer's action carrying the participant's own outcome, following the Xiang (2013) precedent. model_class (MEDIUM): assigned from the standard norm-adaptation architecture, since the paper describes the model only verbally. wc_rule10 (MEDIUM): data on request only, no code; scored Partial following the lu0959 precedent rather than No.

---

Study ID `65eadc352ef9b799a_s1` · [Open this study on the review website](../index.html#paper/molins2026a)
