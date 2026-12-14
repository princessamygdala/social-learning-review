# Kang et al. (2024)

**Causal involvement of dorsomedial prefrontal cortex in learning the predictability of observable actions**

Kang, P., Moisa, M., Lindström, B., Soutschek, A., Ruff, C. C., & Tobler, P. N. (2024). Causal involvement of dorsomedial prefrontal cortex in learning the predictability of observable actions. *Nature Communications*, *15*, 8305. https://doi.org/10.1038/s41467-024-52559-0

2024 · peer-reviewed journal · [DOI: 10.1038/s41467-024-52559-0](https://doi.org/10.1038/s41467-024-52559-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Disrupting dorsomedial prefrontal cortex impaired learning from a reliable demonstrator's actions while leaving learning from observed outcomes and from one's own experience intact, and it specifically weakened the model term that tracks how predictable the demonstrator is. This supports a causal role for the region in gauging how much another person's behavior is worth copying rather than in copying itself.

**Research question (LLM generated):** Whether dorsomedial prefrontal cortex is causally required for learning how predictable a demonstrator is when only their actions can be observed.

**Study focus (LLM generated):** Observational learning — learning from observed actions and outcomes of a demonstrator, and specifically learning about demonstrator predictability (a proxy for reliability) to modulate action-based observational learning.

**Task description:** Participants observed a demonstrator choosing between two fractal images in a two-armed bandit and then chose for themselves; in different conditions they saw only the demonstrator's actions (Action-Only) or both actions and outcomes (Action-Outcome), with either a superb (≥70% correct) or bad (50% correct/random) demonstrator, while their own outcomes were scrambled to force reliance on observational learning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed actions and outcomes of the demonstrator. Source: other. |
| Target (learns about) | Other (demonstrator predictability/reliability); world (stimulus-reward associations). Target: other / world. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (outcome learning rate), κ (action learning rate), ω (outcome/action weighting), β (softmax temperature), ρ (perseverance), upsilon (predictability learning rate), tau_choice (stimulation parameter) |
| θ, social parameter | - υ |
| Y, fit to | choice behavior (choice for self in decision phase; prediction of demonstrator actions fitted separately) |

## Computational level

**Players:** Single agent (participant), single target (demonstrator; pre-recorded from previous study)

**Agent constellation:** Dyadic-observation (Participant passively observes a single (pre-recorded, non-live) demonstrator's actions and/or outcomes on a two-armed bandit; the demonstrator does not respond to the participant.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Modulators and contexts of learning; Observational learning; Source credibility and expertise; Brain stimulation

**Agent goal:**

- Prediction: Predicting, on every observation trial, which of the two fractals the demonstrator will choose; prediction accuracy is a separate dependent measure fitted with its own model.
- Inference: Inferring how predictable (and thus how reliable) the current demonstrator is, an accumulated latent quantity that in the winning model scales the rate of learning from observed actions.
- Evaluation: Learning the values of the two fractal stimuli (which one carries the 70% reward probability) from observed actions and/or observed outcomes.

**Partner type:** artificial (Participants were told the demonstrators were participants of a previous study, and each demonstrator was represented by a neutral Caucasian face photograph, but the choice sequences were simulated to be either superb (>=70% correct) or bad (50% correct, random).)

**Setting:** lab

**Stimuli:** Fractal images (pairs), face photographs of demonstrators, monetary outcomes (points convertible to CHF)

### Main results and effect sizes

- Main Results:
- DMPFC/preSMA cTBS decreased performance (proportion choosing high-reward option) in Action-Only condition with superb demonstrator vs. vertex (b = 0.341, z = 2.536, BF₁₀ = 7.26)
- DMPFC/preSMA cTBS had no effect on Action-Outcome learning from bad demonstrator (b = 0.016, z = 0.078, BF₁₀ = 0.02)
- DMPFC/preSMA cTBS decreased prediction accuracy of superb demonstrator actions in Action-Only condition (b = 0.264, z = 2.368, BF₁₀ = 0.78)
- Best model: Predictability learning-Action model (Model 5) — DMPFC/preSMA cTBS disrupted learning about demonstrator predictability which modulates action-based learning
- Stimulation parameter τ_choice significantly > 1 (t(29) = 5.83, d = 0.68, 95% CI [0.47, 0.98])
- Correlation between TMS-induced change in predictability learning rate and performance difference (r = 0.340)
- Individual learning unaffected by DMPFC/preSMA cTBS (b = −0.015, z = −0.407, BF₁₀ = 0.03)
- No effect on imitation behavior

**Effect sizes:**

- Cohen's d = 0.68 for τ_choice stimulation parameter; Pearson's r = 0.340 (predictability learning rate difference ~ performance difference); BF₁₀ = 7.26 (Action-Only superb demonstrator choice); BF₁₀ = 5.08 (demonstrator quality main effect)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (observed choices of demonstrator) [social] |
| Target type | other (demonstrator) [social] |
| Target content | state (mental state; reliability/predictability) [social] |

## Algorithmic level

**Winning model:** Predictability learning-Action model (Model 5): RL framework with simulated demonstrator Q-learning (fixed α_demonstrator = 0.2, β_demonstrator = 9), outcome prediction error update (Eq. 3), action prediction error update modulated by accumulated predictability (AcP; Eq. 14), Shannon entropy-based predictability (Eq. 9-10), predictability learning rate υ, stimulation parameter τ_choice modulating predictability learning in DMPFC/preSMA condition (Eq. 12); softmax with perseverance ρ.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with meta-learning (predictability-modulated learning rate)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_demonstrator (fixed = 0.2): demonstrator's simulated learning rate
- β_demonstrator (fixed = 9): demonstrator's simulated choice temperature
- α: observer's outcome-based learning rate (range 0–1)
- κ: observer's action-based learning rate (range 0–1) [S]
- ω: weighting parameter arbitrating outcome vs. action predictions in Action-Outcome condition (range 0–1) [S]
- β: observer's softmax temperature (range 0–30)
- ρ: perseverance parameter (range 0–3)
- υ: predictability learning rate (range 0–1) [S] — rate of learning about demonstrator predictability
- τ_choice: stimulation parameter (range 0–10) [S] — modulates predictability learning under DMPFC/preSMA cTBS

**Update rule (LLM generated):**

```text
Q(a)^outcome_i = Q(a)^outcome_i + α (R^demonstrator_i − Q(a)^outcome_i) [Eq. 3]; winning Model 5 replaces Eq. 4 with Q(a)^action_i = Q(a)^action_i + AcP_i (A^demonstrator_i − Q(a)^action_i) [Eq. 14]; V(a)_i = w Q(a)^outcome_i + (1 − w) Q(a)^action_i, w = 0 in Action-Only condition [Eq. 5]; p(a) = 1 / (1 + exp(β(V_{a_i} − V_{b_i}) + ρ (C_a − C_b))) [Eq. 6]; H(x) = −Σ_{i=1}^{n} P^demonstrator(x_i) log P^demonstrator(x_i) [Eq. 9]; predictability = 1 − H(x) [Eq. 10]; AcP(i) = AcP(i−1) + υ (predictability_i − AcP(i−1)) [Eq. 11, vertex]; AcP(i) = AcP(i−1) + (υ/τ_choice)(predictability_i − AcP(i−1)) [Eq. 12, DMPFC/preSMA]; demonstrator simulated by Q^demonstrator_a(i) = Q^demonstrator_a(i) + α_demonstrator * δ(i) [Eq. 1]. All in Methods, 'Computational modeling' (operators such as − and × are dropped in the extracted text and restored here from context).
```

**Social term (LLM generated):**

```text
Q(a)^action_i = Q(a)^action_i + AcP_i (A^demonstrator_i − Q(a)^action_i) [Eq. 14]: action prediction error from the demonstrator's observed choice A^demonstrator, scaled by the learned predictability AcP; AcP(i) = AcP(i−1) + (υ/τ_choice)(predictability_i − AcP(i−1)) [Eq. 12]
```

**Social parameter(s):** - υ (predictability learning rate) [S]: rate at which the observer learns about the predictability of the demonstrator's actions (proxy for demonstrator reliability) - τ_choice [S]: captures the effect of DMPFC/preSMA downregulation on predictability learning - κ (action learning rate) [S]: learning rate for action prediction errors from observed demonstrator choices - ω (weighting parameter) [S]: arbitrates between outcome- vs. action-based observational learning signals

**Social parameter, fitted value:** - υ (range 0–1)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Outcome learning | RL (RW) | α, κ, ω, β, ρ, τ | DIC |
| Model 2: Action learning | RL (RW) | α, κ, ω, β, ρ, τ | DIC |
| Model 3: Action-Outcome learning | RL (RW) | α, κ, ω, β, ρ, τ (x2) | DIC |
| Model 4: Predictability learning-Outcome | RL (RW) + predictability | α, κ, ω, β, ρ, υ, τ | DIC |
| Model 5: Predictability learning-Action (WINNING) | RL (RW) + predictability | α, κ, ω, β, ρ, υ, τ_choice | DIC |
| Model 6: Predictability learning-Both | RL (RW) + predictability | α, κ, ω, β, ρ, υ, τ | DIC |

**Comparison metric:** DIC (Deviance Information Criterion)

**Fitting method:** individual-level-fit (hierarchical Bayesian approach with group-level priors constraining individual parameters; MCMC via JAGS/R2jags; 3 chains, 40,000 samples per chain, 10,000 burn-in, thinning every 5th)

**Fitted data:** choice behavior (choice for self in decision phase; prediction of demonstrator actions fitted separately)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (TMS study; no neuroimaging data collected during task)

**Analysis type:** N/A (no neuroimaging in this study; TMS behavioral study)

**Contrasts:**

- DMPFC/preSMA cTBS vs. vertex cTBS (within-subject)
- Action-Only vs. Action-Outcome × superb vs. bad demonstrator

**Key regions:** mPFC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| DMPFC/preSMA (stimulation target) | 6 | 14 | 52 |

## Study methodology, limitations and future directions

**Study design:** experiment (cTBS downregulation of DMPFC/preSMA vs vertex control; crossed with demonstrator quality (superb/bad) and observed information (action-only/action-outcome))

**Intervention:** continuous theta-burst stimulation (cTBS) to DMPFC/preSMA vs vertex (within-subject, offline TMS)

**Field of study:** Neuroscience

**Method:** TMS (continuous theta burst stimulation, cTBS)

**Population:** healthy adults

**Sample size:** N = 30 (1 excluded from original 31; 18 females; M_age = 23.59 ± 2.45); within-subject design (each participant received both DMPFC/preSMA and vertex cTBS in separate sessions)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** target (The winning model included a stimulation parameter that captured the cTBS effect; DMPFC/preSMA cTBS (vs vertex) disrupted learning about demonstrator predictability, reducing the predictability learning rate that dynamically weights observed action prediction errors, and this parameter change correlated with the behavioral stimulation effect.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Offline TMS cannot disambiguate whether DMPFC/preSMA implements performance monitoring only or also performance adjustment
- the stimulated area has ambiguous anatomical labeling (DMPFC vs. preSMA vs. posterior mPFC vs. dorsal ACC/rostral cingulate zone)
- model recovery was weaker for prediction of demonstrator actions
- precise area in dorsal and ventral MPFC distinguishing self from other may depend on individual traits
- cannot determine whether DMPFC controls behavior directly or sends error information to other brain regions like LPFC

**Future directions (from the paper):**

- Future research may want to dissociate performance monitoring from performance adjustment by stimulating online, either before prediction or before choice, and/or by combining cTBS with neuroimaging measures.
- It is well possible that different portions of the DMPFC govern both functions (observational learning and self-other distinction), and the precise area distinguishing self from other may depend on individual traits, warranting further anatomical dissociation.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: MEDIUM — these are stimulation coordinates from a prior study (Suzuki et al. 2012), not activation peaks from this study
- model_params (fitted values): LOW — mean fitted parameter values referenced in Tables S3–S6 in supplement, which was not accessible; only fixed demonstrator parameters (α = 0.2, β = 9) and stimulation parameter statistics reported in main text
- wc_guidelines Rule 8: MEDIUM — model simulation shown but no formal posterior predictive check with quantitative fit metrics

## Task figure

![Task figure](../task_figures/a243d5dfd1ae939fc.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a243d5dfd1ae939fc_s1` · [Open this study on the review website](../index.html#paper/kang2024a)
