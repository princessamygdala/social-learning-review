# Barnby et al. (2025)

**Self-other generalisation shapes social interaction and is disrupted in borderline personality disorder**

Barnby, J. M., Nguyen, J., Griem, J., Wloszek, M., Burgess, H., Richards, L. J., Kingston, J., Cooper, G., Montague, P. R., Dayan, P., Nolte, T., Fonagy, P., & London Personality and Mood Disorders Consortium. (2025). Self-other generalisation shapes social interaction and is disrupted in borderline personality disorder. *eLife*, *14*, RP104008. https://doi.org/10.7554/eLife.104008

2025 · peer-reviewed journal · [DOI: 10.7554/eLife.104008](https://doi.org/10.7554/eLife.104008) · [code/repository](https://github.com/josephmbarnby/SocialTransfer_Barnby_etal_2024)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Typical participants both used their own preferences as a starting point for predicting a partner and drifted toward the partner's preferences afterward, while participants with borderline personality disorder did neither, holding unusually rigid views of themselves alongside uninformative priors about others and updating less as evidence arrived. The two directions of transfer between self and other appear to be linked aspects of a single permeable boundary, and the extent of that permeability varied with reported childhood adversity and mentalizing difficulty.

**Research question (LLM generated):** Whether people predict a stranger's social preferences by assuming they resemble their own, whether observing that stranger then shifts their own preferences, and whether either process is disrupted in borderline personality disorder.

**Study focus (LLM generated):** Self-other generalization in social learning; self-insertion (using own preferences to predict others) and social contagion (others' preferences shifting one's own) during observational social value orientation learning, and disruption in borderline personality disorder.

**Task description:** Participants played the "Intentions Game, " a three-phase social value orientation task with virtual partners. In Phase 1, participants chose between two options for splitting points with an anonymous partner (36 trials); in Phase 2, they predicted a new partner's choices and received accuracy feedback (54 trials; partner calibrated to be ~50% different from participant); in Phase 3, they again chose allocations with a third anonymous partner (36 trials), allowing measurement of whether observing the Phase 2 partner shifted their own preferences.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (anonymous virtual partner); partner's binary allocation choices with accuracy feedback |
| Target (learns about) | Other's social value preferences (absolute reward α and relative/prosocial-competitive reward β); secondarily, own shifted preferences (social contagion) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | αm_ppt, βm_ppt, ασ_ppt, βσ_ppt, αref_par, βref_par (M1, controls); BPD winner M4 adds ᾱm_par, β̄m_par (8) |
| θ, social parameter | ᾱm_par |
| Y, fit to | choice behavior (binary allocation choices in Phase 1 & 3; binary predictions in Phase 2) |

## Computational level

**Players:** Single agent (participant), sequential dyadic (3 anonymous virtual partners across 3 phases; Phase 2 partner algorithmically matched to be ~50% dissimilar)

**Agent constellation:** Dyadic-interactive [medium confidence] (Three-phase Intentions Game with a single anonymous virtual partner per phase. In Phases 1 and 3, participants choose resource splits affecting an anonymous partner who does not reciprocate or act within the task loop (recipient, not an acting agent). In Phase 2, participants explicitly predict a new (pre-matched, non-reactive) partner's choices and receive accuracy feedback, a clear passive-observation/prediction structure. No live back-and-forth exchange occurs in any phase, so coded as Dyadic-observation rather than Dyadic-interactive despite the game being framed as a 'social interaction' task; this is a judgment call given the resource-allocation framing in Phases 1/3.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting, trial by trial, which of two point-split options an anonymous partner will choose, with correct/incorrect feedback across 54 trials.
- Inference: Inferring the partner's social value orientation, that is their preference for absolute self-reward (alpha) and their relative prosocial-competitive preference (beta), from their observed binary allocations.
- Evaluation: Evaluating one's own allocation preferences in phases 1 and 3, so that any shift in the participant's own alpha and beta after observing the partner indexes social contagion.

**Partner type:** artificial (Three anonymous 'virtual partners' generated by a bespoke AWS server architecture; the phase 2 partner was algorithmically calibrated to differ from the participant on about 50% of trials.)

**Setting:** online

**Stimuli:** Binary forced-choice point allocation options (e.g., self=5/other=5 vs self=10/other=5), correctness feedback in Phase 2, slider ratings for partner attributions

### Main results and effect sizes

- Main Results:
- Healthy controls best fit by M1 (self-insertion + social contagion; exceedance probability = 0.98, frequency = 0.59); BPD best fit by M4 (neither self-insertion nor social contagion; exceedance probability = 0.86, frequency = 0.54)
- No group difference in predictive accuracy (CON = 77.2%, BPD = 72.7%; linear estimate = 2.44, 95% CI: -0.67, 5.54; t = 1.56, p = 0.12)
- BPD participants had lower absolute reward preferences (Δμ[αm_ppt] = -7.83, 95% HDI: -11.06, -4.75) and greater certainty over self-preferences (Δμ[ασ_ppt] = -0.89, 95% HDI: -1.01, -0.75; Δμ[βσ_ppt] = -0.32, 95% HDI: -0.60, -0.04)
- BPD participants used neutral, disintegrated priors about partner relative reward (Δμ[0 - βm_par] = -0.39, 95% HDI: -0.77, -0.05)
- BPD participants showed less belief updating (KL divergence) throughout Phase 2 vs CON (DKL[αm_par]: linear estimate = 0.40, t = 7.18, p < 0.001; DKL[βm_par]: linear estimate = 0.17, t = 3.06, p = 0.002)
- CON participants shifted preferences more between Phases 1 and 3 than BPD (M1: linear estimate = 0.67, 95% CI: 0.16, 1.19; t = 2.57, p = 0.011)
- Childhood trauma (CTQ) negatively associated with shifts in absolute reward preferences (r = -0.25, p[fdr] = 0.03); poor mentalizing (MZQ) negatively associated with shifts in relative reward preferences (r = -0.26, p[fdr] = 0.03)
- Model recovery: simulated data reproduced model comparison (CON → M1, exceedance probability = 0.98; BPD → M4, exceedance probability = 0.85); parameter recovery ρ = 0.70-0.94

**Effect sizes:**

- Exceedance probability M1 for CON = 0.98; M4 for BPD = 0.86
- Δμ[αm_ppt] = -7.83, 95% HDI: [-11.06, -4.75]
- Δμ[ασ_ppt] = -0.89, 95% HDI: [-1.01, -0.75]
- Δμ[βσ_ppt] = -0.32, 95% HDI: [-0.60, -0.04]
- DKL[αm_par] group difference: linear estimate = 0.40, t = 7.18
- DKL[βm_par] group difference: linear estimate = 0.17, t = 3.06
- M1 contagion group effect: linear estimate = 0.67, 95% CI: [0.16, 1.19]
- CTQ → Δαm_ppt: r = -0.25
- MZQ → Δβm_ppt: r = -0.26
- Model simulation accuracy: median = 0.80; parameter recovery ρ = 0.70-0.94; model confusion ρ = 0.46-0.97

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous virtual partner) [social] |
| Source content | action/policy (partner's binary allocation choices + correctness feedback) [social] |
| Target type | other (anonymous virtual partner) [social] |
| Target content | state (mental state; social value preferences -- absolute reward α and relative/prosocial-competitive reward β) [social] |

## Algorithmic level

**Winning model:** Fehr-Schmidt utility + Bayesian belief updating. CON: M1 (self-insertion + social contagion; 6 free params: αm_ppt, βm_ppt, ασ_ppt, βσ_ppt, αref_par, βref_par). BPD: M4 (neither transfer; 8 free params: αm_ppt, βm_ppt, ασ_ppt, βσ_ppt, ᾱm_par, β̄m_par, αref_par, βref_par).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / social inference

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- αm_ppt: Median of absolute reward preferences (free, Phase 1). CON mean = 18.41; BPD mean = 10.57
- βm_ppt: Median of relative reward preferences (free, Phase 1) [S]. CON mean = -7.50; BPD mean = -6.59
- ασ_ppt: SD of absolute reward preferences (free, Phase 1)
- βσ_ppt: SD of relative reward preferences (free, Phase 1) [S]
- αref_par: Prior beliefs SD over partner's absolute reward preferences (free, Phase 2) — belief flexibility
- βref_par: Prior beliefs SD over partner's relative reward preferences (free, Phase 2) [S] — belief flexibility
- ᾱm_par (M3/M4 only): New prior median over partner's absolute reward preferences (free, Phase 2) [S]
- β̄m_par (M3/M4 only): New prior median over partner's relative reward preferences (free, Phase 2) [S]. BPD mean = -0.47
- αm_par: Posterior belief median over partner's absolute reward (derived, Phase 2) [S]
- βm_par: Posterior belief median over partner's relative reward (derived, Phase 2) [S]
- ασ_par: Posterior belief SD over partner's absolute reward (derived, Phase 2) [S]
- βσ_par: Posterior belief SD over partner's relative reward (derived, Phase 2) [S]
- α̃m_ppt (M1/M3 only): Shifted median absolute reward preferences (derived, Phase 3)
- β̃m_ppt (M1/M3 only): Shifted median relative reward preferences (derived, Phase 3) [S]
- α̃σ_ppt (M1/M3 only): Shifted SD absolute reward preferences (derived, Phase 3)
- β̃σ_ppt (M1/M3 only): Shifted SD relative reward preferences (derived, Phase 3) [S]

**Update rule (LLM generated):**

$$
\theta ^t_{par} = p(d_t | \theta _{par}; R_t) \theta ^{t-1}_{par} / \Sigma _{\theta _{par}} p(d_t | \theta _{par}; R_t) \theta ^{t-1}_{par}
$$

**Social term (LLM generated):**

```text
U_{α, β} = α ∗ R_ppt + β ∗ max(R_ppt − R_par, 0) (Computational analysis, Fehr-Schmidt utility); prior over partner p(θ_par | D_0) ∼ N(θ_par; θ^m_ppt, θ^ref_par) (Eq. 3, self-insertion: prior centred on own preferences; M3/M4 use a free central tendency ᾱ^m_par, β̄^m_par instead); social contagion for phase 3: θ́^σ_ppt = ((θ^σ_ppt)^{−2} + 2((θ^ref_par)^2 + (θ^σ_par)^2)^{−1})^{−1}, θ́^m_ppt = (θ́^σ_ppt)^2 · [(θ^σ_ppt)^{−2} · θ^m_ppt + 2((θ^ref_par)^2 + (θ^σ_par)^2)^{−1} · θ^m_par] (Eq. 7)
```

**Social parameter(s):** βm_ppt (relative reward preference — how much the participant cares about equality of outcomes with partner); β̄m_par (new prior over partner's relative reward); βref_par (flexibility of prior beliefs about partner's relative reward); social contagion mechanism (Eq. 7) shifting self-preferences based on precision-weighted combination of self and inferred partner beliefs.

**Social parameter, fitted value:** ᾱm_par = -7.50

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 (self-insertion + social contagion) | Bayesian belief updating | 6 | HBI exceedance probability |
| M2 (self-insertion only) | Bayesian belief updating | 6 | HBI exceedance probability |
| M3 (social contagion only) | Bayesian belief updating | 8 | HBI exceedance probability |
| M4 (neither transfer) | Bayesian belief updating | 8 | HBI exceedance probability |
| Beta model (M1 architecture, single β dimension only) | Bayesian belief updating | 3 | HBI exceedance probability |

**Comparison metric:** Hierarchical Bayesian Inference (HBI) with random effects: group-level model frequency, individual-level model responsibility, protected exceedance probability

**Fitting method:** individual-level-fit (hierarchical Bayesian inference with group-level hyperparameters and individual-level parameters via HBI algorithm; Piray et al., 2019)

**Fitted data:** choice behavior (binary allocation choices in Phase 1 & 3; binary predictions in Phase 2)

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

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** mixed

**Sample size:** N = 103 (53 healthy controls, 50 BPD); matched on age (CON mean = 30.0, BPD mean = 31.2), gender, education (~14.6 years), and social deprivation index. Ages not range-specified.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (preprint posted September 2024, eLife publication 2025; no mention of preregistration)

**Role of modeling:** outcome / biomarker (Case-control (BPD vs healthy controls): BPD best fit by model M4 (disintegrated self-other) vs controls by M1 (self-insertion plus contagion); BPD showed higher self-certainty, lower prior flexibility, and reduced social contagion than controls.)

**Code / repository:** [https://github.com/josephmbarnby/SocialTransfer_Barnby_etal_2024](https://github.com/josephmbarnby/SocialTransfer_Barnby_etal_2024)

**Limitations (from the paper):**

- We focused on the ability of individuals to integrate their self-concept into beliefs about others. It is also possible that humans possess strong, salient representations of others (or groups of others) that serve as dominant templates for learning"
- "The use of a salient, negative other-prior as a basis for learning was not measured in this study"
- "While we predict that these processes will apply in more naturalistic settings, this has yet to be tested, and it remains unclear whether these effects will persist in richer conditions, particularly when higher affective arousal and challenges to mentalising are present"
- "The action space and parameters governing choice in our study were quite simple — two actions influenced by two parameters. This was a deliberate computational choice to avoid overly complex action spaces"
- "behaviour in tasks based on economic preferences may not have clinical validity

**Future directions (from the paper):**

- A key task for future work will be to assess whether generalization principles may be restored in within-individuals with a diagnosis of BPD following intervention.
- It is important to assess this mechanism alongside momentary assessments of mood to understand whether more entropic learning processes contribute to distressing mood fluctuation.
- While we predict that these processes will apply in more naturalistic settings, this has yet to be tested, and it remains unclear whether these effects will persist in richer conditions, particularly when higher affective arousal and challenges to mentalizing are present.
- The use of a salient, negative other-prior as a basis for learning was not measured in this study, but it may explain the ambivalent prior observed in phase 2... Individuals with BPD may integrate priors from different sources as a mixture.
- The action space and parameters governing choice in our study were quite simple... which might fail to capture how these mechanisms operate in the context of increasing action and model complexity.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- preregistered (MEDIUM): No explicit mention of preregistration in the paper; defaulting to "Not reported"
- sample_size (MEDIUM): Age range not explicitly stated; only means and SDs given

---

Study ID `a6e0cdae5974d3b41_s1` · [Open this study on the review website](../index.html#paper/barnby2025a)
