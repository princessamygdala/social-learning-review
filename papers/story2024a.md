# Story et al. (2024)

**A computational signature of self-other mergence in Borderline Personality Disorder**

Story, G. W., Ereira, S., Valle, S., Chamberlain, S. R., Grant, J. E., & Dolan, R. J. (2024). A computational signature of self-other mergence in Borderline Personality Disorder. *Translational Psychiatry*, *14*, 473. https://doi.org/10.1038/s41398-024-03170-w

2024 · peer-reviewed journal · [DOI: 10.1038/s41398-024-03170-w](https://doi.org/10.1038/s41398-024-03170-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In borderline personality disorder, evidence available only to the participant intruded on their representation of what the other person believed, while the reverse leak was not increased. The self-other confusion is asymmetric and shows up as a specific misassignment of learning signals rather than as a general inability to track others.

**Research question (LLM generated):** Whether borderline personality disorder involves a failure to keep learning about one's own beliefs separate from learning about what another person believes.

**Study focus (LLM generated):** Mentalizing learning / self-other distinction in belief updating; how individuals with BPD fail to selectively assign learning signals to self vs. other agents during belief tracking.

**Task description:** Participants observed binary outcomes (umbrella vs. sunshade purchases) sampled from a changing Bernoulli distribution and periodically estimated the underlying probability from their own perspective or from the perspective of a fictive other person (store manager) who received partial or misleading information. The task included Shared, Privileged, and Decoy trial types that created divergent information streams for self and other.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; own observations (privileged + shared samples) and other's observations (decoy + shared samples) of binary outcomes from a changing probability |
| Target (learns about) | Other's belief state (mental state — what the other person believes about the underlying probability) and own belief state about the world |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, lambda_Self, lambda_Other, τ, δ |
| θ, social parameter | λ_Self |
| Y, fit to | choice behavior (continuous probability estimates on probe trials; likelihood function = Beta distribution) |

## Computational level

**Players:** Single agent (participant), single target (fictive other — store manager with partial/misleading information)

**Agent constellation:** Dyadic-observation (The participant tracks their own belief and separately estimates the belief of a single fictive 'store manager' who receives partial/misleading (Shared/Privileged/Decoy) information; the fictive other does not respond to the participant, so this is one-way modeling of a single non-interactive other.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Belief and knowledge inference; Self-other distinction

**Agent goal:**

- Prediction: Predicting the probability that the next customer buys a pink umbrella rather than a yellow sunshade, from the participant's own perspective (Self probes).
- Inference: Inferring the store manager's false belief about that same probability, given that the manager missed the Privileged samples and saw out-of-date Decoy footage (Other probes).
- Simulation / planning: Maintaining a parallel belief update on the manager's behalf, with leak parameters lambda_Self and lambda_Other quantifying how far one agent's prediction error is generalized to the other's belief.

**Partner type:** artificial (The other is a hypothetical, scripted character (the 'store manager', shown as a cartoon face) whose information access is dictated by trial type (Privileged, Shared, Decoy); no real person is involved.)

**Setting:** online

**Stimuli:** Binary purchase outcomes (pink umbrellas vs. yellow sunshades), cartoon face icons indicating trial type (open door = shared, closed door = privileged, computer disc = decoy), continuous probability rating scale

### Main results and effect sizes

- Main Results:
- BPD participants showed significantly higher idiocentric updating (λ_Self) than controls (t(110) = 3.19, p = 0.002; Cohen's d = 0.64)
- No significant group difference in allocentric updating (λ_Other; t(110) = −1.50, p = 0.137)
- Idiocentric outcome-belief correlation (O_Self; B_Other) significantly greater in BPD group (t(110) = 3.12, p = 0.002)
- λ_Self positively related to BPD symptoms (BSL-95) across all participants (β = 0.0009, t(109) = 2.20, p = 0.030)
- λ_Self–BSL-95 relationship remained significant after controlling for demographics, depression, mania, impulsivity (β = 0.0014, t(82) = 2.73, p = 0.0078)
- Significant group × symptom interaction on λ_Self (β = −0.0007, t(109) = −2.58, p = 0.011)
- Sensitivity analysis excluding random responders: BPD vs. control λ_Self difference remained (t(93) = 2.78, p = 0.007; Cohen's d = 0.55)

**Effect sizes:**

- Cohen's d = 0.64 (BPD vs. control on λ_Self); Cohen's d = 0.55 (sensitivity analysis); β_BSL-95 = 0.0014 (multiple regression); Bayes factor = 29.5 (winning model vs. symmetric λ model)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary samples from Bernoulli distribution) [non-social] |
| Target type | self (own belief about the underlying probability) [non-social] |
| Target content | state (world state; current probability estimate) [non-social] |

## Algorithmic level

**Winning model:** Reinforcement learning with unrestricted leakage and equal learning rates: B_Self(t) = B_Self(t-1) + α(PE_Self + λ_Other · PE_Other) + δ(0.5 − B(t-1)); B_Other(t) = B_Other(t-1) + α(PE_Other + λ_Self · PE_Self) + δ(0.5 − B(t-1)). Four free parameters: α (learning rate, shared), λ_Self (idiocentric leakage), λ_Other (allocentric leakage), τ (choice noise/temperature), δ (memory decay).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (agent-specific belief updating with cross-agent leakage)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate, shared for Self and Other): governs sensitivity to new information; 0 < α < 1. Mean BPD: not separately reported. [Recovery r from parameter recovery analysis available in supplement]
- λ_Self [S] (idiocentric leakage): degree to which self PE generalizes to other's belief; bounded −1 to 1. Mean BPD = 0.14, mean control = −0.01
- λ_Other [S] (allocentric leakage): degree to which other's PE generalizes to self's belief; bounded −1 to 1. No group mean explicitly reported for λ_Other
- τ (choice temperature): stochasticity of responses; bounded 0.001 to 0.08
- δ (memory decay): drift of beliefs toward 0.5; bounded 0 to 1

**Update rule (LLM generated):**

```text
Eq. (1), Methods 'Computational model of agent-specific belief updating' (p. 4, Transl Psychiatry): B^Self_t = B^Self_{t−1} + α(PE^Self_t + λ_Other · PE^Other_t) + δ(0.5 − B_{t−1}); B^Other_t = B^Other_{t−1} + α(PE^Other_t + λ_Self · PE^Self_t) + δ(0.5 − B_{t−1}) ['beliefs (B) about P are updated proportionally to a prediction error (PE), given by the difference between new observations (1 or 0) and existing predictions'; '0 < α < 1 is a learning rate parameter ... 0 < δ < 1 is a memory decay rate']
```

**Social term (LLM generated):**

```text
Eq. (1) (same location): the terms λ_Other · PE^Other_t (in the Self update) and λ_Self · PE^Self_t (in the Other update) — 'leakage parameters, λ_Self and λ_Other, bounded between −1 and 1, which allow prediction errors pertinent to belief representation of one agent to erroneously update the belief representation of the other agent'
```

**Social parameter(s):** λ_Self (idiocentric leakage) — degree to which one's own prediction errors generalize to updating the representation of the other's belief. λ_Other (allocentric leakage) — degree to which the other's prediction errors generalize to updating one's own belief.

**Social parameter, fitted value:** λ_Self = 0.14

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| λ Unrestricted, α equal | RW with leakage | 5 | Bayesian model evidence (fixed-effects sum of log evidence + protected exceedance probability) |
| λ Unrestricted, α unrestricted | RW with leakage | 6 | Bayesian model evidence |
| λ_Self = λ_Other, α equal | RW with symmetric leakage | 4 | Bayesian model evidence |
| λ_Self = λ_Other, α unrestricted | RW with symmetric leakage | 5 | Bayesian model evidence |
| λ = 0, α equal | RW agent-specific | 3 | Bayesian model evidence |
| λ = 0, α unrestricted | RW agent-specific | 4 | Bayesian model evidence |

**Comparison metric:** Bayesian model evidence (marginal likelihood approximated via sampling from prior, K=2000 samples); fixed-effects comparison (sum of log model evidence across participants); random-effects comparison (protected exceedance probability via Stephan et al. 2009; Rigoux et al. 2014)

**Fitting method:** individual-level-fit (MAP estimation per participant using fminunc in Matlab with Gaussian priors)

**Fitted data:** choice behavior (continuous probability estimates on probe trials; likelihood function = Beta distribution)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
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

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** mixed (M=31.3 (SD=13.1))

**Sample size:** N = 112 (38 BPD, 74 general population controls); BPD mean age 31.3 (SD 13.1), control mean age 32.4 (SD 13.0); 58% female in BPD, 57% in controls; 8% non-binary in both groups

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Case-control comparison: idiocentric leakage lambda_Self (Self-relevant prediction errors generalizing to Other) was significantly higher in BPD than matched controls (Cohen's d=0.64) and correlated with BPD symptom severity (BSL-95) even controlling for demographics and mood; the p-FBT was administered at baseline before drug/placebo allocation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- we could reject a null hypothesis of random responding in only 85% of participants"
- "since data collection was interrupted by the Covid-19 pandemic, a small number of BPD participants (9 out of 38), and all control participants, completed the study online"
- making the task easier (e.g., increasing stimulus presentation time) would reduce rates of unusable data
- the p-FBT is "social only in its framing, and requires no inference about strictly interpersonal statistics"
- the behavioural effect "is unlikely to depend on a participant's inference regarding the other's social characteristics"
- question of specificity to BPD vs. transdiagnostic marker

**Future directions (from the paper):**

- A pertinent question therefore concerns whether idiocentric updating, as measured by the p-FBT, varies dynamically as a function of affective or relational disturbance.
- Future work might focus on evaluating the computational model described here as a transdiagnostic measure of mentalizing ability in clinical settings.
- Agent-specific updating also suggests a novel outcome-measure for relational psychotherapy, the goal of which is to help individuals form more veridical representations of self and other.
- A possibility that mentalizing deficits observed in BPD are not specific to social cognition begs the question of to what extent the findings reported here are specific to BPD symptomatology.
- Making the task easier (for instance, by increasing stimulus presentation time) would reduce the rates of unusable data.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): exact mean fitted values for α, τ, δ not reported by group in main text; only λ_Self means reported by group
- `ecological_validity` (HIGH): authors themselves note the task is "social only in its framing"
- `wc_8` (MEDIUM): no formal posterior predictive check; convergence of model-free and model-based analyses serves as informal validation

---

Study ID `a5025a357ec0cf23b_s1` · [Open this study on the review website](../index.html#paper/story2024a)
