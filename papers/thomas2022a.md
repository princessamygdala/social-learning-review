# Thomas et al. (2022), Study 1 of 3

**Contagion of temporal discounting value preferences in neurotypical and autistic adults**

Thomas, L., Lockwood, P. L., Garvert, M. M., & Balsters, J. H. (2022). Contagion of temporal discounting value preferences in neurotypical and autistic adults. *Journal of Autism and Developmental Disorders*, *52*, 700–713. https://doi.org/10.1007/s10803-021-04962-5

2022 · peer-reviewed journal · [DOI: 10.1007/s10803-021-04962-5](https://doi.org/10.1007/s10803-021-04962-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](thomas2022b.md) · [Study 3](thomas2022c.md)

Tags: online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning someone else's willingness to wait shifted participants' own preferences toward it, more reliably when the other person was the more patient of the two. Preferences ordinarily treated as stable traits are modified by exposure to another person's choices, and the direction of that exposure matters.

**Research question (LLM generated):** Whether learning another person's tolerance for delayed reward changes one's own.

**Study focus (LLM generated):** Contagion of temporal-discounting preferences: the initial demonstration that adults shift their own discount rate after learning two other agents' discounting preferences

**Task description:** Participants made hypothetical choices between a smaller immediate and a larger delayed monetary amount across five blocks (Self1, Other1, Self2, Other2, Self3). In the Other blocks they chose on behalf of two named agents presented as previous participants, with trial-by-trial correct/incorrect feedback; unknown to participants each agent's behavior was generated online to sit one log k above or below the participant's own discount rate, with direction counterbalanced. Fifty trials per block, self-paced.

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

**Agent constellation:** Dyadic-observation (Participants observe and predict the choices of two simulated agents (a more patient and a more impulsive agent), but only one agent is presented at a time in separate interleaved blocks (Other1, Other2); the simulated agents are fixed behavioral models that do not respond to the participant, so each block is a single-agent observation instance rather than a live or simultaneous multi-agent exchange.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting, on each Other trial, which of the smaller-sooner or larger-later amounts the named agent would choose, with correct/incorrect feedback after every choice.
- Inference: Inferring each agent's discount rate (log k), represented as a Bayesian posterior over log k and log beta updated trial by trial.
- Evaluation: Computing the subjective value of immediate versus delayed monetary amounts, V = M / (1 + kD), for oneself in the Self blocks.

**Partner type:** artificial (Two named agents presented as previous participants; in fact each agent's choices were simulated online within the script from the participant's own Self1 log k plus or minus 1, with the softmax temperature fixed at beta = 1.)

**Setting:** lab

**Stimuli:** Monetary reward pairs (£1–20, immediate vs. delayed by 1 day to 3 months), trial-by-trial correct/incorrect feedback during Other blocks

### Main results and effect sizes

- Main Results:
- Significant contagion toward more patient agents (W(47) = 1005, d = 0.62, BF10 = 284.98)
- Contagion toward more impulsive agents (t(43) = 2.05, d = 0.31, BF10 = 1.10, anecdotal support)
- Effect of direction on contagion, stronger for patient others (t(27) = -2.07, d = 0.32, BF10 = 0.91)
- Higher accuracy for patient than impulsive agents (t(43) = -2.50, d = -0.38, BF10 = 2.60)
- No relationship between accuracy and contagion (impulsive r = -0.06, BF01 = 4.97; patient r = 0.17, BF01 = 2.86)
- Descriptives: log k = -2.17 (0.84); log beta = -0.13 (0.27); D_KL impulsive 0.96 (3.08), patient 2.14 (3.44)

**Effect sizes:**

- Significant contagion toward more patient agents (W(47) = 1005, d = 0.62, BF10 = 284.98)
- Contagion toward more impulsive agents (t(43) = 2.05, d = 0.31, BF10 = 1.10, anecdotal support)
- Effect of direction on contagion, stronger for patient others (t(27) = -2.07, d = 0.32, BF10 = 0.91)
- Higher accuracy for patient than impulsive agents (t(43) = -2.50, d = -0.38, BF10 = 2.60)
- No relationship between accuracy and contagion (impulsive r = -0.06, BF01 = 4.97; patient r = 0.17, BF01 = 2.86)
- Descriptives: log k = -2.17 (0.84); log beta = -0.13 (0.27); D_KL impulsive 0.96 (3.08), patient 2.14 (3.44)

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
No explicit update equation; described in prose: 'Participants' own log k, and log β values were also derived from Eqs. (1), and (2), and were updated on a trial-by-trial basis using a Bayesian model. A uniform prior was updated on each trial, and the posterior was calculated as the likelihood of an individual's choice given the parameters log k, and log β weighted by this prior. This posterior was then set as the prior for the next trial' [Methods, 'Temporal Discounting Contagion Task', J Autism Dev Disord 52: 704]. Observation model: V = M/(1 + kD) (Eq. 1); P_LL = 1/(1 + e^{−β(V_LL − V_SS)}) (Eq. 2) [p. 703]
```

**Social term (LLM generated):**

```text
'During Other-trials, choices were modelled to reflect the preferences of an agent whose discount rate (log k) was plus one or minus one from the participant's own log k'; 'the posterior from the end of the Self1-block then became the prior for the start of the Other1-block'; contagion = D_KL between the posterior distributions over log k at the end of two blocks [Methods, pp. 703-704]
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

**Study design:** experiment (learning another agent's discounting preference (more patient vs more impulsive other); NT vs ASC group comparison)

**Field of study:** Psychology

**Method:** behavioral (online questionnaires + lab-based computerized task)

**Population:** clinical (M=23.81)

**Sample size:** N = 48 analyzed of 49 recruited at the University of Oxford (1 outlier excluded at +/-3 SD of D_KL); 23 female, M_age 23.81, SD 3.86. For 4 participants whose two agents fell in the same direction, only the agent furthest from their own rate was analyzed.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (participants' log k shifted toward the other agent's discount rate after learning (contagion); D_KL quantified the shift magnitude; contagion and accuracy were statistically equivalent across ASC and matched NT groups)

**Code / repository:** not reported

**Limitations (from the paper):**

- It is difficult to link individual differences in questionnaires with task data due to differences in variability"
- "Behavioural tasks produce replicable results because between-subject variability is low, which results in low reliability for measuring individual differences"
- "The lack of a significant group difference may reflect under sampling of the autistic population (N = 12)"
- "Much of the data was collected from a university population" limiting generalizability.

**Future directions (from the paper):**

- These findings highlight the need for further research investigating variability in the strength of contagion and why some individuals are more influenced by others.
- Future research could manipulate the consistency of the other agents to account for the greater noise seen in social behavior and assess learning for ASC and NT samples.
- It could be that without explicit feedback, autistic individuals would show impairment on the task, suggesting future work should test learning about others under implicit social cues.
- Future research could seek to recruit participants both with high and low AQ scores, in order to determine whether group differences exist, and explore whether relationships between contagion and autistic traits become clearer outside university populations.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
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

Study ID `a19d005cbfacf5616_s1` · [Open this study on the review website](../index.html#paper/thomas2022a)
