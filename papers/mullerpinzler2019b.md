# Müller-Pinzler et al. (2019), Study 2 of 3

**Negativity-bias in forming beliefs about own abilities**

Müller-Pinzler, L., Czekalla, N., Mayer, A. V., Stolz, D. S., Gazzola, V., Keysers, C., Paulus, F. M., & Krach, S. (2019). Negativity-bias in forming beliefs about own abilities. *Scientific Reports*, *9*, 14416. https://doi.org/10.1038/s41598-019-50821-w

2019 · peer-reviewed journal · [DOI: 10.1038/s41598-019-50821-w](https://doi.org/10.1038/s41598-019-50821-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](mullerpinzler2019a.md) · Study 2 · [Study 3](mullerpinzler2019c.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The asymmetric updating of self-beliefs persisted whether or not an observer was present, so an audience does not create it. What the audience did was amplify it in socially anxious individuals, indicating that publicity acts on individual sensitivity rather than on the updating rule itself.

**Research question (LLM generated):** Whether being observed by another person changes how people update beliefs about their own ability.

**Study focus (LLM generated):** Effect of an observing audience on self-related ability learning and the negativity bias (Audience-LOOP)

**Task description:** Participants performed the same estimation task with manipulated percentile feedback, but only in the Self role (no Other condition), in a High and a Low Ability condition of 30 trials each. They were tested alone and randomly assigned to a Private group or a Public group in which the experimenter sat behind them observing throughout.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; performance feedback (manipulated percentile ranking) on own cognitive estimation performance. Also other (co-participant) in Exp 1 & 3. |
| Target (learns about) | Self; own ability beliefs (cognitive estimation ability). Also other (co-participant's ability) in Exp 1 & 3. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_PE+, α_PE−, 2 initial-value parameters (High/Low Ability) |
| θ, social parameter | alpha_PE+ |
| Y, fit to | choice behavior (performance expectation ratings) |

## Computational level

**Players:** Exp 1 & 3: Multi-agent (dyad), asymmetric (participant + co-participant taking turns); Exp 2: Single agent (participant), no partner (Private vs Public audience manipulation between-subjects)

**Agent constellation:** Individual

**Topic (LLM generated):** Self in the social world; Modulators and contexts of learning; Self-efficacy and ability beliefs; Social presence and audience

**Agent goal:**

- Prediction: Rating one's own expected percentile performance for the upcoming trial in each of the High and Low Ability estimation categories.
- Evaluation: Updating the belief about one's own estimation ability from positive versus negative prediction errors, with the Valence Model (separate alpha_PE+ and alpha_PE-) winning model comparison.

**Partner type:** human (In the Public group the experimenter sat behind the participant and observed throughout, ostensibly to record additional performance characteristics; the Private group was alone. There was no co-participant.)

**Setting:** lab

**Stimuli:** Estimation questions (weights of animals, heights of houses), percentile performance feedback (numeric), category cues

### Main results and effect sizes

- Experiment 2 (Audience-LOOP; N = 61, 30 private and 31 public) removed the other-person condition and instead varied between subjects whether an experimenter sat behind the participant, ostensibly observing performance characteristics the computer could not record
- The negativity bias in self-related learning replicated (main effect of prediction-error valence F(1,57) = 12.64, p = 0.001; private alpha_PE- = 0.10 vs alpha_PE+ = 0.07; public 0.08 vs 0.06) and the Valence Model again outperformed all others (protected exceedance probability > 0.999, BOR < 0.001)
- The audience itself had no effect on anything measured: not on expectation ratings (main effect F(1,57) = 0.09, p = 0.767; audience x ability F(1,57) = 0.15, p = 0.700), not on learning rates overall (F(1,57) = 1.14, p = 0.290), and not on the valence asymmetry (audience x valence F(1,57) = 0.35, p = 0.559)
- Being observed therefore does not shift updating toward negative or positive information as a main effect, which sets up the paper's individual-difference result that the audience matters only for socially anxious participants
- Valence bias scores again predicted final self-expectations in both groups (r_part = 0.78 private, 0.86 public)

**Effect sizes:**

- main effect of prediction-error valence F(1,57) = 12.64, p = 0.001; private alpha_PE- = 0.10 vs alpha_PE+ = 0.07; public 0.08 vs 0.06; main effect F(1,57) = 0.09, p = 0.767; audience x ability F(1,57) = 0.15, p = 0.700; F(1,57) = 1.14, p = 0.290; audience x valence F(1,57) = 0.35, p = 0.559

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (performance feedback percentile) [non-social] |
| Target type | self (own ability beliefs) [non-social] |
| Target content | state (self-efficacy belief / ability estimate) [non-social] |

## Algorithmic level

**Winning model:** Valence Model (Model 3): Rescorla-Wagner delta-rule updating of expectancy ratings with separate learning rates for positive and negative prediction errors (alpha_PE+, alpha_PE-), 4 estimated parameters; sum PSIS-LOO = -495.2, protected exceedance probability > 0.999 (BOR < 0.001).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_PE+(S) [S]: Learning rate for positive PEs about self. Exp 1: M = 0.12, SD = 0.06; Exp 3: M = 0.09, SD = 0.05
- alpha_PE-(S) [S]: Learning rate for negative PEs about self. Exp 1: M = 0.14, SD = 0.09; Exp 3: M = 0.15, SD = 0.10
- alpha_PE+(O): Learning rate for positive PEs about other. Exp 1: M = 0.11, SD = 0.08; Exp 3: M = 0.12, SD = 0.08
- alpha_PE-(O): Learning rate for negative PEs about other. Exp 1: M = 0.10, SD = 0.07; Exp 3: M = 0.11, SD = 0.07
- alpha_PE+ (Exp 2 only): Learning rate for positive PEs. Private: M = 0.07, SD = 0.06; Public: M = 0.06, SD = 0.06
- alpha_PE- (Exp 2 only): Learning rate for negative PEs. Private: M = 0.10, SD = 0.08; Public: M = 0.08, SD = 0.08
- Initial value parameters (IV) for each ability condition (fitted, values not individually reported)

**Update rule (LLM generated):**

```text
Results 'Model selection for computational models of learning behavior' (p. 5) and Supplementary Methods: EXP_{t+1} = EXP_t + α PE_t, while PE_t = FB_t − EXP_t [Unity Model]; the Valence Model uses separate learning rates for positive PEs (α_PE+) vs negative PEs (α_PE−) in the same delta rule
```

**Social parameter(s):** alpha_PE-(S) — learning rate for negative prediction errors about self; captures the self-specific negativity bias in belief updating. The asymmetry alpha_PE-(S) > alpha_PE+(S) indexes the negativity bias when learning about one's own abilities.

**Social parameter, fitted value:** alpha_PE+ = 0.12 (SD = 0.06)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Mean Model (M7) | Mean/baseline | 4 | PSIS-LOO = -2953.6 |
| Unity Model, Self=Other (M1) | Rescorla-Wagner | 5 | PSIS-LOO = -2380.1 |
| Ability Model, Self=Other (M2) | Rescorla-Wagner | 6 | PSIS-LOO = -2336.5 |
| Valence Model, Self=Other (M3) | Rescorla-Wagner | 6 | PSIS-LOO = -2320.5 |
| Unity Model, Self!=Other (M4) | Rescorla-Wagner | 6 | PSIS-LOO = -2376.2 |
| Ability Model, Self!=Other (M5) | Rescorla-Wagner | 8 | PSIS-LOO = -2330.7 |
| Valence Model, Self!=Other (M6) [WINNER] | Rescorla-Wagner | 8 | PSIS-LOO = -2244.8, pxp = 0.998 |
| Mean Model (M4) | Mean/baseline | 2 | PSIS-LOO = -1189.5 |
| Unity Model (M1) | Rescorla-Wagner | 3 | PSIS-LOO = -708.2 |
| Ability Model (M2) | Rescorla-Wagner | 4 | PSIS-LOO = -570.2 |
| Valence Model (M3) [WINNER] | Rescorla-Wagner | 4 | PSIS-LOO = -495.2, pxp > 0.999 |

**Comparison metric:** PSIS-LOO (Pareto-smoothed importance sampling leave-one-out cross-validation) + Bayesian model selection (BMS) with protected exceedance probability (pxp) and Bayesian omnibus risk (BOR)

**Fitting method:** individual-level-fit (Bayesian MCMC via RStan; 3 chains, 2400 post-burn-in samples after 1000 burn-in, thinned by factor 3)

**Fitted data:** choice behavior (performance expectation ratings)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (M=23.75 (SD=3.22))

**Sample size:** N = 61 (Private group n = 30, 20 female, aged 18-32, M = 22.27, SD = 3.01; Public group n = 31, 22 female, aged 19-32, M = 22.58, SD = 2.69). Participants invited alone and randomly assigned.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The interpretation that self-improvement motives drove the negativity bias is speculative
- participants could not actually improve performance
- alternative factor of reduced task relevance compared to IQ or health feedback could reduce positivity bias
- healthy sample with non-clinical social anxiety levels limits clinical generalizability
- future studies needed to directly test impact of distinctive affective states like embarrassment and motives of self-enhancement or improvement on specific biases in self-related learning
- do not know if the motivation to improve might have driven the individuals' learning behavior

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM confidence — alpha_PE-(S) is the key parameter but the paper frames the *difference* (Valence Bias Score) as the social parameter rather than alpha_PE-(S) alone
- learning_mode source type: MEDIUM confidence — learning from manipulated feedback could be categorized as "world" (experimenter-generated) rather than "self"; classified as self because the paper frames it as learning from one's own performance outcomes
- Initial value parameters: MEDIUM confidence — values not individually reported in text, only noted as estimated

## Task figure

![Task figure](../task_figures/a3eee84fe04f1d7f6.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3eee84fe04f1d7f6_s2` · [Open this study on the review website](../index.html#paper/mullerpinzler2019b)
