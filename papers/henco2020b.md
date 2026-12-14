# Henco et al. (2020)

**Aberrant computational mechanisms of social learning and decision-making in schizophrenia and borderline personality disorder**

Henco, L., Diaconescu, A. O., Lahnakoski, J. M., Brandi, M.-L., Hormann, S., Hennings, J., Hasan, A., Papazova, I., Strube, W., Bolis, D., Schilbach, L., & Mathys, C. (2020). Aberrant computational mechanisms of social learning and decision-making in schizophrenia and borderline personality disorder. *PLoS Computational Biology*, *16*(9), e1008162. https://doi.org/10.1371/journal.pcbi.1008162

2020 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1008162](https://doi.org/10.1371/journal.pcbi.1008162) · [code/repository](https://osf.io/8kfph/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Borderline and schizophrenia groups gave more weight to the social cue than controls, and the borderline group in particular updated its estimate of how volatile the world was more readily while updating the underlying probability less. These differences aligned with diagnosis but not with a self-report measure of social anhedonia, so social cue weighting is a candidate computational marker that does not map cleanly onto symptom questionnaires.

**Research question (LLM generated):** Whether learning from a social cue and from non-social outcomes under changing volatility differs across borderline personality disorder, schizophrenia and depression.

**Study focus (LLM generated):** Social learning and decision-making across psychiatric disorders (BPD, SCZ, MDD) -- probabilistic social inference in volatile environments; social cue weighting in decision-making; volatility learning in social vs. non-social domains.

**Task description:** Participants chose between two colored cards to maximize monetary reward over 120 trials. An animated face gazed toward one card before each choice; the gaze's predictive validity and the card's winning probability varied independently across stable and volatile phases.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social: other (animated face gaze direction); Non-social: world (card color outcome) |
| Target (learns about) | Social: other (predictive value/reliability of social gaze cue); Non-social: world (winning probability of cards) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | omega_2card, omega_2gaze, omega_3card, omega_3gaze, z (social weighting), β (decision noise), η (reward weighting) |
| θ, social parameter | omega_2gaze |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single social target (animated face avatar)

**Agent constellation:** Dyadic-observation [medium confidence] (The 'social' partner is an animated gaze-cue avatar with a fixed probabilistic gaze-validity schedule; it does not respond to or interact with the participant (an automated cue system rather than a live interactive agent). Coded as Dyadic-observation as the closest fit to a single non-reciprocating social stimulus; note this paper would also be flagged under the project's eligibility criteria for an automated 'social agent.')

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Source credibility and expertise; Social cue integration; Uncertainty and change; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which of the two colored cards will win on the current trial, given the gaze cue and the card's own winning tendency.
- Inference: Inferring the hidden tendency of the gaze cue to point at the winning card and of the blue card to win, plus the log-volatility of each of those tendencies (parallel HGF hierarchies for social and non-social inputs).

**Partner type:** artificial (An animated face avatar whose gaze shifted toward one card; no real or ostensible human partner, and participants were told the face was only there to make the task more interesting.)

**Setting:** lab

**Stimuli:** Animated face with gaze cues, colored cards (blue/green), binary feedback (correct/wrong), reward values (1-9)

### Main results and effect sizes

- Overall performance difference between groups (F(3,108) = 7.504, p < .001, eta-squared = 0.167): SCZ and BPD performed worse than HC and MDD
- Group x Cue Type interaction for response accuracy (F(3,108) = 4.820, p = .003, eta-squared = 0.108): BPD showed higher accuracy for social cue, HC and MDD for non-social cue
- BPD showed reduced second-level precision weights (learning rates) compared to HC (d = 0.288)
- BPD showed higher third-level precision weights (volatility learning) than all groups (BPD-HC: d = -0.390; BPD-MDD: d = -0.297; BPD-SCZ: d = -0.284)
- Phase x Group interaction for volatility learning (F(3,108) = 5.962, p < .001, eta-squared = 0.071): BPD increased volatility learning more during volatile phases
- Social weighting parameter z: BPD and SCZ showed higher z than HC (BPD-HC: d = -0.847; SCZ-HC: d = -0.691); BPD also higher than MDD (d = -0.818)
- No transdiagnostic association of social anhedonia (ACIPS) with computational parameters (R-squared = 0.009, F(2,106) = 0.477, p = .622)

**Effect sizes:**

- See above (Cohen's d and eta-squared reported inline).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (animated face / gaze cue) [social] |
| Source content | action/policy (gaze direction toward winning card) [social] |
| Target type | world [non-social] |
| Target content | state (probabilistic contingency of card winning & its volatility) [non-social] |

## Algorithmic level

**Winning model:** HGF (3-level) with dual parallel hierarchies (social & non-social) + response model 1 (decision noise modulated by both social and non-social volatility estimates); parameters: omega_2card, omega_2gaze, omega_3card, omega_3gaze, z [S], beta, eta

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Prediction error learning / hierarchical belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega_2card: learning rate for non-social contingency (second level)
- omega_2gaze [S]: learning rate for social contingency (second level)
- omega_3card: learning rate for non-social volatility (third level)
- omega_3gaze [S]: learning rate for social volatility (third level)
- z [S]: social weighting factor -- weight of social vs. non-social prediction precision in decision-making
- beta: inverse decision temperature (constant component)
- eta: reward weighting parameter (linear vs. logarithmic reward weighting) (Mean fitted values reported in S5 Table -- supplement not accessible)

**Update rule (LLM generated):**

```text
Methods, 'Perceptual model', Eqs. 2-5 (p. 6-7): Δμ_i^(k) ∝ ψ_i^(k) δ_{i−1}^(k) (i = 2, 3) (2); ψ_2^(k) = 1 / π_2^(k) (3); q(ψ_2^(k)) = ψ_2^(k) s(μ_2^(k))(1 − s(μ_2^(k))) (4); ψ_3^(k) = π̂_2^(k) / π_3^(k) (5); first level Eq. 1: p(x_1^(t) = 1) = 1 / (1 + exp(−x_2^(t))); two parallel 3-level HGFs (gaze, card) with ω_2card, ω_2gaze, ω_3card, ω_3gaze
```

**Social term (LLM generated):**

```text
Response model Eqs. 6-8 (p. 7): b(t) = w_gaze^(t) μ̂_1, gaze^(t) + w_card^(t) μ̂_1, card^(t) (6); w_gaze^(t) = ζ π̂_1, gaze^(t) / (ζ π̂_1, gaze^(t) + π̂_1, card^(t)) (7); w_card^(t) = π̂_1, card^(t) / (ζ π̂_1, gaze^(t) + π̂_1, card^(t)) (8), 'The constant parameter ζ represents the weight on the precision of the social prediction compared to the precision of the non-social prediction'; decision temperature Eq. 12: γ(t) = β exp(−μ̂_3, card^(t) − μ̂_3, gaze^(t))
```

**Social parameter(s):** z -- social weighting factor representing the propensity to weight social (gaze) over non-social (card) information in decision-making. Also omega_2gaze and omega_3gaze as social-domain learning rates.

**Social parameter, fitted value:** omega_2gaze

### Model comparison

- 1. HGF + Response Model 1 (decision noise ~ both volatilities): PXP = 0.173, XP = 0.914 -- WINNER
- 2. HGF + Response Model 2 (decision noise ~ social volatility): PXP = 0.119, XP = 0.019
- 3. HGF + Response Model 3 (decision noise ~ non-social volatility): PXP = 0.117, XP = 0
- 4. HGF + Response Model 4 (constant decision noise): PXP = 0.117, XP = 0
- 5. Sutton K1 + Response Model 4: PXP = 0.117, XP = 0
- 6. Rescorla-Wagner + Response Model 4: PXP = 0.122, XP = 0.068
- 7. Win-Stay-Lose-Shift: PXP = 0.117, XP = 0
- 8. Random responding: PXP = 0.117, XP = 0

**Comparison metric:** Random-effects Bayesian Model Selection (BMS) using log model evidence (LME); protected exceedance probability (PXP), exceedance probability (XP), expected posterior probability (EXP_R)

**Fitting method:** Individual-level fit (per-participant parameter estimation using HGF toolbox v4.1, TAPAS)

**Fitted data:** Choice behavior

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

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral

**Population:** mixed

**Sample size:** N = 116 (31 HC, 28 MDD, 29 SCZ, 28 BPD); age-matched groups; recruited from Max Planck Institute and university hospitals in Munich

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (HGF parameters fit per participant were compared across diagnostic groups (HC/MDD/SCZ/BPD): BPD and SCZ showed stronger reliance on social predictions (higher zeta), and BPD showed reduced second-level precision weights with exaggerated volatility learning relative to controls.)

**Code / repository:** [https://osf.io/8kfph/](https://osf.io/8kfph/)

**Limitations (from the paper):**

- No non-social control cue to rule out general rather than specifically social information processing differences
- most patients were in psychopharmacological treatment during data acquisition with different degrees of disorder severity and chronicity
- different patient groups were assessed in different clinical centers
- gender imbalance in the SCZ and BPD groups.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | general; source+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (mean fitted values): MEDIUM confidence -- mean posteriors reported only in S5 Table (supplement not accessible); parameter names and roles are clear from main text
- omega_3card recovery: LOW confidence -- authors note this parameter could not be well recovered
- PXP interpretation: MEDIUM confidence -- PXP = 0.173 is low; however XP = 0.914 is high, and the low PXP reflects the conservative correction for chance

## Task figure

![Task figure](../task_figures/a9159d74bfbe6e921.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9159d74bfbe6e921_s1` · [Open this study on the review website](../index.html#paper/henco2020b)
