# Mahmoodi et al. (2024), Study 1 of 4

**Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction**

Mahmoodi, A., Luo, S., Harbison, C., Piray, P., & Rushworth, M. F. S. (2024). Human hippocampus and dorsomedial prefrontal cortex infer and update latent causes during social interaction. *Neuron*, *112*(22), 3796–3809. https://doi.org/10.1016/j.neuron.2024.09.001

2024 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2024.09.001](https://doi.org/10.1016/j.neuron.2024.09.001) · [code/repository](https://github.com/alimahmoodia/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](mahmoodi2024b.md) · [Study 3](mahmoodi2024c.md) · [Study 4](mahmoodi2024d.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI / stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning about individuals from shared outcomes requires first assigning credit and then updating selectively about the person held responsible, which is what people do rather than adjusting their view of both partners equally. The hippocampus carried the inference about who was responsible along with a map of the characters' abilities, while dorsomedial prefrontal cortex carried the selective update, separating the credit assignment problem from the belief revision that follows it.

**Research question (LLM generated):** How people decide which of two people was responsible for a jointly produced outcome, and how they then revise their beliefs about each person's ability.

**Study focus (LLM generated):** Latent-cause inference in social interaction: inferring which of two co-acting characters was responsible for a joint outcome and asymmetrically updating beliefs about their ability (fMRI)

**Task description:** Participants observed an outcome (a score bar) said to have been achieved by a pair of fictional characters working together, then saw the two characters in sequence and judged which was responsible, updating beliefs about each character's ability across trials. Performed inside a 3T MRI scanner alongside a localizer task, in a session of about 80 minutes.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; jointly achieved performance outcome (numerical score) |
| Target (learns about) | Other (fictional characters); ability/competence (latent cause of outcomes) |
| f, model | Kalman filter |
| θ, parameters | β (softmax inverse temperature), μ (HMM transition/stay probability) |
| θ, social parameter | μ |
| Y, fit to | choice behavior (trial-by-trial choice of responsible character) |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional characters forming 3 possible pairs)

**Agent constellation:** Group [medium confidence] (Participant passively observes outcomes achieved by pairs drawn from three fictional characters working together and infers/rates each character's responsibility and ability; this involves tracking multiple (three) distinct others (appearing in shifting pairings) without any network/graph structure or sequential-chain ordering, and with no live exchange back from the characters (fixed/simulated stimuli), closest to the Group category. Could also be viewed as a 'joint outcome' variant since outcomes are jointly attributed to pairs of characters.)

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Credit assignment in social settings; Competence and reliability as attributes; Brain stimulation

**Agent goal:**

- Prediction: Predicting the score each character would produce, since the signed and unsigned prediction errors between the observed team score and each character's current ability estimate are what drive the responsibility choice (participants chose the character with the smaller |PE|, B = -1.62, SE = 0.13, p < 0.001).
- Inference: Inferring which of the two co-acting characters was the latent cause of the observed joint score, decodable from left hippocampal activity at outcome onset before either character appeared.

**Partner type:** artificial (Three fictional characters represented by face images from public databases; their joint outcomes were drawn from three fixed overlapping Gaussian distributions, so no real person's behavior was observed. Participants judged and rated them but never interacted with them.)

**Setting:** lab

**Stimuli:** Face images (from Radboud and Basel face databases), numerical performance outcomes displayed as bar on a score frame

### Main results and effect sizes

- Experiment 1 (n = 33, fMRI) had participants watch outcomes achieved jointly by pairs drawn from three characters of differing ability, judge which character was more responsible for each outcome, and intermittently rate a character's ability, across three blocks with the best and worst characters' abilities swapped in the third
- Choice followed the inference the Bayesian learner predicts: participants chose the character with the smaller unsigned prediction error, so an outcome was attributed to whoever it was less surprising for (B = -1.62, SE = 0.13)
- Ratings depended on outcome (B = 0.51, SE = 0.03) and, critically, on a negative interaction between outcome and unsigned prediction error (B = -0.32, SE = 0.03), so an outcome moved a character's rating less when it was surprising, that is when that character was unlikely to have been responsible for it
- Update was therefore asymmetric: participants raised the best character's rating more than the worst following positive prediction errors (V = 67, p = 0.003) and lowered the worst character's rating more following negative ones (V = 61, p = 0.003), matching the Bayesian simulation and constituting a form of confirmation bias in which evidence contradicting prior beliefs is discounted
- A Kalman filter combined with a hidden Markov model, in which a latent binary responsibility variable gates which character is updated, beat both a generic Kalman filter and the Bayesian learner (protected exceedance probability 0.87), and only it reproduced both the effect of responsibility on update and the asymmetry; parameters were recoverable
- Left hippocampus was the only region whose activity decoded the most likely responsible character before any character appeared on screen (Z = 2.48), with character identity at the time of perception decodable instead from fusiform face area, and hippocampal representational geometry matched a three-dimensional map of the characters' abilities (left W = 366, p = 0.065; right W = 398, p = 0.035)
- Once a character appeared, hippocampus instead tracked the probability that this particular character was responsible (left p_FDR = 0.003, right p_FDR = 0.011), so hippocampus performs the inference rather than the update
- Dorsomedial prefrontal cortex (peak Z = -3.65, MNI -4, 48, 36) carried the asymmetric update, responding differently to prediction error for the best and worst characters (V = 420, p = 0.023) with a positive probability-by-prediction-error interaction for the best character (p_FDR = 0.010) and a negative one for the worst (p_FDR = 0.005), a pattern absent in vmPFC and OFC/anterior insula
- A psychophysiological interaction showed dmPFC coupling with left hippocampus increased with the unsigned prediction error (p_FDR = 0.003), linking the inference and update processes

**Effect sizes:**

- B = -1.62, SE = 0.13; B = 0.51, SE = 0.03; B = -0.32, SE = 0.03; V = 67, p = 0.003; V = 61, p = 0.003; Z = 2.48; left W = 366, p = 0.065; right W = 398, p = 0.035; peak Z = -3.65, MNI -4, 48, 36; V = 420, p = 0.023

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

**Key regions:** vmPFC, mPFC, dmPFC, OFC, AI, hippocampus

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

**Study design:** experiment (latent social-cause inference task with best/worst character outcome distributions and an ability reversal; plus cTBS to dmPFC vs vertex vs sham)

**Intervention:** continuous theta-burst stimulation (cTBS/TMS) to dmPFC

**Field of study:** Neuroscience

**Method:** fMRI, cTBS (TMS), behavioral

**Population:** healthy adults (M=24.55)

**Sample size:** N = 33 analyzed of 37 recruited (4 removed for excessive head motion); mean age 24.55 +/- 5.68, 18 female; all right-handed.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (dmPFC cTBS selectively impaired the inference-dependent (responsibility-modulated) update, increasing the effect of outcome on ratings for high-|PE| trials that should not be updated, while sparing |PE|-based inference itself (unchanged relative to vertex).)

**Code / repository:** [https://github.com/alimahmoodia/](https://github.com/alimahmoodia/)

**Limitations (from the paper):**

- The authors acknowledge that their approach assumes a known, finite number of latent causes, whereas in other situations there may be an infinite capacity prior requiring additional mechanisms
- they recognize that additional mechanisms are likely needed when the number of latent causes is unknown
- the study focuses on a situation where participants single out one individual as responsible, which may not generalize to all forms of collaborative credit assignment.

**Future directions (from the paper):**

- While our findings can be generalized to any process similar to the social latent-cause inference task, we recognize that additional mechanisms are likely to be needed when there is an infinite capacity prior (when the number of latent causes is unknown).
- Latent-cause inference may take place under different assumptions in different contexts, including cases where characters might have synergy and their collaboration constitutes a separate latent cause distinct from what each achieves in isolation.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params` (MEDIUM): Fitted mean parameter values not numerically reported in main text; shown in Figure S2 (supplement not accessible)
- `coordinates_peak` for hippocampus MVPA (MEDIUM): Exact peak MNI coordinates not stated as numbers in main text; only Z-statistic and cluster correction reported
- `wc_guidelines rule 5` (MEDIUM): Parameter recovery stated as done (Figure S2) but supplement not accessible for verification
- All other fields: HIGH confidence

---

Study ID `ad853afe5ab730771_s1` · [Open this study on the review website](../index.html#paper/mahmoodi2024a)
