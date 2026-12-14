# Pisauro et al. (2022)

**Neural implementation of computational mechanisms underlying the continuous trade-off between cooperation and competition**

Pisauro, M. A., Fouragnan, E. F., Arabadzhiyska, D. H., Apps, M. A. J., & Philiastides, M. G. (2022). Neural implementation of computational mechanisms underlying the continuous trade-off between cooperation and competition. *Nature Communications*, *13*, 6873. https://doi.org/10.1038/s41467-022-34509-w

2022 · peer-reviewed journal · [DOI: 10.1038/s41467-022-34509-w](https://doi.org/10.1038/s41467-022-34509-w) · [code/repository](https://osf.io/sydea)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants maintained a belief distribution over the co-player's cooperativeness and updated it with a divergence-based social prediction error, with posterior right temporoparietal junction tracking the magnitude of the update and a more anterior part tracking its direction and anticipating subsequent behavioral change. The social frame itself was carried by cingulate and dorsomedial prefrontal signals, indicating separable processes for inferring another's intentions and for setting how cooperative to be.

**Research question (LLM generated):** How people infer a partner's cooperativeness and adjust their own behavior when the incentive structure shifts between cooperation and competition.

**Study focus (LLM generated):** Cooperation-competition trade-off learning; learning to adjust one's degree of cooperativeness based on social context and inferences about a co-player's intentions in a continuous economic game.

**Task description:** Two players simultaneously position themselves in a continuous linear space representing a foraging territory; the player closest to a randomly appearing target wins a reward, with the payoff split between winner and loser determined by a social context parameter (cooperative, intermediate, competitive). Participants must infer the co-player's degree of cooperativeness and adjust their own positioning across 180 trials (60 per context).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (co-player); co-player's spatial positioning (reflecting cooperativeness) observed trial-by-trial. |
| Target (learns about) | Other (co-player); co-player's degree of cooperativeness/competitiveness (intentions). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | Precision, SocialBias, TitXTat, q_risk |
| θ, social parameter | TitXTat |
| Y, fit to | choice behavior (spatial positioning in the continuous space) |

## Computational level

**Players:** Multi-agent (dyad), symmetric; one participant in fMRI scanner, one in adjacent room.

**Agent constellation:** Dyadic-interactive (Two players (one in the scanner, one in an adjacent room) simultaneously and repeatedly position themselves in a shared space, each observing and reciprocating (tit-for-tat) the other's prior moves across trials -- a live, bidirectional two-agent exchange.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Cooperation, collaboration and coordination; Competition; Intention and goal inference

**Agent goal:**

- Prediction: Predicting the co-player's next position on the line (their degree of cooperativeness) before the target appears, generating the social prediction errors used as neural regressors.
- Inference: Inferring the co-player's cooperative versus competitive intentions from their observed trial-by-trial positioning, over and above the payoff structure imposed by the context.
- Action / policy: Choosing one's own location in the continuous space on each of 180 trials, trading off the reward available at that location against the risk that the co-player defects toward the midpoint.

**Partner type:** human (Real same-sex pairs of participants playing live, one member in the fMRI scanner and the other in an adjacent room; 27 pairs tested, 25 retained.)

**Setting:** lab

**Stimuli:** Linear spatial territory (bar moving across screen), target position (randomly sampled), reward feedback dependent on distance to target and social context (α parameter).

### Main results and effect sizes

- Main Results:
- Social context significantly shifts cooperativeness: participants more competitive in competitive context, more cooperative in cooperative context (β = −0.12, fixed effect of condition on average cooperativeness)
- Distance between players decreased across contexts from cooperative to competitive (β = −0.25, fixed effect of condition)
- Tit-for-tat reciprocation: larger co-player deviations produced larger reciprocal changes (β = 0.03, fixed effect of bin)
- Bayesian model B6 best fit: observed vs predicted positions r = 0.91
- Strong negative correlation between Social Bias and TitxTat parameters (r = −0.62, β = −3.79)
- Precision parameter correlated with behavioral variance (r = 0.73, β = 1.09)
- Unsigned social prediction error (KLD magnitude) encoded in posterior rTPJ (Z = 4.40, MNI: 52, −58, 30)
- Signed social prediction error (KLD sign) encoded in anterior rTPJ (Z = −3.67, MNI: 50, −38, 32)
- Context-modulated cooperation encoding in pDMPFC (Z = −4.09, MNI: −8, 16, 52)
- Context-modulated signed PE in ACCg (Z = −3.13, MNI: 0, 34, 20) and PaCg (Z = −3.36, MNI: 2, 50, 12)
- arTPJ activity predicted future changes in cooperativeness in intermediate context

**Effect sizes:**

- r = 0.91 (correlation between observed and predicted positions from winning Bayesian model)
- r = −0.62 (correlation between TitxTat and Social Bias parameters)
- r = 0.73 (correlation between precision parameter and behavioral precision)
- β = −0.12 (fixed effect of condition on cooperativeness)
- β = −0.25 (fixed effect of condition on inter-player distance)
- β = 0.03 (fixed effect of bin on tit-for-tat reciprocation)
- β = −2.41 (fixed effect of condition on dyad reward)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (co-player in dyad) [social] |
| Source content | action/policy (co-player's spatial positioning reflecting their cooperativeness) [social] |
| Target type | other (co-player) [social] |
| Target content | state (mental state; intentions/cooperativeness level) [social] |

## Algorithmic level

**Winning model:** Bayesian belief-updating model B6 with context-modulated tit-for-tat: choice(t) ~ N(TitXTatFactor × E[P(θ(t))] + SocialBias, 1/Precision), where TitXTatFactor = TitXTat / (1 + q_risk × social_risk); 4 free parameters: Precision, SocialBias, TitXTat, q_risk.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Prediction error learning (social Bayesian inference)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Precision: captures sensory-motor response variability (mean fitted value not explicitly reported; range 0–10000) [confidence: HIGH]
- SocialBias: individual inherent preference toward cooperation or competition (range −1000 to 1000) [confidence: HIGH]
- TitXTat [S]: context-independent reciprocation factor, scaled by social risk to produce TitXTatFactor (range 0–2) [confidence: HIGH]
- q_risk [S]: sensitivity to social risk induced by context; modulates TitXTat via social_risk = 2α − 1 [confidence: HIGH]
- (Derived: TitXTatFactor = TitXTat / (1 + q_risk × social_risk)) [S]

**Update rule (LLM generated):**

$$
P(\theta (t+1)) = P(\theta (t+1) | D) = P(D | \theta (t)) \cdot  P(\theta (t)) / P(D)
$$

**Social term (LLM generated):**

```text
choice(t) ~ N(TitXTatfactor · coplayer_exp_pos(t) + SocialBias, 1/Precision) (Eq. 23): the expected co-player cooperation E(P(θ(t))) enters scaled by TitXTatfactor = TitXTat / (1 + q_risk · social_risk) (Eq. 22) plus the SocialBias term
```

**Social parameter(s):** - TitXTat [S]: determines the degree to which the player reciprocates the co-player's expected cooperativeness - q_risk [S]: captures sensitivity to the social risk of the context (how much the payoff redistribution parameter α modulates reciprocation) - SocialBias [S]: individual bias toward cooperation or competition

**Social parameter, fitted value:** TitXTat (range 0–2)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| S1 (Simple reciprocation) | Reactive/tit-for-tat | 1 | BIC = 9484 |
| S2 (Simple + social bias) | Reactive/tit-for-tat | 2 | BIC = 12647 |
| S3 (Simple + 3 social biases) | Reactive/tit-for-tat | 4 | BIC = 12683 |
| S4 (Simple scaled tit-for-tat) | Reactive/tit-for-tat | 3 | BIC = 7295 |
| B1 (Bayesian, precision only) | Bayesian belief updating | 1 | BIC = 7184 |
| B2 (Bayesian + social bias) | Bayesian belief updating | 2 | BIC = 6463 |
| B3 (Bayesian + TitXTat + social bias) | Bayesian belief updating | 3 | BIC = 5845 |
| B4 (Bayesian + TitXTat + social bias + target) | Bayesian belief updating | 4 | BIC = 6169 |
| B5 (Bayesian + context-modulated TitXTat + target) | Bayesian belief updating | 5 | BIC = 6606 |
| B6 (Bayesian + context-modulated TitXTat + social bias) [WINNER] | Bayesian belief updating | 4 | BIC = 5553 |
| B7 (B6 + betrayal sensitivity, added to social risk) | Bayesian belief updating | 5 | BIC = 5995 |
| B8 (B6 + betrayal sensitivity, added to choice) | Bayesian belief updating | 5 | BIC = 5933 |
| R1 (Reward-based shift, win/lose) | Reward-based | 3 | BIC = 7841 |
| R2 (Reward-based directional shift) | Reward-based | 3 | BIC = 8181 |
| R3 (Reward + TitXTat + social bias) | Reward-based | 5 | BIC = 7709 |
| R4 (Reward directional + TitXTat + social bias) | Reward-based | 5 | BIC = 7749 |
| R5 (R1 with actual previous choice) | Reward-based | 3 | BIC = 6213 |
| R6 (R2 with actual previous choice) | Reward-based | 3 | BIC = 6241 |

**Comparison metric:** BIC (Bayesian Information Criterion); also reported negative log-likelihood (LL)

**Fitting method:** individual-level-fit (fitted to individual participant data across all three social contexts using MATLAB fmincon)

**Fitted data:** choice behavior (spatial positioning in the continuous space)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from Bayesian model: KLD magnitude as unsigned PE, KLD sign as signed PE, expected co-player position from Bayesian prior, player cooperation level, reward, win/loss)

**Analysis type:** whole-brain (cluster-corrected at |Z| > 3.1, FWE P < 0.05, with follow-up ROI time-course analyses)

**Contrasts:**

- Unsigned social prediction error (absPE: KLD magnitude) at co-player response reveal: prTPJ (Z = 4.40)
- Signed social prediction error (signPE: KLD sign) at co-player response reveal: arTPJ (Z = −3.67)
- Cooperation vs Competition context contrast for player cooperation level (Pcoop): pDMPFC (Z = −4.09), Precuneous (Z = −3.95), Insula (Z = −3.85), SFG (Z = −3.54)
- Cooperation vs Competition context contrast for signed PE: ACCg (Z = −3.13), PaCg (Z = −3.36)
- Win trials: bilateral striatum (L: Z = 5.43
- R: Z = 5.21), with context modulation
- Cooperation > Competition baseline (GLM2 boxcar): dACC (Z = 3.94)
- Competition > Cooperation baseline: IFG (Z = −4.29), PCG (Z = −3.5), SPL (Z = −3.4)

**Key regions:** striatum, mPFC, dmPFC, ACC, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, vmPFC, dlPFC, insula, ACC, PCC/precuneus, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Posterior TPJ | 52 | -58 | 30 |
| Inferior Frontal Gyrus | 50 | 16 | 14 |
| Middle Temporal Gyrus | 56 | -30 | -10 |
| Middle Temporal Gyrus | 60 | 4 | -24 |
| Middle Frontal Gyrus | 44 | 16 | 40 |
| Lateral Occipital Cortex | 44 | -68 | 46 |
| Parietal Operculum Cortex | 48 | -28 | 24 |
| Anterior TPJ | 50 | -38 | 32 |
| Lingual Gyrus | -12 | -82 | -10 |
| Paracingulate Gyrus | 2 | 50 | 12 |
| Anterior Cingulate Gyrus | 4 | 32 | 20 |
| Dorsomedial Prefrontal Cortex | -8 | 16 | 52 |
| Precuneous Cortex | -6 | -56 | 56 |
| Insula | 30 | 26 | 0 |
| Superior Frontal Gyrus | 28 | 6 | 56 |
| Putamen | -14 | 8 | -10 |
| Orbital Frontal Cortex | 30 | 24 | -10 |
| dlPFC | -38 | 36 | 14 |
| Middle Cingulate Cortex | -2 | 8 | 28 |
| Anterior Cingulate Cortex | -10 | 34 | 20 |
| Middle Frontal Cortex | -26 | 2 | 56 |
| ACC/Paracingulate Gyrus | -2 | 52 | 4 |
| Posterior Cingulate Cortex | -4 | -32 | 34 |
| Mid Cingulate Gyrus | -4 | -10 | 34 |
| sgACC | -4 | 34 | -10 |
| vmPFC | -2 | 26 | -26 |
| Anterior Cingulate Cortex (dACC) | -4 | 22 | 28 |
| Precentral Gyrus | 48 | 8 | 30 |
| Superior Parietal Lobule | 42 | -56 | 56 |
| Inferior Frontal Gyrus | 50 | 20 | 8 |

## Study methodology, limitations and future directions

**Study design:** experiment (social context set by payoff-matrix parameter alpha (cooperative vs intermediate vs competitive); co-player behavior)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 54 (27 same-sex pairs) for fMRI; 2 pairs removed (1 excessive head movement, 1 technical problem), leaving N = 50 individual participants (25 dyads) for analysis (7 male pairs, 18 female pairs). N = 81 participated in initial behavioral session.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (TitxTat factor scaled by a context-dependent factor tied to social context; social PE (KLD) tracked in TPJ and predicted future cooperativeness; social bias anticorrelated with TitxTat; precision correlated with behavioral variance)

**Code / repository:** [https://osf.io/sydea](https://osf.io/sydea)

**Limitations (from the paper):**

- Future experiments using this paradigm might help to probe further hypotheses. For example, future studies might address questions relating to the impact of uncertainty, for instance varying the reward probability of each location (making the reward location — to an extent – predictable through uni/multimodal distribution instead of a uniform one), the difficulty of the task (speeding up or making it harder to make a certain choice) or the social dynamics (increasing the number of players or the distribution of the rewards among them).

**Future directions (from the paper):**

- Future experiments using this paradigm might help to probe further hypotheses, for example addressing the impact of uncertainty by varying the reward probability of each location to make the reward location predictable through a uni/multimodal distribution instead of a uniform one.
- Future studies could vary the difficulty of the task (speeding up or making it harder to make a certain choice) or the social dynamics (increasing the number of players or the distribution of the rewards among them).

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- Mean fitted parameter values not individually reported for the 4 free parameters (only distributions shown in Supplementary Fig 3c) — MEDIUM confidence on exact parameter values
- Effect sizes for neural contrasts reported as Z-values rather than standardized effect sizes (d, r, etc.) — this is standard for fMRI but limits comparability

---

Study ID `a1b888b8698de3495_s1` · [Open this study on the review website](../index.html#paper/pisauro2022a)
