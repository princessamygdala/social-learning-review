# Kuroda et al. (2022), Study 1 of 3

**Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction**

Kuroda, K., Ogura, Y., Ogawa, A., Tamei, T., Ikeda, K., & Kameda, T. (2022). Behavioral and neuro-cognitive bases for emergence of norms and socially shared realities via dynamic interaction. *Communications Biology*, *5*, 1379. https://doi.org/10.1038/s42003-022-04329-1

2022 · peer-reviewed journal · [DOI: 10.1038/s42003-022-04329-1](https://doi.org/10.1038/s42003-022-04329-1) · [code/repository](https://osf.io/d2f73/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](kuroda2022b.md) · [Study 3](kuroda2022c.md)

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Simply seeing a partner's estimate made the two participants' underlying perceptual mappings converge and made each person's own mapping more stable across trials, even though nobody learned what the right answer was. A shared reality can form from mutual influence alone and it alters the covert perceptual function, not just the answer that gets reported.

**Research question (LLM generated):** Whether two people who exchange judgments without any accuracy feedback converge on a shared way of perceiving, and whether interaction stabilizes their private judgment.

**Study focus (LLM generated):** Norm learning / emergence of a socially shared perceptual reality through genuine bilateral dyadic interaction

**Task description:** Participants viewed 25-55 randomly sized dots for 0.8 s and typed an estimate of their number, with no accuracy feedback, across three phases (16 solo trials, 144 interaction trials, 16 solo trials). In the interaction phase, pair-condition participants sat behind a partition with an anonymous partner, estimated the same dot arrays independently and then saw both estimates for 5 s each trial, while individual-condition participants repeated the task alone as a control.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (partner's dot estimates); social influence via shared estimates after each trial. |
| Target (learns about) | World / self (own psychophysical estimation weight for perceptual stimuli; convergence toward shared perceptual norm). |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | σ_obs, i (observation noise), σ_μ, i (system noise; stability index) of the hierarchical local-level state-space model on the estimation weight w_i(t) |
| θ, social parameter | \$Coef_{Sim}\$ — coefficient for similarity with partner |
| Y, fit to | Choice behavior (numeric dot estimates) |

## Computational level

**Players:** Single agent (participant), dyadic (partner: real participant in Study 1; computer agent described as another participant in Studies 2–3). Study 3: between-subjects 2x2 design (partner type x estimation bias).

**Agent constellation:** Dyadic-interactive (Participants are paired with a partner (a real co-participant in the laboratory behavioral study; a programmed computer agent described as another participant in the fMRI and online studies) in a dot-estimation task where both sides estimate independently and then see each other's estimates every trial, with subsequent trial-by-trial reciprocal adjustment (especially in the Sherif-type/reciprocating condition) -- a live, bidirectional two-agent exchange, even though one 'partner' role is computer-simulated across most studies.)

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Norm learning; Social cue integration

**Agent goal:**

- Inference: Inferring the number of dots in the briefly presented array from one's own percept together with the partner's reported estimate on the preceding trial.
- Rule acquisition: Acquiring a shared generative rule, the covert psychophysical function (estimation weight w mapping true dot number onto the reported estimate), which converges within pairs and stabilizes within individuals after interaction.

**Partner type:** human (Real co-participant seated behind a partition, anonymous, no verbal communication; 21 real pairs in the pair condition.)

**Setting:** lab

**Stimuli:** Random colored dots (25–55), numeric estimates displayed after each trial.

### Main results and effect sizes

- The laboratory behavioral experiment (N = 63; 42 in pairs, 21 alone) had participants estimate the number of dots in a briefly presented display, with pairs seeing the same displays and exchanging estimates in Phase 2 but never being asked to agree, and never receiving accuracy feedback
- A linear psychophysical model fitted per participant gave an estimation weight w, and participants underestimated at baseline (M = 0.915, t(41) = 2.75, P = 0.009, d = 0.42), a bias they retained after interacting (M = 0.912, t(41) = 3.08, P = 0.004)
- Interaction converged the covert psychophysical functions of paired individuals: the absolute difference between partners' estimation weights fell from Phase 1 to Phase 3 (paired t(20) = 2.81, P = 0.011, d = 0.61), and although shuffled non-partners also showed a small decrease from the large sample (t(839) = 3.03, d = 0.10), the real pairs' decrease was larger (Welch t(21.2) = 2.27, P = 0.034, d = 0.49)
- Interaction also stabilized each individual's function, indexed by the system noise of a state-space model: sigma fell sharply in the pair condition (paired t(41) = 34.86, d = 5.38) and rose in the individual condition (t(20) = -31.37, d = 6.85), a large between-condition difference (Welch t(42.4) = 46.02, d = 12.18)
- Stabilization was functional rather than merely a reduction in variability: participants whose functions stabilized more also improved at rank-ordering the stimuli (robust r = -0.39, P = 0.011), so interaction can improve accuracy of ordering even while the numerical underestimation bias persists

**Effect sizes:**

- M = 0.915, t(41) = 2.75, P = 0.009, d = 0.42; M = 0.912, t(41) = 3.08, P = 0.004; paired t(20) = 2.81, P = 0.011, d = 0.61; t(839) = 3.03, d = 0.10; Welch t(21.2) = 2.27, P = 0.034, d = 0.49; paired t(41) = 34.86, d = 5.38; t(20) = -31.37, d = 6.85; Welch t(42.4) = 46.02, d = 12.18; robust r = -0.39, P = 0.011

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (interaction partner / computer agent) [social] |
| Source content | action/policy (partner's dot-number estimates) [social] |
| Target type | world (perceptual stimulus — number of dots) [non-social] |
| Target content | state (psychophysical function / estimation weight calibration) [non-social] |

## Algorithmic level

**Winning model:** Linear psychophysical model Est_i(t) = w_i x DotNum(t) + eps (outperformed the log-linear model by AIC), with estimation weights fitted per phase by maximum likelihood and their trial-to-trial stability quantified by a hierarchical local-level state-space model (observation noise sigma_obs, i; system noise sigma_mu, i as the stabilization index).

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

**Key regions:** mPFC, dmPFC, TPJ

### Peak coordinates (MNI)

Unavailable — not reported as MNI coordinates in main text. Individual ROIs were defined from a functional localizer; group peaks referenced in Supplementary Table 2, which is not accessible. Supplement not available for coordinate extraction.

## Study methodology, limitations and future directions

**Study design:** experiment (interaction type (Sherif-type reciprocal vs Asch-type unresponsive computer partner); pair vs individual condition; under- vs over-estimating partner (online study))

**Field of study:** Neuroscience

**Method:** fMRI (Study 2), behavioral (Studies 1 and 3; Study 3 was online).

**Population:** healthy adults

**Sample size:** N = 63 University of Tokyo students; pair condition n = 42 (27 men, 15 women; 21.2 +/- 1.0 y), individual control condition n = 21 (14 men, 7 women; 22.0 +/- 1.7 y). Sample size set by power analysis; no overlap with the fMRI or online samples.

**Publication type:** peer-reviewed journal

**Preregistered:** Partial — Study 3 (online) was pre-registered (https://osf.io/d2f73/). Studies 1 and 2 were not described as pre-registered.

**Role of modeling:** outcome / biomarker (sigma decreased more (covert psychophysical function more stable) after Sherif-type reciprocal than Asch-type interaction and in pair vs individual condition; Sim coefficient negative (reciprocal concession) with Sherif, positive with Asch; RTPJ activity tracked Sim and predicted post-interaction sigma)

**Code / repository:** [https://osf.io/d2f73/](https://osf.io/d2f73/)

**Limitations (from the paper):**

- Authors acknowledge: limited to perceptual norms and dot estimation (suggest extending to social/moral norms)
- anonymous interaction without verbal communication limits ecological validity
- computer agents may not fully capture real social dynamics
- the paradigm cannot distinguish informational vs. normative social influence fully.

**Future directions (from the paper):**

- Exploring the applicability of the computational approach (used here to study perceptual norms) to more social norms (about shared values and morals), while focusing on the formation of shared generative models, could be a promising way to better understand emerging problems in our digitally connected but often morally divided world.
- Investigating collective decision-making accuracy from this perspective appears to be a promising approach.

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

Study ID `a1bfd75a72ec23693_s1` · [Open this study on the review website](../index.html#paper/kuroda2022a)
