# Mahmoodi et al. (2024), Study 2 of 4

**Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction**

Mahmoodi, A., Luo, S., Harbison, C., Piray, P., & Rushworth, M. F. S. (2024). Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction. *Neuron*, *112*(22), 3796–3809. https://doi.org/10.1016/j.neuron.2024.09.001

2024 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2024.09.001](https://doi.org/10.1016/j.neuron.2024.09.001) · [code/repository](https://github.com/alimahmoodia/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](mahmoodi2024a.md) · Study 2 · [Study 3](mahmoodi2024c.md) · [Study 4](mahmoodi2024d.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI / stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same pattern appeared when the collaborating agents were companies rather than people, so the computation is a general solution to assigning credit among joint causes rather than a social-specific process. This is a useful negative result for claims that credit assignment among people requires dedicated social machinery.

**Research question (LLM generated):** Whether the selective updating of the agent inferred to be responsible is specific to judgments about people.

**Study focus (LLM generated):** Latent-cause inference in social interaction: whether the asymmetric, inference-dependent update generalizes from a social to a non-social context

**Task description:** Within-subject online experiment in which participants completed a social and a non-social version of the latent-cause task in randomized order. The social version was identical to Experiment 1; in the non-social version the human characters were replaced by companies, each with a fractal image, described as three companies collaborating to produce a product whose quality was the outcome. Every other aspect including the trial sequence was identical.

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

- Prediction: Predicting the score each character or company would produce, so that the unsigned prediction error indexes how surprising the observed joint outcome is for that entity.
- Inference: Inferring which of the two paired characters, or which of the two paired companies, was responsible for the observed outcome on each trial.

**Partner type:** artificial (Fictional characters with face images in the social version and fictional companies with fractal images in the non-social version; in both cases the outcomes came from the same fixed distributions and no real counterpart existed.)

**Setting:** online

**Stimuli:** Face images (from Radboud and Basel face databases), numerical performance outcomes displayed as bar on a score frame

### Main results and effect sizes

- Main Results:
- Negative interaction of outcome and |PE| on rating in BOTH contexts (social: B = -0.30, SE = 0.02; non-social: B = -0.30, SE = 0.02)
- No three-way interaction between outcome, |PE| and context (B = -0.01, SE = 0.02), so the inference-dependent update did not differ between social and non-social settings

**Effect sizes:**

- social outcome x |PE|: B = -0.30, SE = 0.02
- non-social outcome x |PE|: B = -0.30, SE = 0.02
- three-way outcome x |PE| x context: B = -0.01, SE = 0.02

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

**Sample size:** N = 50 (online). Sample size chosen because the experiment had fewer trials than Experiment 1.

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
| Algorithmic | parametric; target+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): Fitted mean parameter values not numerically reported in main text; shown in Figure S2 (supplement not accessible)
- `coordinates_peak` for hippocampus MVPA (MEDIUM): Exact peak MNI coordinates not stated as numbers in main text; only Z-statistic and cluster correction reported
- `wc_guidelines rule 5` (MEDIUM): Parameter recovery stated as done (Figure S2) but supplement not accessible for verification
- All other fields: HIGH confidence

---

Study ID `ad853afe5ab730771_s2` · [Open this study on the review website](../index.html#paper/mahmoodi2024b)
