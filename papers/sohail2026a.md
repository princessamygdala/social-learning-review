# Sohail et al. (2026)

**Transdiagnostic factors differentially shape choices and decision times in social evaluative learning**

Sohail, A., Magda, A., Said, M., Phillips, L., Lu, Y., Reynolds, G., Comer-Fenn, A., Russell, J., Lu, H., Sims, T., Saulin, A. C., & Zhang, L. (2026). Transdiagnostic factors differentially shape choices and decision times in social evaluative learning. PsyArXiv. https://doi.org/10.31234/osf.io/svbfw_v2

2026 · preprint · [DOI: 10.31234/osf.io/svbfw_v2](https://doi.org/10.31234/osf.io/svbfw_v2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How transdiagnostic dimensions of psychopathology, rather than single diagnostic categories, shape the behavioral and computational mechanisms (valence-specific learning rates, choice accuracy and decision times) with which people learn whether a persona likes, dislikes or is neutral toward them.

**Study focus (LLM generated):** Social evaluative learning (learning from valenced social feedback whether a persona likes, dislikes, or is neutral toward the self) and its transdiagnostic modulation by social avoidance, emotional insensitivity, and depressive self-identity traits

**Task description:** Participants completed the Social Evaluation Learning Task: in three 32-trial self-referential blocks, each with a different computer persona (Like, Dislike, Neutral), they saw 'I think you are...' followed by a positive/negative trait-word pair and chose the word they thought the persona would apply to them, receiving correct/incorrect feedback under hidden probabilistic contingencies (80/20, 20/80, 50/50). At the end of each block participants rated how much the persona liked them (0-100); six questionnaires (AQ-10, SPIN, BDI-II, AMI, NARQ, BPD checklist) followed the task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (fictional computer persona); binary correct/incorrect social evaluative feedback on a chosen self-descriptive trait word |
| Target (learns about) | other's evaluation of the self (how much the persona likes/dislikes the participant; which valence of trait words the persona endorses) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+ x 3 conditions, α- x 3 conditions, τ x 3 conditions, initV (subject-level) |
| Y, fit to | choice behavior (trial-by-trial word choices); decision times and ratings analysed separately with fitted parameters as regressors, not fitted by the RL model |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional computer personas: Like, Dislike, Neutral; one per block)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Social approval and self-esteem; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting which of a positive and a negative trait word the current persona would apply to the participant ('I think you are...').
- Inference: Inferring whether each persona likes, dislikes or is neutral toward the participant (end-of-block 0-100 liking rating; value of the positive versus negative word).

**Partner type:** artificial (Three computer personas (Like, Dislike, Neutral), described to participants as computer profiles, delivering correct/incorrect feedback under 80/20, 20/80 and 50/50 contingencies.)

**Setting:** online

**Stimuli:** text (sentence stem 'I think you are...' plus positive/negative trait-word pairs from a list of 64), binary correctness feedback, end-of-block 0-100 liking rating, self-report questionnaires

### Main results and effect sizes

- Dual-learning-rate Rescorla-Wagner model with a shared initial-value bias (M2b) won model comparison (delta LOOIC = 18.4 vs next-best M1b; pseudo-BMA+ weight 0.978)
- Choice accuracy differed by persona condition: Like 80.6% > Dislike 75.9% > Neutral 51.6% (partial eta-squared = 0.52); end-of-block ratings tracked condition (partial eta-squared = 0.634); decision times were faster in Dislike (1604 ms) than Neutral (1698 ms)
- Learning-rate valence x condition interaction: positive learning rate higher in Like and Dislike than Neutral (group means alpha+ 0.39, 0.39, 0.32); negative learning rate lower in Like (0.05) than Neutral (0.13) and Dislike (0.12); inverse temperature higher in Like (2.14) and Dislike (2.20) than Neutral (1.62) (partial eta-squared = 0.11)
- Positive learning rate (Kendall tau = 0.262) and positive learning bias alpha+ minus alpha- (tau = 0.195) correlated with accuracy in the Like condition; negative learning rate did not (tau = -0.055)
- Model-derived mean V(positive) correlated with end-of-block liking ratings in Neutral (tau = 0.161, r = 0.251) and Like (tau = 0.235, r = 0.360) but not Dislike (tau = 0.064, r = 0.10)
- EFA yielded three transdiagnostic factors (Social Avoidance, Emotional Insensitivity, Depressive Self-Identity; 25.8% variance explained)
- Social Avoidance credibly predicted higher negative learning rate (posterior mean 0.023, 89% CrI [0.007, 0.040]) and a smaller positive learning bias (-0.022, 89% CrI [-0.040, -0.005]); no other factor predicted any parameter; no factor predicted the inverse temperature or initV
- Emotional Insensitivity attenuated the accuracy advantage in Like (-0.333, 89% CrI [-0.513, -0.152]) and Dislike (-0.222, 89% CrI [-0.390, -0.050]) conditions
- Decision time: negative learning rate main effect (0.543, 89% CrI [0.246, 0.844]), negative learning rate x Social Avoidance (-0.359, 89% CrI [-0.702, -0.021]), and Like x negative learning rate x Social Avoidance three-way interaction (0.478, 89% CrI [0.148, 0.810]): socially avoidant participants with high negative learning rates were slower in the Like condition
- No credible associations for the Depressive Self-Identity factor

**Effect sizes:**

- partial eta-squared = 0.52 (condition on accuracy), 0.634 (condition on ratings), 0.11 (condition on inverse temperature); Kendall tau = 0.262 (alpha+ vs Like accuracy), 0.195 (alpha+ minus alpha- vs Like accuracy), -0.055 (alpha- vs Like accuracy); Kendall tau = 0.161 (r = 0.251), 0.235 (r = 0.360), 0.064 (r = 0.10) for V(positive) vs ratings in Neutral, Like, Dislike; Bayesian regression posterior means with 89% CrI as listed in main_result (semi-standardized coefficients for parameter models; logit coefficients for accuracy; log-DT coefficients for decision time); delta LOOIC = 18.4, pseudo-BMA+ weight = 0.978 for the winning model; EFA 25.8% variance explained. Condition effects on DT and learning-rate ANOVAs reported with F statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (fictional computer persona presented as an evaluator of the participant) [social] |
| Source content | outcome (binary correct/incorrect feedback on the chosen self-descriptive word, i.e. social evaluative feedback) [social] |
| Target type | other (the persona's evaluative attitude toward the self; self-referential) [social] |
| Target content | state (mental state: the persona's like/dislike/neutral evaluation of the participant) [social] |

## Algorithmic level

**Winning model:** M2b: hierarchical RW, dual LRs (alpha+, alpha- per condition), softmax inverse temperature tau per condition, plus subject-level initial-value bias initV applied on trial 1 of each block. V(t+1) = V(t) + alpha+ (R - V(t)) if R > 0; V(t+1) = V(t) + alpha- (R - V(t)) if R < 0; p(positive) = 1 / (1 + exp(-tau (V(pos) - V(neg)))); trial 1: V(pos) = 0.5 initV, V(neg) = -0.5 initV, choice ~ categorical_logit(V) without tau; initV = inv_logit(mu + eps sigma) x 4 - 2

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (valence-asymmetric learning rates with softmax choice; hierarchical Bayesian estimation)

**Class:** prediction error learning (asymmetric positive/negative feedback updating of social evaluative value)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha+ [S] (positive learning rate, per condition; group posterior means Neutral 0.32, Like 0.39, Dislike 0.39); alpha- [S] (negative learning rate, per condition; Neutral 0.13, Like 0.05, Dislike 0.12); tau (inverse temperature, per condition; Like 2.14, Dislike 2.20, Neutral 1.62; written as beta in main-text Eq. 2); initV [S] (subject-level initial positive-word value bias on trial 1 of each block, bounded [-2, 2]; subject-level regression intercept 0.177, 89% CrI [0.174, 0.181]); derived: positive learning bias alpha+ minus alpha- (regression intercept 0.139); hierarchical priors: mu ~ Normal(0,1), sigma ~ Exponential(2), eps ~ Normal(0,1), mu_initV ~ Normal(1.237, 1)

**Update rule (LLM generated):**

```text
Methods, Equation (1): 'V_{t+1} = V_t + α+ PE_t if O_t > 0; V_{t+1} = V_t + α− PE_t if O_t < 0'; Equation (2): 'p(Positive)_t = 1 / (1 + e^{-β(V(Positive)_t - V(Negative)_t)})'. Winning model M2b, Results 'Model comparison and winning model specification', Equations (3)-(7): 'Choice_{(s, t+1)} ~ categorical_logit(τ_{(s, c)} ⋅ V_{(s, t)})' (3); 'V_{(t+1)} = V_{(t)} + α+_{(s, c)} ⋅ (R − V_{(t)}) if R > 0; V_{(t+1)} = V_{(t)} + α−_{(s, c)} ⋅ (R − V_{(t)}) if R < 0' (4); first trial of each block: 'V^pos_{(s,1)} = 0.5 ⋅ initV_{(s)}, V^neg_{(s,1)} = −0.5 ⋅ initV_{(s)}' (5), 'Choice_{(s,1)} ~ categorical_logit(V_{(s,1)})' (6), 'initV_{(s)} = inv_logit(μ_initV + ε_initV, (s) ⋅ σ_initV) × 4 − 2' (7). Hierarchical priors: μ_α+, μ_α-, μ_τ ~ Normal(0, 1); μ_initV ~ Normal(1.237, 1); σ_initV ~ Exponential(2); ε_initV ~ Normal(0, 1).
```

**Social term (LLM generated):**

```text
No term is specifically social, because every outcome in the task is social evaluative feedback and there is no non-social comparison condition inside the model. The closest is the social prior initV: 'V^pos_{(s,1)} = 0.5 ⋅ initV_{(s)}, V^neg_{(s,1)} = −0.5 ⋅ initV_{(s)}' (Equation 5), 'a subject-level shared-scalar baseline initial-value bias applied at the first trial of each block' capturing that 'participants preferentially chose the positive option in their initial choice across blocks' (i.e. the prior expectation of being evaluated positively by a new persona).
```

**Social parameter(s):** alpha+ and alpha- (learning rates from positive versus negative social evaluative feedback; their difference indexes a positive learning bias, which Social Avoidance reduced); initV (prior bias to expect positive evaluation from a new persona). All parameters are social in the sense that all outcomes are social evaluative feedback; the model contains no explicitly social versus non-social contrast.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1a: single learning rate, no initial-value bias | Rescorla-Wagner | 2 per condition (alpha, tau) x 3 conditions = 6 per subject (condition-specific parameterization inferred from the winning-model specification) | LOOIC = 18665.7 (SE 258.7); elpd_diff = -142.9; pseudo-BMA+ weight < 0.001 |
| M1b: dual learning rate, no initial-value bias | Rescorla-Wagner | 3 per condition (alpha+, alpha-, tau) x 3 = 9 per subject | LOOIC = 18398.4 (SE 259.4); elpd_diff = -9.2 (SE 7.6); pseudo-BMA+ weight = 0.022 |
| M2a: single learning rate, with initial-value bias | Rescorla-Wagner | 6 + 1 shared initV = 7 per subject | LOOIC = 18583.2 (SE 254.9); elpd_diff = -101.6 (SE 21.3); pseudo-BMA+ weight < 0.001 |
| M2b: dual learning rate, with initial-value bias (winning) | Rescorla-Wagner | 9 + 1 shared initV = 10 per subject | LOOIC = 18380.0 (SE 258.8); elpd_diff = 0; pseudo-BMA+ weight = 0.978 |

**Comparison metric:** LOOIC (loo package, PSIS-LOO) with pseudo-BMA+ weights

**Fitting method:** individual-level-fit within hierarchical Bayesian model (Stan/hBayesDM; 4 MCMC chains, >= 1000 post-warmup iterations per chain; R-hat < 1.02)

**Fitted data:** choice behavior (trial-by-trial word choices); decision times and ratings analysed separately with fitted parameters as regressors, not fitted by the RL model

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

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (online, Gorilla)

**Population:** healthy adults / non-clinical university students (transdiagnostic psychiatric traits measured dimensionally) (18-25 years (M = 19.4, SD = 2.0))

**Sample size:** N = 193 (198 collected, 5 excluded for failed attention checks); 173 female, 20 male (sex at birth); age 19.4 +/- 2.0, eligibility 18-25; non-clinical university students; a priori G*Power estimate of 191 for an ANOVA

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Although we compared four RL models assessing selective learning from positive and negative feedback, along with an initial-value bias, this represents a relatively restricted model space
- we deliberately adopted a parsimonious model specification without additional parameters (e.g., choice lapse, perseveration), because such parameters may only be informative in longer tasks or reversal-learning paradigms
- in the present task there were no reversals and participants completed only 32 trials per condition block, so adding further parameters would risk weak identifiability and parameter trade-offs
- we also opted for not including an outcome sensitivity parameter, as outcomes in our task were binary
- our winning model may nonetheless be regarded as best-fitting only among these candidate models
- our sample is mainly comprised of females and consisted exclusively of university students, which may explain the lack of any significant results with the Depressive Self-Identity factor
- depressive symptomatology may only emerge with more severe cases than those present in our non-clinical student population
- given the non-clinical nature of the sample our findings should be interpreted as reflecting subclinical trait dimensions
- further studies within clinical and more diverse samples are warranted before drawing conclusions about clinical mechanisms

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM: personas are called 'computer profiles/personas' and 'fictional persona'; the paper does not state what participants were told about their nature); all_models_tested n_params (MEDIUM: condition-specific alpha and tau are explicit for the winning model (alpha(s, c), tau(s, c)); assumed to apply to the three comparison models, not stated); model_params tau values (HIGH for means; the main text labels the inverse temperature beta in Eq. 2 and tau elsewhere); initV mean (MEDIUM: taken from the subject-level regression intercept in Supplementary Table 6, not a directly reported group posterior); wc_rule3 (MEDIUM: simulations exist (parameter recovery, PPC) but were performed after fitting, not as an a priori design check); wc_rule8 (MEDIUM: PPC performed but the model failed to capture Like-condition accuracy on empirical data); learning_mode target type (MEDIUM: self-referential evaluation; coded as other's mental state about the self); publication_type/year (HIGH: PsyArXiv v2, references dated up to 2026)

---

Study ID `4db0b92dfea43e4a7_s1` · [Open this study on the review website](../index.html#paper/sohail2026a)
