# Mahmoodi et al. (2024), Study 3 of 4

**Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction**

Mahmoodi, A., Luo, S., Harbison, C., Piray, P., & Rushworth, M. F. S. (2024). Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction. *Neuron*, *112*(22), 3796–3809. https://doi.org/10.1016/j.neuron.2024.09.001

2024 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2024.09.001](https://doi.org/10.1016/j.neuron.2024.09.001) · [code/repository](https://github.com/alimahmoodia/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](mahmoodi2024a.md) · [Study 2](mahmoodi2024b.md) · Study 3 · [Study 4](mahmoodi2024d.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI / stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Selective updating persisted without any requirement to name the responsible agent, though it was weaker, indicating the inference happens spontaneously rather than being manufactured by the demand to make a judgment. Being asked to attribute responsibility strengthens an inference that people are already making.

**Research question (LLM generated):** Whether people infer who was responsible for a joint outcome even when they are never asked to say who it was.

**Study focus (LLM generated):** Whether latent-cause inference is automatic: the asymmetric update without any requirement to identify the responsible character

**Task description:** Participants performed the same social and non-social versions of the task as Experiment 2 but were NOT required to identify the responsible character on each trial. All other aspects were identical to Experiment 2, testing whether the interaction between |PE| and outcome depends on forced, explicit responsibility judgment.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; jointly achieved performance outcome (numerical score) |
| Target (learns about) | Other (fictional characters); ability/competence (latent cause of outcomes) |
| f, model | Kalman filter |
| θ, parameters | β, μ (HMMKF, Experiment 1) |
| θ, social parameter | μ |
| Y, fit to | choice behavior (trial-by-trial choice of responsible character) |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional characters forming 3 possible pairs)

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Credit assignment in social settings; Competence and reliability as attributes; Brain stimulation

**Agent goal:**

- Prediction: Predicting the score each character or company would produce, giving the unsigned prediction error that modulates how much the observed outcome moves the rating.
- Inference: Spontaneously inferring which entity caused the observed joint outcome, without being asked: the effect of outcome on rating was still attenuated by |PE| (social B = -.09, SE = .01, p < .001).

**Partner type:** artificial (Fictional characters in the social version and fictional companies in the non-social version, with outcomes drawn from fixed distributions; no real counterpart.)

**Setting:** online

**Stimuli:** Face images (from Radboud and Basel face databases), numerical performance outcomes displayed as bar on a score frame

### Main results and effect sizes

- Main Results:
- Significant negative interaction of outcome and |PE| in BOTH contexts even without an explicit responsibility judgment (social: B = -0.09, SE = 0.01; non-social: B = -0.08, SE = 0.01)
- No difference between contexts (B = 0.002, SE = 0.01)
- Comparing the social blocks of Experiments 2 and 3, a significant three-way interaction of experiment x |PE| x outcome (B = 0.25, SE = 0.025): the effect was weaker without the explicit judgment, but still present

**Effect sizes:**

- social outcome x |PE|: B = -0.09, SE = 0.01
- non-social outcome x |PE|: B = -0.08, SE = 0.01
- context difference: B = 0.002, SE = 0.01
- experiment x |PE| x outcome (Exp2 vs Exp3, social blocks): B = 0.25, SE = 0.025

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (jointly achieved performance score) [non-social] |
| Target type | other (fictional characters working in pairs) [social] |
| Target content | state (mental state; ability/competence of each character) [social] |

## Algorithmic level

**Winning model:** HMMKF: Kalman filter combined with a hidden Markov model that infers a binary latent responsibility variable z_t and updates only the character inferred to be responsible (protected exceedance probability = 0.87; beats a generic Kalman filter and a model-free RL algorithm; free parameters recoverable, see Fig. S2).

**Family:** Kalman filter

**Family, as the paper names it (from the paper):** Kalman filter combined with Hidden Markov Model (HMMKF); Rao-Blackwellized particle filtering for inference over latent responsibility variable

**Class:** Prediction error learning with latent cause inference (joint Bayesian filtering: HMM infers responsible agent, KF updates ability estimates)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- β (softmax inverse temperature): fitted per participant, prior mean x = 0, prior variance = 6.25; β = exp(x) to ensure positive values
- μ (HMM transition probability, bounded 0.5–1.0): probability that latent responsibility variable z remains the same across trials [S]
- φ (process noise): fixed at 0.0001
- υ (observation noise): fixed at 0.0001
- Note: Fitted parameter values not reported as group means in the main text; individual fitted values shown in Figure S2 (supplement not accessible).

**Update rule (LLM generated):**

$$
\delta _t = o_t - m_{t-1}
$$

**Social term (LLM generated):**

$$
p(o_t | x_t, z_t) = N(o_t - x_{1,t}; \upsilon )^{z_t} N(o_t - x_{2,t}; \upsilon )^{1-z_t}
$$

**Social parameter(s):** μ (HMM transition probability) [S] — governs how stable the latent social cause assignment (which character is responsible) is across trials; together with the responsibility inference (z), this parameter makes the model assign outcomes asymmetrically to characters rather than updating both equally.

**Social parameter, fitted value:** μ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian learner | Bayesian estimation (online EM) | 0 | protected exceedance probability |
| Kalman Filter (KF) | Kalman filter | 1 | protected exceedance probability |
| HMMKF | Hidden Markov Model + Kalman filter | 2 | protected exceedance probability |

**Comparison metric:** Protected exceedance probability (random-effects Bayesian model selection via VBA toolbox)

**Fitting method:** individual-level-fit (MAP estimation using CBM toolbox, fitted to each participant's trial-by-trial choice data)

**Fitted data:** choice behavior (trial-by-trial choice of responsible character)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors from HMMKF PE estimates) / MVPA (searchlight SVM decoding) / RSA / PPI

**Analysis type:** both (whole-brain searchlight MVPA with cluster correction + ROI-based analyses for hippocampus RSA, time-course analyses in dmPFC/vmPFC/OFC/AI ROIs)

**Contrasts:**

- PE of first character at first character presentation (GLM1): dmPFC (peak Z = −3.65, MNI: −4, 48, 36), vmPFC (peak Z = −3.86, MNI: −4, 60, −8), OFC/AI (peak Z = −4.24, MNI: −30, 20, −12)
- Searchlight MVPA decoding of most likely responsible character at outcome time: left hippocampus (Z = 2.48, cluster-corrected)
- PE of chosen vs unchosen character at decision time (GLM2): dmPFC encoded PE of chosen character (Figure S6)
- PPI: dmPFC-hippocampus connectivity modulated by |PE| at first character presentation
- cTBS disruption of dmPFC: impaired asymmetric update but not inference

**Key regions:** Latent cause inference (which character is responsible) decoded from left hippocampus at outcome presentation; hippocampus maintained map of 3D character ability space (RSA); dmPFC updated character ability estimates asymmetrically based on inferred responsibility (PE x probability interaction); vmPFC and OFC/AI encoded PE but did not show inference-dependent update; dmPFC-hippocampus functional coupling increased with |PE|; cTBS of dmPFC impaired responsibility-dependent update but spared inference.

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, vmPFC, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC (PE of first character, GLM1) | -4 | 48 | 36 |
| vmPFC (PE of first character, GLM1) | -4 | 60 | -8 |
| OFC/AI (PE of first character, GLM1) | -30 | 20 | -12 |
| dmPFC cTBS target site | -2 | 48 | 38 |
| Vertex control site | 0 | -34 | 72 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / TMS / behavioral

**Population:** healthy adults (M=24.55)

**Sample size:** N = 50 (online).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/alimahmoodia/](https://github.com/alimahmoodia/)

**Limitations (from the paper):**

- The authors acknowledge that their approach assumes a known, finite number of latent causes, whereas in other situations there may be an infinite capacity prior requiring additional mechanisms
- they recognize that additional mechanisms are likely needed when the number of latent causes is unknown
- the study focuses on a situation where participants single out one individual as responsible, which may not generalize to all forms of collaborative credit assignment.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): Fitted mean parameter values not numerically reported in main text; shown in Figure S2 (supplement not accessible)
- `coordinates_peak` for hippocampus MVPA (MEDIUM): Exact peak MNI coordinates not stated as numbers in main text; only Z-statistic and cluster correction reported
- `wc_guidelines rule 5` (MEDIUM): Parameter recovery stated as done (Figure S2) but supplement not accessible for verification
- All other fields: HIGH confidence

---

Study ID `ad853afe5ab730771_s3` · [Open this study on the review website](../index.html#paper/mahmoodi2024c)
