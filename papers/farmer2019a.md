# Farmer et al. (2019)

**The neural basis of shared preference learning**

Farmer, H., Hertz, U., & Hamilton, A. F. de C. (2019). The neural basis of shared preference learning. *Social Cognitive and Affective Neuroscience*, *14*(10), 1061–1072. https://doi.org/10.1093/scan/nsz076

2019 · peer-reviewed journal · [DOI: 10.1093/scan/nsz076](https://doi.org/10.1093/scan/nsz076)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Impressions of similarity appear to be built from a running record of whether the other person agrees with you, rather than from a representation of similarity itself: consistency-based quantities were tracked in dorsomedial prefrontal cortex, striatum and the mentalizing network, while the similarity account had no neural counterpart. Learning who is like you may reduce to accumulating agreement.

**Research question (LLM generated):** How the brain works out whether another person's aesthetic preferences resemble one's own.

**Study focus (LLM generated):** Shared preference learning — learning about the similarity of others' aesthetic preferences to one's own, and how the brain tracks preference similarity via consistency versus direct similarity mechanisms.

**Task description:** Participants chose which of two paintings they preferred, then observed the choices of two agents — a similar agent (ASim; 75% agreement) and a different agent (ADiff; 25% agreement) — across 80 trials in an fMRI scanner. After every 20 trials, participants rated each agent on similarity, likeability, and trustworthiness.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (two agents); agents' painting preference choices (agree/disagree with participant) |
| Target (learns about) | Other (each agent); preference similarity/consistency to self |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | none fitted (λ fixed at 0.5) |
| θ, social parameter | AC |
| Y, fit to | neural activity (parametric modulators in GLM) |

## Computational level

**Players:** Single agent (participant), multi-target (2 computer agents: ASim, ADiff)

**Agent constellation:** Dyadic-observation [medium confidence] (Participant passively observes the choices of two computer agents (ASim, ADiff) sequentially within each trial; neither agent responds to the participant's own choices. The spec's Dyadic-observation category is defined for exactly ONE observed agent, but here there are two independently-tracked agents observed one after another (not a simultaneous crowd/group), so this is coded as the closest fit (effectively two parallel dyadic-observation relationships) rather than Group.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Trait and impression learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting which painting each agent (ASim, ADiff) will choose on the current trial, generating similarity or consistency prediction errors.
- Inference: Inferring each agent's stable level of preference similarity to the self (accumulated similarity / accumulated consistency).
- Evaluation: Evaluating each agent on similarity, likeability and trustworthiness ratings collected after every 20 trials.

**Partner type:** artificial (Two 'previous participants' with names and faces were in fact computer agents whose choices were generated contingent on the participant's own choice (75% vs. 25% agreement).)

**Setting:** lab

**Stimuli:** Abstract and landscape paintings (paired), agent faces (from KDEF database), binary preference choices, 10-point rating scales

**Keywords:** fMRI, reinforcement learning, prediction error, self, social cognition

### Main results and effect sizes

- Main Results:
- Participants rated ASim as more similar, likeable, and trustworthy than ADiff (similarity: η²p = 0.58; liking: η²p = 0.58; trust: η²p = 0.31)
- Significant interaction between agent and session for similarity ratings (η²p = 0.25), indicating learning over time
- No brain areas tracked accumulated similarity (AS) from the similarity model
- dmPFC (bilateral superior medial frontal gyrus) tracked accumulated consistency (AC) from the consistency model
- Bilateral caudate nucleus tracked positive consistency prediction errors (PE_Con)
- Right angular gyrus, right STS, right SFS, and precuneus tracked negative consistency PE (i.e., increased activity for inconsistent agent choices)
- Occipital cortex (bilateral lateral occipital cortex, lingual gyrus) tracked negative similarity PE (unexpected dissimilarity)
- ADiff > ASim contrast: right inferior frontal sulcus (z = 3.86) and right fusiform gyrus (z = 3.51)

**Effect sizes:**

- Similarity ratings main effect of agent: η²p = 0.58
- Liking ratings main effect of agent: η²p = 0.58
- Trust ratings main effect of agent: η²p = 0.31
- Agent × session interaction for similarity: η²p = 0.25
- Neural effects reported as z-scores at peak voxels (see coordinates)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two computer agents posing as prior participants) [social] |
| Source content | action/policy (agents' painting preference choices) [social] |
| Target type | other (each agent individually) [social] |
| Target content | state (mental state; preference similarity/consistency to self) [social] |

## Algorithmic level

**Winning model:** Consistency RL model (fixed λ = 0.5; AC and PE_Con tracked per agent). The consistency model outperformed the similarity model in terms of brain areas showing significant tracking — dmPFC tracked AC, caudate tracked positive PE_Con, and mentalizing network tracked negative PE_Con. The similarity model only captured occipital cortex responses to unexpected dissimilarity.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- λ (learning rate) = 0.5 (fixed a priori, not fitted)
- AS (accumulated similarity; initial value = 0) — similarity model
- PE_Sim (similarity prediction error) — similarity model
- AC (accumulated consistency; initial value = 0) [S] — consistency model
- PE_Con (consistency prediction error) [S] — consistency model

**Update rule (LLM generated):**

```text
PE_Con_n(t) = ChoiceCon(t) − AC_n(t) [3]; AC_n(t+1) = AC_n(t) + λ ∗ PE_Con_n(t) [4], where ChoiceCon(t) = 1 if the agent's choice was consistent with their overall similarity to the participant's choice and −1 if inconsistent, λ = 0.5, initial AC = 0 (Methods, 'Model-based fMRI analysis'); the similarity model is PE_Sim_n(t) = ChoiceSim(t) − AS_n(t) [1]; AS_n(t+1) = AS_n(t) + λ ∗ PE_Sim(t) [2]
```

**Social term (LLM generated):**

```text
PE_Con_n(t) = ChoiceCon(t) − AC_n(t) [3], with n = ASim or ADiff the agent and ChoiceCon(t) coding whether the agent's choice conformed to its established similarity to the participant (Methods, 'Model-based fMRI analysis')
```

**Social parameter(s):** AC (accumulated consistency) — tracks the consistency of each agent's preference similarity to the participant across trials, representing a person-specific model of the other. PE_Con (consistency prediction error) — signals whether an agent's choice is consistent or inconsistent with their established pattern of similarity to the participant.

**Social parameter, fitted value:** AC = 0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Similarity RL model | Rescorla-Wagner | 1 | model-based fMRI (neural fit comparison) |
| Consistency RL model | Rescorla-Wagner | 1 | model-based fMRI (neural fit comparison) |

**Comparison metric:** Model-based fMRI comparison (brain areas tracked by each model's parametric regressors; no formal behavioral model comparison metric — models were not fit to behavioral data but compared by neural evidence)

**Fitting method:** params-calculated-independently (learning rate fixed at 0.5; model parameters calculated from task structure without fitting to behavioral responses)

**Fitted data:** neural activity (parametric modulators in GLM)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors)

**Analysis type:** whole-brain

**Contrasts:**

- ADiff > ASim outcome screen: rIFS (z = 3.86), rFG (z = 3.51)
- Negative PE_Sim conjunction (ASim ∩ ADiff): bilateral LOC, lingual gyrus (z = 3.79–4.06)
- Positive AC conjunction (ASim ∩ ADiff): bilateral smFG/dmPFC (z = 3.17–3.37)
- Positive PE_Con conjunction (ASim ∩ ADiff): bilateral caudate nucleus (z = 3.90–4.54)
- Negative PE_Con conjunction (ASim ∩ ADiff): rAG (z = 4.22), rSFS (z = 4.20), rSTS (z = 3.19–3.85), precuneus (z = 3.72), rMTG (z = 3.46)

**Key regions:** caudate, mPFC, dmPFC, ACC, STS, precuneus, FFA

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, STS, TPJ, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right inferior frontal sulcus (BA44) | 38 | 10 | 34 |
| Right fusiform gyrus (BA18) | 14 | -82 | -10 |
| Right lateral occipital gyrus (BA19) | 30 | -82 | -14 |
| Left lateral occipital gyrus (BA18) | -28 | -94 | 16 |
| Right lateral occipital gyrus (BA37) | 32 | -54 | -16 |
| Right lateral occipital gyrus (BA18) | 24 | -90 | 18 |
| Right middle occipital gyrus (BA19) | 36 | -80 | 22 |
| Left lingual gyrus (BA17) | -6 | -78 | 8 |
| Right lateral occipital gyrus (BA19) | 28 | -82 | -16 |
| Left lateral occipital gyrus (BA37) | -28 | -60 | -16 |
| Left fusiform gyrus (BA37) | -26 | -48 | -14 |
| Right superior medial frontal gyrus (BA9) | 8 | 56 | 34 |
| Left superior medial frontal gyrus (BA10) | -2 | 54 | 24 |
| Right superior medial frontal gyrus (BA10) | 6 | 56 | 22 |
| Left corpus callosum | -12 | -6 | 28 |
| Right caudate nucleus | 16 | -6 | 28 |
| Left corpus callosum | -4 | 14 | 12 |
| Right angular gyrus (BA40) | 56 | -46 | 50 |
| Right intraparietal sulcus (BA40) | 32 | -50 | 40 |
| Right superior frontal sulcus (BA10) | 34 | 50 | 10 |
| Right superior temporal sulcus (BA37) | 60 | -58 | 16 |
| Right superior temporal sulcus (BA41) | 44 | -42 | 20 |
| Right superior temporal sulcus (BA39) | 42 | -54 | 16 |
| Right precuneus (BA39) | 10 | -56 | 48 |
| Right middle temporal gyrus (BA21) | 60 | -20 | -16 |
| Right superior temporal sulcus (BA21) | 62 | -28 | -10 |
| Left lateral occipital gyrus (BA18) | -30 | -92 | 22 |
| Left cuneus (BA18) | -12 | -88 | 16 |
| Right lateral occipital gyrus (BA37) | 32 | -54 | -16 |
| Right fusiform gyrus (BA19) | 30 | -64 | -14 |
| Right fusiform gyrus (BA37) | 28 | -46 | -14 |
| Left lingual gyrus (BA17) | -6 | -78 | 8 |
| Left lingual gyrus (BA18) | -8 | -70 | -2 |
| Right occipital superior gyrus (BA18) | 24 | -92 | 16 |
| Right middle occipital gyrus (BA19) | 36 | -80 | 22 |
| Right lateral occipital gyrus (BA19) | 28 | -82 | -16 |
| Left lateral occipital gyrus (BA37) | -28 | -60 | -16 |
| Left fusiform gyrus (BA37) | -26 | -48 | -14 |
| Left corpus callosum | -2 | 14 | 10 |
| Right corpus callosum | 16 | -6 | 28 |
| Right superior temporal sulcus (BA37) | 62 | -58 | 12 |
| Right supramarginal gyrus (BA40) | 58 | -42 | 46 |
| Right intraparietal sulcus (BA7) | 28 | -50 | 42 |
| Right superior frontal sulcus (BA10) | 34 | 50 | 10 |
| Right precuneus | 8 | -58 | 48 |
| Right middle temporal gyrus (BA20) | 62 | -24 | -14 |
| Right middle temporal gyrus (BA21) | 64 | -18 | -8 |

## Study methodology, limitations and future directions

**Study design:** experiment (agent choice-similarity probability (similar agent agrees 75%, different agent 25%); agent identity ASim vs ADiff)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=25.1)

**Sample size:** N = 25 (mean age 25.1 ± 5.7 years; 11 male); n = 18 for behavioral ratings analysis (7 excluded due to data recording issues); all 25 used for fMRI analysis.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Two RL model accounts (similarity vs consistency) were used as parametric fMRI modulators to characterize which representation the brain tracked; consistency-based signals dominated, but parameters were fixed rather than linked to a manipulation as an outcome.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The task did not allow collection of trial-by-trial behavioural data showing what participants had learnt about the agents, because the authors wanted participants to learn implicitly rather than making explicit predictions
- a learning rate of 0.5 was approximated and used in the RL models rather than fitted, raising the possibility of a weak fit between the model learning rate and participants' actual learning rate
- however, the main predictions related to the direction of tracked PEs and accumulated preferences, which are less likely to be affected by this approximation.

**Future directions (from the paper):**

- Further research in this area could build on our results by examining whether the neural correlates of similarity learning are modulated by having pre-existing cues about how similar that person is to oneself.
- it is possible that this consistency approach also applies to learning about other domains including people's traits, attitudes and competence.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | structural; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_comparison_metric: MEDIUM — no formal behavioral model comparison; models compared by neural evidence only
- winning_model: MEDIUM — "winning" determined by which model produced more significant neural activations, not by formal model fit statistics
- model_params (learning rate): HIGH — explicitly stated as fixed at 0.5
- how_model_fit: HIGH — explicitly stated that parameters were not fit to behavioral data

## Task figure

![Task figure](../task_figures/ae331daacca1dedbe.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ae331daacca1dedbe_s1` · [Open this study on the review website](../index.html#paper/farmer2019a)
