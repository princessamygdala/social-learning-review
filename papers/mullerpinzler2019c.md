# Müller-Pinzler et al. (2019), Study 3 of 3

**Negativity-bias in forming beliefs about own abilities**

Müller-Pinzler, L., Czekalla, N., Mayer, A. V., Stolz, D. S., Gazzola, V., Keysers, C., Paulus, F. M., & Krach, S. (2019). Negativity-bias in forming beliefs about own abilities. *Scientific Reports*, *9*, 14416. https://doi.org/10.1038/s41598-019-50821-w

2019 · peer-reviewed journal · [DOI: 10.1038/s41598-019-50821-w](https://doi.org/10.1038/s41598-019-50821-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](mullerpinzler2019a.md) · [Study 2](mullerpinzler2019b.md) · Study 3

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The asymmetry replicated and remained confined to learning about oneself. Its robustness across private and public settings suggests it is a stable property of self-related belief updating rather than a reputational strategy.

**Research question (LLM generated):** Whether the self-specific negativity bias in ability beliefs holds when participants know their expectations are visible to another person.

**Study focus (LLM generated):** Replication and extension of the Agent-LOOP negativity bias with publicity introduced minimally, testing whether the audience effect is specific to self-related learning

**Task description:** Participants performed the Agent-LOOP estimation task with manipulated percentile feedback in Self and Other conditions, as in Experiment 1, but were told they had been randomly assigned to a Public group whose expectancy ratings were shown to the other participant, while they could see only the other participant's performance feedback. This introduced being observed without allowing reciprocal observation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; performance feedback (manipulated percentile ranking) on own cognitive estimation performance. Also other (co-participant) in Exp 1 & 3. |
| Target (learns about) | Self; own ability beliefs (cognitive estimation ability). Also other (co-participant's ability) in Exp 1 & 3. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_PE+(Self), α_PE−(Self), α_PE+(Other), α_PE−(Other), 4 initial-value parameters (Agent × Ability condition) |
| θ, social parameter | alpha_PE+ |
| Y, fit to | choice behavior (performance expectation ratings) |

## Computational level

**Players:** Exp 1 & 3: Multi-agent (dyad), asymmetric (participant + co-participant taking turns); Exp 2: Single agent (participant), no partner (Private vs Public audience manipulation between-subjects)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Modulators and contexts of learning; Self-efficacy and ability beliefs; Competence and reliability as attributes; Social presence and audience

**Agent goal:**

- Prediction: Rating the expected percentile performance for the upcoming trial, for oneself or for the co-participant.
- Inference: Inferring the co-participant's cognitive estimation ability from their percentile feedback in the High and Low Ability categories.
- Evaluation: Updating the belief about one's own estimation ability asymmetrically from negative versus positive prediction errors (alpha_PE-(S) = 0.15 vs alpha_PE+(S) = 0.09).

**Partner type:** human (A real co-participant; the participant could see only the other's performance feedback while believing their own expectancy ratings were shown to the other, creating asymmetric observation.)

**Setting:** lab

**Stimuli:** Estimation questions (weights of animals, heights of houses), percentile performance feedback (numeric), category cues

### Main results and effect sizes

- Experiment 3 (Agent-LOOP, public; N = 30) repeated Experiment 1 but introduced publicity minimally, telling participants their expectation ratings would be visible to the other participant rather than seating an observer behind them; debriefing confirmed the manipulation worked, with 38% bothered by being observed against 9% in the private version
- The self-specific negativity bias replicated and strengthened (agent x valence F(1,28) = 15.45, p = 0.001), with a clear bias for the self (alpha_PE- = 0.15 vs alpha_PE+ = 0.09, t(28) = 3.57, p = 0.001) and none for the other person (0.11 vs 0.12, t(28) = -1.35, p = 0.132)
- Combining Experiments 1 and 3 with audience as a between-subjects factor left the agent x valence interaction intact (F(1,50) = 19.01) with no main effect of audience (F(1,50) < 0.01, p = 0.966) and no interaction involving it (all p > 0.125), again indicating publicity does not modulate the bias on average
- Cumulative Bayesian analysis across all three experiments gave extremely strong evidence for a negative valence bias (BF10 = 19081.7, delta = -0.68, 95% CI [-0.41, -0.95]), which survived adopting an informed prior favoring the positivity bias reported elsewhere in the literature (BF10 = 94.4, delta = -0.36)
- Two individual differences shaped the bias: lower self-esteem predicted a stronger negativity bias in self-related learning (r(52) = 0.44, p = 0.001, BF10 = 30.0), and higher trait social anxiety did so only in the public groups (r(58) = -0.39, p = 0.002, BF10 = 14.4) and not the private ones (r(50) = 0.06, p = 0.669, BF10 = 0.2; difference between correlations z = 2.39, p = 0.018), with no equivalent effect on learning about the other person

**Effect sizes:**

- agent x valence F(1,28) = 15.45, p = 0.001; alpha_PE- = 0.15 vs alpha_PE+ = 0.09, t(28) = 3.57, p = 0.001; 0.11 vs 0.12, t(28) = -1.35, p = 0.132; F(1,50) = 19.01; F(1,50) < 0.01, p = 0.966; BF10 = 19081.7, delta = -0.68, 95% CI [-0.41, -0.95]; BF10 = 94.4, delta = -0.36; r(52) = 0.44, p = 0.001, BF10 = 30.0; r(58) = -0.39, p = 0.002, BF10 = 14.4; r(50) = 0.06, p = 0.669, BF10 = 0.2; difference between correlations z = 2.39, p = 0.018

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (performance feedback percentile) [non-social] |
| Target type | self (own ability beliefs) [non-social] |
| Target content | state (self-efficacy belief / ability estimate) [non-social] |

## Algorithmic level

**Winning model:** Valence Model with separate learning rates for Self and Other (Model 6): Rescorla-Wagner delta-rule updating of expectancy ratings with alpha_PE+(S), alpha_PE-(S), alpha_PE+(O), alpha_PE-(O); 8 estimated parameters; sum PSIS-LOO = -2244.8, protected exceedance probability = 0.998 (BOR < 0.001); individual-level R^2 = 0.37 +/- 0.24 with posterior predictive checks reported.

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

**Social term (LLM generated):**

```text
Supplementary Methods: 'Model 6 extended the Valence Model by separate learning rates for oneself (α_PE+(S), α_PE−(S)) and the other person (α_PE+(O), α_PE−(O))' applied in EXP_{t+1} = EXP_t + α PE_t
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

**Sample size:** N = 30 included of 32 recruited (24 female, aged 18-30). University of Luebeck.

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
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM confidence — alpha_PE-(S) is the key parameter but the paper frames the *difference* (Valence Bias Score) as the social parameter rather than alpha_PE-(S) alone
- learning_mode source type: MEDIUM confidence — learning from manipulated feedback could be categorized as "world" (experimenter-generated) rather than "self"; classified as self because the paper frames it as learning from one's own performance outcomes
- Initial value parameters: MEDIUM confidence — values not individually reported in text, only noted as estimated

## Task figure

![Task figure](../task_figures/a3eee84fe04f1d7f6.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3eee84fe04f1d7f6_s3` · [Open this study on the review website](../index.html#paper/mullerpinzler2019c)
