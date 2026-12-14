# Wittmann et al. (2016)

**Self-other mergence in the frontal cortex during cooperation and competition**

Wittmann, M. K., Kolling, N., Faber, N. S., Scholl, J., Nelissen, N., & Rushworth, M. F. S. (2016). Self-other mergence in the frontal cortex during cooperation and competition. *Neuron*, *91*(2), 482–493. https://doi.org/10.1016/j.neuron.2016.06.022

2016 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2016.06.022](https://doi.org/10.1016/j.neuron.2016.06.022)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Information about the other person's performance leaked into judgments of one's own ability and the reverse, with the direction of the leak depending on whether the relationship was cooperative or competitive, and dorsomedial frontal cortex tracked this mixing. Beliefs about self and other are not maintained independently but are bound together by the social relationship between them.

**Research question (LLM generated):** Whether estimates of one's own ability stay separate from estimates of a partner's when the two people are cooperating or competing.

**Study focus (LLM generated):** Self-other ability estimation; learning about own and others' abilities in cooperative vs competitive social contexts; self-other mergence (misattribution of performance information between self and other).

**Task description:** Participants performed reaction-time minigames in an MRI scanner while observing predetermined performance feedback for themselves and two confederate players. On each trial, they chose to engage or avoid cooperation/competition with a specified other player, rated expected performance for self and other, played the minigame, and received parametric feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other; own and other's performance feedback on minigames |
| Target (learns about) | Self (own ability estimate) and other (other's ability estimate); abilities are interdependent (self-other mergence) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate; fitted per subject; full parameterization in Supplemental Experimental Procedures 1, not available locally) |
| Y, fit to | choice behavior (performance feedback sequences) |

## Computational level

**Players:** Single agent (participant), multi-target (2 confederate players; one relevant per trial)

**Agent constellation:** Group [medium confidence] (On each trial the participant engages with one of two confederate 'relevant others' in a cooperative or competitive economic game with a joint payoff structure and an engage/avoid decision. Performance feedback for both self and other was predetermined/scripted rather than truly live, but the task is structurally a two-party interactive game (not passive observation), so coded as Dyadic-interactive.)

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Affective, moral and prosocial learning; Social exchange; Self-efficacy and ability beliefs; Competence and reliability as attributes; Self-other distinction; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Rating one's own and the relevant other player's expected performance on the upcoming minigame.
- Inference: Inferring one's own ability and the two other players' abilities from the recent history of parametric performance feedback.
- Action / policy: Deciding on each trial whether to engage in or avoid cooperation/competition with the specified other player given the threshold to be exceeded.

**Partner type:** artificial (Two other 'players' were said to perform the minigames simultaneously, but performance feedback for all three agents followed pre-determined schedules held constant across subjects.)

**Setting:** lab

**Stimuli:** Abstract minigames (time task, color task), numerical performance feedback on 15-point scale, cooperation/competition context cues, variable thresholds

### Main results and effect sizes

- Main Results:
- Self-other mergence (SOM) in cooperation: O-performance positively predicted S-ability ratings; reversed in competition (SOM_int(O/S), t_23 = 3.39, p = 0.0025)
- Reciprocal SOM: S-performance influenced O-ability ratings in context-dependent manner (SOM_int(S/O), t_23 = 3.21, p = 0.0039)
- S-performance signal in pgACC correlated with behavioral influence of S-performance on S-ability (r = 0.55, p = 0.0053)
- O-performance signal in area 9 predicted SOM_main(O/S) (r = -0.48, p = 0.0177)
- Contextual S-performance signal in area 9 predicted SOM_int(S/O) (r = 0.43, p = 0.0341)
- O-PE signal in area 9 predicted O-influence on S-pChange (r = 0.43, p = 0.0369)
- SOM also affected objective minigame performance adjustments (O-influence on S-pChange, t_23 = 2.25, p = 0.0346)
- Preference for cooperation over competition (t_23 = 3.82, p < 0.01)

**Effect sizes:**

- Main Results:
- Self-other mergence (SOM) in cooperation: O-performance positively predicted S-ability ratings; reversed in competition (SOM_int(O/S), t_23 = 3.39, p = 0.0025)
- Reciprocal SOM: S-performance influenced O-ability ratings in context-dependent manner (SOM_int(S/O), t_23 = 3.21, p = 0.0039)
- S-performance signal in pgACC correlated with behavioral influence of S-performance on S-ability (r = 0.55, p = 0.0053)
- O-performance signal in area 9 predicted SOM_main(O/S) (r = -0.48, p = 0.0177)
- Contextual S-performance signal in area 9 predicted SOM_int(S/O) (r = 0.43, p = 0.0341)
- O-PE signal in area 9 predicted O-influence on S-pChange (r = 0.43, p = 0.0369)
- SOM also affected objective minigame performance adjustments (O-influence on S-pChange, t_23 = 2.25, p = 0.0346)
- Preference for cooperation over competition (t_23 = 3.82, p < 0.01)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (own performance feedback on minigame) [non-social] |
| Target type | self [non-social] |
| Target content | state (self-ability estimate) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner reinforcement learning model (1 learning rate alpha per player; updates expected performance based on prediction error between feedback and expected performance). Confidence: MEDIUM -- model details referenced as being in "Supplemental Experimental Procedures 1" which is not accessible.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) -- fitted individually per subject; used to compute recency-weighted average of performance feedback (S-performance and O-performance). Exact values not reported in main text (supplement not accessible).
- Note: The RL model was used to generate summary statistics of performance histories (S-performance, O-performance) that were then used as regressors in behavioral GLMs and fMRI GLMs. It was not the primary model being tested; rather it served as a tool to summarize performance history.

**Update rule (LLM generated):**

```text
Performance_{t+1} = performance_t + α × PE_t (Eq. 1); PE_t = feedback_t − performance_t (Eq. 2) (formula applied separately for S, O1, O2, given minigame T1 or T2) (Supplemental Experimental Procedures 1, 'Reinforcement learning model', Neuron supplement mmc1.pdf p. 12-13)
```

**Social term (LLM generated):**

```text
No separate social term: the same delta rule with one shared α and one β tracks S-performance and O-performance for Self and the two other players; the social variables enter the decision rule EVengage = S-performance − O-performance − threshold (competition, Eq. 6a) and EVengage = (S-performance + O-performance)/2 − threshold (cooperation, Eq. 6b) (Supplemental Experimental Procedures 1, mmc1.pdf p. 13)
```

**Social parameter(s):** No explicitly designated social parameter. The model tracked S-performance and O-performance separately using the same RL update rule. The social component was captured in the behavioral GLM (context x O-performance interaction on S-ability).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL model (Rescorla-Wagner) | Rescorla-Wagner | unknown (supplement not accessible) | not reported in main text |

**Comparison metric:** Not reported in main text. The RL model was used as a descriptive tool rather than compared against alternatives.

**Fitting method:** individual-level-fit (fitted individually for each subject, per Supplemental Experimental Procedures 1)

**Fitted data:** choice behavior (performance feedback sequences)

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

**fMRI model type:** model-based fMRI (parametric regressors from RL model used in GLM); whole-brain analysis with subsequent ROI time-course analyses

**Analysis type:** both (whole-brain family-wise error cluster corrected z > 2.5, p < 0.05; followed by ROI time-course analyses)

**Contrasts:**

- S-performance parametric regressor > baseline: pgACC (0, 40, 6
- Z = 3.98), precuneus (-6, -64, 18
- Z = 3.38)
- O-performance parametric regressor > baseline: area 9 (2, 44, 36
- Z = 3.43)
- Context-dependent S-performance in area 9 (competition > cooperation interaction)
- O-PE signal in area 9 during feedback phase related to S-pChange

**Key regions:** ACC

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Perigenual anterior cingulate cortex (pgACC) | 0 | 40 | 6 |
| Precuneus | -6 | -64 | 18 |
| Brodmann area 9 | 2 | 44 | 36 |

## Study methodology, limitations and future directions

**Study design:** experiment (cooperative vs competitive social context (engage/avoid decision); relevant-other identity and minigame varied trialwise)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (19–31)

**Sample size:** N = 24 (26 recruited, 2 excluded for excessive motion; 9 female; aged 19-31)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived other-performance biased self-ability estimates in a context-dependent way (inflating them under cooperation, depressing them under competition), and self/other performance estimates predicted engage decisions and tracked activity in pgACC (self) and area 9 (other).)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge that the direction and strength of self-other mergence may depend on the social situation and other constraints
- that the effect could be a byproduct of relational computations rather than a primary cognitive mechanism
- that predetermined performance feedback was necessary for experimental control but limits naturalistic validity.

**Future directions (from the paper):**

- The strength of the direction of influence of self-other mergence (self to other or other to self) may depend on the social situation and other constraints.
- Area 9 may integrate self, other, and relational information to compute one's own position in a social network when an individual's status is a reflexion of its alliances, used to flexibly compute one's status within one's social network as circumstances change.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target+context |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params: MEDIUM -- exact parameter specifications and fitted values are in Supplemental Experimental Procedures 1 (not accessible)
- winning_model: MEDIUM -- full formula is in supplement
- model_comparison_metric: LOW -- no model comparison conducted; RL used as descriptive tool
- all_models_tested: LOW -- only one model described; cannot verify from supplement
- wc_guidelines items 3, 5, 6: MEDIUM -- could be described in supplement

## Task figure

![Task figure](../task_figures/aaa5af466851f84e7.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aaa5af466851f84e7_s1` · [Open this study on the review website](../index.html#paper/wittmann2016a)
