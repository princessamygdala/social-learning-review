# Flournoy (2018)

**Adolescent social motives: Measurement and implications**

Flournoy, J. C. (2018). *Adolescent social motives: Measurement and implications* [Doctoral dissertation, University of Oregon]. ProQuest Dissertations & Theses Global (No. 10935841).

2018 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Adolescents, Philosophy

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Attaching socially relevant meaning to the same stimuli improves learning, and the model locates the change in the learning rate rather than in choice noise. The benefit did not vary with age across adolescence and did not track self-reported traits, so it looks like a general effect of social relevance on stimulus salience rather than an adolescent-specific motive.

**Research question (LLM generated):** Whether framing an otherwise identical probabilistic learning task in socially motivating terms, such as dating or popularity, changes how people learn.

**Study focus (LLM generated):** Social motive effects on reinforcement learning; how adolescent-relevant social motivational framing (mate-seeking, social status) modulates stimulus salience and learning rate in a probabilistic reinforcement learning task.

**Task description:** Participants view computer-generated faces paired with two descriptors (e.g., Popular vs. Unpopular) and learn which descriptor is probabilistically associated with each face (P = .80) across three conditions: baseline (Hungry/Thirsty), mate-seeking (Dating/Looking), and status (Popular/Unpopular), receiving point-based feedback on each trial across 384 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic binary feedback (correct/incorrect + points) on face-word association choices. |
| Target (learns about) | Other (social); face-descriptor associations framed as social attributes (dating status, popularity) of computer-generated individuals. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ε (learning rate), ρ (reward modifier), ξ (irreducible noise), b (right-arrow bias), each per condition (baseline, mate-seeking, status) |
| θ, social parameter | Condition-specific learning rate differences |
| Y, fit to | choice behavior (binary left/right button press) |

## Computational level

**Players:** Single agent (participant), no interactive partner; stimuli are computer-generated faces.

**Agent constellation:** Individual (Participant learns probabilistic face-descriptor associations from point feedback; faces are static socially-themed stimuli, not live or responsive agents, so no interactive partner is present in the task.)

**Topic (LLM generated):** Mentalizing and social inference; Motivation and social value orientation; Trait and impression learning [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the two descriptors in the current condition pair is the correct one for the face shown (P = .80).
- Inference: Inferring the social attribute of each face (dating availability, popularity) from probabilistic feedback.
- Action / policy: Selecting the left or right response key mapped to the descriptor believed to be correct, with a fitted right-arrow bias parameter b.

**Partner type:** none (No social counterpart. Stimuli are six computer-generated faces; feedback is point-based and delivered by the computer.)

**Setting:** lab

**Stimuli:** Computer-generated human faces (3 male, 3 female), text descriptors (Hungry/Thirsty, Dating/Looking, Popular/Unpopular), binary point feedback (0 or 1/5 points).

### Main results and effect sizes

- Social-motive conditions (Dating/Looking, Popular/Unpopular) enhanced learning relative to baseline (Hungry/Thirsty):
- Dating/Looking vs. Hungry/Thirsty: t(185) = 2.69, D = 0.029, CI_95 = [0.008, 0.051]
- Popular/Unpopular vs. Hungry/Thirsty: t(185) = 4.54, D = 0.047, CI_95 = [0.027, 0.068]
- Learning rate (epsilon) was credibly higher in both social conditions vs. baseline (99.5% credible intervals above 0)
- No credible age x social-condition interaction on learning enhancement (beta ~ 0 for all contrasts with age)
- Older participants showed better overall task performance (beta = 0.17 in adolescent sample)
- Noise parameter (xi) negatively associated with PDS across full sample (beta = -0.14, t = -2.55)
- Reward modifier (rho) correlated with participant confidence (r = .37, 99.5% CI = [.22, .50])
- Individual differences in social-motive learning enhancement did not correlate with self-report traits or health-related behaviors

**Effect sizes:**

- D = 0.029 (Dating/Looking vs. baseline); D = 0.047 (Popular/Unpopular vs. baseline); beta = 0.17 (age-optimal choices, adolescents); r = .37 (rho-confidence); r = -0.34 (xi-confidence)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (probabilistic binary feedback: correct/incorrect + points) [non-social] |
| Target type | other (computer-generated faces) [social] |
| Target content | state (social descriptors: dating status, popularity) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 4 condition-specific parameters: learning rate (epsilon), reward modifier/inverse temperature (rho), irreducible noise (xi), right-arrow bias (b); hierarchical Bayesian estimation (3-level: population, sample, individual).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- epsilon (learning rate), per condition k and individual j; transformed to [0,1] via approximate normal CDF. Population priors: mu ~ N(0,5), sigma ~ exponential(1). No mean fitted values reported on constrained scale.
- rho (reward modifier / inverse temperature), per condition k and individual j; transformed to [0, inf) via exp. Scales magnitude of reward.
- xi (irreducible noise), per condition k and individual j; transformed to [0,1]. When xi = 1, P = 0.5 (random responding).
- b (right-arrow bias), per condition k and individual j; no transformation needed. Encodes bias toward pressing right.
- [S] The condition-specific variation in epsilon across social vs. baseline conditions is the key "social" parameter; social-condition learning rates were credibly higher than baseline.

**Update rule (LLM generated):**

```text
Q_t(a_t, s_t) = Q_{t−1}(a_t, s_t) + ε_jk (ρ_jk r_t − Q_{t−1}(a_t, s_t)), with rewards r_t ∈ {0, 1, 5}; action weight W_t(a, s) = Q_t(a, s) + b_jk if a = press →, Q_t(a, s) otherwise; P(a→_t | s_t) = logit^{−1}(W(a→_t | s_t) − W(a←_t | s_t)) · (1 − ξ_jk) + ξ_jk/2 (Chapter III, 'Reinforcement learning model for the SPLT')
```

**Social term (LLM generated):**

```text
Each parameter (ε, ρ, b, ξ) varies by condition k ∈ 1:K and individual j, with k = 1 Hungry/Thirsty, 2 Popular/Unpopular, 3 Dating/Looking; the social-motive effect is the contrast of the condition-specific learning rates ε_jk (Chapter III, 'Hierarchical Parameters'); no social variable enters the update equation itself
```

**Social parameter(s):** Condition-specific learning rate differences (epsilon_social - epsilon_baseline): the difference in learning rates between social-motive conditions (Dating/Looking, Popular/Unpopular) and the minimally social baseline (Hungry/Thirsty), reflecting social-motive salience effects on learning.

**Social parameter, fitted value:** Condition-specific learning rate differences

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 3-level maximal (epsilon, rho, xi, b) | Rescorla-Wagner | 4 per condition x 3 conditions = 12 per individual + hierarchical | LOOIC = 134588.73 |
| 2-level maximal (epsilon, rho, xi, b) | Rescorla-Wagner | 4 per condition x 3 conditions = 12 per individual + hierarchical | LOOIC = 134590.78 |
| 3-level without b (epsilon, rho, xi) | Rescorla-Wagner | 3 per condition x 3 | LOOIC = 135881.48 |
| 2-level without b (epsilon, rho, xi) | Rescorla-Wagner | 3 per condition x 3 | LOOIC = 135891.82 |
| 3-level without b, rho (epsilon, xi) | Rescorla-Wagner | 2 per condition x 3 | LOOIC = 136889.85 |
| 2-level without b, rho (epsilon, xi) | Rescorla-Wagner | 2 per condition x 3 | LOOIC = 136914.50 |

**Comparison metric:** Leave-one-individual-out cross-validation information criterion (LOOIC), estimated via the R package loo.

**Fitting method:** individual-level-fit (hierarchical Bayesian; RStan, 6 chains, 1200 warm-up + 334 sampling iterations per chain)

**Fitted data:** choice behavior (binary left/right button press)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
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

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (social-motive-relevant vs baseline face-word association framing (within-subject); developmental (age/puberty) comparisons are observational)

**Field of study:** Philosophy

**Method:** behavioral (in-lab and online)

**Population:** adolescents (5–25)

**Sample size:** N = 334 (118 male; 4 subsamples: FCA n=39, CA n=65, CSYA n=85, CSYA-O n=145); ages 12.5-25 years. After exclusion of 1 participant >25 years and 6 for inattentive responding. Effective task-completing N varies slightly by analysis due to missing data (~21 missing task data total).

**Publication type:** thesis

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (RW-model learning rates were compared across the motive-frame manipulation: learning and learning rates were higher in the social-motive conditions than baseline, while the social-motive enhancement was roughly constant across age/puberty.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Learning task may be obviously irrelevant to actual social goals participants have
- binary choice outcomes are less reliable indicators of latent constructs than continuously measured behavior
- minimal stimulus set examines only a small slice of possible motive-relevant descriptors
- social descriptors convey relational/network information confounded with motive relevance
- trait-state dimension confounded across conditions
- only RW-family models tested
- cross-sectional data precludes developmental inference
- samples not exchangeable across age
- task measures did not correlate with self-report traits, possibly due to low construct validity of one or both measurement approaches
- limited generalizability from single manipulation per motive domain.

**Future directions (from the paper):**

- estimate within-person differences in how stimulus characteristics affect learning
- expand content
- manipulate the stability of the learning environment in different domains
- allow exploration and exploitation during learning to increase diversity of stimuli
- examine different models
- entire classes (instance-based, model-based) not tested
- refine the conceptual space to produce more valid taxonomy of motivational constructs
- account for variance across status- and mate-seeking manipulations for generalization

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM): Borderline social learning -- task uses social stimulus framing but learning is from non-social probabilistic feedback
- social_param (MEDIUM): No single dedicated social parameter; the "social" component is the condition-level variation in standard RL parameters
- model_params (MEDIUM): Population-level fitted values not reported on constrained scales; only contrasts and unconstrained posterior means shown
- wc_guidelines Rule 10 (MEDIUM): Dissertation is CC-licensed but explicit data/code repository link not confirmed

---

Study ID `ae1d06b9cc1a41631_s1` · [Open this study on the review website](../index.html#paper/flournoy2018a)
