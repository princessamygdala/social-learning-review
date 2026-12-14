# Barnby et al. (2024)

**D2/D3 dopamine supports the precision of mental state inferences and self-relevance of joint social outcomes**

Barnby, J. M., Bell, V., Deeley, Q., Mehta, M. A., & Moutoussis, M. (2024). D2/D3 dopamine supports the precision of mental state inferences and self-relevance of joint social outcomes. *Nature Mental Health*, *2*, 562–573. https://doi.org/10.1038/s44220-024-00220-6

2024 · peer-reviewed journal · [DOI: 10.1038/s44220-024-00220-6](https://doi.org/10.1038/s44220-024-00220-6) · [code/repository](https://github.com/josephmbarnby/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, pharmacological, Healthy adults, Pharmacology, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Blocking dopamine receptors with an antagonist made attributions of harmful intent track the partner's most recent behavior more closely and less precisely, and decoupled judgments of harmful intent from judgments of self-interest, while dopamine precursor administration did little. Dopamine appears to govern how much weight incoming social evidence receives when inferring intentions, rather than setting the content of those inferences.

**Research question (LLM generated):** Whether dopamine shapes how people infer harmful intent and self-interest from a partner's repeated behavior.

**Study focus (LLM generated):** Mentalizing learning / mental state inference under dopaminergic manipulation — how D2/D3 antagonism (haloperidol) alters computational mechanisms governing attributions of harmful intent and self-interest during iterative social observation.

**Task description:** Participants played a within-subjects, multi-trial Dictator game ("The Sharing Game") against three types of partner (fair, partially fair, unfair) over 6 trials each, under placebo, haloperidol (3 mg), and L-DOPA (150 mg) in a double-blind crossover design. After each trial, participants rated (1-100) the degree to which the partner was motivated by self-interest and by harmful intent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (Dictator partner); partner's fair/unfair monetary split actions |
| Target (learns about) | Other (Dictator partner); partner's harmful intent and self-interest motivations (mental states) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | pHI_0, pSI_0 (prior means), u_Pri (shared prior uncertainty), w_0 (likelihood intercept), w_HI, w_SI (likelihood weights), u_pi (partner policy uncertainty), η (belief persistence across partners) |
| θ, social parameter | w_HI |
| Y, fit to | Self-report ratings (trial-by-trial attributions of harmful intent and self-interest, scale 1-100) |

## Computational level

**Players:** Single agent (participant), multi-target (3 Dictator partners: fair, partially fair, unfair)

**Agent constellation:** Dyadic-observation (Participant passively observes the outcome/action of one Dictator partner per block (6 trials each, 3 partner types in sequence) and rates attributions; the Dictator does not respond to the participant's behavior. (Participants also briefly play Dictator themselves, but those decisions were not used for the reported analyses.))

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Social exchange; Intention and goal inference; Pharmacological intervention; Fairness and inequity

**Agent goal:**

- Prediction: Predicting whether the current partner will take half or all of the money on the next trial, via the updated belief over that partner's policy.
- Inference: Inferring the degree to which the partner's allocations are motivated by a desire to reduce the participant's bonus (harmful intent) versus a desire to earn more (self-interest), rated 1-100 after every trial.

**Partner type:** human (Three cartoon-avatar Dictators presented as real partners; their allocation policies were experimenter-assigned (always half, 50:50, always all), and participants' own later Dictator choices were collected to ex-post match subsequent participants with real partners' decisions, so the counterpart is nominally human but behaviorally scripted.)

**Setting:** lab

**Stimuli:** Cartoon avatars with neutral expressions, monetary outcomes (fair split = £0.05 each vs. unfair = partner takes £0.10), numeric rating scales (1-100)

### Main results and effect sizes

- Haloperidol increased learning rate from recent encounters (η; mean diff. = 0.15, 95% HDI: 0.03, 0.26; d = 0.66, 95% HDI: 0.22, 1.10)
- Haloperidol increased impact of partner behavior on harmful intent attributions (w_HI; mean diff. = 0.10, 95% HDI: 0.06, 0.13; d = 1.20, 95% HDI: 0.64, 1.75)
- Haloperidol shifted policy intercept toward 0 (w_0; mean diff. = 0.58, 95% HDI: 0.01, 1.10; d = 0.43, 95% HDI: 0.02, 0.82) — note: within ROPE, treat with caution
- Haloperidol induced negative coupling between harmful intent and self-interest attributions (mean diff. = -0.26, 95% CI: -0.32, -0.20; d = 2.22, 95% HDI: 1.22, 3.24)
- w_HI reduced precision of harmful intent attributions (β = -6.13, 95% CI: -6.28, -5.97; effect size = -0.88, 95% CI: -0.92, -0.85)
- Two-factor model discriminated drug conditions with mean accuracy = 0.86 (AUC = 0.91, sensitivity = 0.80, specificity = 0.78)
- Factor 1 (flexibility) discriminated conditions (d = 0.94, 95% HDI: 0.35, 1.59); Factor 2 (learning) discriminated conditions (d = 1.23, 95% HDI: 0.64, 1.84)
- Haloperidol had no significant effect on pHI_0, pSI_0, u_Pri, w_SI, or u_π

**Effect sizes:**

- Haloperidol increased learning rate from recent encounters (η; mean diff. = 0.15, 95% HDI: 0.03, 0.26; d = 0.66, 95% HDI: 0.22, 1.10)
- Haloperidol increased impact of partner behavior on harmful intent attributions (w_HI; mean diff. = 0.10, 95% HDI: 0.06, 0.13; d = 1.20, 95% HDI: 0.64, 1.75)
- Haloperidol shifted policy intercept toward 0 (w_0; mean diff. = 0.58, 95% HDI: 0.01, 1.10; d = 0.43, 95% HDI: 0.02, 0.82) — note: within ROPE, treat with caution
- Haloperidol induced negative coupling between harmful intent and self-interest attributions (mean diff. = -0.26, 95% CI: -0.32, -0.20; d = 2.22, 95% HDI: 1.22, 3.24)
- w_HI reduced precision of harmful intent attributions (β = -6.13, 95% CI: -6.28, -5.97; effect size = -0.88, 95% CI: -0.92, -0.85)
- Two-factor model discriminated drug conditions with mean accuracy = 0.86 (AUC = 0.91, sensitivity = 0.80, specificity = 0.78)
- Factor 1 (flexibility) discriminated conditions (d = 0.94, 95% HDI: 0.35, 1.59); Factor 2 (learning) discriminated conditions (d = 1.23, 95% HDI: 0.64, 1.84)
- Haloperidol had no significant effect on pHI_0, pSI_0, u_Pri, w_SI, or u_π

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Dictator partner) [social] |
| Source content | action/policy (fair/unfair monetary split) [social] |
| Target type | other (Dictator partner) [social] |
| Target content | state (mental state; harmful intent and self-interest motivations) [social] |

## Algorithmic level

**Winning model:** Bayesian belief updating (Model 3): separate likelihood weights for HI and SI attributions (w_HI, w_SI), shared prior uncertainty (u_Pri), 8 free parameters: {pHI_0, pSI_0, u_Pri, w_0, w_HI, w_SI, u_π, η}

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (intentional attribution inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- pHI_0: Prior magnitude for harmful intent [S]
- pSI_0: Prior magnitude for self-interest [S]
- u_Pri: Shared uncertainty over both attribution priors [S]
- w_0: Intercept of likelihood matrix (calibrates magnitude of attributional change) [S]
- w_HI: Impact of partner behavior on harmful intent beliefs (belief flexibility for HI) [S]
- w_SI: Impact of partner behavior on self-interest beliefs (belief flexibility for SI) [S]
- u_π: Consistency with which partner believed to act in accordance with their character [S]
- η: Mixture of prior vs. posterior beliefs at partner change points (between-partner learning) [S]  Note: All parameters are social as they govern inferences about others' mental states. Mean fitted values not reported in a consolidated table (individual-level parameter estimates available via GitHub).

**Update rule (LLM generated):**

```text
p(HI, SI)_t = π_gen(rew; HI, SI) p(HI, SI)_{t−1} / Σ_{HI, SI} π_gen(rew; HI, SI) p(HI, SI)_{t−1} [Table 1, 'Update']; likelihood π_gen(rew = 0; HI, SI) = σ(w_0 + [w_HI × HI-δ] + [w_SI × SI-δ]), π_gen(rew = 0.5; HI, SI) = 1 − π_gen(rew = 0; HI, SI), δ = (NB + 1)/2, σ(x) = 1/(1 + e^{−x}) [Table 1, 'Likelihood']; consistency rule p(HI, SI)_t ∝ p(HI, SI)_t^{1/(u_π)} + ξ, ξ = 0.02/NB^2 [Table 1, 'Consistency rule', as printed]; priors p(HI)_{t=0} ≈ Bin(HI; pHI_0, u_Pri, NB), p(SI)_{t=0} ≈ Bin(SI; pSI_0, u_Pri, NB), p(HI, SI)_{t=0} = p(HI)_{t=0} p(SI)_{t=0}, NB = 9 [Table 1, 'Prior']
```

**Social term (LLM generated):**

```text
Likelihood of the partner's action given attributed mental states: π_gen(rew = 0; HI, SI) = σ(w_0 + [w_HI × HI-δ] + [w_SI × SI-δ]) [Table 1]; w_HI = 'Impact on beliefs that an outcome (rew) is motivated by harmful intent' (the parameter changed by haloperidol); η = mixture of prior and posterior beliefs used as a starting point for each new partner [Table 1]
```

**Social parameter(s):** w_HI (impact of partner behavior on harmful intent attributions — the key parameter modulated by haloperidol, d = 1.20); η (between-partner learning rate, d = 0.66)

**Social parameter, fitted value:** w_HI = 1.20

### Model comparison

- 1. Model 1 (M1): Separate uncertainties AND separate likelihood weights for each attribution dimension. n_params = 9. (Full model from Barnby et al., 2022)
- 2. Model 2 (M2): Separate uncertainties but single shared likelihood weight (w). n_params = 7.
- 3. Model 3 (M3): Single shared prior uncertainty (u_Pri) but separate likelihood weights (w_HI, w_SI). n_params = 8.

**Comparison metric:** Bayesian model selection via HBI (Hierarchical Bayesian Inference) — exceedance probability and model frequency at group and individual levels.

**Fitting method:** Individual-level fit via Hierarchical Bayesian Inference (HBI) algorithm (Piray et al., 2019), fitted independently per drug condition. Parameters estimated in native space with broad priors (μ_m = 0, σ_m = 6.5).

**Fitted data:** Self-report ratings (trial-by-trial attributions of harmful intent and self-interest, scale 1-100)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (partner policy (fair/partially-fair/unfair Dictator) in the Sharing Game; drug condition)

**Intervention:** haloperidol (D2/D3 antagonist, 3 mg) and L-DOPA (150 mg) vs placebo

**Field of study:** Pharmacology, Psychiatry / Computational psychiatry

**Method:** Behavioral (pharmacological: double-blind, placebo-controlled, within-subjects crossover with haloperidol, L-DOPA, placebo)

**Population:** healthy adults

**Sample size:** N = 28 healthy males (from 86 phone-screened, 35 fully screened, 30 recruited, 2 dropped out); age mean = 29.21, SD = 8.61; within-subjects crossover (each participant in all 3 drug conditions)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes — the paper states "Following from our preregistered behavioral experiment" (ref. 35, Barnby et al., 2020). The original behavioral experiment was preregistered; the computational modeling analysis in this paper appears to be a secondary analysis of that preregistered data.

**Role of modeling:** outcome / biomarker (Haloperidol vs placebo increased w_HI (impact of partner behavior on harmful-intent beliefs) and η (reliance on recent encounters), yielding greater belief flexibility and negative coupling of harmful-intent/self-interest; L-DOPA produced no parameter changes.)

**Code / repository:** [https://github.com/josephmbarnby/](https://github.com/josephmbarnby/)

**Limitations (from the paper):**

- Did not use a patient population, findings may not generalize to persecutory delusions
- only included males to avoid hormonal heterogeneity, must be addressed in future
- no non-social comparator to assess domain-specificity of haloperidol effects
- design does not probe generalization of social knowledge outside game-theoretic task
- l-DOPA showed no effect possibly due to insufficient dose or non-specific postsynaptic binding

**Future directions (from the paper):**

- A core test of the hypothesis that D2/D3 dopamine is crucial for self-relevant, recursive mentalization is to use models of hierarchical mentalization in future experiments that allow estimation of recursive depth in joint social contexts.
- The direction of this relationship (self-relevance precedes self-value, or vice versa) is a fruitful target for future research.
- Replicating the present work with non-social comparators of our social task (for example, using a slot machine partner) may help understand the relations between formal theories of general decision making and how this is expressed at a recursive and intentional level.
- This important limitation must be addressed in future studies powered to examine the computational structure of antipsychotic medication in people of different hormonal status and gender.
- The degree to which D2/D3 dopamine receptor function is specific to harmful intent or all attributions relevant to the self (for example, altruistic intent of another) can be tested by including an extra dimension within our model.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size for w_0: MEDIUM — authors note posterior within ROPE, should be treated with caution
- preregistered: MEDIUM — the original behavioral experiment was preregistered; this computational analysis may not have been preregistered separately

---

Study ID `a22a39917d0dd8ed8_s1` · [Open this study on the review website](../index.html#paper/barnby2024a)
