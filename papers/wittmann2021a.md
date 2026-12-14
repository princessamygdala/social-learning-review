# Wittmann et al. (2021)

**Causal manipulation of self-other mergence in the dorsomedial prefrontal cortex**

Wittmann, M. K., Trudel, N., Trier, H. A., Klein-Flügge, M. C., Sel, A., Verhagen, L., & Rushworth, M. F. S. (2021). Causal manipulation of self-other mergence in the dorsomedial prefrontal cortex. *Neuron*, *109*(14), 2353–2361. https://doi.org/10.1016/j.neuron.2021.05.027

2021 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2021.05.027](https://doi.org/10.1016/j.neuron.2021.05.027) · [code/repository](https://osf.io/h7jf8/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: code available, fMRI / stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Ability estimates for self and partner contaminated one another in a way that depended on whether the relationship was cooperative or competitive, and disrupting dorsomedial prefrontal cortex increased that contamination while reducing the signal tracking it. The region appears to protect the boundary between self and other during learning rather than to represent other people as such.

**Research question (LLM generated):** Whether estimates of one's own and another person's ability interfere with each other, and whether dorsomedial prefrontal cortex keeps them apart.

**Study focus (LLM generated):** Self-other mergence — learning about one's own and others' abilities in cooperative and competitive social contexts, and the causal role of dmPFC in separating self and other performance representations.

**Task description:** Participants performed short reaction-time-based "minigames" and received predetermined performance feedback for themselves and two other players on each trial, while making engage/avoid decisions in cooperative or competitive contexts. Before each minigame, participants rated expected performance for self and the relevant other player, providing a behavioral readout of ability estimation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; own and other player's performance feedback in minigames |
| Target (learns about) | Self and other; ability estimates for self and other player (modulated by cooperation/competition context) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature) |
| Y, fit to | choice behavior (ratings and engage/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (2 other players; cooperative or competitive pairing per trial)

**Agent constellation:** Group [medium confidence] (Participants received predetermined performance feedback for themselves and two other players simultaneously each trial and rated ability estimates for self and others; only one of the two others is contextually relevant (cooperative/competitive) per trial. Feedback schedules were predetermined (non-reciprocal/non-live), so this is not a fully live interactive dyad; coded as Group given the simultaneous multi-target (2 others) tracking rather than a single fixed partner, though a Dyadic-observation reading is also defensible.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Self in the social world; Mentalizing and social inference; Modulators and contexts of learning; Self-other distinction; Self-efficacy and ability beliefs; Competence and reliability as attributes; Brain stimulation

**Agent goal:**

- Prediction: Rating, at the start of each trial, how well the self or the relevant other player will perform in the upcoming minigame.
- Inference: Estimating the underlying ability of oneself (S-ability) and of each other player (O-ability) from recency-weighted performance feedback histories.
- Action / policy: Deciding trial by trial whether to engage in or avoid the cooperative or competitive pairing with the specified other player, given the current ability estimates.

**Partner type:** artificial (Two nominal 'other players' whose performance feedback followed predetermined schedules matched across participants; the authors describe procedures (false-start trials) used specifically to make the predetermined feedback believable.)

**Setting:** lab

**Stimuli:** Abstract minigames (reaction-time perceptual tasks), numerical performance feedback on 15-point scales, player initials, cooperative/competitive context cues

### Main results and effect sizes

- Main Results:
- Self-other mergence (SOM) present at baseline: O-ability influenced more positively by S-performance in cooperation than competition (SOM_int(S/O): t(55) = 3.233)
- S-ability similarly influenced by O-performance in a context-dependent manner (SOM_int(O/S): t(55) = 2.162)
- cTBS to dmPFC reduced neural SOM_int(S/O) signal in dmPFC (z = 3.94 at MNI 6/46/30)
- cTBS to dmPFC increased behavioral SOM_int(S/O) (group × stimulation interaction: F(1,54) = 6.681; within dmPFC group: t(27) = 2.578)
- S-performance signal during competition reduced after dmPFC cTBS vs. vertex (z = −4.27 at MNI −4/46/24; survived whole-brain correction)

**Effect sizes:**

- SOM_int(S/O) group × stimulation interaction: F(1,54) = 6.681
- SOM_int(S/O) within dmPFC group cTBS effect: t(27) = 2.578
- Neural SOM_int(S/O) dmPFC > vertex: z = 3.94
- S-performance competition dmPFC > vertex: z = −4.27
- S-performance competition dmPFC alone: z = −3.91

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (performance feedback) [non-social] |
| Target type | self [non-social] |
| Target content | state (ability estimate) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 α, 1 β); performance estimates updated via PE-based learning rule; ratings modeled with softmax

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): fitted per group (dmPFC group and vertex group separately); exact fitted values not reported
- β (inverse temperature): fitted per group; exact fitted values not reported

**Update rule (LLM generated):**

```text
performance_{t+1} = performance_t + α × PE_t [Eq. 1, STAR Methods 'Reinforcement learning model'; 'formula was applied separately for S, O1, O2, given T1 or T2']; PE_t = feedback_t − performance_t [Eq. 2]; P(positiveRating) = exp[β × (performance − ratingmarker)] / (exp[β × (performance − ratingmarker)] + 1) [Eq. 3]
```

**Social parameter(s):** None explicitly designated. The model itself does not contain a social parameter — it tracks performance for self and other independently. Social effects (SOM) are measured at the GLM regression level, not within the RL model.

### Model comparison

- [{"name": "RL model (PE-based performance tracking + softmax)", "family": "Rescorla-Wagner", "n_params": 2, "metric": "NLL (negative log-likelihood)"}]
- Note: Only one model was tested. The RL model served as a tool to derive performance estimates (S-performance, O-performance) for subsequent GLM analyses, not as a model comparison exercise. The paper's primary analytical focus was on behavioral and neural GLM regressions testing SOM effects.

**Comparison metric:** NLL (negative log-likelihood); no formal model comparison conducted (single model)

**Fitting method:** group-level-fit (parameters fitted by minimizing NLL across all trials from both fMRI sessions from all participants within each group)

**Fitted data:** choice behavior (ratings and engage/avoid decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from RL model)

**Analysis type:** ROI (primary analyses conducted within 16-mm sphere around dmPFC stimulation coordinates; whole-brain maps shown for transparency but not formally tested except for S-performance competition contrast which survived whole-brain correction)

**Contrasts:**

- S-performance × context (neural SOM_int(S/O)): dmPFC [cTBS − no-cTBS] > vertex [cTBS − no-cTBS] (z = 3.94 at 6/46/30)
- S-performance during competition: dmPFC [cTBS − no-cTBS] > vertex [cTBS − no-cTBS] (z = −4.27 at −4/46/24
- whole-brain corrected)
- S-performance during competition: dmPFC [cTBS − no-cTBS] (z = −3.91 at 0/44/26)

**Key regions:** mPFC, dmPFC, ACC, sgACC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, ACC, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC (SOM_int(S/O), dmPFC > vertex × cTBS) | 6 | 46 | 30 |
| dmPFC (S-performance competition, dmPFC > vertex × cTBS) | −4 | 46 | 24 |
| dmPFC (S-performance competition, dmPFC cTBS − no-cTBS) | 0 | 44 | 26 |
| cTBS stimulation target (dmPFC area 9) | 2 | 44 | 36 |
| pgACC (reference ROI) | 0 | 40 | 6 |
| sgACC (reference ROI) | 9 | 26 | −14 |
| Vertex control stimulation site | 0 | −34 | 72 |

## Study methodology, limitations and future directions

**Study design:** experiment (cTBS to dmPFC (area 9) vs vertex (between-group); within-task cooperation vs competition social context)

**Intervention:** continuous theta-burst stimulation (cTBS) to dmPFC vs vertex (offline TMS, between-groups)

**Field of study:** Neuroscience

**Method:** fMRI, TMS (cTBS)

**Population:** healthy adults (18–39)

**Sample size:** N = 56 (28 dmPFC group, 28 vertex group); age range 18–39; 26 female. 65 recruited total, 9 excluded (2 premature cessation, 4 technical difficulties, 2 inability to follow procedure, 1 believed deception).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (RL modeling was used to derive S- and O-performance estimates feeding the SOM regression measure; the cTBS effect was expressed on the (regression-based) neural and behavioral self-other mergence measures rather than on a fitted model parameter, so dmPFC cTBS increased behavioral SOM relative to vertex.)

**Code / repository:** [https://osf.io/h7jf8/](https://osf.io/h7jf8/)

**Limitations (from the paper):**

- Authors note that the within-participant dmPFC group correlation between neural and behavioral SOM was not significant
- they acknowledge potential ambiguities in interpreting correlations between behavior and neural activity across participants
- they note the need for causal methods beyond correlational fMRI to disambiguate interpretations
- they acknowledge that the cTBS effect was particularly pronounced during competition and offer a post-hoc explanation for this asymmetry.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `winning_model` (MEDIUM): Only one model tested; the RL model is a preprocessing tool rather than the primary analytical focus
- `model_params` (LOW): Exact fitted values for α and β not reported in paper
- `social_param` (HIGH): No social parameter in the RL model — social effects assessed via GLM regression, not within the computational model
- `eligibility_flag` (MEDIUM): Authors explicitly describe SOM as "decision-related rather than learning-related" — borderline inclusion
- `effect_size` (MEDIUM): Effect sizes reported as F-values, t-values, and z-values rather than standardized effect sizes (Cohen's d, η², etc.)

---

Study ID `a26945158028580df_s1` · [Open this study on the review website](../index.html#paper/wittmann2021a)
