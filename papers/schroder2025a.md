# Schröder et al. (2025)

**Initial expectations and confidence affect the formation of novel self-beliefs and their revision**

Schröder, A., Czekalla, N., Mayer, A. V., Zhang, L., Stolz, D. S., Korn, C. W., Diekelmann, S., Luebber, F., Paulus, F. M., Müller-Pinzler, L., & Krach, S. (2025). Initial expectations and confidence affect the formation of novel self-beliefs and their revision. *Open Mind: Discoveries in Cognitive Science*, *9*, 1576–1596. https://doi.org/10.1162/OPMI.a.36

2025 · peer-reviewed journal · [DOI: 10.1162/OPMI.a.36](https://doi.org/10.1162/OPMI.a.36) · [code/repository](https://osf.io/8x4vp/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When forming a new belief about their own ability, participants gave more weight to worse-than-expected feedback than to better-than-expected feedback, a bias absent when the belief concerned another person, and people with lower initial expectations showed it most. Once a belief was established, and particularly once confidence in it had grown, contradicting evidence produced much less revision, so early feedback has a lasting advantage over later correction.

**Research question (LLM generated):** How beliefs about one's own ability are formed from comparative performance feedback, and whether those beliefs are revised when the feedback later reverses.

**Study focus (LLM generated):** Self-belief formation and revision; how initial expectations and confidence shape biased learning from performance feedback about self and others (confirmation bias in belief updating).

**Task description:** In the Learning of Own Performance (LOOP) task, participants estimate attributes of objects (heights, weights, quantities, distances) and receive manipulated percentile-rank feedback about their own or another person's performance relative to a reference group. In session T1, feedback is predominantly positive or negative by category to establish novel ability beliefs; in session T2, feedback contingencies reverse to probe belief revision.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (social comparison feedback from reference group); percentile-rank performance feedback. Source: other/world (experimenter-delivered social comparison). |
| Target (learns about) | Self (own estimation ability beliefs) and other (another person's estimation ability beliefs). Target: self / other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self/PE+/T1, α_self/PE−/T1, α_other/PE+/T1, α_other/PE−/T1, α_self/PE+/T2, α_self/PE−/T2, α_other/PE+/T2, α_other/PE−/T2, w_T1, w_T2, SV_self/high/T1, SV_self/low/T1, SV_other/high/T1, SV_other/low/T1, SV_self/high/T2, SV_self/low/T2, SV_other/high/T2, SV_other/low/T2 |
| θ, social parameter | α_{self/PE+/T1} |
| Y, fit to | choice behavior (performance expectation ratings) |

## Computational level

**Players:** Single agent (participant), dyadic (another participant or confederate observed but no direct interaction)

**Agent constellation:** Dyadic-observation (Participants were invited in pairs (or paired with a trained confederate) and took turns either performing the estimation task themselves (Self) or passively observing the other person perform it (Other); no direct interaction or exchange occurs between the pair.)

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Advice, instruction and communicated information; Modulators and contexts of learning; Learning strategies, modalities and selection; Uncertainty and change; Self-efficacy and ability beliefs; Competence and reliability as attributes; Evaluative feedback from an agent; Uncertainty and change; Confidence and information weighting

**Agent goal:**

- Prediction: Rating, before each trial, the expected percentile performance of oneself or of the other person ('Tom') in the current estimation category, with payment tied to the accuracy of that expectation.
- Inference: Inferring one's own and the other person's ability in each estimation category (heights, weights, quantities, distances) from percentile feedback relative to a reference group.

**Partner type:** human (A second participant invited in the same session, or a trained confederate when no second participant was available; observed performing the estimation task but never interacted with directly.)

**Setting:** lab

**Stimuli:** Estimation questions (heights, weights, quantities, distances), percentile-rank performance feedback, confidence rating scales

**Keywords:** belief formation, belief revision, social learning, computational modeling, confirmation bias, confidence

### Main results and effect sizes

- Self-specific negativity bias during belief formation at T1: negative PEs led to greater updates than positive PEs for self (interaction Agent x PE-Valence x Session: β = 0.07, 95% CI [0.01; 0.13])
- Lower initial self-expectations linked to more negatively biased belief formation (ρ = 0.23, p_FDR = .035)
- Confidence increased with learning during T1 (post T1 vs. pre T1: β = 11.15, 95% CI [8.08; 14.23])
- Learning rates at T2 greatly reduced vs. T1 (main effect Session: β = −0.16, 95% CI [−0.19, −0.12])
- Higher pre-T2 confidence linked to less belief revision (ρ = −0.27, p_FDR = .012)
- Confirmatory bias in revision: lower initial expectations at T2 predicted more negatively biased updating for both self and other

**Effect sizes:**

- Interaction Agent x PE-Valence x Session: β = 0.07, 95% CI [0.01; 0.13], t(490) = 2.15
- Self negativity bias T1: α_Self/PE+ vs α_Self/PE−: t(490) = −6.08, p_Tukey < .001
- Main effect Agent on valence bias: β = 0.25, 95% CI [0.17; 0.33], t(98) = 5.96
- Main effect Session on learning rates: β = −0.16, 95% CI [−0.19, −0.12], t(358.23) = −8.23
- Initial expectation x self valence bias T1: ρ = 0.23, 95% CI [0.03; 0.41]
- Confidence post T1 vs pre T1: β = 11.15, 95% CI [8.08; 14.23], t(1401) = 7.12
- Pre-T2 confidence x self learning rate T2: ρ = −0.27, 95% CI [−0.44; −0.07]
- Pre-T2 confidence x learning rate change T1-T2 (self): ρ = 0.31, 95% CI [0.12; 0.48]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (experimenter/reference group providing social comparison feedback) [social] |
| Source content | outcome (performance feedback percentile) [non-social] |
| Target type | self / other (another participant) [social] |
| Target content | state (mental state; ability belief about cognitive estimation performance) [social] |

## Algorithmic level

**Winning model:** Extended Valence Model (M7): EXP_{s, a, b, t+1} = EXP_{s, a, b, t} + α_{s, a, v} * PE_{s, a, b, t} * (1 − w_s * ND); separate α for PE+/PE− x Self/Other x T1/T2; weighting factor w per session discounting extreme feedback; 4 starting values per session. (18 parameters total: 8 α [4 per session x 2 sessions], 2 w, 8 SV)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_{self/PE+/T1} [S]: Learning rate for positive PEs, self, session T1 (mean not reported individually)
- α_{self/PE−/T1} [S]: Learning rate for negative PEs, self, session T1
- α_{other/PE+/T1} [S]: Learning rate for positive PEs, other, session T1
- α_{other/PE−/T1} [S]: Learning rate for negative PEs, other, session T1
- α_{self/PE+/T2} [S]: Learning rate for positive PEs, self, session T2
- α_{self/PE−/T2} [S]: Learning rate for negative PEs, self, session T2
- α_{other/PE+/T2} [S]: Learning rate for positive PEs, other, session T2
- α_{other/PE−/T2} [S]: Learning rate for negative PEs, other, session T2
- w_{T1}: Weighting factor for normal distribution-based feedback discounting, session T1
- w_{T2}: Weighting factor for normal distribution-based feedback discounting, session T2
- SV_{self/high/T1}, SV_{self/low/T1}, SV_{other/high/T1}, SV_{other/low/T1}: Starting values (initial expectations), session T1
- SV_{self/high/T2}, SV_{self/low/T2}, SV_{other/high/T2}, SV_{other/low/T2}: Starting values (initial expectations), session T2  Note: Individual mean fitted parameter values are not reported in main text or supplement. Valence bias scores are reported (Self T1: M = −0.14, SD = 0.27; Other T1: M = 0.11, SD = 0.29; Self T2: M = −0.11, SD = 0.41; Other T2: M = 0.14, SD = 0.32).

**Update rule (LLM generated):**

$$
EXP_{s,a,b,t+1} = EXP_{s,a,b,t} + \alpha _{s,a,v} \cdot  PE_{s,a,b,t} (1 - w_s ND)
$$

**Social term (LLM generated):**

```text
α_{s, a, v} in Eq. 3, where 'a' indexes the Agent condition (Self vs. Other): separate learning rates for updating beliefs about own versus the other participant's performance from performance feedback (Methods, p. 1584)
```

**Social parameter(s):** α_{self/PE+} and α_{self/PE−} [S] — self-related learning rates that capture self-specific biases in processing social performance feedback; α_{other/PE+} and α_{other/PE−} [S] — other-related learning rates. The difference between self and other learning rates reveals the self-specific negativity bias.

**Social parameter, fitted value:** α_{self/PE+/T1}

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Unity Model (M1) | Rescorla-Wagner | 10 | PSIS-LOO + BMS |
| Ability Model (M2) | Rescorla-Wagner | 12 | PSIS-LOO + BMS |
| Valence Model (M3) | Rescorla-Wagner | 12 | PSIS-LOO + BMS |
| Unity Model T1≠T2 (M4) | Rescorla-Wagner | 12 | PSIS-LOO + BMS |
| Ability Model T1≠T2 (M5) | Rescorla-Wagner | 16 | PSIS-LOO + BMS |
| Valence Model T1≠T2 (M6) | Rescorla-Wagner | 16 | PSIS-LOO + BMS |
| Extended Valence Model (M7) [WINNING] | Rescorla-Wagner | 18 | PSIS-LOO + BMS |
| Expectation Model (M8) | Rescorla-Wagner | 24 | PSIS-LOO + BMS |
| Mean Model (M9) | Descriptive (mean) | 8 | PSIS-LOO + BMS |

**Comparison metric:** PSIS-LOO (Pareto-smoothed importance sampling leave-one-out cross-validation) + Bayesian Model Selection (protected exceedance probability)

**Fitting method:** individual-level-fit (MCMC sampling via RStan; 3 chains, 3400 samples per chain with 1000 burn-in, thinned by factor 3)

**Fitted data:** choice behavior (performance expectation ratings)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (manipulated performance-feedback valence (High vs Low ability conditions) with reversed feedback contingencies at T2 (belief revision); Self vs Other agent)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (18–31)

**Sample size:** N = 99 (from two pooled studies: n1 = 40, n2 = 62; 3 excluded from original 102; 79 females; ages 18–31, M = 22.49, SD = 2.82)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Lower initial expectations were linked to a more negative self-related valence bias, learning rates were lower at T2 than T1, and higher learning rates correlated with higher confidence.)

**Code / repository:** [https://osf.io/8x4vp/](https://osf.io/8x4vp/)

**Limitations (from the paper):**

- Authors note the use of "somewhat artificial belief domains" to avoid confounds from emotionally or motivationally charged domains
- they discuss that estimation abilities have "little impact on everyday life"
- they note that RStan scripts are available only upon request rather than publicly shared
- they acknowledge that the negativity bias during belief revision did not reach statistical significance for the self-other interaction at T2.

**Future directions (from the paper):**

- Interventions that target metacognitive aspects, such as confidence in belief accuracy, may be essential for promoting belief revision.
- Enhancing the flexibility of belief updating by decoupling new learning experiences from rigid initial beliefs may thus be key to improving adaptive cognitive processes.
- Our findings may inform interventions aimed at modifying maladaptive beliefs, particularly in disorders such as major depressive disorder, where negative schemas and pessimistic belief updating are central features.
- A deeper understanding of how expectation and confidence shape belief formation and revision processes may inform both theory and intervention across domains, from education and politics to mental health.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence — individual mean fitted α and w values not reported; only group-level LME results and valence bias score distributions given
- learning_mode source type: MEDIUM confidence — feedback is delivered by the experimenter but framed as social comparison (percentile relative to reference group); classified as social source but could be debated
- limitations_reported: MEDIUM confidence — no explicit limitations section; limitations inferred from discussion language

---

Study ID `a9586876f56b22b88_s1` · [Open this study on the review website](../index.html#paper/schroder2025a)
