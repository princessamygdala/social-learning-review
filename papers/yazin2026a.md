# Yazin et al. (2026)

**Specialized Computations for Generalized World Modelling in Medial Prefrontal Cortex**

Yazin, F., Majumdar, G., Lucas, C. G., Bramley, N. R., & Hoffman, P. (2026). Specialized computations for generalized world modelling in medial prefrontal cortex. bioRxiv. https://doi.org/10.64898/2026.04.15.718798

2026 · preprint · [DOI: 10.64898/2026.04.15.718798](https://doi.org/10.64898/2026.04.15.718798)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether functional specialization in medial prefrontal cortex during the learning of internal world models is representational (encoding domain-specific features, including social ones) or computational (implementing domain-general computations shared across social, spatial and sequential domains).

**Study focus (LLM generated):** Social inference learning: incidental learning of the statistical mapping between one virtual character's behavior (bandit queen's movement speed) and another character's action/intent (mayor gives silk gifts = romantic vs weapons = professional), as the social domain of a three-domain world-model learning task

**Task description:** During fMRI, participants watched 72 short videos of a bandit queen from one of two clans meeting a town mayor who offered silks or weapons, overtly categorizing the queen's clan by clothing color with correct/incorrect feedback while incidentally learning, without feedback, how her movement speed predicted the mayor's gift. In a 72-trial test phase, the mayor no longer gave gifts and participants inferred from two sequential exemplars with novel speeds whether his intent was romantic or professional (no feedback, no reward).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (scripted virtual characters); observed co-occurrence of the queen's movement speed and the mayor's gift type in videos, no feedback on this mapping |
| Target (learns about) | other; the mayor's intent (romantic vs professional) as predicted by the queen's speed, i.e. the two y-conditional Gaussian distributions over speed |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ε (ABC tolerance) |
| Y, fit to | choice behavior (test-phase binary y1/y2 judgments across seven conditions); response times analyzed separately with a linear mixed-effects model on model-derived surprise |

## Computational level

**Players:** Single agent (participant), observing a dyad of scripted virtual characters (bandit queen and mayor; Age of Empires II avatars); no interaction

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Groups, identity and social structure; Intention and goal inference; Structure learning and generalization [medium confidence]

**Agent goal:**

- Prediction: Predicting the mayor's gift (silks or weapons) from the queen's movement speed during learning, with the surprise of each new speed under the current posterior predictive (dmPFC correlate)
- Inference: Inferring the parameters of the two speed distributions (posterior over mu and sigma squared for each latent state) during learning, and at test inferring the mayor's hidden intent (romantic versus professional) from two novel speeds
- Rule acquisition: Acquiring the generative rule that slower speeds go with the romantic gift and faster speeds with the professional gift (the y-z mapping shared across domains), incidentally and without feedback

**Partner type:** artificial (Scripted Age of Empires II characters (bandit queens from two clans and a town mayor) in prerecorded videos; participants only watched them)

**Setting:** lab

**Stimuli:** videos of Age of Empires II game characters (bandit queen in blue/red clothing, mayor offering silk or weapons; movement speed as the continuous feature), correct/incorrect feedback images on the overt categorization

### Main results and effect sizes

- Overt clan categorization near ceiling in the social domain (M = 95.53%, SD = 7.64)
- Test-phase EE accuracy M = 99.2% (SE = 0.4); order effect A1A2 vs A2A1 not significant (d = 0.14); ambiguous exemplar favoring the wrong Gaussian reduced accuracy (E2A1 vs E2A2, d = 0.68); order effect A2E2 vs E2A2 (d = 0.42)
- Monte Carlo sampler had the best leave-one-condition-out log-likelihood of five models in every domain including the social one and uniquely reproduced within-subject biases and sequential effects
- Fitted tolerance in the social domain (M = 3.8) was lower than in the sequential domain (M = 4.8; d = 0.75)
- Model-derived surprise slowed response times across domains during learning (beta = 0.002) and at test (beta = 0.03)
- Learning-phase searchlight RSA: no medial PFC representation of stimulus features (x, y, z); y-feature RDM engaged V1 and fusiform face area in the social domain; model-derived |delta mu| RDM -> vmPFC, direction-change RDM -> amPFC, surprise RDM -> dmPFC, each present in the social domain as in the other two
- Test-phase parametric modulators (averaged over domains): state evidence -> vmPFC, direction change -> amPFC, surprise -> dmPFC
- Regressor collinearity within participants was small (social domain: r = 0.018 for delta mu vs theta, r = 0.10 for delta mu vs surprise, r = 0.008 for theta vs surprise)

**Effect sizes:**

- Cohen's d: A1A2 vs A2A1 social d = 0.14; E2A1 vs E2A2 social d = 0.68; A2E2 vs E2A2 social d = 0.42; tolerance social vs sequential d = 0.75; mixed-effects beta of surprise on RT: 0.002 (learning), 0.03 (test); within-participant regressor correlations (social): 0.018, 0.10, 0.008. No neural effect sizes reported; RSA and GLM results given as thresholded maps only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two scripted virtual characters, a bandit queen and a town mayor, observed in videos; no interaction with the participant) [social] |
| Source content | action/policy (queen's movement speed, z) co-occurring with the mayor's action (gift type, y); the clan color (x) is a non-social categorization feature with correct/incorrect feedback [social] |
| Target type | other (the mayor) [social] |
| Target content | state (mental state: the mayor's romantic vs professional intent, operationalized as the y feature) as a function of the queen's speed; formally the parameters (mean, variance) of the two y-conditional Gaussians generating z [social] |

## Algorithmic level

**Winning model:** Monte Carlo sampler: per-trial MCMC (Metropolis-Hastings, 1000-sample chains, proposal width 4) over the mean and variance of a y-conditional Gaussian using running sufficient statistics (count, sum z, sum z^2); at test, Approximate Bayesian Computation (likelihood-free): fraction of posterior samples whose simulated z lies within tolerance epsilon of the observed z approximates the likelihood; posterior after exemplar 1 (prior 0.5 x acceptance rate, normalized) becomes the prior for exemplar 2, using only surviving samples. 1 free parameter (epsilon; fitted M = 4 spatial, 3.8 social, 4.8 sequential).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Sampling-based approximate Bayesian inference (online Markov chain Monte Carlo, Metropolis-Hastings, over the parameters of Gaussian generative distributions) with an Approximate Bayesian Computation (likelihood-free) choice rule

**Class:** latent-structure (unsupervised category) learning and probabilistic state inference

**MB / MF / Bayesian:** Bayesian (sampling-based approximate inference over a generative model)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Monte Carlo sampler: tolerance epsilon (only free parameter; ABC acceptance threshold on the Euclidean distance between simulated and observed z values; fitted by grid search 2 to 6 in 0.1 steps; group means: spatial M = 4, social M = 3.8, sequential M = 4.8). Fixed quantities: Gaussian proposal width 4 for both mu and sigma^2; MCMC chain of 1000 samples per learning trial; Metropolis-Hastings acceptance; inverse-gamma prior on sigma^2 with a = 5, b = 10; weak prior on mu; prior state probability p(s1) = p(s2) = 0.5 at test. No parameter is social [S]: the same model with the same single parameter is fitted in the social and the two non-social domains.

**Update rule (LLM generated):**

```text
Learning phase (Methods, '# Monte Carlo Sampler', Learning Phase, pp. 39-40 of the bioRxiv PDF; read from the rendered pages because the .txt mangles the math fonts): "log L(μ, σ²) = −(n/2) ln(2πσ²) − (1/(2σ²)) Σ_{i=1}^{n} (z_i − μ)²"; "Σ_{i=1}^{n} (z_i − μ)² = Σ_{i=1}^{n} z_i² − 2μ Σ_{i=1}^{n} z_i + nμ²"; "Suf_i ≡ Σ_{i=1}^{n} z_i", "Suf_i^{(2)} ≡ Σ_{i=1}^{n} z_i²"; "log L(μ, σ²) = −(n/2) ln(2πσ²) − (Suf_i^{(2)} − 2μ Suf_i + nμ²)/(2σ²)", "[w]hich can be updated as the data comes in"; "p(μ, σ² | z) = p(z|μ, σ²) p(μ, σ²) / p(z)", "log p(μ, σ² | z) ∝ log p(z|μ, σ²) + log p(μ, σ²)"; target log posterior "log p(μ, σ² | Z_{1:i}) ∝ − (Suf_i^{(2)} − 2μ Suf_i + nμ²)/(2σ²) + log N(μ | μ_0, σ_0²) + log InvGamma(σ² | α_0, β_0)"; proposals "μ' ~ N(μ_{t−1}, σ²_prop)" and "σ²' ~ N(σ²_{t−1}, α²_prop)" [the width symbol is printed inconsistently as σ²_prop and α²_prop; "We fixed the proposal distribution width for both parameters to 4", chain length 1000 per trial]; acceptance "α = min{1, L(μ', σ²') / L(μ_prev, σ²_prev)}"; "σ² ~ InvGamma(α_0, β_0)" with α_0 = 5, β_0 = 10. Test phase (pp. 41-42): "p(z_1^{test} | θ^{s1}) ≅ (1/N) Σ_{i=1}^{N} K(d(z_i^{θ s1}, z_1^{test}) < ϵ)"; "p(θ_{z1}^{s1} | z_1^{test}, θ) = p(θ) p(z_1^{test} | θ_{z1}^{s1}) / Σ_{s ∈ S} p(θ) p(z_1^{test} | θ_{z1}^{s1})"; "p(z_2^{test} | z_1^{test}, θ_{z1}^{s1}) = (1/N) Σ_{i=1}^{N} K(d(z_i^{θ s1}, z_1^{test}) < ϵ)"; final posterior "p(θ_{z2}^{1} | z_2^{test}, z_1^{test}, θ) = p(θ_{z1}^{s1} | z_1^{test}, θ) p(z_2^{test} | z_1^{test}, θ_{z1}^{s1}) / Σ_{s ∈ {s1, s2}} p(θ_{z1}^{s} | z_1^{test}, θ) p(z_2^{test} | z_1^{test}, θ_{z1}^{s})".
```

**Social parameter(s):** None. The winning model has one free parameter (tolerance epsilon) that is not social; the same model is fitted identically in the social and non-social domains.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random responder | fixed 0.5 choice probability (null model) | 0 | leave-one-condition-out cross-validated out-of-sample log-likelihood |
| Boundary learner (decision-bound heuristic) | logistic decision boundary on z with softmax temperature | 2 (boundary c, temperature tau) - inferred from the Methods description, not stated as a count | leave-one-condition-out cross-validated out-of-sample log-likelihood |
| Prototype learner | distance to category means (prototypes) with attentional weight and softmax temperature | 2 (weight w, temperature tau) - inferred from the Methods description, not stated as a count | leave-one-condition-out cross-validated out-of-sample log-likelihood |
| Normative Bayesian learner | exact conjugate Bayesian updating (Normal-Gamma prior on Gaussian mean and precision; Student-t posterior predictive) with softmax temperature | 1 free (temperature tau); hyperpriors fixed - inferred from the Methods description | leave-one-condition-out cross-validated out-of-sample log-likelihood |
| Monte Carlo sampler (winning) | online MCMC (Metropolis-Hastings) approximate Bayesian inference over Gaussian mean and variance from sufficient statistics; likelihood-free (ABC) test-phase inference with sample reuse across the two test exemplars | 1 free (tolerance epsilon; grid 2 to 6 in steps of 0.1); proposal width fixed at 4, chain length 1000 per trial, inverse-gamma prior on sigma^2 (a = 5, b = 10) fixed | leave-one-condition-out cross-validated out-of-sample log-likelihood |

**Comparison metric:** Leave-one-condition-out cross-validation: total out-of-sample log-likelihood (negative log-likelihood, Fig 5b); model recovery via confusion matrices (Fig 5d)

**Fitting method:** individual-level-fit (per participant, per domain; maximum likelihood via L-BFGS-B in R for the boundary, prototype and Bayesian models; grid search over tolerance for the Monte Carlo sampler; leave-one-condition-out cross-validation)

**Fitted data:** choice behavior (test-phase binary y1/y2 judgments across seven conditions); response times analyzed separately with a linear mixed-effects model on model-derived surprise

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** RSA (whole-brain searchlight with stimulus-based and model-derived RDMs, learning phase) and model-based fMRI (parametric regressors from the fitted Monte Carlo sampler, test phase)

**Analysis type:** whole-brain

**Contrasts:**

- Learning phase, whole-brain searchlight RSA per domain (TFCE p < 0.01): stimulus-feature RDMs (x category, binary y, continuous z) -> premotor/motor/cerebellum (x), V1 and domain-specific visual areas (y, z)
- no medial PFC effects
- Learning phase RSA, model-derived RDMs from each participant's fitted Monte Carlo sampler: |delta mu| (posterior state change) -> vmPFC in all three domains
- theta (local 0/180 degree update direction plus 90 degree between-state shift) -> amPFC in all three domains
- predictive surprise (negative log posterior predictive of z) -> dmPFC in all three domains
- Test phase model-based GLM, parametric modulators averaged across domains (FDR q < 0.05, k = 25): joint likelihood ratio (state evidence) -> vmPFC
- within-trial direction change -> amPFC
- surprise of exemplar 2 given exemplar 1 -> dmPFC
- No neural effect sizes reported

**Key regions:** Ventromedial PFC pattern similarity tracked trial-wise change in the posterior mean (latent state update); anteromedial PFC tracked direction shifts within and between latent states (task coordinate frame); dorsomedial PFC tracked predictive surprise (policy monitoring); all three effects were present in the spatial, social and sequential domains and recurred as parametric modulators at test. Stimulus-feature RDMs engaged visual and motor cortex only (plus fusiform face area in the social domain). Anterior temporal lobe effects varied by domain (supplementary).

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T multi-echo EPI; learning and test phases in the scanner)

**Population:** healthy young adults (university sample, screened on a brief online categorization task) (19-37 (mean 22.84, SD 3.9))

**Sample size:** N = 31 scanned (mean age 22.84, SD 3.9, range 19-37; 81% female); 2 participants excluded from social-domain behavioral analyses for <50% test accuracy (N = 29 for model fitting, inferred); fMRI N not separately stated

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- While this is not the only model that may be compatible with our data, it does provide an account of vmPFC that is consistent with other findings
- We make no assumption that this is the way the brain necessarily implements probabilistic inference, but only that it is a form of approximation that is well-suited to the task goal
- Although the randomised trial structure renders explicit prediction non-instrumental, this surprise signal provides a behaviourally consequential index
- no dedicated limitations section in the preprint

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- learning_mode_description target (MEDIUM: the paper alternates between the queen's mental states and the mayor's intent; coded as the mayor's intent following the test-phase instruction); eligibility_flag (MEDIUM: social criterion judged borderline, not failed); n_params for the boundary, prototype and Bayesian models (MEDIUM: counted from the Methods equations, the paper does not state counts); coordinates_peak (HIGH that none are reported in the main text; supplement not available); sample_size for model fitting (MEDIUM: 2 participants excluded per domain for spatial and social, 5 for sequential, on <50% test accuracy; it is not stated whether the exclusions also applied to the fMRI analyses); effect_size (HIGH for reported d and beta values; no neural effect sizes exist); wc_rule3 (MEDIUM: Partial, see other_notes); limitations_reported (MEDIUM: no limitations section; sentences quoted from the Discussion and Results)

---

Study ID `f453aa066d518c276_s1` · [Open this study on the review website](../index.html#paper/yazin2026a)
