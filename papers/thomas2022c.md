# Thomas et al. (2022), Study 3 of 3

**Contagion of temporal discounting value preferences in neurotypical and autistic adults**

Thomas, L., Lockwood, P. L., Garvert, M. M., & Balsters, J. H. (2022). Contagion of temporal discounting value preferences in neurotypical and autistic adults. *Journal of Autism and Developmental Disorders*, *52*, 700–713. https://doi.org/10.1007/s10803-021-04962-5

2022 · peer-reviewed journal · [DOI: 10.1007/s10803-021-04962-5](https://doi.org/10.1007/s10803-021-04962-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](thomas2022a.md) · [Study 2](thomas2022b.md) · Study 3

Tags: online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** No group difference appeared in either accuracy at learning the other's preference or in the resulting shift in one's own, with the evidence positively favoring equivalence for accuracy. This argues against a general account of autism as a failure to represent others' preferences, though the autistic sample was small enough that the comparison is not decisive.

**Research question (LLM generated):** Whether autistic adults learn another person's preferences, and are influenced by them, to the same extent as non-autistic adults.

**Study focus (LLM generated):** Whether contagion of temporal-discounting preferences and accuracy in learning another's preferences are intact in autistic adults

**Task description:** Participants made hypothetical choices between a smaller immediate and a larger delayed monetary amount across five blocks (Self1, Other1, Self2, Other2, Self3). In the Other blocks they chose on behalf of two named agents presented as previous participants, with trial-by-trial correct/incorrect feedback; unknown to participants each agent's behavior was generated online to sit one log k above or below the participant's own discount rate, with direction counterbalanced. Shortened 30-trial blocks as in Study 2, with the AQ and awareness questions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (simulated agent's temporal discounting choices, via explicit feedback); source: other |
| Target (learns about) | Self (own discount rate / value preference); target: self |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | log k (discount rate), log β (choice noise) |
| θ, social parameter | The social manipulation operates through log k |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 simulated agents: 1 more patient, 1 more impulsive)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting which monetary option each named agent would choose, scored trial by trial as correct or incorrect (accuracy 75-80 percent).
- Inference: Inferring each agent's discount rate (log k) from feedback, via Bayesian posterior updating.
- Evaluation: Computing one's own subjective value of immediate versus delayed monetary amounts in the Self blocks.

**Partner type:** artificial (Two simulated agents presented as previous participants, generated from the participant's own Self1 log k plus or minus 1.)

**Setting:** lab

**Stimuli:** Monetary reward pairs (£1–20, immediate vs. delayed by 1 day to 3 months), trial-by-trial correct/incorrect feedback during Other blocks

### Main results and effect sizes

- Main Results:
- No ASC vs NT difference in D_KL for impulsive agents (Yuen t = 0.51, df = 6.21, xi = 0.23, BF = 1.68) or patient agents (t = 0.01, df = 9.50, xi = 0.00, BF = 2.12)
- No group difference in accuracy (impulsive t = 0.37, df = 10.85, xi = 0.12, BF = 2.59; patient t = 0.90, df = 13.77, xi = 0.22, BF = 2.50)
- Bayesian equivalence support strong for accuracy (impulsive BF = 18.66, patient BF = 16.00) and moderate for D_KL (impulsive BF = 4.96, patient BF = 9.13)
- ASC group scored higher on AQ Total (t = 7.46, df = 13.84, xi = 0.88, BF = 72616.40) and on Social Skills, Attention Switching, Communication and Imagination subscales; Attention to Detail did not differ (t = 2.10, xi = 0.57, BF = 0.41)
- Descriptives: log k = -2.28 (0.78); log beta = -0.08 (0.52); D_KL impulsive 1.50 (3.31), patient 1.36 (3.57)

**Effect sizes:**

- No ASC vs NT difference in D_KL for impulsive agents (Yuen t = 0.51, df = 6.21, xi = 0.23, BF = 1.68) or patient agents (t = 0.01, df = 9.50, xi = 0.00, BF = 2.12)
- No group difference in accuracy (impulsive t = 0.37, df = 10.85, xi = 0.12, BF = 2.59; patient t = 0.90, df = 13.77, xi = 0.22, BF = 2.50)
- Bayesian equivalence support strong for accuracy (impulsive BF = 18.66, patient BF = 16.00) and moderate for D_KL (impulsive BF = 4.96, patient BF = 9.13)
- ASC group scored higher on AQ Total (t = 7.46, df = 13.84, xi = 0.88, BF = 72616.40) and on Social Skills, Attention Switching, Communication and Imagination subscales; Attention to Detail did not differ (t = 2.10, xi = 0.57, BF = 0.41)
- Descriptives: log k = -2.28 (0.78); log beta = -0.08 (0.52); D_KL impulsive 1.50 (3.31), patient 1.36 (3.57)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (simulated agent with distinct discount rate) [social] |
| Source content | action/policy (the other agent's temporal discounting choices, conveyed via trial-by-trial feedback) [social] |
| Target type | self (own discount rate / value preferences) [non-social] |
| Target content | state (own internal value representation — discount rate k) [non-social] |

## Algorithmic level

**Winning model:** Bayesian belief updating of log k (discount rate) with KL divergence as contagion measure. Log-hyperbolic discounting model: V = M / (1 + kD); softmax choice rule: P_LL = 1 / (1 + exp(-β(V_LL - V_SS))); trial-by-trial Bayesian update of uniform prior over log k and log β.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- log k: discount rate (range -4 to 0); updated trial-by-trial via Bayesian posterior. Higher values = steeper discounting (more impulsive). [S] — the other agent's log k is set at participant's log k ± 1, making the social manipulation operate through this parameter.
- log β: inverse temperature / choice noise (range -1 to 1); fixed at 1 for Other blocks, starts at 0.3 for Self blocks.
- DKL (Kullback-Leibler divergence): derived measure quantifying shift in posterior distribution between blocks (not a fitted parameter per se, but the key dependent variable measuring contagion).  Mean fitted values: Study 1 mean log k = -2.17 (SD = 0.84), mean log β = -0.13 (SD = 0.27); Study 2 mean log k = -1.68 (SD = 0.67), mean log β = -0.19 (SD = 0.35); Study 3 mean log k = -2.28 (SD = 0.78), mean log β = -0.08 (SD = 0.52).

**Update rule (LLM generated):**

```text
No explicit update equation; prose: 'A uniform prior was updated on each trial, and the posterior was calculated as the likelihood of an individual's choice given the parameters log k, and log β weighted by this prior. This posterior was then set as the prior for the next trial' [Methods, p. 704]. Observation model: V = M/(1 + kD) (Eq. 1); P_LL = 1/(1 + e^{−β(V_LL − V_SS)}) (Eq. 2) [p. 703]
```

**Social term (LLM generated):**

```text
Other agent's log k = participant's log k ± 1; own Self-block posterior used as prior for the Other-block; contagion = D_KL between block-end posteriors over log k [Methods, pp. 703-704]
```

**Social parameter(s):** The social manipulation operates through log k — the other agent's discount rate is set at ±1 of the participant's own log k. Contagion is measured as the KL divergence of the participant's posterior log k distribution toward the other's.

**Social parameter, fitted value:** The social manipulation operates through log k (range -4–0)

### Model comparison

- Only one computational model is reported (Bayesian belief updating of the log-hyperbolic discounting model). The paper compares the DKL contagion measure against a simpler "shift" measure (from Garvert et al., 2015) and finds DKL produces larger Bayes factors, but this is a comparison of outcome measures, not competing generative models.
- [{"name": "Bayesian belief updating (log-hyperbolic + softmax)", "family": "Bayesian belief updating", "n_params": 2, "metric": "N/A — single model"}]

**Comparison metric:** Bayes factors (comparing DKL measure vs. shift measure, not formal model comparison)

**Fitting method:** individual-level-fit (Bayesian posterior updated trial-by-trial per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** clinical (M=23.81)

**Sample size:** N = 12 autistic adults analyzed of 14 recruited (2 outliers excluded; for 2 of the final sample only one agent was analysable); 8 female, M_age 22.33, SD 3.63. Comparison group: 12 neurotypical participants (8 female) SELECTED FROM THE STUDY 2 SAMPLE, matched on age, gender and agent direction. Power analysis indicated n = 4 for 80% power on contagion; equivalence bounds of +/-0.7 set for 33% power at n = 12 per group.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- It is difficult to link individual differences in questionnaires with task data due to differences in variability"
- "Behavioural tasks produce replicable results because between-subject variability is low, which results in low reliability for measuring individual differences"
- "The lack of a significant group difference may reflect under sampling of the autistic population (N = 12)"
- "Much of the data was collected from a university population" limiting generalizability.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric: LOW — no formal model comparison conducted; BF comparison is between measures, not models
- wc_2 (good models): enforced No — single model
- wc_7 (compare models): enforced No — single model
- preregistered: MEDIUM — not mentioned in paper

## Task figure

![Task figure](../task_figures/a19d005cbfacf5616.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a19d005cbfacf5616_s3` · [Open this study on the review website](../index.html#paper/thomas2022c)
