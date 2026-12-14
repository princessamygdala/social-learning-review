# Meffert et al. (2015)

**Prediction errors to emotional expressions: the roles of the amygdala in social referencing. Social Cognitive and Affective Neuroscience, 10(4), 537-544**

Meffert, H., Brislin, S. J., White, S. F., & Blair, J. R. (2015). Prediction errors to emotional expressions: the roles of the amygdala in social referencing. Social Cognitive and Affective Neuroscience, 10(4), 537-544.

2015 · peer-reviewed journal · [DOI: 10.1093/scan/nsu085](https://doi.org/10.1093/scan/nsu085)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Emotional expressions act as teaching signals about objects in the world, with amygdala responses scaling with how unexpected the expression was for both fearful and happy expressions. The region tracks the informativeness of another's expression rather than responding to threat alone, which supports treating social referencing as a form of value learning.

**Research question (LLM generated):** Whether learning the value of an object from another person's emotional expression toward it involves prediction errors in the amygdala.

**Study focus (LLM generated):** Social referencing; learning object valence from another's emotional expression toward the object (expression as affective signal about a world stimulus)

**Task description:** Participants viewed novel objects followed by faces that turned toward the objects and displayed fearful, happy, or neutral expressions probabilistically (75% or 25% emotional); participants judged the gender of the face, then at the end of each run rated whether they would approach or avoid each object.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (face actors); emotional expressions (fearful/happy/neutral) directed toward objects |
| Target (learns about) | World (novel objects); object valence (approach/avoid) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (group average 0.474, applied to all participants) |
| Y, fit to | choice behavior (approach/avoid ratings) |

## Computational level

**Players:** Single agent (participant), multi-target (4 Ekman face actors; 8 novel objects across 4 runs)

**Agent constellation:** Dyadic-observation [medium confidence] (Participant passively observes a single face actor's emotional expression (turning toward an object and displaying fear/happy/neutral) on each trial; the face is a fixed probabilistic stimulus that does not respond to or interact with the participant, fitting a social-referencing style Dyadic-observation. Four different actors were used across runs, but each run/trial involves one face at a time referencing one object, not a simultaneous multi-agent group.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Social threat and fear; Emotion inference

**Agent goal:**

- Prediction: Predicting, for each novel object, whether the face that turns toward it will show an emotional (fearful/happy) or a neutral expression; expected value ranged 0 (maximal expectation of neutral) to 1 (maximal expectation of emotional), updated by a Rescorla-Wagner rule with mean learning rate 0.474.
- Inference: Inferring the affective valence (approach-worthy vs avoid-worthy) of a novel, otherwise meaningless object from another person's emotional reaction directed at it.
- Evaluation: Assigning an approach/avoid value to each object at the end of each run, indexed by the proportion of avoidance selections and by left amygdala recruitment during rating of 'happy' objects.

**Partner type:** human (Four Ekman face actors (two male, two female) presented as static photographs with Photoshop-manipulated eye gaze; real human faces but non-interactive and pre-recorded.)

**Setting:** lab

**Stimuli:** Novel gray-scale objects (Tarr Lab), Ekman faces with manipulated gaze direction, fearful/happy/neutral expressions, binary approach/avoid rating

**Keywords:** social referencing, amygdala, fMRI, emotion, neuroscience, learning

### Main results and effect sizes

- Bilateral amygdala BOLD response positively modulated by PE for both fearful and happy expressions (SVC corrected)
- Participants more likely to avoid fear-associated objects than happy-associated objects (t(22)=3.397, p=.003; fear avoidance M=0.63, happy avoidance M=0.34)
- PE-modulated left amygdala response for happy expressions correlated with approach selections for happy objects (r=0.514, p=.012)
- Left amygdala recruited during rating of happy objects (SVC)
- Bilateral fusiform gyrus modulated by PE for both fearful and happy expressions (conjunction)
- Striatum not significantly modulated by PE for either expression type
- Stronger PE modulation for happy vs fearful expressions in bilateral middle occipital gyrus, lingual gyrus, and right premotor cortex

**Effect sizes:**

- t(22)=3.397, d not reported; r=0.514 (amygdala PE-approach correlation); amygdala SVC clusters: right fear t=3.744, left fear t=3.248, left happy t=5.230/5.169, right happy t=3.374

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Ekman face actors displaying expressions toward objects) [social] |
| Source content | reaction (emotional facial expressions: fearful, happy, neutral) [social] |
| Target type | world (novel objects) [non-social] |
| Target content | stimulus (object valence — approach/avoid) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (1 α = 0.474, group average; fixed across participants)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): 0.474 (group average; computed by iterating 0.001–0.999 and maximizing R² between model EVs and behavioral ratings)

**Update rule (LLM generated):**

```text
Methods 'fMRI task' / 'Modeling' (SCAN 10(4): 538-539, PDF re-extracted): PE(t) = F(t) − EV(t) ['where the PE for the current trial (t) equaled the feedback value for the current trial minus the EV for the current trial'; F = 1 for the object-typical emotional expression, 0 for neutral]; EV(t) = EV(t−1) + (α × PE(t−1)) ['the EV of the current trial (t) equals the EV of the previous trial (t−1) plus the PE of the previous trial multiplied by the learning rate (α)']; 'The EV for the first trial of each object was 0'
```

**Social parameter(s):** None explicitly designated as social; the entire model captures learning from social signals (emotional expressions) but no parameter differentiates social from non-social

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner with single learning rate | Rescorla-Wagner | 1 | R² (correlation of model-based EVs with behavioral approach/avoid ratings) |

**Comparison metric:** R² (correlation between model-based end-of-run EVs and participant-based end-of-run EVs from approach/avoid ratings)

**Fitting method:** params-calculated-independently (learning rate optimized per object per run by maximizing R² between model EVs and behavioral choice proportions, then averaged)

**Fitted data:** choice behavior (approach/avoid ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors)

**Analysis type:** both (whole-brain corrected at p<.005 with cluster extent 10 voxels at p<.05 map-wise; plus SVC/ROI for amygdala, caudate, nucleus accumbens)

**Contrasts:**

- PE for fearful expressions > baseline (bilateral amygdala SVC
- bilateral fusiform
- right STS)
- PE for happy expressions > baseline (bilateral amygdala SVC
- bilateral fusiform
- bilateral STS
- bilateral premotor
- bilateral vlPFC
- dmPFC)
- PE happy > PE fearful (bilateral middle occipital gyrus
- bilateral lingual gyrus
- right premotor)
- Conjunction PE fear AND PE happy (bilateral fusiform)
- EV for fear objects (bilateral middle temporal gyrus)
- EV for happy objects (bilateral fusiform gyrus)
- EV happy > EV fear (left fusiform
- right lingual gyrus)
- Happy object rating > baseline (left amygdala SVC)

**Key regions:** mPFC, dmPFC, STS, amygdala, FFA

**Regions, atlas parcels of the reported peaks (LLM generated):** hippocampus, amygdala, STS, vmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right amygdala (SVC) | 25.5 | -7.5 | -21.5 |
| Left amygdala (SVC) | -22.5 | -4.5 | -18.5 |
| Right fusiform gyrus/inferior temporal gyrus (BA 37/19) | 49.5 | -64.5 | -0.5 |
| Left fusiform gyrus (BA 37) | -37.5 | -46.5 | -15.5 |
| Left inferior temporal gyrus (BA 37) | -49.5 | -70.5 | 5.5 |
| Right superior temporal sulcus (BA 22) | 52.5 | -40.5 | 5.5 |
| Right precentral gyrus (BA 4) | 37.5 | -16.5 | 50.5 |
| Left amygdala | -28.5 | -4.5 | -15.5 |
| Left amygdala | -16.5 | -1.5 | -9.5 |
| Right amygdala (SVC) | 25.5 | -1.5 | -18.5 |
| Left fusiform gyrus/middle occipital gyrus (BA 37/18) | -25.5 | -79.5 | 8.5 |
| Right fusiform gyrus/middle occipital gyrus (BA 37/18) | 49.5 | -64.5 | 2.5 |
| Left superior temporal sulcus (BA 21) | -52.5 | -34.5 | -0.5 |
| Right superior temporal sulcus (BA 41) | 58.5 | -43.5 | 11.5 |
| Left precentral gyrus (BA 6) | -40.5 | -4.5 | 50.5 |
| Right precentral gyrus (BA 6) | 49.5 | 1.5 | 32.5 |
| Right postcentral gyrus (BA 1) | 46.5 | -16.5 | 47.5 |
| Right inferior frontal gyrus (BA 44) | 37.5 | 10.5 | 26.5 |
| Left inferior frontal gyrus (BA 44) | -40.5 | 10.5 | 23.5 |
| Right dorsal medial PFC (BA 24) | 7.5 | -4.5 | 47.5 |
| Left superior parietal lobe (BA 7) | -28.5 | -58.5 | 47.5 |
| Right temporal pole (BA 38) | 55.5 | 4.5 | -12.5 |
| Left middle occipital gyrus/cuneus (BA 18/19) | -13.5 | -88.5 | 8.5 |
| Right middle occipital gyrus/cuneus (BA 19) | 25.5 | -82.5 | 17.5 |
| Left lingual gyrus (BA 18) | -19.5 | -70.5 | -9.5 |
| Left lingual gyrus (BA 19) | -7.5 | -85.5 | -3.5 |
| Right precentral/postcentral gyrus (BA 3/4) | 40.5 | -16.5 | 56.5 |
| Left middle temporal gyrus (BA 21) | -58.5 | -43.5 | -0.5 |
| Left middle temporal gyrus (BA 21) | -49.5 | -28.5 | -0.5 |
| Right middle temporal gyrus (BA 37) | 49.5 | -61.5 | -6.5 |
| Right fusiform gyrus (BA 37) | 28.5 | -55.5 | -9.5 |
| Left fusiform gyrus (BA 37) | -28.5 | -52.5 | -9.5 |
| Left amygdala | -25.5 | -4.5 | -9.5 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=26.91)

**Sample size:** N=23 (from 30 enrolled; 2 excluded for MRI preprocessing, 5 for below-average behavioral performance; 48% female; mean age 26.91 ± 4.69 years; mean IQ 118.96 ± 10.53)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Learning could not be directly indexed on a trial-by-trial basis
- data were modeled using an average learning rate set at 0.65 based on object rating after each run
- no association found between fear learning and amygdala PE-modulated BOLD response, possibly reflecting crude avoidance measure, Type II error due to insufficient power, or overall stronger PE modulation for happy than fearful expressions.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | general; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params (MEDIUM): paper reports α=0.474 as the optimized group average, but discussion mentions using 0.65 — inconsistency
- coordinates_peak (HIGH): coordinates reported in Talairach space, not MNI
- social_param (MEDIUM): no explicitly designated social parameter; entire model is applied to social learning context
- effect_size (LOW): Cohen's d or standardized effect sizes not reported for most contrasts; only t-values and r-values available

## Task figure

![Task figure](../task_figures/a5827b540b620ffdf.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a5827b540b620ffdf_s1` · [Open this study on the review website](../index.html#paper/meffert2015a)
