# Zaragoza-Jimenez et al. (2023)

**Modeling face recognition in the predictive coding framework: A combined computational modeling and functional imaging study**

Zaragoza-Jimenez, N., Niehaus, H., Thome, I., Vogelbacher, C., Ende, G., Kamp-Becker, I., Endres, D., & Jansen, A. (2023). Modeling face recognition in the predictive coding framework: A combined computational modeling and functional imaging study. *Cortex*, *168*, 203--225. https://doi.org/10.1016/j.cortex.2023.05.021

2023 · peer-reviewed journal (registered report) · [DOI: 10.1016/j.cortex.2023.05.021](https://doi.org/10.1016/j.cortex.2023.05.021) · [code/repository](https://osf.io/tye24/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Face familiarity is well described as an incremental process in which each encounter reduces the mismatch between expectation and input, and the fusiform response tracked that mismatch as previously reported. The prediction that a separate region would track the familiarity of the surrounding context did not replicate, so the contextual part of the account is less secure than the identity-based part.

**Research question (LLM generated):** Whether becoming familiar with a new face can be described as predictive learning, and whether the associated brain signals replicate a previous report.

**Study focus (LLM generated):** Face identity learning / perceptual learning of faces (replication of Apps & Tsakiris, 2013, using predictive coding framework to model how unfamiliar faces become familiar through repeated exposure, combining computational modeling with fMRI)

**Task description:** Participants were repeatedly shown 24 computer-generated face identities from different viewpoints (front, 30 degrees left, 30 degrees right) and had to indicate via a two-option forced choice whether they had seen that person before, with 15 identities repeated up to 12 times and 9 shown only once. Contextual familiarity (average familiarity of recently presented faces) and stimulus familiarity (number of prior presentations) were systematically varied across 189 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; repeated visual presentations of face stimuli and contextual history of recent face familiarity |
| Target (learns about) | Other (face identities); facial identity familiarity |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β (inverse temperature), l (maximum view-independent familiarity), α (view-independent learning rate), σ (contextual learning rate) |
| Y, fit to | choice behavior (binary yes/no face recognition responses) |

## Computational level

**Players:** Single agent (participant), multi-target (24 computer-generated face identities)

**Agent constellation:** Individual (Pure face-identity familiarity/recognition learning with no live social partner or interactive target; the faces are content only (24 static computer-generated identities), not agents in the task.)

**Topic (LLM generated):** Mentalizing and social inference; Learning strategies, modalities and selection; Trait and impression learning; Memory for social information [low confidence]

**Agent goal:**

- Prediction: Predicting how familiar the upcoming face will be, given the running contextual familiarity of recently presented faces, which in the predictive-coding model shapes the response to the current stimulus.
- Inference: Inferring whether the presented identity has been encountered before, i.e. updating a facial-familiarity estimate from the prediction error between predicted and actual stimulus familiarity.

**Partner type:** none (Stimuli were 24 computer-generated face identities presented from three viewpoints; no agent, partner or counterpart of any kind.)

**Setting:** lab

**Stimuli:** Computer-generated faces (FaceGen software), color images, three viewpoints (front, 30 degrees left, 30 degrees right), binary forced-choice response ("yes"/"no" recognition), text feedback

**Keywords:** Face learning, Computational modeling, Predictive coding, Functional neuroimaging, Functional magnetic resonance imaging

### Main results and effect sizes

- Behavioral learning effect: significant increase in "yes" responses from first three to last three presentations (t(30) = 15.697, d = 3.297, BF10 >= 100)
- View-independent and context-dependent model (winning model) confirmed at group level with ABF10 = 9999.50 (posterior model probability > 99.999%)
- Right FFA activity covaried with view-independent prediction error (delta): t-value = 4.99 (p < .05 svc)
- Right FFA activity also covaried with view-independent familiarity (VI) and total familiarity (Ft)
- No significant association between right pSTS and contextual familiarity (Ct) -- Hypothesis 2 not replicated
- Left FFA prediction error association not replicated (p = .11)
- Whole-brain analysis for delta: left superior frontal gyrus medial (t = 6.44), left caudate (t = 6.56), right amygdala (t = 6.65), right FFA (t = 4.99 svc)

**Effect sizes:**

- Behavioral learning effect: d = 3.297
- ABF10 = 9999.50 for winning model (view-independent and context-dependent)
- Right FFA delta modulation: t = 4.99 (svc)
- CLES = 0.32 for novel-face habituation control test

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | stimulus (visual face presentations and contextual history of recent faces) [non-social] |
| Target type | other (face identities of other people) [social] |
| Target content | stimulus (facial identity familiarity) [social] |

## Algorithmic level

**Winning model:** View-independent and context-dependent predictive coding model: Ft = VI_i, t * Ct; VI updated by prediction error delta = l - VI_i, n-1 with learning rate alpha; Ct updated by contextual PE epsilon = Ct-1 - VI_i, t with learning rate sigma; response via softmax with beta. (4 params: beta, l, alpha, sigma)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- β (beta): stochasticity/inverse temperature parameter, sensitivity of response to total familiarity; bounds (0.1, 20), step 0.01
- l (lambda): maximum view-independent familiarity; bounds (0, 2), step 0.01
- α (alpha): view-independent learning rate; bounds (0, 1), step 0.01
- σ (sigma): contextual learning rate; bounds (0, 1), step 0.01  Note: No mean fitted parameter values reported in the paper or supplement.

**Update rule (LLM generated):**

$$
VI_{i,t} = VI_{i,n-1} + \alpha  \delta
$$

**Social parameter(s):** None explicitly designated as social. The contextual familiarity parameter (sigma) captures how recent exposure to familiar faces modulates current face processing, but this is not explicitly a "social" parameter per the authors' framing -- it is a perceptual context parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| View-independent and context-dependent (Model 1, winning) | Predictive coding / RW-like | 4 | BIC/ABF10 |
| View-dependent (Model 2) | Predictive coding / RW-like | 3 | BIC/ABF10 |
| View-dependent and context-dependent (Model 3) | Predictive coding / RW-like | 4 | BIC/ABF10 |
| View-independent (Model 4) | Predictive coding / RW-like | 3 | BIC/ABF10 |
| View-dependent and view-independent (Model 5) | Predictive coding / RW-like | 5 | BIC/ABF10 |
| View-dependent, view-independent, and context-dependent (Model 6) | Predictive coding / RW-like | 6 | BIC/ABF10 |
| Random answer probability (baseline) | Null/random | 0 | BIC/ABF10 |

**Comparison metric:** BIC-based approximate Bayesian model selection; approximate Bayes Factor (ABF10) derived from posterior model odds via BIC sums

**Fitting method:** individual-level-fit (maximum likelihood estimation per subject using L-BFGS-B with basin-hopping)

**Fitted data:** choice behavior (binary yes/no face recognition responses)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) with ROI analysis and whole-brain analysis

**Analysis type:** both (ROI-based primary analysis using individually-defined face localizer ROIs + exploratory whole-brain analysis)

**Contrasts:**

- Face localizer: conjunction "faces > houses" AND "faces > scrambled" (to identify ROIs: OFA, FFA, pSTS, PPA)
- Face identity learning task: faces > baseline (without parametric modulator)
- Parametric modulators from winning model: (1) total familiarity Ft, (2) view-independent familiarity VI, (3) view-independent prediction error delta, (4) contextual familiarity Ct, (5) contextual prediction error epsilon
- Whole-brain analysis for delta: p < .05 FWE corrected at voxel level + small volume correction with face localizer conjunction mask

**Key regions:** caudate, STS, AI, amygdala, SFG

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, dmPFC, striatum, hippocampus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left OFA | -42 | -84 | -10 |
| Right OFA | 48 | -74 | -6 |
| Left FFA | -42 | -46 | -18 |
| Right FFA | 42 | -46 | -16 |
| Left pSTS | -58 | -54 | 8 |
| Right pSTS | 46 | -54 | 14 |
| Left PPA | -22 | -46 | -8 |
| Right PPA | 24 | -46 | -10 |
| Left OFA | -40 | -82 | -8 |
| Right OFA | 42 | -78 | -6 |
| Left FFA | -36 | -44 | -20 |
| Right FFA | 36 | -40 | -16 |
| Left pSTS | -52 | -46 | 14 |
| Right pSTS | 46 | -40 | 14 |
| Left superior frontal gyrus medial | -6 | 34 | 44 |
| Left caudate | -20 | 8 | 4 |
| Right amygdala | 20 | -4 | -14 |
| Right FFA | 42 | -50 | -16 |

## Study methodology, limitations and future directions

**Study design:** experiment (stimulus familiarity and contextual familiarity systematically varied over trials in a face-identity learning task (registered-report replication))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=23.7)

**Sample size:** N = 34 enrolled; N = 31 in final behavioral/modeling analysis (11 male, 20 female; mean age 23.7 +/- 2.6 years; 1 excluded for low recognition, 2 for poor MRI quality); N = 28 in fMRI analysis (3 additional excluded for aberrant parametric modulator values)

**Publication type:** peer-reviewed journal (registered report)

**Preregistered:** Yes (Registered Report at Cortex; Stage 1 preregistration at https://doi.org/10.17605/OSF.IO/A8VU7)

**Role of modeling:** mediator / correlate (Trial-by-trial model-derived prediction error covaried with activity in the right FFA and contextual familiarity was tested against pSTS activity, linking predictive-coding parameters to brain activity.)

**Code / repository:** [https://osf.io/tye24/](https://osf.io/tye24/)

**Limitations (from the paper):**

- the computational parameters partly covary across trials and therefore one cannot conclude that single-parameter based significances reflect a unique contribution of that parameter"
- actual power for the STS was .37, lower than for the FFA
- winning model only fitted 12 of 31 subjects best at the individual level
- localization of STS differed from the original study which may explain non-replication of Hypothesis 2
- contextual familiarity formula was modified from the original for numerical stability

**Future directions (from the paper):**

- In future work, we aim to investigate further aspects of the compatibility of predictive processes with facial identity learning. First, we will test whether other computational modeling approaches consistent with hierarchical predictive coding (e.g., hierarchical Gaussian filter) are better suited to model behavioral data.
- If so, we plan to assess how these model parameters are related to the BOLD activity of the face-processing areas.
- Second, we will further investigate whether interindividual differences in the winning models are also associated with differences on the neural system level.
- In the long term, we want to use similar approaches to understand better mental disorders (e.g., autism spectrum disorder), leveraging theory-driven computational psychiatry methods.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: none |
| Algorithmic | general; source+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): No mean fitted parameter values reported; only bounds and step sizes given. Cannot determine typical values.
- `social_param` (MEDIUM): No parameter explicitly designated as social by the authors. Contextual familiarity rate (sigma) is the closest candidate but reflects perceptual context, not social information per se.
- `eligibility_flag` (MEDIUM): Borderline social context -- face identity learning is relevant to social cognition but the task itself involves no social interaction, social agent, or social feedback.
- `learning_mode` (MEDIUM): Source classified as non-social (world) because stimuli are computer-generated faces with no social agent involvement; target classified as social because faces represent other people's identities, though there is no actual social interaction.

---

Study ID `a81bf6f05519ac865_s1` · [Open this study on the review website](../index.html#paper/zaragozajimenez2023a)
