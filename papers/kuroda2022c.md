# Kuroda et al. (2022), Study 3 of 3

**Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction**

Kuroda, K., Ogura, Y., Ogawa, A., Tamei, T., Ikeda, K., & Kameda, T. (2022). Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction. *Communications Biology*, *5*, 1379. https://doi.org/10.1038/s42003-022-04329-1

2022 · peer-reviewed journal · [DOI: 10.1038/s42003-022-04329-1](https://doi.org/10.1038/s42003-022-04329-1) · [code/repository](https://osf.io/d2f73/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](kuroda2022a.md) · [Study 2](kuroda2022b.md) · Study 3

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In a preregistered online replication the stabilizing effect of a reciprocating partner held whether that partner systematically over- or underestimated, so it depends on the structure of the interaction rather than on the content of what the partner believes. This strengthens the claim that shared reality is built by mutual adjustment.

**Research question (LLM generated):** Whether the reciprocity effect on judgment stabilization generalizes across the direction of the partner's bias.

**Study focus (LLM generated):** Norm learning / social influence: pre-registered replication and generalization of the reciprocity effect to over- as well as under-estimating partners

**Task description:** In a pre-registered online experiment participants estimated dot numbers alone (24 trials), then exchanged trial-by-trial estimates with a computer partner described as another participant in a single 48-trial interaction phase, then performed 24 solo trials. Partner type (Sherif-type reciprocating vs Asch-type non-reciprocating) was crossed with the partner's built-in estimation bias (underestimator vs overestimator) in a 2 x 2 between-participants design.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner's dot estimates); social influence via shared estimates after each trial. |
| Target (learns about) | World / self (own psychophysical estimation weight for perceptual stimuli; convergence toward shared perceptual norm). |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | σ_obs, i (observation noise), σ_μ, i (system noise; stability index) of the hierarchical local-level state-space model on w_i(t) |
| θ, social parameter | \$Coef_{Sim}\$ — coefficient for similarity with partner |
| Y, fit to | Choice behavior (numeric dot estimates) |

## Computational level

**Players:** Single agent (participant), dyadic (partner: real participant in Study 1; computer agent described as another participant in Studies 2–3). Study 3: between-subjects 2x2 design (partner type x estimation bias).

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Norm learning; Social cue integration

**Agent goal:**

- Inference: Inferring the number of dots from one's own percept combined with the partner's trial-by-trial estimate.
- Rule acquisition: Acquiring and stabilizing the covert psychophysical estimation weight after interaction; stabilization was greater after the reciprocating partner in both the under- and overestimation conditions.

**Partner type:** artificial (Scripted computer partner (Sherif-type reciprocating vs Asch-type non-reciprocating) crossed with built-in underestimation vs overestimation bias, described as another participant.)

**Setting:** online

**Stimuli:** Random colored dots (25–55), numeric estimates displayed after each trial.

### Main results and effect sizes

- The preregistered online experiment (N = 216) crossed partner type (Sherif or Asch) with the computer partner's built-in bias (underestimation or overestimation) between subjects, testing whether the fMRI results depend on the direction of the bias
- Estimates moved toward the partner in both bias conditions: participants lowered their weights after underestimating partners (Asch paired t(59) = 8.65, d = 1.12; Sherif t(48) = 2.49, corrected P = 0.033, d = 0.36) and raised them after overestimating partners (Asch t(50) = 5.82, d = 0.82; Sherif t(55) = 1.95, corrected P = 0.056, d = 0.26), with a partner-type by bias interaction (F(1,212) = 33.09, eta_p2 = 0.14) reflecting that the Sherif partner rapidly approached the participant's estimates and so exerted less pull
- The stabilization result replicated and generalized: estimation weights became more stable after the reciprocating Sherif partner than the Asch partner regardless of bias direction (partner type F(1,212) = 388.03, eta_p2 = 0.65; bias F(1,212) = 1373.32, eta_p2 = 0.87; interaction F(1,212) = 410.39, eta_p2 = 0.66)
- The Sherif advantage was more pronounced in the overestimation condition, so reciprocal concession stabilizes the covert psychophysical function independently of which way the partner's bias runs
- Individual-level correlations between improved stability and improved relative ordering of the stimuli also replicated

**Effect sizes:**

- Asch paired t(59) = 8.65, d = 1.12; Sherif t(48) = 2.49, corrected P = 0.033, d = 0.36; Asch t(50) = 5.82, d = 0.82; Sherif t(55) = 1.95, corrected P = 0.056, d = 0.26; F(1,212) = 33.09, eta_p2 = 0.14; partner type F(1,212) = 388.03, eta_p2 = 0.65; bias F(1,212) = 1373.32, eta_p2 = 0.87; interaction F(1,212) = 410.39, eta_p2 = 0.66

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (interaction partner / computer agent) [social] |
| Source content | action/policy (partner's dot-number estimates) [social] |
| Target type | world (perceptual stimulus — number of dots) [non-social] |
| Target content | state (psychophysical function / estimation weight calibration) [non-social] |

## Algorithmic level

**Winning model:** Same linear psychophysical function and hierarchical local-level state-space model of w_i(t), with sigma_mu compared across the 2 x 2 cells (partner type x built-in bias).

**Family:** regression or descriptive (no learning rule)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / psychophysical function tracking

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- \$w_i\$ — estimation weight (psychophysical slope)
- $\sigma_{obs, i}$ — observation noise
- $\sigma_{\mu, i}$ — system noise (stability index) [S — key dependent variable reflecting social influence effect]
- Baseline — estimation weight without social influence
- \$Coef_{Sim}\$ — coefficient for similarity with partner [S]
- \$Coef_{Atyp}\$ — coefficient for partner's atypicality [S]
- $\gamma_{Sim}$, $\gamma_{Atyp}$ — drift terms for Sim and Atyp coefficients
- \$a_j\$, \$b_j\$ (j=1...5) — Sherif-type partner's updating weights from partner's and participant's past estimates

**Update rule (LLM generated):**

```text
Psychophysical model: Est_i(t) = w_i × DotNum(t) + ε (Eq. 1); state-space model of the estimation weight: w_i(t) ~ N(μ_i(t), σ_obs, i) (Eq. 4), μ_i(t) ~ N(μ_i(t−1), σ_μ, i) (Eq. 5), 'We used σ_μ, i as an index of stabilization of estimation weights' [Methods, 'Estimating the stability of estimation weights', Commun Biol 5:1379, p. 8]
```

**Social term (LLM generated):**

```text
w_i(t) = Baseline + Coef_Atyp(t) × Atyp(t−1) + Coef_Sim(t) × Sim(t−1) (Eq. 2; Eq. 11 in the fMRI time-series model, Est_i(t) = (Baseline + Coef_Atyp(t) × Atyp(t−1) + Coef_Sim(t) × Sim(t−1)) × DotNum(t) + ε), where Sim(t−1) is the closeness of the participant's and partner's estimates at trial t−1 relative to their pre-interaction closeness (Eq. 13) and Coef_Sim(t) ~ N(Coef_Sim(t−1) + γ_Sim(t−1), σ_CoefSim) (Eq. 15) [Results p. 4; Methods p. 9]
```

**Social parameter(s):** \$Coef_{Sim}\$ (Similarity coefficient) — how the participant updates estimation weight in response to closeness with partner's estimate in the preceding trial. Negative value = approaching partner. Also $\sigma_{\mu}$ as an index of stabilization modulated by social interaction (reciprocity).

**Social parameter, fitted value:** \$Coef_{Sim}\$ — coefficient for similarity with partner

### Model comparison

- Linear psychophysical model (Eq. 1: Est(t) = w_i * DotNum(t) + epsilon) — won over log-linear by AIC (Supplementary Table 1)
- Log-linear psychophysical model (Eq. 3: Est(t) = w_i * log(DotNum(t)) + epsilon)
- State-space model for sigma estimation (Eqs. 4–7) — fit via MCMC
- Time-series model (Eq. 11 with Eqs. 12–13) — Baseline + Atypicality + Similarity decomposition, fit via MCMC
- For the time-series model, 7 reduced models compared via WAIC (see Supplementary Fig. 5): Null, +Similarity, +Atypicality, +Atypicality+Similarity (full), and variants

**Comparison metric:** AIC (linear vs. log-linear); WAIC (time-series model variants)

**Fitting method:** Individual-level fit via MCMC (rstan); posterior predictive checking performed (Supplementary Fig. 6)

**Fitted data:** Choice behavior (numeric dot estimates)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from time-series model) + PPI (gPPI for RTPJ-DMPFC functional connectivity)

**Analysis type:** ROI (a priori individual ROIs from functional localizer for RTPJ and DMPFC)

**Contrasts:**

- GLM1: Parametric modulation of Sim on RTPJ activity during interaction (Sherif > Asch)
- GLM3: Parametric modulation of Est on DMPFC activity during interaction
- gPPI: RTPJ seed, Sim-modulated connectivity with DMPFC
- Functional localizer: ToM > non-ToM (for ROI definition)

**Key regions:** RTPJ tracked estimation similarity with reciprocating partner; DMPFC tracked estimation output during interaction; RTPJ-DMPFC functional connectivity predicted post-interaction stabilization of psychophysical function (Sherif-type only).

### Peak coordinates (MNI)

Unavailable — not reported as MNI coordinates in main text. Individual ROIs were defined from a functional localizer; group peaks referenced in Supplementary Table 2, which is not accessible. Supplement not available for coordinate extraction.

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / online / behavioral

**Population:** healthy adults

**Sample size:** N = 216 University of Tokyo students (132 men, 84 women; 23.0 +/- 2.1 y), none of whom had taken part in the earlier experiments; pre-registration at https://osf.io/d2f73/.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial — Study 3 (online) was pre-registered (https://osf.io/d2f73/). Studies 1 and 2 were not described as pre-registered.

**Code / repository:** [https://osf.io/d2f73/](https://osf.io/d2f73/)

**Limitations (from the paper):**

- Authors acknowledge: limited to perceptual norms and dot estimation (suggest extending to social/moral norms)
- anonymous interaction without verbal communication limits ecological validity
- computer agents may not fully capture real social dynamics
- the paradigm cannot distinguish informational vs. normative social influence fully.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `coordinates_peak`: LOW — Referred to Supplementary Table 2 for group peaks, supplement not accessible. Individual ROIs used but coordinates not reported in main text.
- `model_family`: MEDIUM — Described as "state-space modeling approach" and "hierarchical local-level model" with MCMC estimation; classified as Bayesian hierarchical state-space model.
- `learning_mode target_type`: MEDIUM — The target is arguably both "world" (perceptual stimulus) and "self" (own psychophysical function); classified primarily as world/joint since the convergence creates a shared norm.

---

Study ID `a1bfd75a72ec23693_s3` · [Open this study on the review website](../index.html#paper/kuroda2022c)
