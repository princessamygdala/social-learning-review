# Kang et al. (2021)

**Why we learn less from observing outgroups**

Kang, P., Burke, C. J., Tobler, P. N., & Hein, G. (2021). Why we learn less from observing outgroups. *The Journal of Neuroscience*, *41*(1), 144–152. https://doi.org/10.1523/JNEUROSCI.0926-20.2020

2021 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.0926-20.2020](https://doi.org/10.1523/JNEUROSCI.0926-20.2020) · [code/repository](https://osf.io/savw4/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The group difference is specific to learning from what an outgroup member did, not from what happened to them. People discount others' actions as a source of information when they view those others as outsiders, while learning from observed outcomes is left intact, which locates intergroup bias in imitation rather than in reward processing.

**Research question (LLM generated):** Why people learn less from watching a member of an outgroup than from watching a member of their own group.

**Study focus (LLM generated):** Observational learning — ingroup vs. outgroup action and outcome learning

**Task description:** Participants observed an ingroup (same political leaning) or outgroup (opposite political leaning) demonstrator choose between two fractal images with different reward probabilities. In action_outcome blocks they saw both the demonstrator's choice and outcome; in action_only blocks they saw only the choice. Participants then chose between the same fractals to maximize their own rewards.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (ingroup/outgroup demonstrator); observed actions and outcomes of demonstrator |
| Target (learns about) | World; stimulus-reward contingencies (reward probability of fractal images) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ω (common), κ_ingroup, κ_outgroup, perseverance |
| θ, social parameter | κ_ingroup |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 demonstrators: 1 ingroup, 1 outgroup; computer-generated choices presented as social agents)

**Agent constellation:** Dyadic-observation (Participant passively observes prerecorded choices/outcomes of one demonstrator at a time (ingroup or outgroup); demonstrators do not respond to the participant.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Groups, identity and social structure; Observational learning; Prejudice and intergroup bias

**Agent goal:**

- Prediction: Predicting which fractal the demonstrator will choose (action prediction error) and what outcome that choice will deliver (outcome prediction error).
- Evaluation: Estimating the reward probability attached to each of the two fractal images from what was observed, weighted differently for ingroup and outgroup sources.
- Action / policy: Choosing between the same two fractals on one's own behalf after each observation phase.

**Partner type:** artificial (Demonstrator choices were computer-simulated but participants believed they came from a real left-wing (ingroup) or right-wing (outgroup) individual whose political ratings they had seen during a pre-scan group induction.)

**Setting:** lab

**Stimuli:** Abstract fractal images, binary reward outcomes (0 or 10), abstract symbols representing demonstrators, political initiative rating scales for group induction

**Keywords:** fMRI, ingroup, observational reinforcement learning, outgroup, prediction error

### Main results and effect sizes

- Main Results:
- Outgroup deficit in observational learning: fewer correct choices after observing outgroup vs. ingroup demonstrator (F(1,28) = 7.839, η² = 0.219)
- Outgroup deficit driven by action-only condition (F(1,28) = 7.421, η² = 0.210), marginal in action-outcome condition (F(1,28) = 3.323, η² = 0.106)
- Outgroup vs. computer demonstrator: fewer correct choices (F(1,57) = 14.343, η² = 0.201), confirming outgroup deficit rather than ingroup enhancement
- Model comparison: best model has common outcome weight (ω) but separate action weights (κ) for ingroup vs. outgroup
- κ-ingroup > κ-outgroup (Wilcoxon z = 3.13)
- Left IFG activity correlated with ingroup vs. outgroup differential κ (MNI: -34, 0, 28; Z = 4.07, p_FWE = 0.041)

**Effect sizes:**

- η² = 0.219 (group effect on correct choices, fMRI study)
- η² = 0.210 (group effect, action-only condition)
- η² = 0.106 (group effect, action-outcome condition, marginal)
- η² = 0.201 (outgroup vs. computer demonstrator)
- z = 3.13 (κ-ingroup vs. κ-outgroup, Wilcoxon)
- Z_stats = 4.07 (IFG correlation with differential κ, whole-brain FWE corrected p = 0.041)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ingroup or outgroup demonstrator) [social] |
| Source content | action/policy (observed choices) and outcome (observed reward feedback) [social] |
| Target type | world (reward probabilities of fractal stimuli) [non-social] |
| Target content | stimulus (stimulus-reward contingencies) [non-social] |

## Algorithmic level

**Winning model:** Observational RL with common outcome weight (ω) and separate action weights (κ_ingroup, κ_outgroup); softmax with perseverance parameter (range 0–3)  Equations: - sOPE = R^other_t - Q^other_outcome_(t-1) (simulated outcome prediction error) - APE = A^other_t - P^subject_(t-1) (action prediction error) - Q update (outcome): Q^subject_(t) = Q^subject_(t-1) + ω × sOPE - P update (action): P^subject_(t) = P^subject_(t-1) + κ × APE - ω common for ingroup/outgroup; κ separate for ingroup/outgroup

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (observational reinforcement learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- ω (outcome learning weight; range -1 to 1): weights simulated outcome prediction errors for updating Q values. Common across ingroup and outgroup. Mean fitted value: not reported.
- κ_ingroup [S] (action learning weight, ingroup; range -1 to 1): weights action prediction errors from ingroup demonstrator. Mean fitted value: not reported (but significantly > κ_outgroup).
- κ_outgroup [S] (action learning weight, outgroup; range -1 to 1): weights action prediction errors from outgroup demonstrator. Mean fitted value: not reported.
- Perseverance parameter (range 0–3): softmax perseverance. Mean fitted value: not reported.

**Update rule (LLM generated):**

```text
Materials and Methods 'Computational model', Eqs. 1–4 (p. 147–148): sOPE = R^other_t − Q^other_outcome_{t−1}(a) (1); APE = A^other_t − P^subject_{t−1, other action}(a) (2); Q^subject_{t, other outcome}(a) = Q^subject_{t−1, other outcome}(a) + ω·(R^other_t − Q^other_{t−1, other outcome}(a)) (3); P^subject_{t, other action}(a) = P^subject_{t−1, other action}(a) + κ·(A^other_t − P^subject_{t−1, other action}(a)) (4)
```

**Social term (LLM generated):**

```text
Eq. 4 (p. 148): P^subject_t(a) = P^subject_{t−1}(a) + κ·APE, 'the action learning weight κ denotes the degree to which participants integrate the APEs into their own choice'; winning model has common ω but separate κ_ingroup and κ_outgroup (κ range −1 to 1)
```

**Social parameter(s):** κ_ingroup and κ_outgroup — action learning weights capturing how strongly participants rely on observed ingroup vs. outgroup action prediction errors for their own choices. The key finding is κ_ingroup > κ_outgroup, indicating reduced reliance on outgroup action information.

**Social parameter, fitted value:** κ_ingroup (range -1–1)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Common ω, common κ | Observational RL | 3 | AIC |
| Separate ω, common κ | Observational RL | 4 | AIC |
| Common ω, separate κ | Observational RL | 4 | AIC |
| Separate ω, separate κ | Observational RL | 5 | AIC |

**Comparison metric:** AIC (summed maximum likelihood across all conditions and trials per participant)

**Fitting method:** individual-level-fit (models fitted at the individual level using maximum likelihood estimation via bbmle package in R)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors — trial-by-trial sOPE and APE from computational model used as parametric modulators in GLM)

**Analysis type:** whole-brain (all analyses used whole-brain cluster-level FWE correction p < 0.05, with cluster-inducing voxel-level threshold p < 0.001)

**Contrasts:**

- sOPE parametric modulator (ingroup + outgroup combined): DMPFC, bilateral insula, caudate, midbrain (inverse coding — activity increases with decreasing sOPE)
- APE parametric modulator (ingroup + outgroup combined): bilateral IFG, parietal cortex, bilateral cerebellum/occipital
- Ingroup vs. outgroup sOPE: no significant differences at corrected threshold
- Ingroup vs. outgroup APE: no significant differences at corrected threshold
- Second-level regression: κ_ingroup minus κ_outgroup correlated with ingroup vs. outgroup action observation activity in left IFG (MNI: -34, 0, 28
- Z = 4.07
- p_FWE = 0.041)

**Key regions:** caudate, mPFC, dmPFC, insula, AI, IFG, parietal, midbrain

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, insula, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| DMPFC | -2 | 8 | 54 |
| Caudate (L) | -16 | 10 | 6 |
| Insula (L) | -42 | 16 | 4 |
| Insula (R) | 38 | 6 | -8 |
| Midbrain | -10 | -36 | -34 |
| Precuneus | -26 | -54 | 46 |
| Inferior frontal gyrus (L) | -46 | 8 | 34 |
| Inferior frontal gyrus (R) | 42 | 6 | 34 |
| Precuneus/inferior parietal lobe (R) | 34 | -68 | 40 |
| Inferior parietal lobe (L) | -38 | -48 | 44 |
| Cerebellum/occipital lobe (R) | 30 | -62 | 0 |
| Cerebellum/occipital lobe (L) | -34 | -74 | -20 |
| Left IFG (posterior) | -34 | 0 | 28 |

## Study methodology, limitations and future directions

**Study design:** experiment (demonstrator group membership (ingroup vs outgroup, induced via political attitude) and observation of actions-only vs actions+outcomes)

**Field of study:** Neuroscience

**Method:** fMRI (main study); behavioral (control study)

**Population:** healthy adults (M=22.51)

**Sample size:** fMRI study: N = 29 (of 32 recruited; 19 females; mean age 22.51 ± 0.54 years; 3 excluded for right-wing attitudes). Control behavioral study: N = 30 (of 33 recruited; 18 females; mean age 23.25 ± 3.34 years; 3 excluded for right-wing attitudes). All right-handed, Swiss, politically left-wing.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The action prediction error weight k was larger for ingroup than outgroup demonstrators while outcome weight phi was common across groups; the ingroup-outgroup k difference correlated with lateral prefrontal/IFG activity.)

**Code / repository:** [https://osf.io/savw4/](https://osf.io/savw4/)

**Limitations (from the paper):**

- Used exclusively political attitude to manipulate group membership
- studied left-wing participants only — future research should study right-wing individuals or other political groups
- relatively small sample size — recent studies recommend larger samples for replicable fMRI findings
- correlation findings should be reassessed with a larger sample
- did not specify which outgroup attributes drive the group differences in observational learning mechanisms
- did not investigate whether participants' trust of outgroup actions or individual impressions/emotions toward the outgroup modulate the deficit

**Future directions (from the paper):**

- That said, future research may want to investigate observational learning with a different group manipulation.
- Future research may also want to study right-wing individuals or other political groups to generalize our findings.
- Future research may want to investigate whether the observed difference in observational learning arose because participants are less likely to trust outgroup actions without disambiguating feedback about the correctness of the outgroup demonstrator's choice.
- It is conceivable that the individual impressions and/or emotions toward the respective outgroup might modulate the outgroup-related observational learning deficits observed in our study, an assumption that should be investigated in future studies.
- However, the putative link with the mirror system will need to be tested formally.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params (MEDIUM): Mean fitted values for ω, κ_ingroup, κ_outgroup, and perseverance parameter not reported in main text or supplement. Only the direction of the κ difference is reported.
- all_models_tested n_params (MEDIUM): Exact parameter counts inferred from model structure (ω, κ, perseverance as base = 3 params; +1 for each separated parameter). Not explicitly enumerated in paper.

## Task figure

![Task figure](../task_figures/a3131de84618ce7d6.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a3131de84618ce7d6_s1` · [Open this study on the review website](../index.html#paper/kang2021a)
