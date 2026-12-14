# Kuroda et al. (2022), Study 2 of 3

**Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction**

Kuroda, K., Ogura, Y., Ogawa, A., Tamei, T., Ikeda, K., & Kameda, T. (2022). Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction. *Communications Biology*, *5*, 1379. https://doi.org/10.1038/s42003-022-04329-1

2022 · peer-reviewed journal · [DOI: 10.1038/s42003-022-04329-1](https://doi.org/10.1038/s42003-022-04329-1) · [code/repository](https://osf.io/d2f73/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](kuroda2022a.md) · Study 2 · [Study 3](kuroda2022c.md)

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Only a partner who reciprocated influence stabilized the participant's perceptual function; a partner who held their own line did not, despite being equally visible. Right temporoparietal junction tracked trial-by-trial similarity to the reciprocating partner and its coupling with dorsomedial prefrontal cortex predicted how much stabilization followed, implicating mutual influence rather than mere exposure to another view.

**Research question (LLM generated):** Whether the stabilizing effect of social interaction depends on the partner being influenced in return, and what neural process supports it.

**Study focus (LLM generated):** Norm learning / social influence and its neural basis: how reciprocated influence during interaction (RTPJ tracking of similarity, DMPFC tracking of own estimate, RTPJ-DMPFC connectivity) stabilizes the covert psychophysical function

**Task description:** In the scanner, participants performed the dot-estimation task alone (24 trials), then completed two interaction phases (48 trials each) in which they exchanged trial-by-trial estimates with a Sherif-type (reciprocating) or Asch-type (non-reciprocating) computer partner described as another participant, followed by two 24-trial solo phases. Partner order was counterbalanced within subject, and both partners carried a strong built-in underestimation bias (w = 0.61); an independent theory-of-mind localizer defined RTPJ and DMPFC ROIs.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner's dot estimates); social influence via shared estimates after each trial. |
| Target (learns about) | World / self (own psychophysical estimation weight for perceptual stimuli; convergence toward shared perceptual norm). |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | Baseline, Coef_Sim(t), Coef_Atyp(t), γ_Sim(t), γ_Atyp(t) with noise terms σ_Baseline, σ_CoefSim, σ_γSim, σ_CoefAtyp, σ_γAtyp (local linear trend state-space model, Eqs. 11-17); plus σ_obs, i, σ_μ, i from the local-level model |
| θ, social parameter | \$Coef_{Sim}\$ — coefficient for similarity with partner |
| Y, fit to | Choice behavior (numeric dot estimates) |

## Computational level

**Players:** Single agent (participant), dyadic (partner: real participant in Study 1; computer agent described as another participant in Studies 2–3). Study 3: between-subjects 2x2 design (partner type x estimation bias).

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Norm learning; Social cue integration

**Agent goal:**

- Inference: Inferring the number of dots from one's own percept together with the partner's estimate, with RTPJ activity tracking trial-by-trial similarity between own and partner estimates (perspective taking toward the partner).
- Rule acquisition: Acquiring and stabilizing the covert psychophysical function (estimation weight) as a generative rule, indexed by the state-space noise parameter sigma after interaction with each partner type.

**Partner type:** artificial (Two computer agents following programmed estimation rules (Eqs. 8-10), both with a built-in underestimation bias w = 0.61, described to participants as another participant; no participant reported suspicion.)

**Setting:** lab

**Stimuli:** Random colored dots (25–55), numeric estimates displayed after each trial.

### Main results and effect sizes

- The fMRI experiment (28 scanned, 27 analyzed) replaced the human partner with two computer partners, both endowed with a stronger underestimation bias than the average participant (w = 0.61): a reciprocating Sherif-type that adjusted its weights toward the participant's estimates, and a non-reciprocating Asch-type that held its bias fixed
- Both partners pulled participants toward greater underestimation (post-Sherif paired t(27) = 2.35, corrected P = 0.053, d = 0.44; post-Asch t(27) = 3.87, corrected P = 0.002, d = 0.73) with no reliable difference between them (t(27) = 1.55, P = 0.132)
- The partners differed sharply in whether they stabilized the participant's psychophysical function: both improved stability but the reciprocating partner did so far more (Sherif t(27) = 33.78, d = 6.38; Asch t(27) = 4.56, d = 0.86; difference t(27) = 39.56, d = 7.48), so bilateral rather than unilateral influence is what stabilizes a shared perceptual reality
- Time-series decomposition of the estimation weight showed reciprocated concession: greater similarity on the preceding trial made participants move further toward the Sherif partner (mean coefficient -0.06, t(27) = 3.46, P = 0.002) but away from the Asch partner (0.09, t(27) = 3.19, P = 0.004; difference t(27) = 5.46, d = 1.03)
- Right temporoparietal junction (x = 54) tracked trial-by-trial similarity to the partner with the reciprocating Sherif-type (t(27) = 2.63, P = 0.014) but not the Asch-type (t(27) = 0.69, P = 0.495; difference t(27) = 2.25, P = 0.033), whereas dorsomedial prefrontal cortex (x = 8) tracked the participant's own estimation output for both partners equally (t(27) = 2.05 and 2.29; difference P = 0.502)
- RTPJ activity during interaction predicted how stable that individual's function became afterwards for the Sherif partner (robust r = -0.48, P = 0.010) but not the Asch partner (r = -0.07, P = 0.691), and RTPJ-DMPFC functional connectivity showed the same selective pattern (r = -0.74, P < 0.001 versus r = 0.26, P = 0.145)

**Effect sizes:**

- w = 0.61; post-Sherif paired t(27) = 2.35, corrected P = 0.053, d = 0.44; post-Asch t(27) = 3.87, corrected P = 0.002, d = 0.73; t(27) = 1.55, P = 0.132; Sherif t(27) = 33.78, d = 6.38; Asch t(27) = 4.56, d = 0.86; difference t(27) = 39.56, d = 7.48; mean coefficient -0.06, t(27) = 3.46, P = 0.002; 0.09, t(27) = 3.19, P = 0.004; difference t(27) = 5.46, d = 1.03; t(27) = 2.63, P = 0.014; t(27) = 0.69, P = 0.495; difference t(27) = 2.25, P = 0.033; t(27) = 2.05 and 2.29; difference P = 0.502; robust r = -0.48, P = 0.010; r = -0.07, P = 0.691; r = -0.74, P < 0.001 versus r = 0.26, P = 0.145

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (interaction partner / computer agent) [social] |
| Source content | action/policy (partner's dot-number estimates) [social] |
| Target type | world (perceptual stimulus — number of dots) [non-social] |
| Target content | state (psychophysical function / estimation weight calibration) [non-social] |

## Algorithmic level

**Winning model:** Same linear psychophysical function plus hierarchical local-level state-space model of w_i(t) (sigma_mu as stability index), combined with trial-by-trial regression of estimate updating on partner-estimate similarity (Sim) and atypicality (Eqs. 2, 11-13) used as the parametric fMRI regressors.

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

**Sample size:** N = 28 analyzed (30 right-handed University of Tokyo students scanned, 2 excluded for not following instructions; 13 men, 15 women; 22.2 +/- 2.3 y); no overlap with the behavioral or online samples.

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

Study ID `a1bfd75a72ec23693_s2` · [Open this study on the review website](../index.html#paper/kuroda2022b)
