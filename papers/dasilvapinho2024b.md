# Pinho et al. (2024), Study 2 of 2

**Youths' sensitivity to social media feedback: A computational account**

da Silva Pinho, A., Céspedes Izquierdo, V., Lindström, B., & van den Bos, W. (2024). Youths' sensitivity to social media feedback: A computational account. *Science Advances*, *10*, eadp8775. https://doi.org/10.1126/sciadv.adp8775

2024 · peer-reviewed journal · [DOI: 10.1126/sciadv.adp8775](https://doi.org/10.1126/sciadv.adp8775) · [code/repository](https://osf.io/mt2nv/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](dasilvapinho2024a.md) · Study 2

Tags: code available, fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Sensitivity to online approval, estimated from years of real posting behavior, was associated with the volume of several subcortical structures, with the amygdala the only one linked to sensitivity, social anxiety, and problematic use alike. The design is correlational and cross-sectional, so it identifies a candidate convergence point rather than a mechanism.

**Research question (LLM generated):** Whether individual differences in sensitivity to social media approval relate to the size of particular brain structures and to social anxiety or problematic platform use.

**Study focus (LLM generated):** Neural correlates of social media feedback sensitivity; associations between brain volume (subcortical/cortical regions) and individual differences in sensitivity to social media feedback (RL learning rate) in emerging adults.

**Task description:** Emerging adults provided their historical Instagram trace data (spanning ~5.74 years of use), underwent structural MRI, and completed questionnaires on social anxiety and problematic social media use. The RL model was fit to their Instagram data to extract learning rates, which were then related to brain region volumes using random forest analyses.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group (anonymous audience); social feedback (likes on Instagram posts over ~5.74 years) |
| Target (learns about) | self; own posting policy/engagement behavior (with brain volume correlates) |
| f, model | actor-critic |
| θ, parameters | α (learning rate), C (effort cost sensitivity), ρ (initial policy) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (posting latencies from historical Instagram trace data) |

## Computational level

**Players:** Single agent (participant/Instagram user), multi-target (anonymous social media audience)

**Agent constellation:** Group (Same structure as Study 1 (historical Instagram trace data with likes from an anonymous audience), now related to structural brain volumes; crowd feedback, no network/graph modeled.)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Evaluative feedback from an agent; Social approval as reinforcement

**Agent goal:**

- Prediction: Predicting the reward rate obtainable from posting, against which the likes on each post generate a net reward prediction error.
- Evaluation: Trading the reward rate from likes against the effort cost of opening the app and creating a post.
- Action / policy: Setting the latency until the next post under the learned policy.

**Partner type:** human (Real followers and viewers who liked the participants' own historical Instagram posts (mean 5.74 years of use); anonymous and not individuated.)

**Setting:** digital platform

**Stimuli:** Real Instagram posts and likes (historical trace data); structural MRI scans

### Main results and effect sizes

- Several subcortical regions predicted social feedback sensitivity (alpha): amygdala, ventral diencephalon, pallidum, putamen, plus cortical regions
- Amygdala was the only region associated with all three constructs: social feedback sensitivity, social anxiety, and problematic social media use
- RL model fit better than null model (AIC = 67,390 vs. 69,880)

**Effect sizes:**

- Not reported as standard effect sizes; feature permutation importance coefficients from random forest analyses (see Tables S8-S10 in supplement); specific values not extractable from text.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (anonymous social media audience) [social] |
| Source content | outcome (number of likes on Instagram posts) [social] |
| Target type | self [non-social] |
| Target content | action/policy (posting latency / engagement policy) [non-social] |

## Algorithmic level

**Winning model:** RL foraging model (same as Study 1; 3 params: alpha, C, rho) fit to historical Instagram trace data

**Family:** actor-critic

**Family, as the paper names it (from the paper):** EWA

**Class:** prediction error learning (reward rate optimization)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) [S]: sensitivity to social feedback. M = 0.0004 in this sample of emerging adults
- C (effort cost sensitivity)
- rho (initial policy)

**Update rule (LLM generated):**

```text
Policy^{t+1} = Policy^t + α*Δτ_Post^t*δ^t (Fig. 1A 'Policy update', p. 2); δ^t = R^t − C/τ_Post^t − R̄^t * τ_Post^t (Fig. 1A 'Prediction error'); τ_Post^t = e^{Policy^t} (Fig. 1A 'Posting rate'); equations printed only inside Figure 1A
```

**Social term (LLM generated):**

```text
R^t = number of likes received for the current post; δ^t = R^t − C/τ_Post^t − R̄^t * τ_Post^t, 'the difference between the reward received and the average net reward rate (R̄) which considers both the effort cost associated with quick responses and the opportunity cost … of slow responding' (Fig. 1 caption, p. 2)
```

**Social parameter(s):** alpha (learning rate) [S] — sensitivity to social media feedback; used as the dependent variable in random forest brain volume analyses

**Social parameter, fitted value:** alpha = 0.0004

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Null model | null/baseline | 1 | AIC |
| RL model | Rescorla-Wagner (average reward rate) | 3 | AIC |

**Comparison metric:** AIC

**Fitting method:** individual-level-fit (MLE per user)

**Fitted data:** choice behavior (posting latencies from historical Instagram trace data)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (structural MRI volumetry, not functional MRI)

**Analysis type:** ROI (Desikan-Killiany atlas regions; 83 brain regions extracted via FreeSurfer; random forest with leave-one-out cross-validation)

**Contrasts:**

- N/A (no functional contrasts
- structural brain volume analysis using random forest regression with LOOCV)

**Key regions:** putamen, amygdala

### Peak coordinates (MNI)

unavailable — not in main text or supplement (structural volumetric analysis used Desikan-Killiany atlas parcellations, not peak coordinates)

## Study methodology, limitations and future directions

**Study design:** mixed (amount of likes received on posts (high-reward vs low-reward condition, Study 2))

**Field of study:** Neuroscience

**Method:** behavioral + structural MRI (not fMRI; structural brain volume analysis)

**Population:** mixed (18–24)

**Sample size:** N = 96 (emerging adults aged 18-24; reduced from 106 after exclusion of those with <10 posts); 11,277 Instagram posts; structural MRI from 3T Philips Achieva scanner. For random forest analyses: n = 76 (learning rate) and n = 84 (social anxiety, problematic media use) due to further data availability.

**Publication type:** peer-reviewed journal

**Preregistered:** No (Study 3 was exploratory)

**Role of modeling:** outcome / biomarker (The RL learning rate (alpha) was fit to Instagram trace data and compared across naturally occurring age groups, being ~44% higher in adolescents than adults; individual alpha was also linked to subcortical brain volumes. The experimental like manipulation in Study 2 was analyzed model-free, not via the RL parameters.)

**Code / repository:** [https://osf.io/mt2nv/](https://osf.io/mt2nv/)

**Limitations (from the paper):**

- We emphasize that we focused on individual differences in normative social anxiety rather than on clinical cases"
- "future research should include fine-grained developmental windows and longitudinal data"
- results "do not imply direct causation"
- brain processes "were also associated with distinct networks of regions" beyond amygdala.

**Future directions (from the paper):**

- Future research could benefit from examining the relative weights of different sources of likes. For instance, a like from a friend may carry more weight than a like from a random stranger.
- Future empirical work could investigate sex differences in mood responses to social media feedback as well as in the context of reward learning in social media behavior.
- Future research should include fine-grained developmental windows and longitudinal data to investigate how youths' sensitivity to online social feedback is associated with the development of subcortical valuation regions.
- A logical next step would be to focus on comments, which are among the most common affordances of social media... Combining automated sentiment analysis could enable the extension of computational analysis to integrate the impact of comments, including their valence and effect.
- It is crucial to further investigate the cumulative effects of feedback... Our results underscore the urgency of acquiring more comprehensive data and methods, such as data donation and ecological momentary assessment.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- Study 2 eligibility: MEDIUM confidence — model was used for simulations only, not fit to Study 2 data
- Study 3 coordinates: LOW confidence — no MNI coordinates available (structural volumetric analysis, not voxel-based)
- Study 1 age estimates: MEDIUM confidence — participant ages estimated via automated heuristics, not self-reported
- Effect sizes for Study 3: LOW confidence — random forest importance coefficients reported but not standard effect sizes
- Model formula: MEDIUM confidence — exact mathematical formula not written out in full in the paper; described verbally and in Figure 1 caption (policy update based on alpha, delta, and change in posting latency)

---

Study ID `a87df681de092cd6d_s3` · [Open this study on the review website](../index.html#paper/dasilvapinho2024b)
