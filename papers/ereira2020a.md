# Ereira et al. (2020)

**Social training reconfigures prediction errors to shape Self-Other boundaries**

Ereira, S., Hauser, T. U., Moran, R., Story, G. W., Dolan, R. J., & Kurth-Nelson, Z. (2020). Social training reconfigures prediction errors to shape Self-Other boundaries. *Nature Communications*, *11*, 3030. https://doi.org/10.1038/s41467-020-16856-8

2020 · peer-reviewed journal · [DOI: 10.1038/s41467-020-16856-8](https://doi.org/10.1038/s41467-020-16856-8)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** After training in which most information was shared with a co-player, participants' own and the other's beliefs became harder to keep apart, both behaviorally and in the decodability of the corresponding prediction errors, with a leak of the other's errors into one's own updating. The boundary between self and other is not fixed but is set by recent social experience, and shifting it carries costs for tracking one's own knowledge as well as consequences that extend to unrelated tasks.

**Research question (LLM generated):** Whether the extent to which people share experiences with someone changes how separately the brain keeps track of one's own beliefs and that person's beliefs.

**Study focus (LLM generated):** Self-Other boundary learning; learning how to distinguish or merge self-attributed and other-attributed prediction error signals as a function of shared social experience

**Task description:** Participants tracked a drifting Bernoulli parameter while simultaneously estimating a co-player's false belief about the same parameter. Trials were "privileged" (self-only information), "shared" (both see), or "decoy" (misleading information to other). Two social contexts differed in the proportion of shared trials (Hi-Share: 50%; Lo-Share: 12.5%) during training, with identical proportions at test 24 hours later during fMRI.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and other's sensory prediction errors from Bernoulli outcomes; source: self + other (co-player) |
| Target (learns about) | Self-Other boundary / agent-specificity of belief representations; target: self and other (beliefs about environment attributed to each agent) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_s1, alpha_s2, alpha_o1, alpha_o2, tau_s, tau_o, δ, λ (M68) |
| θ, social parameter | α |
| Y, fit to | choice behavior (probe trial reports on continuous probability scale) |

## Computational level

**Players:** Single agent (participant), multi-target (2 co-player avatars representing real previous participants; one Hi-Share, one Lo-Share)

**Agent constellation:** Dyadic-observation [medium confidence] (Each training context presents a single fictive avatar (Hi-Share or Lo-Share) whose belief the participant estimates from shared/privileged/decoy information; the avatar is a non-responsive computer-generated agent with no live exchange back to the participant, so Dyadic-observation fits, though the mentalizing-about-a-fictive-other structure is not a classic demonstration paradigm.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Belief and knowledge inference; Self-other distinction

**Agent goal:**

- Prediction: Predicting the drifting Bernoulli parameter p that generates the observed pink/yellow outcomes, reported on a continuous probability scale (Self probes).
- Inference: Inferring the other player's false belief about p, given that the other saw only shared samples plus misleading decoy samples and never the participant's privileged samples (Other probes).
- Simulation / planning: Simulating the other agent's belief-updating computations, i.e. running a parallel prediction-error-driven update on the other's behalf, with a leak parameter lambda quantifying how far the other's prediction error contaminates one's own belief and vice versa.

**Partner type:** human (The other player was a real person playing a simplified version of the game, represented in the task by a distinct cartoon avatar; participants played two games with two different other players (Hi-Share and Lo-Share).)

**Setting:** lab

**Stimuli:** Bernoulli outcomes (pink/yellow), cartoon avatars, trial-type indicators (privileged/shared/decoy), continuous probability scale for probe responses

### Main results and effect sizes

- In the testing session (identical task statistics), performance was significantly worse in the Hi-Share context (F(1,39) = 6.76, repeated measures ANOVA)
- Interaction between context and probe trial on performance (F(1,39), p = 0.023); Hi-Share impaired Self probes (t(39) = 2.96, p = 0.005) but not Other probes
- Self-Other belief correlation higher in Hi-Share than Lo-Share in both training (F(1,39) = 21.7) and testing (F(1,39) = 3.8)
- Hi-Share behavior best explained by models with leak parameter (λ); Lo-Share by models without λ
- Transfer to perspective-taking task: corrected drift rate change differed by avatar (F(1,45) = 7.4, p = 0.009)
- Self-Other PE classification accuracy higher in Lo-Share than Hi-Share (t(39) = 2.1, p = 0.041)
- Cross-decoding (PE_self predicting PE_other) higher in Hi-Share than Lo-Share (t(39) = 2.75, p = 0.009)
- Cross-decoding difference correlated with λ:α ratio (r = 0.41, p = 0.009)
- vmPFC white matter MT correlated with cross-decoding difference (844 voxels, p < 0.001 FWE)
- vmPFC BOLD tracked P(share) at η = 0.01 (192 voxels, p = 0.008, SVC)
- Left temporal pole tracked P(share) at η = 0.025 (583 voxels, p = 0.006 FWE)
- λ predicted temporal discounting propensity (p = 0.005, permutation test); adding fMRI cross-decoding improved prediction (p = 0.016)

**Effect sizes:**

- PE classification: Lo vs Hi-Share, d not reported; t(39) = 2.1
- Cross-decoding: Hi vs Lo-Share, t(39) = 2.75
- Cross-decoding ~ λ:α correlation: r = 0.41
- vmPFC MT ~ cross-decoding: 844 voxels cluster
- vmPFC contrast ~ cross-decoding: r = 0.35
- λ:α ~ discount factor: ρ = −0.32
- MT ~ discount factor: p = 0.022 SVC
- vmPFC ~ temporal cortex contrast estimates: r = 0.45

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (Bernoulli samples — sensory prediction errors) [non-social] |
| Target type | self and other (self-other boundary / agent-specificity) [social] |
| Target content | state (mental state; beliefs about Bernoulli parameter attributed to self vs. other) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with leak: B_{t+1} = B_t + α·PE_self + δ(0.5 − B_t) + λ·PE_other; separate models won for different contexts. Hi-Share: model with λ + 4 learning rates (α_s1, α_s2, α_o1, α_o2) + 2 τ + 1 δ + 1 λ (M68, 8 params). Lo-Share training: M4 (α + τ + δ, 3 params, no λ). Lo-Share testing: M13 (α_s, α_o + τ_s, τ_o + δ, 4 params, no λ). Hi-Share training: M65 (4α + 2τ + 1λ, 7 params).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with Self-Other leak mechanism)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate) — governs weight on PE for belief update. In winning model M68: 4 separate learning rates: α_s1 [S] (self, privileged/decoy trials), α_s2 [S] (self, shared trials), α_o1 [S] (other, privileged/decoy trials), α_o2 [S] (other, shared trials). α_other > α_self (t(39) = −2.27, p = 0.029).
- τ (decision temperature) — governs choice stochasticity. In M68: 2 separate (τ_s, τ_o) [S].
- δ (memory decay) — rate at which beliefs drift toward 0.5. In M68: 1 shared parameter.
- λ (Self-Other leak) [S] — governs how much the irrelevant agent's PE updates the relevant agent's belief. In M68: 1 shared parameter. Key social parameter.  (Mean fitted values not reported in main text or supplement figures in numeric form.)

**Update rule (LLM generated):**

```text
Eq. (1), Results p. 2 (Nat Commun 11:3030): B_{t+1} = B_t + α PE_self + δ(0.5 − B_t) + λ PE_other ['Here a participant's belief, B_{t+1}, about the Bernoulli parameter is given by their belief on the previous trial, B_t, plus a prediction error, PE_self ... weighted by a learning rate, α. The third term implements a memory decay, whereby beliefs drift towards chance level with rate δ'; 'A parallel belief update is also implemented for the simulation of the Other's learning']; Methods 'Computational modelling' (p. 10): 'PEs were computed as the difference between the Bernoulli outcome (1 or 0) and the previous belief (of Self or Other) about the Bernoulli parameter'
```

**Social term (LLM generated):**

```text
Eq. (1), Results p. 2: the term λ PE_other — 'The final term captures an inability to completely segregate learning for Self and Other, such that belief updates for Self are sensitive to the Other's prediction error, PE_other, governed by a leak parameter, λ'; Methods p. 10: 'The leak parameter operates like a learning rate, but updating with the wrong agent's PE'
```

**Social parameter(s):** λ (Self-Other leak parameter) — captures the degree to which one agent's prediction error leaks into belief updates for the other agent. Higher λ indicates more Self-Other mergence.

**Social parameter, fitted value:** α = 4

### Model comparison

[{"name": "72 RW variants (M1-M72)", "family": "Rescorla-Wagner", "n_params": "2-10", "metric": "BIC (summed across subjects)"}]. Specifically, 72 models crossing: learning rate (1 shared / 2 self-other / 2 shared-vs-privileged / 4 fully separated), temperature (1 or 2), memory decay (0, 1, or 2), leak (0, 1, or 2). Winning models: Lo-Share training M4 (3 params), Hi-Share training M65 (7 params), Lo-Share testing M13 (4 params), Hi-Share testing M68 (8 params).

**Comparison metric:** BIC (summed across subjects)

**Fitting method:** individual-level-fit (maximum likelihood estimation via fmincon in MATLAB; separate fit per subject per dataset)

**Fitted data:** choice behavior (probe trial reports on continuous probability scale)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + MVPA (searchlight multi-voxel pattern analysis) + cross-decoding (linear regression on PE patterns)

**Analysis type:** both (whole-brain for PE localization, MT analysis, and P(share) temporal cortex; ROI/SVC for vmPFC P(share) and vmPFC MT ~ discount factor)

**Contrasts:**

- |PE_self| parametric modulator (GLM, unsigned PE)
- |PE_other| parametric modulator (GLM, unsigned PE)
- Self vs Other PE classification (LASSO logistic regression on multi-voxel patterns)
- Cross-decoding: train on PE_self patterns, test on PE_other (and vice versa), Hi-Share vs Lo-Share
- P(share) regressor in vmPFC ROI and whole-brain
- White matter MT ~ cross-decoding difference (whole-brain regression)

**Key regions:** vmPFC, mPFC, TP, AI, parietal, SMA

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Extrastriate/parietal | 29 | −54 | 44 |
| Right lateral occipital | 47 | −60 | −6 |
| Left lateral occipital | −44 | −66 | −5 |
| Early visual cortex | −9 | −93 | 2 |
| Right parietal | 36 | −77 | 32 |
| Right intraparietal | 35 | −39 | 41 |
| Left occipital | −29 | −84 | 26 |
| Right parietal/occipital | 41 | −65 | 24 |
| Right parietal | 29 | −53 | 48 |
| Right supplementary motor | 18 | −21 | 54 |
| Left occipital | −18 | −92 | 11 |
| Right vmPFC white matter | 12.8 | 59.2 | −18.4 |
| Bilateral vmPFC | 3 | 46 | −15 |
| Left lateral temporal / temporal pole | −62 | −16 | −16 |

## Study methodology, limitations and future directions

**Study design:** experiment (social training on false-belief task with Hi-Share (50% shared) vs Lo-Share (12.5% shared) avatars)

**Intervention:** social learning training (Hi-Share vs Lo-Share false-belief task, effects persisting >=24h and transferring to perspective-taking)

**Field of study:** Neuroscience

**Method:** fMRI, behavioral, quantitative MRI (magnetization transfer)

**Population:** healthy adults (19–54)

**Sample size:** N = 47 recruited (26 female), ages 19–54; N = 46 (25 female, mean age 26.5, SD 7.8) for perspective-taking analysis; N = 40 (22 female, mean age 26.8, SD 8.1) for fMRI and all other analyses (6 did not complete day 3; 1 excluded for not understanding tasks)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** target (Training reconfigured Self-Other boundaries: Hi-Share training increased the leak parameter lambda (Self-Other belief merging) whereas Lo-Share behavior was best fit without lambda; the lambda:alpha ratio tracked neural PE cross-decoding and predicted transfer to perspective-taking and temporal discounting.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the FBT may not engage cognitive processes that are social per se — it merely requires tracking two random variables
- the behavioural transfer may reflect non-social learning
- the notion that future Self is represented like Other is speculative
- a hidden variable such as general task engagement or cognitive control might explain the association between Self-Other distinction and temporal discounting
- they did not measure longitudinal structural brain changes but correlated neural microstructure with PE reconfiguration cross-sectionally
- they did not manipulate temporal contingency between signals per se, using proportion of shared trials as a proxy.

**Future directions (from the paper):**

- It will be important for future work to further investigate the learning algorithm behind this adaptation of Self-Other boundaries.
- We predict that the degree of Self-Other PE circuit overlap should be higher between Self and a familiar other than Self and a stranger, because Self- and Other-attributed PEs will have co-occurred more for the familiar other.
- The notion that future Self is represented like Other is, at this stage, speculative.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params mean fitted values: MEDIUM confidence — parameter estimates shown in Supplementary Fig 1 as bar plots but exact numeric values not reported in text
- ecological_validity: MEDIUM — interpretation of "socialness" is debated by the authors themselves

---

Study ID `a4b676be68b05d63f_s1` · [Open this study on the review website](../index.html#paper/ereira2020a)
