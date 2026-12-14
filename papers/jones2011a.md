# Jones et al. (2011)

**Behavioral and neural properties of social reinforcement learning**

Jones, R. M., Somerville, L. H., Li, J., Ruberry, E. J., Libby, V., Glover, G., Voss, H. U., Ballon, D. J., & Casey, B. J. (2011). Behavioral and neural properties of social reinforcement learning. *The Journal of Neuroscience, 31*(37), 13039–13045.

2011 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.2972-11.2011](https://doi.org/10.1523/JNEUROSCI.2972-11.2011)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Being liked by a specific peer is learned incrementally, with mismatches between expected and received acceptance tracked in striatal and cingulate regions ordinarily associated with reward. Social approval therefore behaves as a reinforcer that supports value learning about particular people rather than as a categorically different kind of feedback.

**Research question (LLM generated):** Whether signals of peer acceptance are learned about through the same reinforcement mechanisms that support learning from other rewards.

**Study focus (LLM generated):** Social reinforcement learning — learning from positive social interactions (peer acceptance) via reinforcement learning mechanisms.

**Task description:** Participants viewed faces of three peers, each associated with a distinct probability (33%, 66%, 100%) of providing positive social reinforcement (a note indicating interest). Participants made a simple button press to a wink stimulus and received probabilistic social feedback, with likeability ratings and reaction times serving as indices of learning.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (peers); social acceptance/rejection feedback (note delivery) |
| Target (learns about) | Other (peers); social value/likeability — expected probability of social reinforcement |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), V0 (initial expected value) |
| Y, fit to | Response times (reaction times) |

## Computational level

**Players:** Single agent (participant), multi-target (3 peers)

**Agent constellation:** Dyadic-observation [medium confidence] (Participant learns from three distinct peers, each with a fixed reinforcement probability, shown one at a time (never simultaneously) and never responding to participant's behavior; no network/hierarchy structure, so coded as Group (multi-target exposure) rather than a single Dyadic-observation.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Affective, moral and prosocial learning; Mentalizing and social inference; Social approval and self-esteem; Evaluative feedback from an agent; Social affiliation and relational value; Trait and impression learning

**Agent goal:**

- Prediction: Predicting the probability that a given peer's face will be followed by a note to the participant, tracked by trial-wise Rescorla-Wagner expected value fitted to speeding of reaction times.
- Evaluation: Assigning acquired value to each peer cue, expressed in post-task likeability ratings that declined linearly with that peer's reinforcement probability and in rACC tracking of modulations of expected cue value.

**Partner type:** artificial (Photographs of putative real peers the participant had selected, but note delivery was fully experimenter-scripted at fixed probabilities and the between-run notes were written by the experimenters.)

**Setting:** lab

**Stimuli:** Peer face photographs, wink detection task, note feedback (social acceptance)

### Main results and effect sizes

- Social preference tracked reinforcement probability: reinforcement probability × time (pre- vs post-interaction) interaction on likeability ratings, F(2,78) = 5.48, with post-task ratings decreasing linearly as interaction probability decreased (linear term F(1,39) = 7.17)
- Pre-task likeability was equivalent across the three peers (ps > 0.48); after the task the Frequent (t(39) = -2.26) and Continuous (t(39) = -2.68) peers were rated more likeable than the Rare peer, with no difference between Frequent and Continuous (t(39) = -0.69, n.s.)
- Attractiveness ratings were not modulated by task condition (all ps > 0.09), indicating specificity to likeability
- Accuracy was at ceiling (95.63%, SD = 3.54) and unaffected by condition (ps > 0.29)
- Reaction times showed learning: reinforcement probability × time interaction F(2,84) = 3.98; no early-trial differences (ps > 0.41) but faster late-trial responses for Frequent than Rare reinforcement (t(42) = 2.49) and a trend for Continuous versus Rare (t(42) = 2.01); overall late < early trials F(1,42) = 15.21; no main effect of reinforcement probability F(2,84) = 1.43
- Reversal confirmed implicit learning: time (sixth run vs reversal) × reinforcement probability interaction F(1,42) = 10.15, with significant speeding when the Rare condition switched to Continuous reinforcement (t(42) = 3.13); no change in the unreversed Frequent condition (t(42) = -1.48, n.s.)
- Trial-to-trial: participants were faster on the trial after not receiving positive reinforcement (mean z-scored RT = -0.01, SD = 0.13) than after receiving it (0.07, SD = 0.1), t(42) = 2.86
- Model-based fMRI: the Rescorla-Wagner prediction error signal correlated positively with activity in rostral ACC (2, 29, 11; t = 4.23; 316 voxels), right anterior insula (32, 11, -10; t = 3.55), left ventral striatum (-4, 5, 5; t = 3.89) and left orbitofrontal cortex (-32, 26, -7; t = 3.47, small-volume corrected), delineating an orbitofrontostriatal circuit
- Expected cue value (V_t) at the cue phase correlated with rostral ACC only; no other region survived whole-brain correction and no frontostriatal region showed negative correlation with expected value
- Learning appeared largely implicit: 93% of participants could not articulate the reinforcement patterns

**Effect sizes:**

- No standardized effect sizes (d, r, η², BF, R²) are reported. Results are given as F and t statistics with p-values: likeability probability × time F(2,78) = 5.48; linear trend F(1,39) = 7.17; Frequent vs Rare t(39) = -2.26; Continuous vs Rare t(39) = -2.68; RT probability × time F(2,84) = 3.98; late vs early F(1,42) = 15.21; Frequent vs Rare late trials t(42) = 2.49; reversal interaction F(1,42) = 10.15; Rare-to-Continuous speeding t(42) = 3.13; post-omission speeding t(42) = 2.86. Imaging reported as peak t values.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (peers) [social] |
| Source content | outcome (social acceptance/note feedback) [social] |
| Target type | other (peers) [social] |
| Target content | state (social value/likeability) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 α, 1 V₀; group-level fit via linear regression to RT)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): mean = 0.15 (individual fits); group-level fit α = 0.07
- V₀ (initial expected value): fitted via linear regression  No parameters specifically marked as social — the standard RW model was applied to social reinforcement without social-specific parameters.

**Update rule (LLM generated):**

```text
δ = R − V; V_{t+1} = V_t + αδ_t for given trial t (Materials and Methods, 'Reinforcement learning model'; R = positive social feedback or no positive social feedback)
```

**Social parameter(s):** None — standard RW applied to social domain without social-specific parameters.

### Model comparison

- Only one model tested:
- [{"name": "Rescorla-Wagner", "family": "Rescorla-Wagner", "n_params": 2, "metric": "linear regression (r)"}]

**Comparison metric:** N/A — only one model tested

**Fitting method:** Group-level fit — linear regression of RW-derived PE and V values to trial-by-trial reaction times across all participants to obtain single set of parameters (α, V₀); individual learning rates also estimated.

**Fitted data:** Response times (reaction times)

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

**fMRI model type:** Model-based fMRI (parametric regressors) — PE and expected value from RW model used as parametric regressors in GLM.

**Analysis type:** Both (whole-brain corrected for PE and EV analyses; ROI/small volume correction for OFC)

**Contrasts:**

- Positive correlation with prediction error (δ_t) at feedback phase → VS, rACC, anterior insula, OFC
- Positive correlation with expected value (V_t) at cue phase → rACC

**Key regions:** VS, striatum, OFC, ACC, rACC, insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, insula, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R rostral ACC | 2 | 29 | 11 |
| R anterior insula | 32 | 11 | -10 |
| L ventral striatum | -4 | 5 | 5 |
| L orbital frontal cortex | -32 | 26 | -7 |

## Study methodology, limitations and future directions

**Study design:** experiment (probability of positive social reinforcement from three peers (Rare 33% / Frequent 66% / Continuous 100%), plus a contingency reversal)

**Field of study:** Neuroscience

**Method:** fMRI (+ behavioral)

**Population:** healthy adults (18–28)

**Sample size:** N = 46 (36 fMRI, 10 behavioral only); 3 excluded from fMRI for poor performance/noncompliance → 33 fMRI analyzed; ages 18–28; 22 females total (19 females in fMRI sample).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived expected-value and prediction-error signals (from an RW model fit to reaction times) correlated with ventral striatum, OFC, and rostral ACC activity, and reinforcement probability drove faster RTs and higher likeability for frequently-reinforcing peers.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Did not assess whether no-reinforcement trials were experienced as mildly rejecting
- did not examine developmental differences (adolescents vs adults)
- the OFC was not sensitive to expected values at whole-brain corrected thresholds
- RT measure indexes approach behaviour rather than explicit choice/strategy.

**Future directions (from the paper):**

- This work clearly raises the question of how peer interaction differentially impacts learning and behavior across development and how this may be differentially represented in the brain.
- It would be interesting to explore whether adolescents show increased sensitivity during social learning relative to children and adults.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- `social_param`: LOW — no social-specific parameter in the model; standard RW applied
- `coordinates_peak`: MEDIUM — coordinates are in Talairach space, not MNI
- `model_comparison_metric`: N/A — only one model tested
- `effect_size`: MEDIUM — F-statistics and t-values reported but no standardized effect sizes (Cohen's d, η², etc.)

## Task figure

![Task figure](../task_figures/a755398898eeb5ca3.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a755398898eeb5ca3_s1` · [Open this study on the review website](../index.html#paper/jones2011a)
