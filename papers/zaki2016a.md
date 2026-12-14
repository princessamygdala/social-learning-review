# Zaki et al. (2016)

**Social cognition as reinforcement learning: Feedback modulates emotion inference**

Zaki, J., Kallman, S., Wimmer, G. E., Ochsner, K., & Shohamy, D. (2016). Social cognition as reinforcement learning: Feedback modulates emotion inference. *Journal of Cognitive Neuroscience, 28*(9), 1270–1282. https://doi.org/10.1162/jocn_a_00978

2016 · peer-reviewed journal · [DOI: 10.1162/jocn_a_00978](https://doi.org/10.1162/jocn_a_00978)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: fMRI · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People learned which channel, face or words, was diagnostic for each individual target, and did so using prediction errors and value signals in striatum and medial prefrontal cortex together with mentalizing regions for the errors. Reading emotions is partly an experience-dependent skill in which observers build person-specific expectations, rather than the application of a fixed decoding rule.

**Research question (LLM generated):** Whether inferring what another person feels can be learned from feedback in the same way as reward, and whether that learning is about the person rather than about cues in general.

**Study focus (LLM generated):** Emotion inference learning — learning to correctly infer others' emotional states through feedback-driven cue weighting.

**Task description:** Participants viewed three social targets who each produced conflicting visual (silent video) and verbal (caption) emotional cues, guessed whether each target felt positive or negative, and received correct/incorrect feedback. Feedback contingencies differed across targets: one target's emotions were reliably predicted by visual cues (~88%), another by verbal cues (~88%), and a third was unpredictable (50%).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; correct/incorrect feedback on own emotion inferences about social targets. |
| Target (learns about) | Other (specific social targets); which cue type (visual vs. verbal) reliably signals each target's emotional state. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β |
| Y, fit to | choice behavior (binary choice: positive vs. negative emotion inference). [confidence: HIGH] |

## Computational level

**Players:** Single agent (participant), multi-target (3 social targets: visual-correct, caption-correct, unpredictable)

**Agent constellation:** Dyadic-observation (Participant repeatedly encounters three distinct social targets, each providing correctness feedback on emotion judgments; multiple social targets, no live exchange, no network/hierarchy structure.)

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Emotion inference; Social cue integration

**Agent goal:**

- Prediction: Predicting which cue channel (video or caption) will yield correct feedback for the target currently being judged.
- Inference: Inferring whether each target actually felt positive or negative on this trial, from a video and a caption that imply opposite valence.
- Evaluation: Updating the expected informational value of visual and verbal cues per target with Q-learning, in a standard version updating only the chosen cue and an augmented version updating the nonchosen cue as well.

**Partner type:** human (Three real social targets presented as prerecorded silent videos with captions, drawn from an existing stimulus library; targets never interact with the perceiver and the feedback contingencies were assigned by the experimenters.)

**Setting:** lab

**Stimuli:** Silent emotion videos, short text captions describing emotional events, binary feedback (correct/incorrect)

### Main results and effect sizes

- Main Results:
- Participants learned to use the correct cue type for visual-correct targets (accuracy across bins: F(5, 85) = 3.55, p < .01) [confidence: HIGH]
- Marginal learning for caption-correct targets (F(5, 85) = 2.12, p = .07) [confidence: HIGH]
- No learning for unpredictable targets [confidence: HIGH]
- Faster learning from visual-correct vs. unpredictable target (F(5, 85) = 4.49) [confidence: HIGH]
- Faster learning from caption-correct vs. unpredictable target (F(5, 85) = 3.78) [confidence: HIGH]
- No difference in learning speed between visual-correct and caption-correct targets (F(5, 85) = 0.49, p > .75) [confidence: HIGH]
- Standard and augmented Q-learning models produced similar fits; secondary learning rate (α2) did not differ from zero [confidence: HIGH]
- Conjunction: Prediction error tracked nucleus accumbens, precuneus, visual cortex; negative PE tracked dACC, anterior insula, TPJ [confidence: HIGH]
- Conjunction: Expected value tracked vMPFC, precuneus [confidence: HIGH]
- Visual-correct > caption-correct: Expected value in fusiform gyrus, supramarginal gyrus, inferior parietal lobe; PE in visual cortex [confidence: HIGH]

**Effect sizes:**

- Only F-statistics and t-statistics reported; no standardized effect sizes (Cohen's d, r, etc.) reported in text. [confidence: HIGH; flagged — no formal effect sizes beyond F/t]

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own inference outcome) [non-social] |
| Source content | outcome (correct/incorrect feedback on emotion inference) [non-social] |
| Target type | other (specific social targets) [social] |
| Target content | state (mental state; emotional state — which cue type reliably signals the target's emotion) [social] |

## Algorithmic level

**Winning model:** Standard Q-learning (1 α, 1 β; values initialized at 0.5; chosen cue updated per trial)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): controls speed of value updating based on feedback. Mean α_vis = 0.22 (SD = 0.25); mean α_cap = 0.26 (SD = 0.30). [confidence: HIGH]
- β (softmax inverse temperature): controls choice stochasticity. Fitted value not reported. [confidence: HIGH for existence; flagged — mean β not reported]
- [Augmented model only] α2 (secondary learning rate for nonchosen cue): mean α2_vis = 0.05 (SD = 0.52); mean α2_cap = 0.04 (SD = 0.56); not significantly different from zero. [confidence: HIGH]
- V_i, t (expected informational value of cue i on trial t): initialized at 0.5. [confidence: HIGH]
- δ_t (prediction error): r_t − V_{i, t-1}. [confidence: HIGH]

**Update rule (LLM generated):**

```text
Methods 'Reinforcement learning models' (p. 1273), Eqs. (1)–(2): V_{i, t} = V_{i, t−1} + α·δ_t (1); δ_t = r_t − V_{i, t−1} (2); softmax choice with inverse temperature β (Eq. 3); values initialised at 0.5
```

**Social parameter(s):** No explicitly social parameter. The model is domain-general Q-learning applied to social cue valuation. The "social" content is in what is being learned about (emotion cues for social targets) rather than in a dedicated social parameter. [confidence: HIGH]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Standard Q-learning | Q-learning | 2 | likelihood ratio test |
| Augmented Q-learning | Q-learning | 3 | likelihood ratio test |

**Comparison metric:** Likelihood ratio test (LRT); no participants were better fit by the augmented vs. standard Q-learning model at p < .05. [confidence: HIGH]

**Fitting method:** individual-level-fit (fmincon with 20 starting points per participant; group mean learning rates used for neuroimaging regressors). [confidence: HIGH]

**Fitted data:** choice behavior (binary choice: positive vs. negative emotion inference). [confidence: HIGH]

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

**fMRI model type:** model-based fMRI (parametric regressors) — trial-by-trial expected value and prediction error regressors derived from Q-learning model entered as parametric modulators in GLM.

**Analysis type:** whole-brain (with conjunction and direct contrast analyses, Monte Carlo corrected)

**Contrasts:**

- Expected value (conjunction: visual-correct ∩ caption-correct) → vMPFC, precuneus
- Prediction error (conjunction: visual-correct ∩ caption-correct) → nucleus accumbens, precuneus, visual cortex
- Negative prediction error (conjunction) → dACC, anterior insula, TPJ
- Expected value (visual-correct > caption-correct) → fusiform gyrus, supramarginal gyrus, inferior parietal lobe, cuneus
- Prediction error (visual-correct > caption-correct) → inferior temporal gyrus, cuneus
- Caption-correct > visual-correct (relaxed threshold): two clusters for PE, one for value (exploratory)

**Key regions:** NAcc, vmPFC, mPFC, ACC, PCC, TPJ, AI, precuneus, FFA

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, ACC, PCC/precuneus, dmPFC, insula, dlPFC, TPJ, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| vMPFC | 2 | 42 | -6 |
| Precuneus | -8 | -36 | 76 |
| Nucleus accumbens (L) | -10 | 12 | -12 |
| vMPFC | 4 | 48 | 12 |
| Precuneus | 12 | -76 | 46 |
| Precuneus | 12 | -40 | 42 |
| Precentral gyrus (L) | -32 | -24 | 56 |
| Precentral gyrus (R) | 24 | -28 | 62 |
| Superior parietal lobe (L) | -18 | -72 | 44 |
| Fusiform gyrus (R) | 28 | -78 | -10 |
| Lingual gyrus | -4 | -72 | -4 |
| Superior occipital gyrus (R) | 24 | -90 | 30 |
| Superior occipital gyrus (L) | -24 | -84 | 22 |
| Inferior occipital gyrus (L) | -26 | -92 | -8 |
| Dorsal ACC/dMPFC | -2 | 34 | 38 |
| ACC/SMA | -10 | 16 | 56 |
| IFG (L) | -30 | 50 | 10 |
| IFG/dorsal anterior insula (R) | 34 | 22 | 12 |
| IFG/dorsal anterior insula (L) | -36 | 22 | 14 |
| Anterior insula (L) | -38 | 18 | -8 |
| Anterior insula (R) | 26 | 20 | -12 |
| Superior frontal gyrus (L) | -54 | 20 | 30 |
| TPJ/inferior parietal lobe (R) | 54 | -50 | 26 |
| Superior temporal gyrus (R) | 44 | -40 | 2 |
| Cuneus | 16 | -90 | 8 |
| Cerebellum | 42 | -54 | -40 |
| Inferior parietal lobe (L) | -30 | -58 | 38 |
| Lingual/fusiform gyrus (L) | -18 | -86 | 0 |
| Supramarginal gyrus (L) | -38 | -34 | 28 |
| Calcarine gyrus (L) | -22 | -58 | 12 |
| Inferior temporal gyrus (L) | -34 | -4 | -36 |
| Cuneus (L) | -12 | -82 | 28 |

## Study methodology, limitations and future directions

**Field of study:** Psychology, Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=23.7)

**Sample size:** N = 18 (11 women; mean age = 23.7 ± 7.9 years). Originally N = 25; 7 excluded (2 computer error, 1 excessive movement, 4 insufficient behavioral variability). [confidence: HIGH]

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported [confidence: HIGH]

**Code / repository:** not reported

**Limitations (from the paper):**

- The current study used a relatively small sample size of 18 participants. This afforded us enough power to detect learning effects in our repeated-measures within-participant design but nonetheless constitutes an important limitation"
- "our study was quite underpowered to detect between-participant effects (18 participants, for instance, would only allow us to reliably detect correlations with r values over .60)"
- "chosen and unchosen options provided inverse—and therefore redundant—information about targets' states... low learning rates over non-chosen options in our paradigm might reflect an artifact of our design, rather than a general feature of social learning"
- "although our paradigm allowed us to isolate brain systems involved in one form of social learning, it might fail to approximate learning in other social settings"
- "the presence of activity in a given brain structure does not allow for strong inference about specific underlying psychological processing" [confidence: HIGH]

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Task figure

![Task figure](../task_figures/a4386e36047c2a720.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a4386e36047c2a720_s1` · [Open this study on the review website](../index.html#paper/zaki2016a)
