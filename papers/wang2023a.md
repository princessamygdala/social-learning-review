# Wang et al. (2023)

**Can testosterone modulate prosocial learning in healthy males? A double-blind, placebo-controlled, testosterone administration study**

Wang, X., Liao, J., Nan, Y., Hu, J., & Wu, Y. (2023). Can testosterone modulate prosocial learning in healthy males? A double-blind, placebo-controlled, testosterone administration study. *Biological Psychology*, *178*, 108524. https://doi.org/10.1016/j.biopsycho.2023.108524

2023 · peer-reviewed journal · [DOI: 10.1016/j.biopsycho.2023.108524](https://doi.org/10.1016/j.biopsycho.2023.108524) · [code/repository](https://osf.io/3u82k/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, pharmacological, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Testosterone speeded learning generally and eliminated the usual advantage for learning about one's own rewards over another person's. Hormonal state can shift the relative weight given to others' outcomes, which argues against a simple account of testosterone as making people uniformly self-interested.

**Research question (LLM generated):** Whether raising testosterone changes how readily men learn to gain rewards for another person compared with themselves.

**Study focus (LLM generated):** Prosocial learning — effects of exogenous testosterone on reinforcement learning for self, other, and computer recipients.

**Task description:** Participants chose between two abstract symbols, one associated with 75% reward probability and the other with 25%, to earn rewards for one of three recipients (self, other, or computer) across 144 trials (3 recipients x 3 blocks x 16 trials). Testosterone or placebo gel was administered in a double-blind, between-subjects design.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcome on chosen symbol |
| Target (learns about) | Other (anonymous other person) — reward value of symbols; also self and computer conditions |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self, β_self, α_other, β_other, α_computer, β_computer (RW fitted separately per recipient condition; 2 per fit) |
| θ, social parameter | α_other [S] |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (self, anonymous other, computer)

**Agent constellation:** Individual [medium confidence] (Solo instrumental learning task (choosing symbols for reward); the 'other' recipient is a passive, non-acting destination for outcomes rather than a live social partner or observed demonstrator, so this is coded as Individual despite the prosocial framing, per the spec's guidance that socially-framed but non-interactive tasks remain Individual.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Pharmacological intervention

**Agent goal:**

- Prediction: Learning which of two abstract symbols is the high-probability (75%) reward symbol in the current block, driven by reward prediction errors on the chosen symbol.
- Action / policy: Choosing the symbol that maximizes reward for the currently cued recipient (self, other or computer) across 144 trials.

**Partner type:** human (An anonymous other person who would receive the rewards earned in the other blocks; a computer recipient served as a non-social control condition. No interaction with the recipient.)

**Setting:** lab

**Stimuli:** Abstract symbols, binary reward feedback (reward/no reward)

**Keywords:** testosterone, prosocial, social status, reinforcement learning

### Main results and effect sizes

- Testosterone increased learning rates across all recipient conditions (main effect of treatment: F(1, 354) = 93.70, p < .001, η² = 0.21)
- Significant treatment x recipient interaction (F(2, 354) = 8.53, p < .001, η² = 0.05)
- Testosterone group had higher prosocial learning rate (α_other) than placebo (d = 1.57)
- Testosterone group: α_other comparable to α_self (d = 0.13, n.s.); placebo group showed self-advantage (α_self > α_other, d = 1.20)
- Prosocial learning rate difference (α_other - α_self) was higher in testosterone vs. placebo group (d = 0.87)

**Effect sizes:**

- Treatment main effect: η² = 0.21
- Recipient main effect: η² = 0.14
- Treatment x Recipient interaction: η² = 0.05
- Testosterone vs. placebo on α_other: d = 1.57
- Testosterone vs. placebo on α_self: d = 0.50
- Testosterone vs. placebo on α_computer: d = 0.99
- Prosocial learning rate (α_other - α_self) group difference: d = 0.87
- Placebo α_self vs. α_other: d = 1.20
- Placebo α_self vs. α_computer: d = 1.21

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (binary reward feedback on chosen symbol) [non-social] |
| Target type | other (anonymous other person) [social] |
| Target content | outcome (reward value of symbols for the other) [social] |

## Algorithmic level

**Winning model:** RW (1 α per recipient condition; 1 β) — Rescorla-Wagner with separate learning rates for self, other, and computer conditions

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) [S in other condition]: controls degree to which expected value is updated by prediction error. Separate α fitted per recipient condition (self, other, computer). Mean fitted values not reported explicitly in paper.
- β (inverse temperature): controls choice stochasticity in SoftMax function. Mean fitted value not reported.

**Update rule (LLM generated):**

$$
Q_{t+1}(a) = Q_t(a) + \alpha   (R_t - Q_t(a))
$$

**Social term (LLM generated):**

```text
No separate social term in the equation: the same RW model is fitted separately to the self, other and computer recipient conditions, giving α_self, α_other and α_computer; the prosocial learning rate is defined as α_other − α_self (Results 3.2)
```

**Social parameter(s):** α_other [S] — learning rate in the other (prosocial) condition; the key parameter showing testosterone enhances learning for others.

**Social parameter, fitted value:** α_other [S]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner (RW) | Rescorla-Wagner | 2 | LOOIC |
| Null model (random choice) | Null | 0 | LOOIC |

**Comparison metric:** LOOIC (leave-one-out cross-validation information criterion)

**Fitting method:** Individual-level fit (hierarchical Bayesian via hBayesDM package)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (recipient condition (self/other/computer) within a prosocial learning task; between-groups testosterone vs placebo)

**Intervention:** single-dose testosterone gel administration (double-blind, placebo-controlled)

**Field of study:** Pharmacology, Neuroscience

**Method:** Behavioral (pharmacological: testosterone gel administration)

**Population:** healthy adults (18–26)

**Sample size:** N = 120 (healthy males; mean age = 21.0, SD = 1.9, range 18-26); between-subjects: testosterone group vs. placebo group (group sizes not specified but presumably ~60 each)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** target (Testosterone administration increased learning rates across all recipients, with the largest increase for the other (prosocial) learning rate (d=1.57).)

**Code / repository:** [https://osf.io/3u82k/](https://osf.io/3u82k/)

**Limitations (from the paper):**

- Only focused on activational effects of testosterone, not organizational effects
- did not examine interaction between testosterone and other hormones (e.g., cortisol per dual-hormone hypothesis)
- testosterone gel protocol required 3-hour wait (nasal spray may be faster)
- no manipulation check of testosterone level
- testosterone transference between groups possible.

**Future directions (from the paper):**

- Future studies could explore how testosterone influences reinforcement learning through the dopaminergic system by taking into account the interaction between dopamine and testosterone or by focusing on how testosterone affects the reward circuit of the brain.
- Future studies could shed light on both the activational effects and organizational effects of testosterone on prosocial learning.
- It is worth exploring the role of cortisol in future testosterone administration studies.
- We encourage future work to better characterize the time course of testosterone administration.
- Future pharmacological studies should consider the transference of testosterone and the importance of manipulation check.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — paper states α and β but does not report mean fitted values; separate α per condition inferred from results
- all_models_tested n_params: MEDIUM — 2 params (α, β) per condition fit, but paper does not state n_params explicitly
- sample_size group breakdown: MEDIUM — total N=120 stated; ~60 per group inferred from between-subjects design but not explicitly stated
- effect_size d values: HIGH — directly reported in text

## Task figure

![Task figure](../task_figures/a972fcd80ff0bfd61.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a972fcd80ff0bfd61_s1` · [Open this study on the review website](../index.html#paper/wang2023a)
