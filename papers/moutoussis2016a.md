# Moutoussis et al. (2016)

**How people use social information to find out what to want in the paradigmatic case of inter-temporal preferences**

Moutoussis, M., Dolan, R. J., & Dayan, P. (2016). How people use social information to find out what to want in the paradigmatic case of inter-temporal preferences. *PLoS Computational Biology, 12*(7), e1004965.

2016 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1004965](https://doi.org/10.1371/journal.pcbi.1004965)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Adolescents, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Shifts toward another person's discount rate were better explained by uncertainty about one's own preference than by noisiness in choosing: those least sure what they wanted moved most, and the decline of contagion with age was accounted for by that uncertainty declining. Social influence on preference can be treated as evidence about one's own tastes rather than as capitulation to someone else's.

**Research question (LLM generated):** Why observing another person's intertemporal choices changes what the observer themselves prefers.

**Study focus (LLM generated):** Social influence learning / preference learning under social influence -- learning about one's own preferences (temporal discounting taste) through observing another's choices

**Task description:** In the Delegated Interpersonal Discounting (DID) task, participants made temporal discounting choices (smaller-sooner vs. larger-later rewards) in Phase 1 to estimate their initial discounting preference (K1). In Phase 2, they learned a simulated peer's discounting preference by predicting the peer's choices and receiving feedback. In Phase 3, they again made choices for themselves and for the other, allowing assessment of preference shift.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's choices (simulated peer's temporal discounting decisions); Source: other |
| Target (learns about) | Own temporal discounting preferences (self's taste for patience); Target: self |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | k̂_s (modal self-preference), u_s (preference uncertainty), σ_r (reference dispersion), τ_o (other-choice temperature), ξ (lapse rate) |
| θ, social parameter | sigma_r |
| Y, fit to | choice behavior (temporal discounting choices across all three phases) |

## Computational level

**Players:** Single agent (participant), single social target (simulated gender-matched peer)

**Agent constellation:** Dyadic-observation (Participant learns the discounting preferences of a single simulated peer by predicting the peer's choices and receiving feedback; the simulated peer's behavior is a fixed generative model that does not respond to the participant, so there is no live back-and-forth exchange.)

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Preference learning; Social cue integration

**Agent goal:**

- Prediction: Predicting which option (smaller-sooner vs larger-later) the named simulated peer would choose on each phase 2 trial, with veridical correct/incorrect feedback until an 8-of-10 criterion.
- Inference: Inferring the simulated peer's discounting parameter K_o, i.e. how patient that person is, from their observed choices.
- Evaluation: Valuing delayed against immediate monetary rewards for oneself, and revising one's own hyperbolic discounting taste (K1 to K3) after exposure to the peer, with the size of the shift predicted by the participant's own taste uncertainty.

**Partner type:** artificial (A simulated gender-matched peer given a typical first name; its choices were generated from a hyperbolic discounting model with K_o set one population SD from the participant's own fitted K1, and feedback on the participant's predictions was veridical with respect to that simulation.)

**Setting:** lab

**Stimuli:** Monetary reward pairs (smaller-sooner vs. larger-later), text-based choices, gender-matched name for simulated other

### Main results and effect sizes

- Main Results:
- The preference-uncertainty (KU) model fit better than the preference-temperature (KT) model: 64% of participants had better log-likelihood under KU (Wilcoxon p = 1.7e-11; BIC difference = 740 over 738 participants)
- Participants shifted preferences toward the other's discounting rate; vast majority shifted toward other without overtaking (consistent with Bayesian updating)
- Preference shift correlated with preference uncertainty (u): partial r(shift, u | sigma_r) = 0.61, p < 1e-30
- Preference shift negatively correlated with reference dispersion (sigma_r): partial r(shift, sigma_r | u) = -0.56, p < 1e-30
- Age negatively correlated with preference shift: r(|m3-m1|, age) = -0.12, p = 0.0021
- Age effect fully mediated by preference uncertainty (u): u declined with age (r = -0.14, p = 7.7e-5); after controlling for u, age partial r for shifting = -0.06, p = 0.11
- Only 4.2% of participants showed strong evidence (BIC > 6) for processes not captured by the main model

**Effect sizes:**

- KU vs KT: BIC difference = 740 (N = 738); 64% of participants favored KU
- Partial r(shift, sigma_r | u) = -0.56
- Partial r(shift, u | sigma_r) = 0.61
- r(K-T correlation in KT model) = 0.55 (abolished under KU: r = -0.03)
- r(|shift|, age) = -0.12
- r(u, age) = -0.14
- Effect size for u difference (patient vs. impatient other): ~0.24
- Effect size for sigma_r difference: ~0.44

### Source and target

- Learning about one's own temporal discounting preferences (taste for patience) from observing a peer's discounting choices. Self-preferences are treated as uncertain beliefs that are updated via Bayesian inference when social evidence becomes available.

## Algorithmic level

**Winning model:** Bayesian uncertainty-relevance preference shift (PS) model: KU backbone (log-normal preference sampling, Eq 3-4) + Bayesian updating of self-preference beliefs using other's choices via reference dispersion (sigma_r). 5 parameters: k_hat_s (modal self-preference), u_s (preference uncertainty), sigma_r (reference dispersion), tau_o (other-choice temperature), xi (lapse rate).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / preference learning

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- k_hat_s (m_s): modal log-discounting preference for self (mean fitted value: population mean m1 = -4.67)
- u_s: preference uncertainty / standard deviation of log(K) belief distribution [S] -- drives social updating (population mean u1: SD = 1.82 for m; u median ~1.19 based on partial results)
- sigma_r [S]: reference dispersion -- width of reference population distribution; quantifies epistemic trust / how relevant the other's preferences are to self (mean fitted = 1.13)
- tau_o: temperature parameter for other-choice predictions (not social per se)
- xi: lapse rate for self-choices (median = 0.015)

**Update rule (LLM generated):**

$$
p(k_s | d_s, d_o) \propto  N(k_s; k_s(d_s), \sigma _s^{2}(d_s)) \cdot  N(k_s; k_o(d_o), 2\sigma _r^{2} + \sigma _o^{2}(d_o))
$$

**Social term (LLM generated):**

```text
The other's choices d_o enter as the likelihood term N(k_s; k̂_o(d_o), 2σ_r² + σ̂_o²(d_o)) (Eq. 5-6), with σ_r 'determining the compactness of the reference class' (p. 7): the smaller σ_r, the more the other's inferred preference k̂_o shifts the self posterior
```

**Social parameter(s):** sigma_r [S] -- reference dispersion parameter quantifying the degree to which the other's preferences are treated as relevant evidence about one's own preferences (epistemic trust); u_s [S] -- preference uncertainty that determines susceptibility to social influence (more uncertain = more shift)

**Social parameter, fitted value:** sigma_r = 1.82 (SD = 1.82)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| KT (preference-temperature) | Hyperbolic discounting + softmax | 2 | BIC, log-likelihood |
| KU (preference-uncertainty) | Hyperbolic discounting + log-normal sampling | 2 | BIC, log-likelihood |
| PS (preference-shift / uncertainty-relevance) | Bayesian belief updating (Gaussian) | 5 | BIC |
| Perturbation model (arbitrary k-shift) | KU + free shift parameter | 3 | BIC |
| KTC model (KT + constant C adjustment) | Hyperbolic + softmax + C | 3 | BIC (in supplement) |

**Comparison metric:** BIC (per-participant), log-likelihood, Wilcoxon signed-rank test across participants

**Fitting method:** individual-level-fit (MCMC with Laplace approximation initial conditions; empirical Bayes priors from population distribution in second pass)

**Fitted data:** choice behavior (temporal discounting choices across all three phases)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (behavioral study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (observing a simulated other's discounting choices whose K was set one SD larger or smaller (more impulsive vs more patient other))

**Field of study:** Psychology

**Method:** behavioral (large community sample)

**Population:** adolescents (14–24)

**Sample size:** N = 738 (from 750 recruited; 5 withdrew, 4 excluded for wellbeing, 3 technical problems); ages 14-24; equal gender distribution; community sample from North London and Cambridgeshire (NSPN cohort)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (preference shift (m3-m1) correlated with taste uncertainty u and reference dispersion sigma_r; participants facing a more patient other were fitted with slightly larger u and smaller sigma_r; declining u mediated the decrease of preference shifting with age)

**Code / repository:** not reported

**Limitations (from the paper):**

- individual variation will be more complex than our simple parametrization allowed"
- authors note 5.4% of participants had very low taste uncertainty and may not have been well-captured
- "one limitation of our experiment is that we have little independent evidence about the value of sigma_r"
- authors acknowledge the slight overall bias toward more patient choices is not fully accounted for
- authors note the need for future studies to "actively manipulate interpersonal context on the basis of specific hypotheses about factors that determine epistemic trust"
- authors acknowledge the cross-sectional (not longitudinal) age design limits causal claims about developmental change in preference malleability

**Future directions (from the paper):**

- manipulate interpersonal context to determine epistemic trust (in/out-group)
- address variation of preference-function structure across individuals
- dissect similarity/relevance parameter via hypothesis-based manipulations
- use longitudinal rather than cross-sectional designs for age effects

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: exact mean fitted values for u_s and sigma_r not reported as single summary statistics; partial information from text (sigma_r mean = 1.13; u mean for patient-other group = 1.27, impatient-other group = 1.11) -- MEDIUM confidence
- wc_guidelines rule 3: rated Partial -- some simulation but no formal simulation study -- MEDIUM confidence
- supplement (S1 Text): described as .DOCX but not available in papers folder; additional analyses (S3 section) referenced but not verified -- LOW confidence for supplement-dependent claims

---

Study ID `a1a7bf1b4dc8e94bb_s1` · [Open this study on the review website](../index.html#paper/moutoussis2016a)
