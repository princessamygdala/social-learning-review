# Müller-Pinzler et al. (2019), Study 1 of 3

**Negativity-bias in forming beliefs about own abilities**

Müller-Pinzler, L., Czekalla, N., Mayer, A. V., Stolz, D. S., Gazzola, V., Keysers, C., Paulus, F. M., & Krach, S. (2019). Negativity-bias in forming beliefs about own abilities. *Scientific Reports*, *9*, 14416. https://doi.org/10.1038/s41598-019-50821-w

2019 · peer-reviewed journal · [DOI: 10.1038/s41598-019-50821-w](https://doi.org/10.1038/s41598-019-50821-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](mullerpinzler2019b.md) · [Study 3](mullerpinzler2019c.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Beliefs about one's own ability are revised more by unfavorable than favorable feedback, and the same asymmetry does not appear when the identical feedback concerns someone else. The bias therefore reflects self-relevance rather than a general tendency to weight bad news more heavily.

**Research question (LLM generated):** Whether people weight negative and positive social-comparison feedback differently when the feedback concerns themselves rather than another person.

**Study focus (LLM generated):** Self-related ability learning and negativity bias: how people update beliefs about their own versus another person's ability from social-comparison performance feedback (Agent-LOOP)

**Task description:** Participants answered cognitive estimation questions (e.g., estimating animals' weights) and, before each trial, rated their expected performance, then received manipulated relative-performance feedback expressed as a percentile against an alleged reference group, in a High Ability and a Low Ability condition. They alternated between performing themselves (Self) and ostensibly observing a co-participant perform (Other), giving four feedback conditions of 25 trials each; the task was private in Experiment 1 and made public in Experiment 3 by telling participants their expectancy ratings were shown to the co-participant.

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

**Agent constellation:** Dyadic-observation [medium confidence] (Design is mixed across the paper's 3 experiments: Experiments 1 and 3 pair participants with a live co-participant who take turns performing the estimation task or passively observing the other's performance/feedback (matches Dyadic-observation: passive observation of one partner within a trial, no back-and-forth exchange), while Experiment 2 removes the live partner entirely and manipulates only audience presence (matches Individual). Coded as Dyadic-observation reflecting the dominant self-vs-other manipulation across the paper, since only one study_id was provided for this multi-experiment paper.)

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Self-efficacy and ability beliefs; Competence and reliability as attributes

**Agent goal:**

- Prediction: Rating the expected percentile performance for the upcoming estimation trial, for oneself or for the other participant (EXP ratings, incentivized up to 6 cents per trial).
- Inference: Inferring the co-participant's cognitive estimation ability in the High and Low Ability categories from their percentile feedback.
- Evaluation: Updating the evaluative belief about one's own estimation ability from signed prediction errors, with separate learning rates for positive and negative PEs (Valence Model).

**Partner type:** human (A real co-participant invited at the same time; participants alternated between performing themselves and allegedly watching the other perform, and feedback for both was shown to both.)

**Setting:** lab

**Stimuli:** Estimation questions (weights of animals, heights of houses), percentile performance feedback (numeric), category cues

### Main results and effect sizes

- Experiment 1 (Agent-LOOP, private; N = 24) had pairs take turns on a cognitive estimation task, rating their expected performance for themselves or for the other person before receiving fixed percentile feedback that made one estimation category appear high-ability and the other low-ability
- Expectation ratings tracked the manipulated ability levels (main effect of ability F(1,22) = 215.26; trial x ability F(24,528) = 31.43) and participants rated their own performance more negatively than the other person's, particularly in the low-ability condition (main effect of agent F(1,22) = 15.24, p = 0.001; agent x ability F(1,22) = 4.65, p = 0.042)
- Model comparison across the two Agent-LOOP experiments selected a Valence Model with separate learning rates for positive and negative prediction errors and separate rates for self and other (protected exceedance probability 0.998, BOR < 0.001), beating both a single-learning-rate model and one that separated the ability conditions instead of the prediction-error valence
- Learning rates showed the negativity bias only for the self: the agent by valence interaction was significant (F(1,22) = 5.49, p = 0.029) with a bias toward negative errors when learning about oneself (alpha_PE- = 0.14 vs alpha_PE+ = 0.12, t(22) = 1.79, p = 0.088) and none when learning about the other person (0.10 vs 0.11, t(22) = -0.71, p = 0.484)
- The winning model captured trial-by-trial belief change within each ability condition (R2 = 0.37 +/- 0.24), and individual valence bias scores predicted where participants' self-expectations ended up (r_part = 0.71)

**Effect sizes:**

- main effect of ability F(1,22) = 215.26; trial x ability F(24,528) = 31.43; main effect of agent F(1,22) = 15.24, p = 0.001; agent x ability F(1,22) = 4.65, p = 0.042; F(1,22) = 5.49, p = 0.029; alpha_PE- = 0.14 vs alpha_PE+ = 0.12, t(22) = 1.79, p = 0.088; 0.10 vs 0.11, t(22) = -0.71, p = 0.484; R2 = 0.37 +/- 0.24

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

**Study design:** experiment (Agent (self vs other, within) and Audience/social context (public vs private, between); High vs Low ability feedback)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (M=23.75 (SD=3.22))

**Sample size:** N = 24 included of 26 recruited (12 female, aged 20-31; M = 23.75, SD = 3.22). University of Luebeck; participants invited in pairs.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A negativity bias (α_PE- > α_PE+) emerged specifically for self vs other learning; the valence bias correlated with self-esteem and, only in the public/audience context, with social anxiety.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The interpretation that self-improvement motives drove the negativity bias is speculative
- participants could not actually improve performance
- alternative factor of reduced task relevance compared to IQ or health feedback could reduce positivity bias
- healthy sample with non-clinical social anxiety levels limits clinical generalizability
- future studies needed to directly test impact of distinctive affective states like embarrassment and motives of self-enhancement or improvement on specific biases in self-related learning
- do not know if the motivation to improve might have driven the individuals' learning behavior

**Future directions (from the paper):**

- Future studies will be needed to directly test the impact of distinctive affective states like embarrassment and motives of self-enhancement or improvement as well as task-related effects on specific biases in self-related learning.
- As our sample consisted of healthy individuals with non-clinical levels of social anxiety, future studies on clinical populations are needed to substantiate this clinically relevant claim.
- Identifying the circumstances under which a preference for negative feedback might be triggered and those that lead to self-improvement vs. consistent negative beliefs, are two interesting avenues for future research.
- We are curious if the observed negativity bias would hold over a variety of self-related performance tasks that suggest an immediate opportunity to improve.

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

Study ID `a3eee84fe04f1d7f6_s1` · [Open this study on the review website](../index.html#paper/mullerpinzler2019a)
