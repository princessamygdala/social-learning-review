# Lengersdorff et al. (2020)

**When implicit prosociality trumps selfishness: The neural valuation system underpins more optimal choices when learning to avoid harm to others than to oneself**

Lengersdorff, L. L., Wagner, I. C., Lockwood, P. L., & Lamm, C. (2020). When implicit prosociality trumps selfishness: The neural valuation system underpins more optimal choices when learning to avoid harm to others than to oneself. *The Journal of Neuroscience*, *40*(38), 7286–7299. https://doi.org/10.1523/JNEUROSCI.0842-20.2020

2020 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.0842-20.2020](https://doi.org/10.1523/JNEUROSCI.0842-20.2020) · [code/repository](https://osf.io/h9txe/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants avoided harm to a confederate more reliably than harm to themselves, and this came from being more sensitive to learned values when acting for the other rather than from learning faster. Valuation cortex, coupled with the temporoparietal junction, carried the difference, placing implicit prosociality at the point where learned values are converted into choice.

**Research question (LLM generated):** Whether people learn to avoid painful outcomes more effectively when the pain would fall on someone else than on themselves.

**Study focus (LLM generated):** Prosocial learning; harm avoidance learning for self vs. other

**Task description:** Participants chose between two abstract symbols on each trial to avoid painful electrical stimulation delivered to themselves (Self condition) or to a confederate (Other condition); one symbol had a 70% chance of no pain, the other 30%. Three blocks of 16 trials per condition (96 total trials) were completed in alternating order inside an fMRI scanner.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (painful vs. non-painful electrical stimulation) |
| Target (learns about) | Other (confederate) in prosocial condition; self in self-relevant condition; harm avoidance — which symbol minimizes pain probability |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+, α−, β_Self, β_Other |
| θ, social parameter | β_Self |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (male confederate partner)

**Agent constellation:** Dyadic-interactive [medium confidence] (A single male confederate is physically present (seated by the scanner) as the target of Other-block choices, but the paper explicitly states the confederate did not actually participate in/respond to the task (deception); passive single social target, no live exchange.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Harm and harm avoidance; Prosocial and altruistic learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is less likely (30% versus 70%) to be followed by painful stimulation, for the current recipient.
- Evaluation: Valuing the two choice alternatives; the winning model attributes better prosocial performance to greater sensitivity to the subjective value difference between alternatives when the other person is at risk.
- Action / policy: Choosing the symbol that minimizes the probability of pain for the current recipient on each of 96 trials.

**Partner type:** human (A male confederate presented as another participant, who was introduced to the participant and to whom the painful stimulation in the Other condition was ostensibly delivered.)

**Setting:** lab

**Stimuli:** Abstract symbols (pairs), color-coded arrows (red = pain, blue = no pain), electrical stimulation, photographs of confederate with neutral/painful facial expressions

**Keywords:** computational modeling, empathy, fMRI, learning, prosocial behavior, valuation

### Main results and effect sizes

- Main Results:
- Participants made significantly more optimal choices for Other than Self (GLMM: β = 0.099, χ² = 5.78, p = .016)
- Optimal choices increased over trials (β = 0.108, χ² = 55.92, p < .001)
- Winning model: higher inverse temperature (value sensitivity) for Other than Self (95% HDI of μ_β, Other − μ_β, Self = [0.03, 0.29]; transformed difference = 0.80 [0.11, 1.54])
- Difference in optimal choices fully mediated by value sensitivity (indirect effect = 0.059, 95% BCa-CI = [0.044, 0.077]; direct effect non-significant p = .666)
- Correlation between difference in optimal choices and difference in value sensitivity (r = 0.476, p < .001)
- Emotional contagion positively predicted prosocial value sensitivity difference (standardized β = 0.43, SE = 0.12, t(81) = 3.614, p < .001)
- Proximal responsivity negatively predicted prosocial value sensitivity difference (standardized β = −0.36, SE = 0.13, t(81) = −2.735, p = .008)
- QCAE subscales explained significant variance in β_Other − β_Self (R² = 0.183, F(5,81) = 3.62, p = .005)
- vmPFC value difference signal correlated with β_Other − β_Self at individual level (whole-brain correlation)
- vmPFC showed increased connectivity with rTPJ during Other vs. Self choices (gPPI; cluster peak: 46, −64, 20, z = 4.47)
- Posterior predictive check correlations: self r = 0.757 [0.678, 0.831]; other r = 0.796 [0.721, 0.867]

**Effect sizes:**

- Main Results:
- Participants made significantly more optimal choices for Other than Self (GLMM: β = 0.099, χ² = 5.78, p = .016)
- Optimal choices increased over trials (β = 0.108, χ² = 55.92, p < .001)
- Winning model: higher inverse temperature (value sensitivity) for Other than Self (95% HDI of μ_β, Other − μ_β, Self = [0.03, 0.29]; transformed difference = 0.80 [0.11, 1.54])
- Difference in optimal choices fully mediated by value sensitivity (indirect effect = 0.059, 95% BCa-CI = [0.044, 0.077]; direct effect non-significant p = .666)
- Correlation between difference in optimal choices and difference in value sensitivity (r = 0.476, p < .001)
- Emotional contagion positively predicted prosocial value sensitivity difference (standardized β = 0.43, SE = 0.12, t(81) = 3.614, p < .001)
- Proximal responsivity negatively predicted prosocial value sensitivity difference (standardized β = −0.36, SE = 0.13, t(81) = −2.735, p = .008)
- QCAE subscales explained significant variance in β_Other − β_Self (R² = 0.183, F(5,81) = 3.62, p = .005)
- vmPFC value difference signal correlated with β_Other − β_Self at individual level (whole-brain correlation)
- vmPFC showed increased connectivity with rTPJ during Other vs. Self choices (gPPI; cluster peak: 46, −64, 20, z = 4.47)
- Posterior predictive check correlations: self r = 0.757 [0.678, 0.831]; other r = 0.796 [0.721, 0.867]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome [non-social] |
| Target type | other (confederate) — in the prosocial condition [social] |
| Target content | outcome (harm avoidance) [social/non-social] |

## Algorithmic level

**Winning model:** RW with outcome-specific learning rates (α+, α−) and condition-specific inverse temperature (β_Self, β_Other)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+ (learning rate for positive outcomes / no-pain): μ = 0.37 [0.26, 0.49] (transformed), logit-scale μ = −0.53 [−1.04, −0.01]
- α− (learning rate for negative outcomes / pain): μ = 0.14 [0.10, 0.18] (transformed), logit-scale μ = −1.83 [−2.19, −1.46]
- β_Self [S] (inverse temperature / value sensitivity for self-relevant learning): μ = 4.73 [3.27, 6.33] (transformed), log-scale μ = 1.54 [1.20, 1.86]
- β_Other [S] (inverse temperature / value sensitivity for prosocial learning): μ = 5.53 [3.82, 7.39] (transformed), log-scale μ = 1.70 [1.36, 2.02]
- μ_β, Other − μ_β, Self = 0.16 [0.03, 0.29] (log-scale); 0.80 [0.11, 1.54] (transformed)

**Update rule (LLM generated):**

```text
V_A, t+1 = V_A, t + α(R_t − V_A, t), where V_A, t is the value of the chosen symbol A in trial t and R_t is 1 for positive outcomes/'no pain' and 0 for negative outcomes/'pain'; P(choice_t = A | V_A, t, V_B, t) = 1 / (1 + e^(−β(V_A, t − V_B, t))) (Materials and Methods, 'Models for valuation' and 'Models for outcome evaluation', pp. 7289–7290; winning model M4.2 with α+, α− and β_Self, β_Other)
```

**Social term (LLM generated):**

```text
β_Self and β_Other: the softmax P(choice_t = A | V_A, t, V_B, t) = 1 / (1 + e^(−β(V_A, t − V_B, t))) is evaluated with a condition-specific inverse temperature for self-relevant vs prosocial (other-directed pain) learning (Materials and Methods, 'Models for valuation', p. 7289; written in prose, no separate numbered equation)
```

**Social parameter(s):** β_Other — inverse temperature (value sensitivity) parameter specific to prosocial learning; significantly higher than β_Self, indicating participants were more sensitive to value differences when choosing for another person.

**Social parameter, fitted value:** β_Self = 4.73 (range 3.27–6.33)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M0 | Rescorla-Wagner | 2 | BF (mixture model) |
| M1 | Rescorla-Wagner | 3 | BF (mixture model) |
| M2.1 | Rescorla-Wagner | 4 | BF (mixture model) |
| M2.2 | Rescorla-Wagner | 4 | BF (mixture model) |
| M3.1 | Rescorla-Wagner | 4 | BF (mixture model) |
| M3.2 | Rescorla-Wagner | 4 | BF (mixture model) |
| M4.1 | Rescorla-Wagner | 4 | BF (mixture model) |
| M4.2 (winning) | Rescorla-Wagner | 4 | BF (mixture model) |
| M5.1 | Rescorla-Wagner | 5 | BF (mixture model) |
| M5.2 | Rescorla-Wagner | 5 | BF (mixture model) |
| M6.1 | Rescorla-Wagner | 5 | BF (mixture model) |
| M6.2 | Rescorla-Wagner | 5 | BF (mixture model) |

**Comparison metric:** Bayes Factors (via mixture model approach; Kamary et al., 2014)

**Fitting method:** individual-level-fit (hierarchical Bayesian modeling with MCMC via STAN)

**Fitted data:** choice behavior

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + PPI (generalized psychophysiological interaction)

**Analysis type:** whole-brain

**Contrasts:**

- ΔValue (value of chosen − unchosen symbol) parametric modulator during choice phase → vmPFC, subgenual ACC, precuneus, bilateral MTG
- Correlation of [ΔValue, Other − ΔValue, Self] with [β_Other − β_Self] → vmPFC, precuneus, left angular gyrus
- gPPI: vmPFC connectivity, Other > Self → rTPJ (right middle temporal gyrus/angular gyrus)
- Positive > Negative outcomes → ventral striatum, vmPFC
- Negative > Positive outcomes → bilateral AI, AMCC, supramarginal gyrus
- (Negative − Positive)_Self > (Negative − Positive)_Other → bilateral AI, AMCC (stronger self-relevant aversive responses)
- Prediction errors during prosocial > self-relevant → bilateral dorsomedial PFC, right orbitofrontal cortex

**Key regions:** vmPFC, mPFC, dmPFC, OFC, ACC, sgACC, TPJ, AI, precuneus

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, vmPFC, STS, hippocampus, TPJ, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| L/R precuneus | 4 | −52 | 18 |
| L/R superior frontal gyrus, medial orbital (vmPFC) | 0 | 58 | −6 |
| L middle temporal gyrus | −62 | −32 | 2 |
| R superior temporal gyrus | 60 | −26 | 2 |
| R fusiform gyrus | 36 | −52 | −4 |
| L hippocampus | −20 | −16 | −20 |
| L angular gyrus | −46 | −70 | 24 |
| L/R olfactory cortex | 0 | 8 | −14 |
| L superior temporal gyrus | −34 | −22 | 2 |
| R postcentral gyrus | 48 | −24 | 62 |
| L/R precuneus | 6 | −54 | 24 |
| L/R superior frontal gyrus, medial orbital (vmPFC) | 2 | 52 | −10 |
| L angular gyrus | −40 | −64 | 24 |
| R middle temporal gyrus (rTPJ) | 46 | −64 | 20 |

## Study methodology, limitations and future directions

**Study design:** experiment (recipient of avoidable pain during learning (self/self-relevant vs other/prosocial), within-subjects)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–35)

**Sample size:** N = 96 males (ages 18–35); 91 included in fMRI analyses (5 excluded for excessive head motion); 87 included in empathy trait analyses (9 missing questionnaire data); 6 participants reported doubts about confederate deception (after session 2, 2 weeks later)

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly noted: "The novelty of the present design precluded formal power analysis" — used benchmark from prior study; no preregistration mentioned)

**Role of modeling:** mediator / correlate (Value sensitivity β was higher for prosocial (other) than self-relevant learning; multilevel mediation showed β mediated the effect of condition on more optimal choices, and the prosocial-vs-self β difference correlated with empathic traits (emotional contagion).)

**Code / repository:** [https://osf.io/h9txe/](https://osf.io/h9txe/)

**Limitations (from the paper):**

- Only tested men, limiting conclusions to males
- 6 of 96 participants reported doubts about confederate after second session — unclear if doubts were present during first session
- cannot rule out that reputation concerns (rather than prosociality) contributed to better Other performance since confederate knew outcomes
- cannot determine whether prosocial advantage is specific to physical harm contexts versus financial loss
- task did not involve conflict between self-harm and other-harm minimization
- GLM-based analyses may be too coarse to detect subtle differences in average VMPFC activation between conditions.

**Future directions (from the paper):**

- Further studies tailored for more complex analysis approaches, such as multivariate pattern analysis or joint brain-behavior modeling, might further elucidate these issues.
- Future studies could thus optimize their design to differentiate between the roles of valuation and exploration/exploitation during prosocial decisions.
- To clearly disentangle the (potentially complementary) roles of 'selfish' and prosocial motives, further studies in which social observation is experimentally manipulated are needed.
- To examine this further, future studies should vary the modality of harm (e.g., pain, financial loss) within the same design.
- Further investigating how such conflicts influence prosocial learning would be of major importance for future research, in situations where minimizing others' harm and minimizing self-harm are conflicting objectives.
- We only tested men, which possibly limits our conclusions to males.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- wc_guidelines rule 3 (simulate): MEDIUM — posterior predictive checks are reported (post-hoc validation), but no evidence of simulation prior to data fitting
- wc_guidelines rule 5 (parameter recovery): HIGH confidence it was not done — not mentioned
- wc_guidelines rule 6 (model recovery): HIGH confidence it was not done — not mentioned
- coordinates for outcome-related and prediction-error contrasts: MEDIUM — main text references Extended Data Figures 4-1 and 4-2 which likely contain these coordinates, but no supplement file was available for extraction

## Task figure

![Task figure](../task_figures/af2dc2132f93e9b22.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `af2dc2132f93e9b22_s1` · [Open this study on the review website](../index.html#paper/lengersdorff2020a)
