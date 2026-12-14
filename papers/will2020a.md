# Will et al. (2020)

**Neurocomputational mechanisms underpinning aberrant social learning in young adults with low self-esteem**

Will, G.-J., Moutoussis, M., Womack, P. M., Bullmore, E. T., Goodyer, I. M., Fonagy, P., Jones, P. B., NSPN Consortium, Rutledge, R. B., & Dolan, R. J. (2020). Neurocomputational mechanisms underpinning aberrant social learning in young adults with low self-esteem. *Translational Psychiatry*, *10*, 96. https://doi.org/10.1038/s41398-020-0702-4

2020 · peer-reviewed journal · [DOI: 10.1038/s41398-020-0702-4](https://doi.org/10.1038/s41398-020-0702-4)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People with low self-esteem enter a social evaluation situation expecting less approval, update those expectations more sluggishly, and sit at a lower baseline of self-worth. The difference appears in how approval feedback is integrated in medial and dorsal prefrontal cortex rather than in the basic prediction error signal itself, which was comparable across groups, so vulnerability seems to reside in valuation rather than in error detection.

**Research question (LLM generated):** Whether low self-esteem reflects a different way of learning from social approval, both in expectations about being liked and in momentary feelings of self-worth.

**Study focus (LLM generated):** Social approval learning / self-esteem updating — how low self-esteem biases learning from social approval prediction errors, affecting both expectations about being liked ("reflected self-appraisals") and momentary feelings of self-worth ("direct self-appraisals").

**Task description:** Participants predicted whether each of 184 peer raters (sorted into 4 groups by approval propensity: 87%, 67%, 33%, 13%) would like them based on their online character profile, then received algorithmic approval/disapproval feedback; after every 2–3 trials they reported momentary self-worth on a visual analog scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (peer raters); social approval/disapproval feedback (thumbs up/down) |
| Target (learns about) | Self; own social value (expected probability of being liked) and momentary self-worth |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η, ESV0_high, ESV0_low, T, ESV0 (response bias), w0, w1, γ, σ |
| θ, social parameter | η |
| Y, fit to | choice behavior (predictions about being liked) + self-report ratings (momentary self-worth) |

## Computational level

**Players:** Single agent (participant), multi-target (184 raters; 4 groups by approval rate)

**Agent constellation:** Dyadic-observation (Participant predicts liking judgments from 184 distinct peer raters (grouped into 4 subgroups by approval propensity) and receives algorithmic feedback framed as coming from this large simultaneous pool of others; no single live partner, no network/graph structure among raters, so coded as Group rather than Dyadic or Network.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Social approval and self-esteem; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting on each trial whether the named rater, cued by group membership color, would like the participant.
- Evaluation: Updating expected social value (probability of being liked) and momentary self-worth from social approval prediction errors.

**Partner type:** artificial (184 purported peer raters aged 18-25 who had ostensibly evaluated the participant's online character profile; in reality the feedback was predetermined by rater group (87%, 67%, 33%, 13% approval) and participants were debriefed about the cover story afterwards.)

**Setting:** lab

**Stimuli:** Names + color-coded group cues for raters, thumbs-up/thumbs-down feedback symbols, visual analog self-worth scale

### Main results and effect sizes

- Main Results:
- Low SE participants predicted being liked less often than high SE (B = 0.22, SE = 0.09, χ²(1) = 5.47)
- Low SE had lower initial expected social value than high SE (Mann-Whitney z = −2.29)
- Low SE had lower learning rates for SPEs (Mann-Whitney z = −2.30)
- Low SE had lower baseline self-worth parameter w₀ (Mann-Whitney z = −3.45)
- Global self-esteem positively associated with w₀ (ρ = 0.60)
- Global self-esteem negatively associated with w₁ (ρ = −0.36)
- CCA: single canonical dimension of "interpersonal vulnerability" (canonical r = 0.79)
- Interpersonal vulnerability modulated ESV-related vmPFC activity (peak: −2, 59, −11; k = 687; FWE cluster-corrected)
- Self-worth updates tracked in vmPFC (peak: −3, 47, −11; t(60) = 4.37, k = 584, FWE cluster-corrected)
- Self-worth updates tracked in dPFC/BA 8m (peak: −23, 29, 51; t(60) = 5.95, k = 2896, FWE cluster-corrected)
- dPFC updating activity correlated with interpersonal vulnerability (ρ = 0.25)
- SPE correlated with VS/sgACC activity in independent ROI (z = 2.95)
- No group difference in SPE neural signal in VS/sgACC (z = −0.65)
- Main effect of self-esteem on self-worth ratings (ηp² = 0.22)
- Main effect of social feedback on self-worth ratings (ηp² = 0.38)

**Effect sizes:**

- Main Results:
- Low SE participants predicted being liked less often than high SE (B = 0.22, SE = 0.09, χ²(1) = 5.47)
- Low SE had lower initial expected social value than high SE (Mann-Whitney z = −2.29)
- Low SE had lower learning rates for SPEs (Mann-Whitney z = −2.30)
- Low SE had lower baseline self-worth parameter w₀ (Mann-Whitney z = −3.45)
- Global self-esteem positively associated with w₀ (ρ = 0.60)
- Global self-esteem negatively associated with w₁ (ρ = −0.36)
- CCA: single canonical dimension of "interpersonal vulnerability" (canonical r = 0.79)
- Interpersonal vulnerability modulated ESV-related vmPFC activity (peak: −2, 59, −11; k = 687; FWE cluster-corrected)
- Self-worth updates tracked in vmPFC (peak: −3, 47, −11; t(60) = 4.37, k = 584, FWE cluster-corrected)
- Self-worth updates tracked in dPFC/BA 8m (peak: −23, 29, 51; t(60) = 5.95, k = 2896, FWE cluster-corrected)
- dPFC updating activity correlated with interpersonal vulnerability (ρ = 0.25)
- SPE correlated with VS/sgACC activity in independent ROI (z = 2.95)
- No group difference in SPE neural signal in VS/sgACC (z = −0.65)
- Main effect of self-esteem on self-worth ratings (ηp² = 0.22)
- Main effect of social feedback on self-worth ratings (ηp² = 0.38)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (184 peer raters, organized into 4 groups) [social] |
| Source content | outcome (approval / disapproval feedback) [social] |
| Target type | self (own social value / self-worth) [social] |
| Target content | state (mental state; self-esteem / self-worth) AND outcome (expected social value — probability of being liked) [social] |

## Algorithmic level

**Winning model:** RW learning model for choices + exponential kernel regression for self-worth (9 params: η, ESV₀_high, ESV₀_low, T, ESV₀_bias, w₀, w₁, γ, σ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (social approval prediction errors drive both expected social value updating and self-worth fluctuations)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- η (learning rate) [S]: weight given to SPEs in updating expected social value. Median fitted: 0.01 (low SE), 0.05 (high SE). Range: 1×10⁻⁵ to 1.
- ESV₀_high (initial expected approval rate, most positive group) [S]: free parameter for initial expected social value for 87% group
- ESV₀_low (initial expected approval rate, least positive group) [S]: free parameter for initial expected social value for 13% group
- T (decision temperature): softmax temperature transforming ESV into choice probabilities
- ESV₀ (response bias) [S]: value of predicting being liked over and above estimated ESV
- w₀ (baseline self-worth) [S]: baseline component of self-worth constant throughout task. Correlated with global SE (ρ = 0.60)
- w₁ (weight of SPEs on self-worth) [S]: extent to which momentary self-worth is shaped by SPEs. Correlated with global SE (ρ = −0.36)
- γ (forgetting factor): decay of influence of past prediction errors on self-worth (0 ≤ γ ≤ 1)
- σ (noise): measurement noise in self-worth equation

**Update rule (LLM generated):**

```text
ESV_{t+1}^k = ESV_t^k + η SPE_t (main text Eq. 1; Supplementary Eq. S3), where k indexes the 4 rater groups; SPE^t = Social feedback − ESV^t with social feedback 1 for approval and −1 for disapproval (Supplementary Eq. S2); choice rule π_L = 1/(1 + e^{−(ESV + ESV_0)/T}) (Supplementary Eq. S4)
```

**Social term (LLM generated):**

```text
Momentary self-worth(t) = w_0 + w_1 Σ_{j=1}^{t} γ^{t−j} SPE_j + ε (main text Eq. 2; Supplementary Eq. S1), with SPE^t = Social feedback − ESV^t the social approval prediction error (Supplementary Eq. S2)
```

**Social parameter(s):** - η (learning rate): rate of updating expected social value in response to social approval prediction errors; lower in low SE participants - w₁ (weight of SPEs on self-worth): degree to which social prediction errors determine momentary self-worth; higher (more negative) in low SE participants - ESV₀ (response bias): propensity to predict being liked beyond learned expected social value

**Social parameter, fitted value:** η = 0.01

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Learning and positive bias | RW + kernel regression | 9 | BIC (summed) = −1693 |
| Model 2: Learning, but no bias | RW + kernel regression | 8 | BIC = −909 (ΔBIC = +428) |
| Model 3: Correct initial beliefs about approval | Kernel regression (no learning) | 6 | BIC = −1646 (ΔBIC = +47) |
| Model 4: Separate term for expectations | RW + kernel regression | 10 | BIC = −1130 (ΔBIC = +563) |
| Model 5: Free initial beliefs about approval (self-worth only) | Kernel regression | 6 | BIC = −9602 |
| Model 6: Outcome valence only (self-worth only) | Kernel regression | 4 | BIC = −9274 (ΔBIC = +328 vs Model 5) |

**Comparison metric:** BIC (summed across participants); lower BIC preferred

**Fitting method:** individual-level-fit (maximum log-likelihood with flat priors, fitted to individual subjects' behavioral data)

**Fitted data:** choice behavior (predictions about being liked) + self-report ratings (momentary self-worth)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from computational model: ESV at cue onset, SPE at feedback, self-worth updates at feedback)

**Analysis type:** both (whole-brain FWE cluster-corrected analyses + independent ROI analyses using 6-mm spheres from prior study)

**Contrasts:**

- ESV as parametric modulator at cue onset (interaction with interpersonal vulnerability → vmPFC cluster)
- SPE as parametric modulator at feedback onset (replication of VS/sgACC signal in independent ROI)
- Self-worth update as parametric modulator at feedback onset (whole-brain → vmPFC and dPFC clusters)
- Group comparison (high vs low SE) on SPE-related activity in VS/sgACC ROI (no significant difference)

**Key regions:** vmPFC, mPFC, ACC, sgACC

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| vmPFC (ESV × interpersonal vulnerability) | −2 | 59 | −11 |
| vmPFC (self-worth updates) | −3 | 47 | −11 |
| dPFC / BA 8m (self-worth updates) | −23 | 29 | 51 |
| VS/sgACC (SPE, independent ROI from prior study) | 5 | 20 | −8 |

## Study methodology, limitations and future directions

**Study design:** observational (social approval feedback probabilities across four rater groups (within-task); groups defined by pre-existing low vs high self-esteem)

**Field of study:** Neuroscience

**Method:** fMRI (model-based)

**Population:** healthy adults (18–30)

**Sample size:** N = 61 (30 low self-esteem, 31 high self-esteem); ages 18–30 (mean ~21); 34 females; drawn from bottom/top decile of RSES in NSPN 2400 cohort (n = 2,402). Control "other evaluation" task: same N = 61.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Parameters were compared between pre-existing low vs high self-esteem groups: low self-esteem participants had lower learning rates, lower initial expected social value, lower w0, and (dimensionally) higher w1, and parameters loaded onto an interpersonal-vulnerability dimension correlated with symptoms.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Neural differences between groups may have been too small to detect within a sample size of 61 participants"
- "findings allow limited claims about the specificity of self-esteem to the mechanisms identified"
- "we had no a priori hypothesis about this region [dPFC] and that the effect was not robust to excluding participants from our analyses who reported doubts about the cover story, this result should be interpreted with caution and needs replication in larger samples

**Future directions (from the paper):**

- Given we had no a priori hypothesis about this region and that the effect was not robust to excluding participants who reported doubts about the cover story, this result should be interpreted with caution and needs replication in larger samples.
- A lack of group differences on a neural level may also reflect the possibility that neural differences between groups may have been too small to detect within a sample size of 61 participants.
- Our findings reveal computational signatures of learning about the self in an ecologically valid sample and only allow limited claims about the specificity of self-esteem to the mechanisms identified.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — many effect sizes reported as z-statistics from Mann-Whitney tests and Spearman ρ; some standardized effect sizes (ηp²) for ANOVAs; Cohen's d not reported for key group comparisons
- model_params mean fitted values: MEDIUM — only median learning rates reported for the two groups (0.01 low SE, 0.05 high SE); mean fitted values for other parameters not explicitly reported
- dPFC finding: LOW — marginal correlation (ρ = 0.25), not robust to participant exclusion; authors flag need for replication

---

Study ID `ae1201f6829a1fb8d_s1` · [Open this study on the review website](../index.html#paper/will2020a)
