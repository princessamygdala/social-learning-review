# García-Arch et al. (2026)

**Anchored and Propagated Updating Within Pseudoscientific Belief Systems**

García-Arch, J., Ballestero-Arnau, M., Barbería, I., & Rodríguez-Ferreiro, J. (2026). Anchored and propagated updating within pseudoscientific belief systems. Annals of the New York Academy of Sciences, 1557, e70229. https://doi.org/10.1111/nyas.70229

2026 · peer-reviewed journal · [DOI: 10.1111/nyas.70229](https://doi.org/10.1111/nyas.70229)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How normative population-level social feedback shapes the revision of pseudoscientific beliefs, and which computational mechanism (prediction-error propagation across correlated beliefs, anchored by initial conviction) best accounts for that iterative belief updating.

**Study focus (LLM generated):** norm learning / social influence on belief updating: revision of pseudoscientific beliefs in response to population-level normative consensus feedback, with prediction errors propagating across correlated beliefs and anchored to initial convictions

**Task description:** Participants rated their agreement (1-7) with 20 pseudoscientific statements in Block 1, completed an arithmetic distractor, then rated the same statements again in Block 2, where immediately after each rating they saw the mean agreement score (to two decimals) of a US nationally representative sample for that statement. No monetary or performance outcome; participants were not instructed to learn, and the learning signal is the discrepancy between their rating and the group consensus.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; average agreement ratings of a US nationally representative reference sample (normative consensus feedback) |
| Target (learns about) | self; own beliefs/agreement about pseudoscientific claims (formally, expected group consensus for each statement) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), γ (anchoring weight on initial belief), E (initial feedback expectation) |
| Y, fit to | self-report ratings (trial-by-trial 1-7 agreement ratings in Block 2) |

## Computational level

**Players:** Single agent (participant), one aggregate social source (US nationally representative reference sample, n = 510, presented as group-average feedback); no interaction

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Norm learning; Conformity and majority influence; Source credibility and expertise

**Agent goal:**

- Prediction: Predicting how strongly the reference group agrees with each upcoming pseudoscientific statement (expected consensus score, updated from prediction errors propagated via the inter-item similarity matrix)
- Evaluation: Revising one's own agreement rating for each pseudoscientific statement toward the normative consensus while anchoring on initial beliefs (gamma)

**Partner type:** human (Aggregate consensus feedback: the mean agreement rating of a real, previously collected US nationally representative sample (n = 510); no individual counterpart and no interaction)

**Setting:** online

**Stimuli:** 20 text pseudoscientific statements from the validated Pseudoscience Endorsement Scale; numeric consensus feedback (1-7 scale, two decimals); 7-point Likert rating scale

### Main results and effect sizes

- Prediction errors decreased across trials (GAM smooth term for trial number: chi-square(1) = 10.47), consistent with iterative belief updating
- Hierarchical Bayesian model comparison favored Model 4 (anchored fine-granularity model): model frequency 0.841 vs 0.142 (Model 1 no learning), 0.004 (Model 2), 0.013 (Model 3), 0 (Model 5); PXP = 1 for Model 4, 0 for all others
- Fitted Model 4 parameters: learning rate alpha M = 0.297 (SD 0.222); anchoring gamma M = 0.727 (SD 0.232); initial expectation E M = 4.009 (SD 1.652)
- Posterior predictive check: empirical mean trajectory fell within the 95% CI of model-simulated trajectories (Figure S4)
- Exploratory robust beta regressions: initial beliefs positively predicted learning rate (beta = 0.137, SE = 0.066); starting expectations negatively predicted learning rate (beta = -0.171, SE = 0.066); gamma not associated with initial beliefs (beta = 0.059, SE = 0.070) or expectations (beta = 0.047, SE = 0.056); initial beliefs positively predicted starting expectations (beta = 0.943, SE = 0.079)
- Belief x starting-expectation interaction on learning rate was negative (beta = -0.375, SE = 0.059): higher initial beliefs predicted larger learning rates when expectations were below consensus (consensus-congruent feedback) and smaller learning rates when expectations were above consensus (consensus-incongruent)
- Parameter recovery for Model 4: alpha r = 0.826, gamma r = 0.963, E r = 0.901; model recovery with 200 simulated datasets per model yielded an identity confusion matrix under PXP

**Effect sizes:**

- Model frequency 0.841 and PXP = 1 for winning model; robust beta regression coefficients beta = 0.137 (SE 0.066), -0.171 (SE 0.066), 0.943 (SE 0.079), 0.059 (SE 0.070), 0.047 (SE 0.056), interaction beta = -0.375 (SE 0.059), main effects in interaction model beta = 0.120 (SE 0.063) and -0.182 (SE 0.062); parameter recovery r = 0.826 / 0.963 / 0.901; GAM reports only a chi-square test statistic (no effect size). No d, eta-squared or R-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (reference sample of 510 US adults, presented as aggregate consensus); Source content (social): state (mental state: others' average agreement ratings). Learning about: Target type (non-social, self): self (own beliefs/agreement ratings about pseudoscientific claims); Target content (non-social): state (world state: truth/endorsement of pseudoscientific claims). Note: the model formally treats the participant's rating P as a prediction of the group feedback (PE = F - P), so the target can equally be read as Target type (social): group; Target content (social): state (group consensus). Both readings are defensible; the authors frame it as pseudoscientific belief revision. [social] |
| Source content | state (mental state: others' average agreement ratings). Learning about: Target type (non-social, self): self (own beliefs/agreement ratings about pseudoscientific claims); Target content (non-social): state (world state: truth/endorsement of pseudoscientific claims). Note: the model formally treats the participant's rating P as a prediction of the group feedback (PE = F - P), so the target can equally be read as Target type (social): group; Target content (social): state (group consensus). Both readings are defensible; the authors frame it as pseudoscientific belief revision. [social] |
| Target type | self (own beliefs/agreement ratings about pseudoscientific claims); Target content (non-social): state (world state: truth/endorsement of pseudoscientific claims). Note: the model formally treats the participant's rating P as a prediction of the group feedback (PE = F - P), so the target can equally be read as Target type (social): group; Target content (social): state (group consensus). Both readings are defensible; the authors frame it as pseudoscientific belief revision. [non-social, self] |
| Target content | state (world state: truth/endorsement of pseudoscientific claims). Note: the model formally treats the participant's rating P as a prediction of the group feedback (PE = F - P), so the target can equally be read as Target type (social): group; Target content (social): state (group consensus). Both readings are defensible; the authors frame it as pseudoscientific belief revision. [non-social] |

## Algorithmic level

**Winning model:** Model 4, Anchored Fine Granularity: Pm(t+1) = E(t) + sum_{i=2}^{t-1} alpha * PE(i) * SIM(i, t+1); P(t) = IB(t) * gamma + (1 - gamma) * Pm(t); PE(t) = F(t) - P(t). Free parameters: alpha (M = 0.297), gamma (M = 0.727), E (initial expectation, M = 4.009)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule with similarity-matrix generalization (hybrid reinforcement learning, anchored to initial beliefs)

**Class:** prediction error learning with structured generalization across correlated beliefs (belief updating)

**MB / MF / Bayesian:** MF (delta-rule update; generalization uses a fixed empirical similarity matrix, not a learned transition model)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] (learning rate scaling propagation of consensus prediction errors; M = 0.297, SD = 0.222); gamma [S] (anchoring weight on initial beliefs vs socially updated prediction, bounded 0-1; M = 0.727, SD = 0.232); E (free initial feedback expectation for the first statement, subsequent expectations derived by linear regression on the similarity matrix; M = 4.009, SD = 1.652). SIM (interitem similarity matrix) is fixed from an independent sample of 510, not fitted. Parameter counts per model read from the parameter-recovery figure (Figure S2): M1 2, M2 2, M3 3, M4 3, M5 4.

**Update rule (LLM generated):**

```text
P_m(t + 1) = E(t) + Σ_{i=2}^{t−1} α · PE(i) · SIM(i, t + 1); P(t) = IB(t) · γ + (1 − γ) · P_m(t) (main text §2.4.4 'Model 4: Anchored Fine Granularity', p. 4). PE is defined in §2.4: 'The PE for all models is the feedback (F) on a certain trial (t) minus the prediction (P) on that trial.'
```

**Social term (LLM generated):**

```text
The social variable enters through the feedback term of the PE: F(t) is the group consensus rating for that pseudoscientific statement, computed from a separate sample of n = 510 ('The similarity matrix included in our models (SIM), together with the feedback ratings, were computed from a large separate sample (n = 510) from the same population', §2.4), so the update is α · PE(i) · SIM(i, t + 1); the anchoring equation P(t) = IB(t) · γ + (1 − γ) · P_m(t) weights the participant's own initial beliefs against the consensus-driven prediction (fitted means α = 0.297, γ = 0.727, E = 4.009).
```

**Social parameter(s):** alpha: learning rate governing how much the discrepancy between own rating and group consensus (social PE) propagates to correlated statements; gamma: anchoring parameter indexing resistance to social feedback (weight on initial beliefs relative to feedback-driven update)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: No learning (linear regression P = beta0 + beta1 * IB) | linear regression (no learning) | 2 | HBI model frequency 0.142, PXP 0 |
| Model 2: Fine granularity (single learning rate, similarity-matrix propagation) | delta-rule RL with similarity generalization | 2 | HBI model frequency 0.004, PXP 0 |
| Model 3: Fine granularity, asymmetric learning (alpha+, alpha-) | delta-rule RL with similarity generalization | 3 | HBI model frequency 0.013, PXP 0 |
| Model 4: Anchored fine granularity (alpha, gamma, E) - WINNER | delta-rule RL with similarity generalization and anchoring | 3 | HBI model frequency 0.841, PXP 1 |
| Model 5: Anchored fine granularity, two learning rates (alpha+, alpha-, gamma, E) | delta-rule RL with similarity generalization and anchoring | 4 | HBI model frequency 0, PXP 0 |

**Comparison metric:** Hierarchical Bayesian inference (HBI, cbm toolbox): model frequency and protected exceedance probability (PXP)

**Fitting method:** individual-level-fit within hierarchical Bayesian inference (HBI; individual and group-level parameters estimated concurrently with model identity as a latent variable; wide Gaussian priors)

**Fitted data:** self-report ratings (trial-by-trial 1-7 agreement ratings in Block 2)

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

**Method:** behavioural (online, Prolific)

**Population:** general adult population (US nationally representative online sample) (not reported (M = 46.14, SD = 15.63))

**Sample size:** N = 300 (153 female; M age = 46.14, SD = 15.63); US nationally representative Prolific sample stratified by sex, age and ethnicity; no exclusions reported

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (AsPredicted, https://aspredicted.org/v94g-r6xs.pdf)

**Code / repository:** not reported

**Limitations (from the paper):**

- our task was conducted in a controlled experimental setting using concise pseudoscientific statements and normative feedback
- future work should examine whether the same computational principles extend to more naturalistic contexts, such as media exposure or interpersonal discussion
- although our sample was large and demographically stratified to reflect the US population, replication in other cultural settings will be important for assessing the generality of the proposed mechanism across societies
- the reference group instantiated by the feedback was a nationally representative sample of US adults, however for some individuals with strong pseudoscientific commitments, day-to-day normative input may come from narrower, identity-relevant communities that are more trusted than population-level information
- future studies should vary the source of the consensus feedback
- the present design focused exclusively on pseudoscientific claims, incorporating established scientific claims under analogous feedback conditions would help determine whether the dynamics are domain general
- the stimulus set cannot directly speak to whether certain (politicized) topics elicit greater receptivity or resistance to consensus feedback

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

- learning_mode_description / learning_about (MEDIUM: target could be coded as self's world-state beliefs or as group consensus state; authors frame it as belief revision but the model's PE is defined against group feedback); model_mb_mf (MEDIUM: authors call the models 'hybrid reinforcement learning models' but the hybrid refers to similarity-based generalization, not MB/MF; coded MF); all_models_tested n_params (MEDIUM: counts inferred from Figure S2 parameter-recovery panels, not stated numerically in the text); population_age_range (LOW: only M and SD reported, no range); wc_rule3 (MEDIUM: simulations were run for recovery and posterior predictive checks, no pre-fitting exploratory simulation reported); wc_rule6 (MEDIUM: model recovery result stated as an identity matrix in text, no figure or table shown); effect_size for beta regressions (MEDIUM: coefficients from robust beta regressions with logit link, not standardized effect sizes)

---

Study ID `9b4bd9526d846dd01_s1` · [Open this study on the review website](../index.html#paper/garciaarch2026a)
