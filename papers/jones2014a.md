# Jones et al. (2014)

**Adolescent-specific patterns of behavior and neural activity during social reinforcement learning**

Jones, R. M., Somerville, L. H., Li, J., Ruberry, E. J., Powers, A., Mehta, N., Dyke, J., & Casey, B. J. (2014). Adolescent-specific patterns of behavior and neural activity during social reinforcement learning. *Cognitive, Affective, & Behavioral Neuroscience*, *14*(2), 683–697. https://doi.org/10.3758/s13415-014-0257-z

2014 · peer-reviewed journal · [DOI: 10.3758/s13415-014-0257-z](https://doi.org/10.3758/s13415-014-0257-z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Children, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Adolescents differed from both children and adults in how strongly they updated on receiving positive social feedback, and showed additional insula, putamen, and supplementary motor recruitment that the other age groups did not, even though the core prediction error signal in ventral striatum and medial prefrontal cortex was age-invariant. Development in social reinforcement learning appears to lie in the weighting and the accompanying salience response rather than in the presence of the learning signal itself.

**Research question (LLM generated):** Whether learning from peer approval follows the same course across childhood, adolescence, and adulthood.

**Study focus (LLM generated):** Social reinforcement learning — developmental differences in learning from positive social feedback (peer approval) across childhood, adolescence, and adulthood.

**Task description:** Participants viewed faces of three age-matched peers, each associated with a distinct probability (33%, 66%, 100%) of delivering positive social feedback (a "note" indicating interest in the participant). On each trial, a peer's face appeared, the participant responded to a wink detection task (providing RT as a learning index), and then received or did not receive a note from that peer.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (age-matched peers); positive social feedback (note indicating interest) — social outcome |
| Target (learns about) | Other (specific peers); reinforcement value / expected probability of receiving positive social feedback |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+, α−, V0 |
| θ, social parameter | α+ |
| Y, fit to | Response times (z-score transformed log RTs) |

## Computational level

**Players:** Single agent (participant), multi-target (3 age-/gender-/ethnicity-matched peers)

**Agent constellation:** Dyadic-observation (Participant repeatedly encounters and learns feedback probabilities from three distinct peer faces across the task; multiple social targets each providing reward-like feedback, no live back-and-forth exchange, no explicit network or rank structure.)

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Social approval and self-esteem; Social affiliation and relational value

**Agent goal:**

- Prediction: Forming an expectation of the probability that the peer whose face is currently shown will send a note indicating interest in the participant.
- Evaluation: Updating the reinforcement value of each of the three peers from receipt or non-receipt of a note, via Rescorla-Wagner with separate positive and negative learning rates, expressed behaviorally in reaction-time differentiation.

**Partner type:** artificial (Photographs of purported real age-matched peers selected by the participant in a first session, with a cover story about exchanged personal surveys; note delivery was in fact fully scripted at fixed probabilities.)

**Setting:** lab

**Stimuli:** Photographs of age-matched peers, wink detection cue, note feedback (hand holding note vs. note given to someone else)

**Keywords:** adolescence, fMRI, reinforcement, social acceptance, peers, brain

### Main results and effect sizes

- Quadratic age effect on positive learning rate (α+): adolescents showed lower α+ than children and adults (β = 0.22, p < 0.02; β = 0.21, p < 0.04 after removing α+ = 0 individuals)
- Linear age effect on α+: increasing age predicted lower α+ (β = −0.26, p < 0.01)
- No age effects on negative learning rate α− (p's > 0.09)
- Preference ratings: main effect of reinforcement probability on likeability change (F(2,228) = 5.64, p < 0.01)
- α+ positively correlated with reversal RT change for Continuous peer (r(117) = 0.23, p < 0.02)
- Prediction error (δ) positively correlated with mPFC (peak: −1, 47, 8) and ventral striatum (−7, 8, 2) activity across age — no age differences
- Adolescent-specific (quadratic) greater insula activity during positive prediction error processing (peak: −40, 2, 2; 62 voxels)
- Adolescent-specific greater putamen (23, −4, 5; 60 voxels) and SMA (15, −34, 53; 49 voxels) activity to receipt of positive social feedback
- Insula positive PE correlated with putamen positive feedback activity (r(76) = 0.27, p < 0.02)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (age-matched peers) [social] |
| Source content | outcome (positive social feedback — receiving a note vs. not) [social] |
| Target type | other (specific peers) [social] |
| Target content | stimulus (reinforcement value / expected probability of positive feedback from each peer) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with 2 learning rates (α+, α−) and initial value V₀, fit to trial-by-trial log-transformed z-scored RTs via MLE. Formula: δ = R − V; V_{t+1} = V_t + α·δ, with separate α+ (positive feedback) and α− (no positive feedback).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α+ (positive learning rate) [S]: rate of updating expected value after receiving positive social feedback. Quadratic age effect; adolescents showed lower values. No group mean reported.
- α− (negative learning rate) [S]: rate of updating expected value after not receiving positive social feedback. No age effects. No group mean reported.
- V₀ (initial expected value): starting value estimate. No values reported.
- β (omnibus model fit): reported as showing no age effects (p's > 0.42). No mean reported.

**Update rule (LLM generated):**

```text
Methods 'Reinforcement Learning Model' (author manuscript pp. 7–8): 'PE takes the form of δ = R − V and can be used to subsequently update expected outcome weighted by a fixed learning rate α: V_{t+1} = V_t + α δ_t for given trial t'; 'separate learning rates for positive social feedback (α+) and no positive social feedback (α−)'; fitted to log-transformed z-scored reaction times
```

**Social term (LLM generated):**

```text
Methods (p. 7): R = 'positive social feedback or no positive feedback'; 'separate learning rates for positive social feedback (α+) and no positive social feedback (α−)' — the social feedback is the outcome term of the delta rule, with no additional social parameter
```

**Social parameter(s):** α+ (positive social learning rate) — rate at which participants update value expectations after receiving positive social feedback from a peer. Lower in adolescents, suggesting less differentiation in response to varying levels of peer approval.

**Social parameter, fitted value:** α+

### Model comparison

- Only one model reported:
- [{"name": "Rescorla-Wagner (2 LRs)", "family": "Rescorla-Wagner", "n_params": 3, "metric": "MLE"}]

**Comparison metric:** N/A — only one model tested. MLE used for fitting.

**Fitting method:** Individual-level fit (MLE to each participant's trial-by-trial RT data)

**Fitted data:** Response times (z-score transformed log RTs)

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

**fMRI model type:** Model-based fMRI (parametric regressors from RL model: prediction error δ_t and cue value V_t) + univariate GLM (positive feedback vs. baseline without parametric modulation)

**Analysis type:** Whole-brain (corrected p < 0.05 via 3dClustSim: p < 0.005, minimum 49 voxels), with ROI follow-up (6-mm spheres around peaks for parameter extraction; anatomical striatum mask for subpeak identification). Classification: **both**

**Contrasts:**

- Prediction error (δ_t) parametric regressor — positive and negative correlations
- Positive prediction error (δ+) parametric regressor — quadratic age covariate
- Cue value (V_t) parametric regressor — positive and negative correlations
- quadratic age covariate
- Positive social feedback receipt vs. baseline — quadratic age covariate

**Key regions:** VS, caudate, putamen, striatum, mPFC, ACC, insula, amygdala

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, STS, PCC/precuneus, TPJ, insula, hippocampus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Bilateral medial prefrontal cortex | −1 | 47 | 2 |
| Ventral striatum (subpeak within striatum mask) | −7 | 8 | 2 |
| L middle temporal gyrus | −55 | −31 | 5 |
| L posterior cingulate | −4 | −52 | 20 |
| R cingulate gyrus | 20 | −6 | 27 |
| Bilateral fusiform gyrus | 10 | −58 | 2 |
| R inferior parietal lobule | 59 | −28 | 35 |
| L precentral gyrus | −13 | −19 | 68 |
| R postcentral gyrus | 56 | −25 | 44 |
| Bilateral medial frontal gyrus | 2 | −10 | 50 |
| R precentral gyrus | 26 | −19 | 62 |
| Bilateral mid cingulate gyrus | −4 | −19 | 44 |
| L anterior-to-mid insula | −40 | 2 | 2 |
| Postcentral gyrus | −19 | −40 | 68 |
| Anterior caudate | −7 | 20 | 8 |
| Uncus/amygdala | −22 | 5 | −22 |
| L precuneus | −7 | −49 | 56 |
| R putamen | 23 | −4 | 5 |
| Bilateral cerebellum | 2 | −46 | −7 |
| R supplementary motor area | 15 | −34 | 53 |

## Study methodology, limitations and future directions

**Study design:** mixed (probability of positive social reinforcement per peer (Rare 33% / Frequent 66% / Continuous 100%); age measured cross-sectionally (not manipulated))

**Field of study:** Neuroscience

**Method:** fMRI + behavioral

**Population:** children (8–25)

**Sample size:** N = 120 behavioral (ages 8–25); N = 78 fMRI (subset). Three age groups for descriptive purposes: 8–12 (beh: 45, fMRI: 37), 13–17 (beh: 38, fMRI: 18), 18–25 (beh: 37, fMRI: 27). Sex breakdown: 62F/120 total (beh), 42F/78 total (fMRI).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were compared across age: α+ showed a quadratic age effect with adolescents having lower positive learning rates than children and adults, while α- showed no age effect.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Continuous age analyses peak at 15–16 years and are not optimized to directly compare subgroups of adolescents
- future work needed to specify ages of greatest social sensitivity
- comparison with monetary reward learning needed to distinguish social from non-social reinforcement learning
- SMA/putamen activation maps are exploratory (positive feedback vs. baseline, no control condition subtraction)
- cannot differentiate whether lower adolescent learning rates reflect general vigilance to all peer approval or increased motivation toward least reinforcing peers.

**Future directions (from the paper):**

- Lower positive learning rates could be explained in part by increased motivation toward that which is socially the least reinforcing... Future work will be necessary to differentiate between these two possible explanations.
- Comparing monetary and social reward learning, specifically in adolescents, would help to illuminate the unique nature of the social learning rate differences observed across age and distinguish social reinforcement learning from other types of reinforcement learning.
- Future work is necessary to explore possible connections between premotor activity and risk-taking behavior during adolescence.
- More work will be required to further specify the ages of greatest social sensitivity during the adolescent years.
- Adolescents' response to positive social signals may inform the development of interventions that target risky behaviors that occur in the presence of peers.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params: MEDIUM — no mean fitted values for α+, α−, V₀ reported; only age regression betas on α+ reported
- coordinates_peak: MEDIUM — extracted from reversed/garbled table text; Talairach not MNI
- effect_size: MEDIUM — limited effect sizes reported (regression betas, correlations); no Cohen's d or η²
- wc_8 (validate winning model): MEDIUM — reversal data provides partial validation but no formal posterior predictive check

---

Study ID `a3fe85a37992e6e91_s1` · [Open this study on the review website](../index.html#paper/jones2014a)
