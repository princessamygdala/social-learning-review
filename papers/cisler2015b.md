# Cisler et al. (2015), Study 2 of 2

**Brain and behavioral evidence for altered social learning mechanisms among women with assault-related posttraumatic stress disorder**

Cisler, J. M., Bush, K., Steele, J. S., Lenow, J. K., Smitherman, S., & Kilts, C. D. (2015). Brain and behavioral evidence for altered social learning mechanisms among women with assault-related posttraumatic stress disorder. *Journal of Psychiatric Research, 63*, 75–83. https://doi.org/10.1016/j.jpsychires.2015.02.014

2015 · peer-reviewed journal · [DOI: 10.1016/j.jpsychires.2015.02.014](https://doi.org/10.1016/j.jpsychires.2015.02.014)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](cisler2015a.md) · Study 2

Tags: fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Comparing structurally identical social and non-social versions of the same task allowed a test of specificity, and the group differences in how expected value was represented were most evident in the social case, while sensitivity to environmental change did not differ. This makes the disorder-related alteration look more like a change in how information about people is used than a general learning deficit.

**Research question (LLM generated):** Whether learning differences in post-traumatic stress disorder are specific to social outcomes or also present in a matched non-social task.

**Study focus (LLM generated):** Social vs non-social reinforcement learning and prediction-error / volatility encoding in assault-related PTSD

**Task description:** During 3T fMRI, participants completed two 100-trial two-armed bandit tasks whose reward probabilities switched across four 25-trial epochs: a social version in which they chose which of two faces would smile at them, and a structurally identical non-social version in which they chose which of two houses would be open. Task order and probability schedules were counterbalanced between the social and non-social versions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (social partner/face); social outcome (smile/frown, monetary reciprocity) |
| Target (learns about) | Other (social partner/face); reward probability / trustworthiness (social state) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | w (β = exp(w), expectation-to-observation link), z (τ = exp(z), expectation-to-action link) |
| θ, social parameter | α |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (computerized partner) in trust game; single agent (participant), multi-target (2 face stimuli) in bandit task

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Social affiliation and relational value; Uncertainty and change [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the two faces is currently more likely to smile (or which house is more likely to be open), tracked as the modeled value expectation and its prediction error.
- Action / policy: Selecting one of the two faces (or houses) on each of the 100 trials, including exploratory choices captured by the model's exploration rate parameter.

**Partner type:** artificial (Two fixed NimStim face photographs that smiled or frowned according to preset epoch-wise probabilities; there was no real or ostensible interaction partner, and the non-social version substituted houses for faces.)

**Setting:** lab

**Stimuli:** Faces (NimStim face set), smiles/frowns as social reinforcers; houses (open/locked) as non-social reinforcers; monetary investments and returns in trust game

**Keywords:** PTSD, assault, fMRI, reinforcement learning, trust, social deficits

### Main results and effect sizes

- The fMRI session (29 participants: 15 with PTSD and 14 controls; 11 of the original sample did not return, 10 of them from the PTSD group) had participants complete two versions of a two-armed bandit task, a social version in which the goal was to obtain smiles from one of two faces and a matched non-social version, so that social learning could be isolated from general learning
- Group comparisons used voxel-wise robust regression in which the social-task coefficient was regressed simultaneously onto group and the same voxel's non-social-task coefficient, so that every reported difference is specific to social learning rather than to learning in general
- Model accuracy was above chance for both tasks (.732 social, .730 non-social) and did not differ between groups for either (ps > .14), and group comparisons of the modeling parameters themselves were not significant, so the neural differences are not explained by differences in fit or in fitted parameters
- Encoding of volatility showed no significant group differences anywhere in the brain
- Social prediction errors were encoded more strongly in left temporoparietal junction in the PTSD group, and the relationship reversed in sign between groups, positive in PTSD and negative in controls, so prediction errors recruited TPJ in PTSD and withdrew it relative to baseline in controls
- Value expectation showed group differences in bilateral middle frontal gyri, perigenual and dorsal anterior cingulate, dorsomedial prefrontal cortex and bilateral temporoparietal junction; because the expectation term is scaled from negative to positive expected value, and the control group showed positive or null relationships while the PTSD group showed consistently negative ones, these regions appear in PTSD to be encoding expectations of negative social value rather than failing to encode expectation
- Linking the two tasks, no cluster related to volatility or prediction-error encoding correlated with trust-game learning rate after correction, but the influence of prediction errors on trust-game investment was related to dorsomedial prefrontal and left middle frontal gyrus encoding of expected social value
- The amygdala, the region canonically linked to hypervigilance in PTSD, showed no differences in this social learning context; peak coordinates are reported in the paper's Table 2, which was not extractable from the available text file

**Effect sizes:**

- No effect sizes reported for the imaging comparisons; the paper reports cluster-level test statistics and model accuracies (.732 social, .730 non-social) only, and the peak coordinate table was not extractable from the available text file

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (face stimuli / partner) [social] |
| Source content | outcome (smile/frown; monetary reciprocity) [social] |
| Target type | other (face stimuli / partner) [social] |
| Target content | state (reward probability / trustworthiness) [social] |

## Algorithmic level

**Winning model:** Modified Rescorla-Wagner / Bayesian learner following Behrens et al. (2007), tracking expected value (theta), prediction error (delta) and volatility, with two free parameters w and z (beta = exp(w) linking expectation at t to observation at t; tau = exp(z) linking expectation at t to action at t+1), recovered by grid search over -3 to 3 in 0.25 steps minimizing negative log-likelihood. Only one model was tested (no model comparison).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) — controls speed of value updating [S in social task context]
- V_initial (initial expected value)
- δ (prediction error) — derived, not fitted
- θ (value expectation) — derived
- Volatility (uncertainty estimate)
- Exploration rate
- Mean fitted values: not reported for individual parameters; model choice prediction accuracy = .732 (SD = .14) social, .730 (SD = .15) non-social

**Social term (LLM generated):**

```text
p(e) = 1/(1 + exp(−beta*(r − (1 − r)))), 'where variable e describes evidence, either the observation {smile, frown} or the action {left, right}; and, r represents the subject's expectation. The beta parameter … is defined as beta = exp(w) for the relationship between expectation at trial t and observation at trial t; it is defined as tau = exp(z) for the relationship between expectation at trial t and action at trial t+1' (Supplement, 'Model fitting for the two-arm bandit task')
```

**Social parameter(s):** α (learning rate) — significantly lower in PTSD group during social trust game; δ (prediction error) impact on subsequent behavior — significantly weaker in PTSD group

**Social parameter, fitted value:** α

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner (trust game) | Rescorla-Wagner | 2 | model fit (correlation) |
| Modified RW with exploration and volatility (bandit task) | Rescorla-Wagner (modified) | not specified (at least 3: α, exploration, volatility) | choice prediction accuracy |

**Comparison metric:** Model fit assessed by prediction accuracy of participant choices (proportion correct); no formal model comparison between competing models reported

**Fitting method:** individual-level-fit

**Fitted data:** choice behavior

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

**fMRI model type:** model-based fMRI (parametric regressors)

**Analysis type:** whole-brain

**Contrasts:**

- Social > non-social encoding of prediction error (|δ|): PTSD > Control in left TPJ (t = 4.3, 51 voxels)
- Social > non-social encoding of value expectation (θ): Control > PTSD in pgACC/dACC (t = −4.07), dmPFC/superior frontal gyrus (t = −3.86), left MFG (t = −3.94), right MFG (t = −5.24), left TPJ (t = −3.91), right parietal lobe/TPJ (t = −4.89)
- Social > non-social encoding of volatility: No significant clusters

**Key regions:** Social prediction error encoding increased in left TPJ in PTSD; expected social value encoding decreased in PTSD in pgACC/dACC, dmPFC, bilateral MFG, bilateral TPJ. dmPFC and left MFG value encoding correlated with trust game behavioral use of prediction errors.

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, dlPFC, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left temporoparietal junction (PE) | −50 | −27 | 16 |
| Right middle frontal gyrus (θ) | 51 | 26 | 16 |
| Superior frontal gyrus / dmPFC (θ) | 1 | 59 | 27 |
| Left temporoparietal junction (θ) | −53 | −44 | 27 |
| Right parietal lobe / TPJ (θ) | 58 | −48 | 30 |
| pgACC/dACC (θ) | −5 | 31 | 20 |
| Left middle frontal gyrus (θ) | −51 | 21 | 22 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / behavioral

**Population:** healthy adults (20–53)

**Sample size:** N = 29 adult women (15 PTSD, 14 control) - a SUBSET of the 40 who completed the trust game, not an independent sample; the 11 unscanned women were disproportionately from the PTSD group (10 of 11)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- No comparison groups of assaulted women without PTSD, non-assault traumatized women without PTSD, or women with PTSD related to non-assaultive traumas
- relatively small sample size limited to women
- trust game did not use genuine social interaction with a conspecific
- fMRI social task did not involve unambiguous social interaction
- used a previously established learning model without testing alternatives
- PTSD group had significant comorbidity limiting specificity of inferences

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact number of free parameters for bandit model not explicitly stated in main text; supplement not accessible
- coordinates_peak: MEDIUM — coordinates are center-of-mass (not peak), as stated in table; extracted from garbled PDF table requiring reconstruction
- all_models_tested: MEDIUM — only one model per task described; supplement may contain additional model details but is not accessible
- winning_model: MEDIUM — full formula for modified RW with exploration and volatility referenced to supplement and prior literature (Behrens et al., 2007; Daw et al., 2006) but not fully specified in main text

---

Study ID `a867322e7b21f303d_s2` · [Open this study on the review website](../index.html#paper/cisler2015b)
