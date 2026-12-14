# Allen et al. (2024)

**Callousness, exploitativeness, and tracking of cooperation incentives in the human default network**

Allen, T. A., Hallquist, M. N., & Dombrovski, A. Y. (2024). Callousness, exploitativeness, and tracking of cooperation incentives in the human default network. *Proceedings of the National Academy of Sciences*, *121*(29), e2307221121. https://doi.org/10.1073/pnas.2307221121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2307221121](https://doi.org/10.1073/pnas.2307221121) · [code/repository](https://github.com/UNCDEPENdLab/fmri.pipeline)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Reciprocity depends on learning the counterpart's cooperation policy, and the default network carries the relevant errors. Callousness and exploitativeness, often treated as one antagonistic dimension, relate to this signal in opposite directions, with callousness accompanied by weaker tracking and poorer earnings and exploitativeness by stronger tracking and better earnings, so antagonistic traits are not uniformly a social learning deficit.

**Research question (LLM generated):** Whether tracking a counterpart's cooperation policy in the default network explains individual differences in reciprocity, and how callousness and exploitativeness relate to it.

**Study focus (LLM generated):** Cooperation learning; reciprocal cooperation; social learning of counterpart cooperation strategies; individual differences in callousness and exploitativeness as predictors of cooperation-related learning signals in the default network.

**Task description:** Participants played a modified iterative trust game with three fictional trustees of varying reputations (good, bad, neutral), choosing to keep \$1.00 or invest it with the trustee across 48 trials per trustee (144 total). If they invested and the trustee returned, they received \$1.50; if the trustee kept, they received nothing; counterfactual feedback about the trustee's decision was provided even on keep trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (trustee); cooperation/defection decisions and social reputation information conveyed via biographical vignettes. |
| Target (learns about) | Other (trustee); counterpart's cooperation policy and expected return on one's own interpersonal cooperation policy. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, κ_subject, κ_trustee(good), κ_trustee(bad) |
| θ, social parameter | kappa_trustee |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (3 fictional trustees of varying reputations: good, bad, neutral)

**Agent constellation:** Dyadic-interactive (Same modified iterated trust-game design as Allen et al. (2023): participant interacts with one trustee at a time (48 trials per trustee) who also acts (returns or keeps), a live dyadic exchange, cycled across 3 trustees of differing reputation.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Trust and trustworthiness; Reputation

**Agent goal:**

- Prediction: Predicting on each trial whether the trustee will return or keep the invested dollar.
- Inference: Inferring each trustee's cooperation rate/disposition by integrating the reputation vignette with the observed history of returns and defections.
- Evaluation: Updating the expected value of one's own interpersonal policy (keep vs. invest) via policy prediction errors, including on counterfactual feedback trials.
- Action / policy: Selecting keep vs. invest on each of 144 trials as a function of trustee reputation and reinforcement history.

**Partner type:** artificial (Three fictional trustees introduced by a NimStim face plus a reputation vignette; return schedules were fully pre-programmed (50%, then 25% or 88%). Participants were told the trustee would respond to their choices but 'made their own determination as to whether the trustees were real players'.)

**Setting:** lab

**Stimuli:** Neutral male face photographs (NimStim), biographical vignettes describing trustee reputation, monetary outcomes (\$0, \$1.00, \$1.50)

**Keywords:** reciprocal cooperation, social learning, personality, individual differences, default network

### Main results and effect sizes

- Main Results:
- Policy model dominated all alternatives (Bayesian omnibus risk < 0.001; protected exceedance probability = 1.00)
- Reciprocity effect: trustee return on prior trial predicted participant investment on next trial (beta = 0.62, SE = 0.07)
- Participants invested less with bad trustee vs. neutral (beta = -0.24, SE = 0.05) and vs. good (beta = -0.26, SE = 0.05)
- Policy PEs in default network predicted greater reciprocity (beta = 0.25, 95% CI [0.09, 0.39])
- Callousness negatively associated with default network PE signaling (beta = -0.39, SE = 0.10)
- Exploitativeness positively associated with default network PE signaling (beta = 0.26, SE = 0.10)
- Indirect effect of callousness on reciprocity via PE-DN (b = -0.05, 95% CI [-0.10, -0.02])
- Indirect effect of exploitativeness on reciprocity via PE-DN (b = 0.03, 95% CI [0.004, 0.07])
- Callousness moderated effect of reputation on investing (beta = 0.26, 95% CI [0.04, 0.45])
- Medial temporal subsystem uniquely moderated reputation effect on investing (beta = -0.31, 95% CI [-0.53, -0.03])
- Callousness negatively related to PE in dorsal attention network (beta = -0.24) and striatum (beta = -0.25); exploitativeness unrelated to these regions
- Callousness related to lower task earnings (beta = -0.26, SE = 0.09); exploitativeness to higher earnings (beta = 0.22, SE = 0.09)

**Effect sizes:**

- Reciprocity effect: beta = 0.62, SE = 0.07
- Policy PE in DN on reciprocity: beta = 0.25, 95% CI [0.09, 0.39]
- Callousness on DN PE: beta = -0.39, SE = 0.10
- Exploitativeness on DN PE: beta = 0.26, SE = 0.10
- Indirect callousness -> PE-DN -> reciprocity: b = -0.05, 95% CI [-0.10, -0.02]
- Indirect exploitativeness -> PE-DN -> reciprocity: b = 0.03, 95% CI [0.004, 0.07]
- Callousness on reputation sensitivity: beta = 0.26, 95% CI [0.04, 0.45]
- MT subsystem on reputation: beta = -0.31, 95% CI [-0.53, -0.03]
- Antagonism on learning rate: beta = -0.05, SE = 0.02

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (trustee counterpart) [social] |
| Source content | action/policy (trustee's cooperation or defection decisions) [social] |
| Target type | other (trustee counterpart) [social] |
| Target content | action/policy (counterpart's likely future cooperation behavior; expected return on one's own cooperation policy) [social] |

## Algorithmic level

**Winning model:** Policy model (Q-learning variant with counterfactual updating; alpha, beta, kappa_subject, kappa_trustee(good), kappa_trustee(bad); 5 params)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (policy prediction error)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha: learning rate, speed of updating keep/invest values. Antagonism negatively related (beta = -0.05, SE = 0.02). [No mean fitted value reported]
- beta: temperature parameter, choice stochasticity. [No mean fitted value reported]
- kappa_subject: participant-level bias to invest vs. keep regardless of reinforcement history (general tendency to invest with neutral trustee). [S] [No mean fitted value reported]
- kappa_trustee(good) [S]: shift in participant's sharing with the good trustee relative to the neutral trustee. [No mean fitted value reported]
- kappa_trustee(bad) [S]: shift in participant's sharing with the bad trustee relative to the neutral trustee. Callousness positively associated (beta = 0.05, SE = 0.02). [No mean fitted value reported]

**Social term (LLM generated):**

```text
Policy model payout matrix (reinforcement encoding): Subject invests / Trustee returns = 1.5; Subject invests / Trustee keeps = 0; Subject keeps / Trustee returns = −0.5; Subject keeps / Trustee keeps = 1 (SI Appendix, Section VI, 'Payout Matrices for Alternative Models'); the trustee's reputation enters through the κ_trustee(good) and κ_trustee(bad) parameters described in the main text ('Computational Model of Learning during Social Exchanges')
```

**Social parameter(s):** kappa_trustee(good) and kappa_trustee(bad) -- participant-level parameters capturing the bias to invest/keep with the good or bad trustee relative to the neutral trustee, reflecting sensitivity to social reputation. kappa_subject -- general tendency to invest capturing baseline cooperation tendency.

**Social parameter, fitted value:** kappa_trustee (SD = SE=0.02)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Regret model | Q-learning | 5 | BMC (BOR, protected exceedance probability) |
| Counterpart-oriented counterfactual model | Q-learning | 5 | BMC (BOR, protected exceedance probability) |
| Policy model | Q-learning | 5 | BMC (BOR, protected exceedance probability) |
| Actual rewards model | Q-learning | 5 | BMC (BOR, protected exceedance probability) |
| Policy model with trustee-specific LRs | Q-learning | 5 | BMC (BOR, protected exceedance probability) |

**Comparison metric:** Bayesian model comparison (BMC) using variational Bayesian analysis; Bayesian omnibus risk (BOR); protected exceedance probability.

**Fitting method:** individual-level-fit (Variational Bayesian Analysis in MATLAB, leveraging group-level parameter estimates to constrain individual estimates)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- signed policy PE and value signals from the RL model were used as parametric regressors in voxelwise GLM, PE aligned to feedback, value aligned to choice.

**Analysis type:** whole-brain (pTFCE correction at FWE p < 0.05), supplemented by atlas-based parcellation extraction for MSEM analyses (Schaefer 200-parcel atlas assigned to Yeo 17-network)

**Contrasts:**

- Signed policy PE (whole-brain, FWE p < 0.05 via pTFCE): widespread activation in default network (85% of posterior hub voxels), striatum, putamen, hippocampus, amygdala, lateral occipital cortex, cerebellum
- PE moderation of reciprocity by default network (MSEM: beta = 0.25)
- PE moderation of reputation by medial temporal subsystem (MSEM: beta = -0.31)
- Callousness negatively associated with DN PE (beta = -0.39)
- exploitativeness positively (beta = 0.26)
- Mediation: callousness -> PE-DN -> reciprocity (b = -0.05)
- exploitativeness -> PE-DN -> reciprocity (b = 0.03)

**Key regions:** putamen, striatum, PCC, amygdala, hippocampus, precuneus

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, insula, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Bilateral Putamen/Striatum/Hippocampus/Amygdala | -15.2 | 8.1 | -10.3 |
| Left Lateral Occipital/Inferior Temporal/Middle Temporal Gyrus | -55.9 | -66.9 | -10.3 |
| Precuneus/PCC/ACC | 6.6 | -45 | 33.1 |
| Right Lateral Occipital/Inferior Temporal/Middle Temporal Gyrus | 50.4 | -60.6 | -13.4 |
| Left Postcentral/Supramarginal/Precentral Gyrus | -49.6 | -38.8 | 61 |
| Right Cerebellum | 37.9 | -70 | -41.3 |
| Left Cerebellum | -46.5 | -73.1 | -35.1 |
| Frontal Pole/Frontal Medial Cortex/Paracingulate | 0.4 | 51.9 | -10.3 |
| Superior Frontal Gyrus/SMA/Paracingulate/ACC (negative) | 9.8 | 14.4 | 70.3 |
| Right Superior Frontal Gyrus | 25.4 | 33.1 | 51.7 |
| Right Precuneus/Lingual/Intracalcerine (negative) | 19.1 | -60.6 | 8.3 |
| Right Insular Cortex/Frontal Operculum (negative) | 31.6 | 20.6 | 8.3 |
| Left Frontal Operculum (negative) | -43.4 | 14.4 | 5.2 |
| Right Postcentral/Precentral Gyrus (negative) | 47.2 | -13.8 | 48.6 |
| Right Temporal Pole (negative) | 50.4 | 8.1 | -38.2 |
| Left Frontal Orbital Cortex (negative) | -40.2 | 20.6 | -13.4 |
| Left Lingual Gyrus (negative) | -21.5 | -51.2 | 2.1 |

## Study methodology, limitations and future directions

**Study design:** observational (trustee reputation (good/bad/neutral vignettes) and cooperation/reinforcement rate independently manipulated within-task; personality traits measured not manipulated)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** mixed (M=31.16 (SD=9.30))

**Sample size:** N = 168 behavioral (113 BPD probable/definite, 55 healthy controls); N = 150 fMRI (after excluding 18 for missing data, poor quality, excessive motion); N = 161 with self-report data. Ages: M = 31.16, SD = 9.30; 78% female.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Policy prediction-error signaling in the default network correlated negatively with callousness and positively with exploitativeness and mediated the traits' opposing effects on reciprocity; authors note observations were contingent on natural personality variation, precluding causal inference.)

**Code / repository:** [https://github.com/UNCDEPENdLab/fmri.pipeline](https://github.com/UNCDEPENdLab/fmri.pipeline)

**Limitations (from the paper):**

- Observations were contingent on natural variation in personality, precluding strong causal inferences
- cannot definitively rule out that findings capture a broader learning process that might extend to other, nonsocial bandit tasks
- sampling strategy recruited BPD and healthy controls, and while BPD status did not attenuate effects in sensitivity analyses, cannot definitively rule out that callousness and exploitativeness function differently in BPD than healthy participants due to interactions with other constructs elevated in BPD
- generalizability limited to more transdiagnostic or general population samples pending future replication.

**Future directions (from the paper):**

- Nonetheless, while our results suggest that learning to anticipate another's behavior is associated with self-reported exploitativeness, our experiment did not capture interpersonal exploitation directly. Future studies are needed to investigate how learning-based predictions are utilized to manipulate and exploit others.
- we cannot definitively rule out that our findings capture a broader learning process that might extend to other, nonsocial bandit tasks as well. Replicating our findings using live social interactions and human counterparts would help resolve this question.
- the only way to know the true generalizability of our findings is for future studies to attempt replications in the general population and in more clinically diverse samples.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params (mean fitted values): MEDIUM -- no mean fitted parameter values reported in main text or supplement; only associations between traits and parameters are given
- wc_guidelines rules 3, 5, 6: MEDIUM -- simulations and recovery analyses were performed in a prior study (Vanyukov et al. 2019) rather than in this paper; the authors explicitly reference this prior work as validation
- coordinates_peak: HIGH -- center-of-mass MNI coordinates reported in Supplement Table S6 (not peak voxel coordinates per se, but center-of-mass for each cluster)
- model_mb_mf: MEDIUM -- classified as MF because Q-learning updates values from experienced and counterfactual outcomes without an explicit world model, though counterfactual processing could be argued as model-based

---

Study ID `ae20b03d9449119c0_s1` · [Open this study on the review website](../index.html#paper/allen2024a)
