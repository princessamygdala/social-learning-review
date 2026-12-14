# Siegel et al. (2020)

**A computational phenotype of disrupted moral inference in borderline personality disorder**

Siegel, J. Z., Curwell-Parry, O., Pearce, S., Saunders, K. E. A., & Crockett, M. J. (2020). A computational phenotype of disrupted moral inference in borderline personality disorder. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging*, *5*(12), 1134–1141. https://doi.org/10.1016/j.bpsc.2020.07.013

2020 · peer-reviewed journal · [DOI: 10.1016/j.bpsc.2020.07.013](https://doi.org/10.1016/j.bpsc.2020.07.013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Tags: online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The disorder was associated with impressions of a harmful agent that were held with too little uncertainty and revised too slowly, alongside quicker revision about a benign agent, so the difficulty is an asymmetry in how moral evidence is weighted rather than a general failure to learn. The treated group showed the opposite pattern of uncertainty and updating, which is consistent with this asymmetry being modifiable, though the comparison is between groups and not a controlled test of treatment.

**Research question (LLM generated):** Whether borderline personality disorder involves altered formation and revision of beliefs about other people's moral character, and whether these differences look different in a treated group.

**Study focus (LLM generated):** Moral inference / moral character learning — how individuals with BPD form and update beliefs about others' moral character, and sensitivity to DTC treatment.

**Task description:** Participants predicted and observed the choices of two agents ("Deciders") who repeatedly decided whether to inflict painful electric shocks on a victim in exchange for varying amounts of money; periodically, participants rated their subjective impressions of each agent's moral character and their certainty about those impressions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (observed agent's choices — whether to shock for money); social |
| Target (learns about) | Other (observed agent's moral character / moral preferences); social |
| f, model | hierarchical Gaussian filter |
| θ, parameters | not reported in main text (participant-specific parameters of a Bayesian model with dynamic learning rate, per Siegel et al. 2018); supplement not in folder |
| θ, social parameter | Dynamic learning rate |
| Y, fit to | choice behavior (trial-by-trial predictions of agent choices) |

## Computational level

**Players:** Single agent (participant), multi-target (2 agents: "good" and "bad" Decider)

**Agent constellation:** Dyadic-observation [medium confidence] (Participants predict and observe the choices of two independent 'Decider' agents (good and bad) across the task; each Decider's choices are shown on distinct trials rather than strictly simultaneously, so this does not cleanly match the spec's 'Group' (simultaneous exposure) or 'Dyadic-observation' (exactly ONE agent) definitions. Best-fit judgment: Group, since two non-interactive observed target agents are tracked in parallel across the session, closer to multi-target passive observation than a single dyadic relationship.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Trait and impression learning; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting, trial by trial, which of two money/shock options each Decider will choose.
- Inference: Inferring each agent's moral preference (their exchange rate between money and shocks delivered to a victim) and the certainty of that belief.
- Evaluation: Rating each agent's moral character from 'nasty' to 'nice' and the confidence in that evaluation at periodic intervals.

**Partner type:** undisclosed (The paper does not state whether 'Decider A' and 'Decider B' were real people, prerecorded human choices, or generated sequences; it says only that participants observed 'the agent's actual choice'. Coded undisclosed on the paper's own silence.)

**Setting:** online

**Stimuli:** Monetary amounts paired with shock quantities (numerical), binary choice outcomes, character and certainty rating scales (0–100 nasty-to-nice; 0–1 uncertain-to-certain)

### Main results and effect sizes

- Main Results:
- BPD vs. non-BPD: Agent x Group interaction on uncertainty ratings (β = −0.263 ± 0.080, t = −3.284, p = .001)
- BPD vs. non-BPD: Agent x Group interaction on learning rates (β = −0.167 ± 0.044, t = −3.827, p < .001)
- BPD held less uncertain impressions of bad agent (β = −0.162 ± 0.058, t = −2.805, p = .005)
- BPD slower to update beliefs about bad agent (β = −0.109 ± 0.034, t = −3.222, p = .001)
- BPD faster to update beliefs about good agent (β = 0.062 ± 0.027, t = 2.287, p = .022)
- DTC vs. untreated BPD: Agent x Group interaction on uncertainty ratings (β = 0.277 ± 0.095, t = 2.904, p = .003)
- DTC vs. untreated BPD: Agent x Group interaction on learning rates (β = 0.589 ± 0.052, t = 11.588, p < .001)
- DTC more uncertain impressions of bad agent (β = 0.188 ± 0.067, t = 2.802, p = .005)
- DTC faster learning rates for bad agent (β = 0.543 ± 0.040, t = 13.698, p < .001)
- Note: No Cohen's d, r², η², or other standardized effect sizes reported beyond standardized betas from robust regression.

**Effect sizes:**

- Main Results:
- BPD vs. non-BPD: Agent x Group interaction on uncertainty ratings (β = −0.263 ± 0.080, t = −3.284, p = .001)
- BPD vs. non-BPD: Agent x Group interaction on learning rates (β = −0.167 ± 0.044, t = −3.827, p < .001)
- BPD held less uncertain impressions of bad agent (β = −0.162 ± 0.058, t = −2.805, p = .005)
- BPD slower to update beliefs about bad agent (β = −0.109 ± 0.034, t = −3.222, p = .001)
- BPD faster to update beliefs about good agent (β = 0.062 ± 0.027, t = 2.287, p = .022)
- DTC vs. untreated BPD: Agent x Group interaction on uncertainty ratings (β = 0.277 ± 0.095, t = 2.904, p = .003)
- DTC vs. untreated BPD: Agent x Group interaction on learning rates (β = 0.589 ± 0.052, t = 11.588, p < .001)
- DTC more uncertain impressions of bad agent (β = 0.188 ± 0.067, t = 2.802, p = .005)
- DTC faster learning rates for bad agent (β = 0.543 ± 0.040, t = 13.698, p < .001)
- Note: No Cohen's d, r², η², or other standardized effect sizes reported beyond standardized betas from robust regression.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent/"Decider") [social] |
| Source content | action/policy (choices to inflict shocks for money) [social] |
| Target type | other (observed agent/"Decider") [social] |
| Target content | state (mental state; moral character/preferences) [social] |

## Algorithmic level

**Winning model:** Hierarchical Bayesian learning model with dynamic learning rate (from Siegel et al., 2018; Mathys et al., 2011, 2014 — essentially a variant of the Hierarchical Gaussian Filter, HGF)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- The paper states that participant-specific parameters were identified describing how beliefs about agents' morality were updated, including dynamic learning rates (which vary trial-by-trial as a function of belief precision). Exact parameter names and fitted values are not reported in the main text. The model is described as per Siegel et al. (2018) and Mathys et al. (2011, 2014). Key derived variable: dynamic learning rate (higher when beliefs are less precise). Mean fitted parameter values not reported.
- Confidence: LOW — parameter details likely in supplement (not accessible)

**Social parameter(s):** Dynamic learning rate — captures how rapidly beliefs about others' moral character are updated; differs by agent type (good vs. bad) and clinical group. [S]

**Social parameter, fitted value:** Dynamic learning rate

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Dynamic learning rate model (HGF-based) | Bayesian belief updating | not reported in main text | random-effects Bayesian model selection |
| Fixed learning rate model | Rescorla-Wagner-like | not reported in main text | random-effects Bayesian model selection |
| Separate fixed learning rates (positive/negative) | Rescorla-Wagner-like (dual LR) | not reported in main text | random-effects Bayesian model selection |

**Comparison metric:** Random-effects Bayesian model selection (BMS)

**Fitting method:** individual-level-fit (hierarchical Bayesian estimation, participant-specific parameters)

**Fitted data:** choice behavior (trial-by-trial predictions of agent choices)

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
| 8. Validate the winning model | Partial |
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

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral (online for controls; in-lab for BPD groups)

**Population:** clinical (39–42)

**Sample size:** N = 149 total (106 non-BPD controls [online]; 20 untreated BPD; 23 DTC-treated BPD). Ages matched (~39–42 years).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates and belief uncertainty from a hierarchical Bayesian model were compared across pre-existing groups (untreated BPD, DTC-treated BPD, non-BPD controls); untreated BPD had more certain, slower-updating beliefs about the harmful agent, whereas DTC-treated patients showed higher uncertainty and faster updating for the bad agent.)

**Code / repository:** not reported

**Limitations (from the paper):**

- A major limitation of this study is that we chose to investigate moral inference in individuals with a primary diagnosis of BPD, rather than considering symptom clusters associated with a primary diagnosis of BPD"
- "disruptions to moral inference are not specific to BPD as a category, but rather relate to aspects of cognition that are predictive of a variety of disorders"
- "data collection in the present study relied on the availability of a small population of participants with BPD who had completed DTC treatment"
- "sample size was determined by participant availability"
- "a number of DTC-treated and untreated patients were receiving psychotropic medication

**Future directions (from the paper):**

- assess whether abnormal moral inference explained by pessimistic priors
- apply/compare measure in alternative treatment groups
- apply measure to larger more diverse samples
- investigate BPD sample free from psychotropic medication
- determine whether DTC effect is treatment-specific or general recovery

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: LOW — exact parameters, number of free parameters, and fitted values not reported in main text; described by reference to prior papers (Siegel et al., 2018; Mathys et al., 2011, 2014). Likely in supplement.
- wc_3 (simulate): LOW — may be in supplement
- wc_5 (parameter recovery): LOW — may be in supplement
- wc_6 (model recovery): LOW — may be in supplement
- wc_10 (transparency): MEDIUM — no data/code sharing mentioned in main text
- effect_size: MEDIUM — only standardized betas from robust regression reported; no traditional effect sizes (d, r², η²)

---

Study ID `a8996ce4e0b44ae3c_s1` · [Open this study on the review website](../index.html#paper/siegel2020a)
