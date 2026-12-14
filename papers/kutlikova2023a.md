# Kutlikova et al. (2023)

**Testosterone eliminates strategic prosocial behavior through impacting choice consistency in healthy males**

Kutlikova, H. H., Zhang, L., Eisenegger, C., van Honk, J., & Lamm, C. (2023). Testosterone eliminates strategic prosocial behavior through impacting choice consistency in healthy males. *Neuropsychopharmacology*, *48*, 1541–1550. https://doi.org/10.1038/s41386-023-01570-y

2023 · peer-reviewed journal · [DOI: 10.1038/s41386-023-01570-y](https://doi.org/10.1038/s41386-023-01570-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: pharmacological, Healthy adults, Pharmacology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Reputation concerns act on learning itself, not only on one-off generous choices: people performed better at learning for a charity when watched. Testosterone removed this effect, and the modeling locates the change in how consistently choices followed learned values rather than in the learning process, suggesting strategic prosociality depends on deliberate choice control.

**Research question (LLM generated):** Whether being observed improves how well people learn on behalf of a charity, and whether testosterone alters that audience effect.

**Study focus (LLM generated):** Prosocial learning / audience effect on prosocial reinforcement learning; role of testosterone in strategic prosociality

**Task description:** Participants performed a probabilistic reinforcement learning task choosing between two abstract symbols (75% vs. 25% reward probability) across 6 blocks (3 for self, 3 for NGO), each of 16 trials. The task was performed either in private or while being observed by two female observers introduced as NGO representatives.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcomes (binary feedback on chosen abstract symbol) |
| Target (learns about) | World; stimulus-reward contingency (which symbol is more rewarding), performed for self or for charitable other (NGO) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_pos, alpha_neg, β (inverse temperature), v_max, v_scaling, a (threshold), T (non-decision time); each estimated separately for self and other conditions (7 x 2) |
| θ, social parameter | $\beta$ |
| Y, fit to | Choice behavior and response times (simultaneously) |

## Computational level

**Players:** Single agent (participant), with between-subjects manipulation of observation (2 female observers present vs. private) and drug treatment (testosterone vs. placebo). N=190 across 4 groups.

**Agent constellation:** Individual [medium confidence] (Single-agent probabilistic reinforcement learning task (choosing between two abstract symbols) performed for self or for an NGO recipient, manipulated by whether two female 'NGO representative' observers are present. The observers watch but do not act as interactive partners or learning targets within the task loop (no exchange, no reciprocation) - the manipulation is an audience-effect / observability manipulation layered onto an otherwise individual learning task, matching the spec's guidance that individual learning remains 'Individual' even with socially-framed content.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Mentalizing and social inference; Prosocial and altruistic learning; Pharmacological intervention; Social presence and audience; Reputation

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is the 75% rewarded one, updated by prediction errors on binary feedback.
- Evaluation: Maintaining and comparing learned values of the two symbols separately for self-benefitting and NGO-benefitting blocks.
- Action / policy: Converting learned values into choices; the reported testosterone effect is on choice consistency and drift-scaling, i.e. how learned value translates into action selection when watched.

**Partner type:** human (Two real female observers introduced as NGO representatives who watched participants perform the task in the observed condition; the beneficiary was a real charitable organization chosen by the participant.)

**Setting:** lab

**Stimuli:** Abstract symbols (pairs), binary feedback (points or no points), red frame indicating observation condition, "YOU" or "NGO" labels indicating recipient

### Main results and effect sizes

- Three-way interaction of drug treatment x visibility x recipient on correct choices (OR = 0.94, CI = [0.89, 1.00], p = 0.043)
- Placebo group showed audience effect: more prosocial choices when observed vs. private (recipient x visibility: OR = 1.43, CI = [1.01, 2.02], p = 0.042)
- Testosterone eliminated the audience effect (recipient x visibility in testosterone group: OR = 0.87, CI = [0.62, 1.22], p = 0.418)
- When observed, testosterone reduced correct prosocial choices vs. placebo (OR = 0.69, CI = [0.50, 0.94], p = 0.019)
- Choice consistency (inverse temperature tau) showed three-way interaction (B = 0.98, CI = [0.97, 0.98], p < 0.001) and predicted prosociality (B = 3.82, CI = [2.64, 5.01], p < 0.001)
- Trait dominance moderated testosterone's effect on correct prosocial choices (4-way interaction: OR = 1.04, CI = [1.01, 1.09], p = 0.026)

**Effect sizes:**

- 3-way interaction on correct choice: OR = 0.94
- Audience effect in placebo: OR = 1.43
- Testosterone effect on prosocial choice when observed: OR = 0.69
- Choice consistency 3-way interaction: B = 0.98
- Choice consistency predicting prosociality: B = 3.82
- 4-way interaction with trait dominance: OR = 1.04

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome [non-social] |
| Target type | world [non-social] |
| Target content | stimulus [non-social] |

## Algorithmic level

**Winning model:** RLDDM-nonlinear with dual learning rates (DLR): $\alpha_{pos}$, $\alpha_{neg}$, $\beta$ (inverse temperature/choice consistency), \$v_{max}\$, \$v_{scaling}\$, threshold \$a\$, non-decision time \$T\$; 14 parameters per between-subject condition (7 for self, 7 for other)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning combined with evidence accumulation (joint RL-DDM)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha_{pos}$ (0 < $\alpha_{pos}$ < 1): Learning rate for positive prediction errors
- $\alpha_{neg}$ (0 < $\alpha_{neg}$ < 1): Learning rate for negative prediction errors
- $\beta$ (inverse temperature, $\beta$ \> 0): Choice consistency — how consistently choices follow learned values [S — key social parameter, as testosterone x audience interaction acts through this parameter]
- \$v_{max}\$ (\$v_{max}\$ > 0): Maximum drift rate in non-linear sigmoid function
- \$v_{scaling}\$ (\$v_{scaling}\$ > 0): Drift scaling mapping value difference into drift rate
- \$a\$ (\$a\$ > 0): Decision threshold — amount of evidence needed for decision
- \$T\$ (0 < \$T\$ < min(RT)): Non-decision time (sensory delay/motor initiation)
- Initial bias \$z\$ fixed at 0.5  Note: All 7 free parameters are estimated separately for "self" and "other" conditions within each between-subject group, yielding 14 parameters per group. Mean fitted values not reported in main text or supplement (only group-level posterior means shown in figures). **Confidence: MEDIUM** for exact fitted values.

**Update rule (LLM generated):**

```text
V_{c, t} = V_{c, t−1} + α^pos (O_{t−1} − V_{c, t−1}), if O_{t−1} > 0; V_{c, t−1} + α^neg (O_{t−1} − V_{c, t−1}), otherwise (Supplement Eq. 2, p. 5); v_t = S[v_scaling (V_correct, t − V_incorrect, t)] (Eq. 7), S(x) = 2 · v_max / (1 + e^{−x}) − v_max (Eq. 8), RT_t ~ wfpt(a, T, z, v_t) (Eq. 5/9) (Supplement pp. 5–6)
```

**Social term (LLM generated):**

```text
No social term inside the equations: 'in all candidate models (Table S3), we introduced differential parameters for the within-subject condition of our experiment, namely, all parameters were separately modeled for the "self" and the "other" conditions' (Supplement p. 6); the audience (observed vs private) and testosterone effects are tested on the fitted parameters, chiefly choice consistency β
```

**Social parameter(s):** $\beta$ (inverse temperature / choice consistency parameter, also called $\tau$ in main text): Captures the degree to which learned values translate into consistent choice behavior. This is the parameter through which testosterone's effect on audience-dependent prosociality operates — testosterone reduced the consistency of prosocial choices when observed.

**Social parameter, fitted value:** $\beta$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW DDM (single LR, DDM only) | DDM | 8 | LOOIC |
| RW RLDDM (single LR, linear RLDDM) | RLDDM | 10 | LOOIC |
| RW RLDDM-nonlinear (single LR, nonlinear RLDDM) | RLDDM-nonlinear | 12 | LOOIC |
| DLR DDM (dual LR, DDM only) | DDM | 10 | LOOIC |
| DLR RLDDM (dual LR, linear RLDDM) | RLDDM | 12 | LOOIC |
| DLR RLDDM-nonlinear (dual LR, nonlinear RLDDM) | RLDDM-nonlinear | 14 | LOOIC (winning) |

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion) + Bayesian Model Averaging (BMA) with Bayesian bootstrap weights

**Fitting method:** Individual-level fit via hierarchical Bayesian analysis (HBA) using Stan/HMC with 4 MCMC chains, 1000 warmup + 1000 sampling iterations each

**Fitted data:** Choice behavior and response times (simultaneously)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (testosterone vs placebo administration crossed with observed vs private (audience) and self vs other recipient)

**Intervention:** pharmacological (single 150mg topical testosterone gel dose vs placebo, double-blind between-subjects)

**Field of study:** Pharmacology

**Method:** Behavioral (pharmacological: testosterone vs. placebo, double-blind, between-subjects)

**Population:** healthy adults (18–40)

**Sample size:** N=190 (from original N=192, 2 excluded for non-compliance); healthy adult males aged 18–40 (M=24.89, SD=4.08); 4 groups: Placebo-Private (n=47), Placebo-Observed (n=45), Testosterone-Private (n=53), Testosterone-Observed (n=45)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Of the fitted RLDDM parameters, only choice consistency showed the drug x visibility x recipient interaction and in turn predicted prosociality: testosterone reduced the consistency of prosocial choices when observed, mediating its elimination of the audience effect.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Due to sex differences in testosterone metabolism and unknown pharmacokinetics following topical administration in women, the study included only male participants — generalization to females requires further investigation
- observers were exclusively female — future research needed to test whether testosterone's influence on audience effect is sensitive to gender, number, and salience of observers
- cultural differences may affect results (contrasting findings in Eastern vs. Western samples)
- value orientation analyses were exploratory and post-hoc, requiring independent confirmation

**Future directions (from the paper):**

- We suggest that future studies should examine the potential mediating role of D2 receptors in testosterone's effect on reward learning in social situations.
- To examine this topic further, studies on testosterone and audience effect should include more explicit measures of subjectively perceived stress and anxiety.
- We suggest future studies of how testosterone affects status-seeking behavior should focus on exploring these cultural differences, specifically by including measures of value orientations, self-construal, implicit behavioral tasks, as well as assessments of dopamine receptor polymorphisms.
- Further research is needed to determine whether testosterone reduces lying per se, or only in situations where dishonest behavior may be considered 'cheap', dishonorable, and lower the subject's feelings of pride and self-image.
- The study included only male participants
- hence, the generalization of these findings to females requires further investigation.
- Future research will also be required to more systematically test whether testosterone's influence on the prosocial audience effect is sensitive to the gender, number, and salience of the present observers.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `learning_mode`: MEDIUM — the task involves social context (audience, prosocial recipient) but the learning target is non-social stimulus-reward associations
- `eligibility_flag`: MEDIUM — borderline social learning; the social component is contextual/motivational rather than the target of learning
- `model_params` (fitted values): MEDIUM — exact mean posterior values not reported in tabular form, only shown in figures
- `social_param`: MEDIUM — $\beta$/tau is not inherently social but is the parameter through which the social (audience) effect operates

## Task figure

![Task figure](../task_figures/ac0dfea8131964cfb.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac0dfea8131964cfb_s1` · [Open this study on the review website](../index.html#paper/kutlikova2023a)
