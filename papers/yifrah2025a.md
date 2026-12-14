# Yifrah et al. (2025)

**Observational learning strategies impact the neural correlates of declarative memory formation**

Yifrah, B., Morris, G., & Mendelsohn, A. (2025). Observational learning strategies impact the neural correlates of declarative memory formation. Communications Biology, 8, 1464. https://doi.org/10.1038/s42003-025-08870-7

2025 · peer-reviewed journal · [DOI: 10.1038/s42003-025-08870-7](https://doi.org/10.1038/s42003-025-08870-7)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How individual differences in the propensity to adopt others' observed decisions during probabilistic reinforcement learning influence one's own choices and subsequent memory for contextual pictures, and which neural mechanisms distinguish observational from active reinforcement learning and their link to declarative memory formation.

**Study focus (LLM generated):** Observational learning; individual differences in the propensity to adopt another agent's choices during probabilistic reinforcement learning, and how experienced versus observed value learning interacts with incidental declarative (picture recognition) memory formation.

**Task description:** During fMRI, participants performed 100 interleaved trials of a probabilistic two-cue reinforcement-learning task in which they either chose between two fractal cues themselves ('experienced' trials, 50) or watched a purported second player choose ('observed' trials, 50), with a trial-unique neutral IAPS picture displayed before the reward/no-reward feedback. One cue pair had identical 80:20 contingencies for both players (congruent) while the other had reversed contingencies (70:30 for the participant vs 30:70 for the other player; incongruent), and after scanning participants took a surprise recognition memory test for the pictures.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own choice outcomes) and other (a purported second player's cue choices and their outcomes) |
| Target (learns about) | World; the reward value / cue-outcome contingencies of the fractal stimuli |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_experienced, α_observed, β (softmax inverse temperature) |
| Y, fit to | choice behavior (trial-by-trial cue choices on experienced trials); the resulting trial-by-trial expected values were then used as parametric fMRI regressors and as predictors in a GLME of trial-by-trial memory success |

## Computational level

**Players:** Single agent (participant), dyadic (one purported 'second player' who was actually a computerized simulation; participants were told they alternated trials and split the combined rewards)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting the reward probability (Q-value) of each fractal cue in two pairs, updated by Rescorla-Wagner prediction errors from the participant's own choice outcomes and from the observed player's choice outcomes, with separate learning rates for experienced and observed trials in the winning model.

**Partner type:** artificial (The 'second player' was introduced in a preparatory Zoom session as a human counterpart but was a computerized simulation choosing the higher-outcome cue on 70% of congruent and 50% of incongruent trials, with pilot-derived pseudo-random reaction times.)

**Setting:** lab

**Stimuli:** Abstract fractal image pairs as reward-predicting cues; trial-unique neutral pictures from the International Affective Picture System (IAPS) as incidental memory items; smiley/sad emoji feedback signalling 500 points or no reward

### Main results and effect sizes

- Participants split into a 'Social ignoring' group (n = 23), who learned both cue pairs well, and a 'Social learning' group (n = 24), who learned the congruent pair but failed on the incongruent pair; group x pair-type interaction on percentage of high-reward choices (F(1,45) = 66.074)
- The Rescorla-Wagner model with separate learning rates for experienced and observed trials was strongly preferred at the population level (mean model frequency 0.93 vs 0.07 for the single-learning-rate model; ~0 for the two congruent/incongruent-alpha and four-alpha models); the same ordering held within each group separately (Social learning 0.913 vs 0.084; Social ignoring 0.984 vs 0.0130)
- Learning rates showed a Group x Condition (experienced/observed) interaction (F(1,45) = 19.046): similar experienced and observed learning rates in the Social learning group, substantially higher experienced than observed learning rates in the Social ignoring group; group difference in observed-trial learning rate Cohen's d = 1.237 (observed power 0.985)
- Model fit (log-likelihood) correlated positively with behavioral performance for the Social ignoring group in congruent (r = 0.82) and incongruent (r = 0.47) trials and for the Social learning group in congruent trials (r = 0.84), but negatively for the Social learning group in incongruent trials (r = -0.48)
- Recognition memory (d') showed no main effect of pair (F(1,45) = 0.812), trial type (F(1,45) = 0.06) or group (F(1,45) = 1.86), but a group x pair interaction (F(1,45) = 4.23): stronger memory in the Social ignoring group for congruent trials only
- Picture exposure (self-paced) time was longer on observed than experienced trials (F(1,45) = 8.35) and did not differ between groups (F(1,45) = 0.2)
- GLME of trial-by-trial memory success on normalized high-reward value: the three-way value x trial-type x group interaction was not significant (beta = 0.137, SE = 0.126, t = 1.09); within-group, the value x trial-type interaction was significant in the Social ignoring group (beta = 0.192, SE = 0.092, t = 2.074) but not the Social learning group (beta = 0.053, SE = 0.086, t = 0.622), with reward value predicting memory only in the observed condition of the Social ignoring group
- Observed > Experienced trials at cue presentation activated bilateral angular gyrus/TPJ (peak t = 8.25), bilateral middle temporal gyrus and vmPFC; Experienced > Observed activated cerebellum (peak t = 15.18), motor/premotor and somatosensory cortex, precuneus, right FEF/dorsal ACC, bilateral (anterior) insula, bilateral caudate/ventral striatum, right DLPFC and left VLPFC (whole-brain FWE p < 0.05, k > 20)
- Subsequently remembered > non-remembered pictures activated bilateral extrastriate/occipital cortex, with no significant group differences
- Parametric modulation by model-derived expected value at picture presentation engaged vmPFC on experienced trials and vmPFC plus bilateral lateral/superior occipital cortex, right fusiform gyrus and posterior cingulate on observed trials; group-wise this parametric effect reached significance only in the Social ignoring group during observed trials
- In the four subsequent-memory occipital ROIs, expected-value parameter estimates were greater for observed than experienced trials (L middle occipital F(1,45) = 6.956; L lateral occipital F(1,45) = 8.582; L superior occipital F(1,45) = 4.779; R superior occipital F(1,45) = 3.229, ns) and differed from baseline on observed trials only (L middle occipital t(46) = 2.895, d = 0.366; L lateral occipital t(46) = 3.995, d = 0.298; L superior occipital t(46) = 2.503, d = 0.270; R superior occipital t(46) = 3.656, d = 0.326)

**Effect sizes:**

- Cohen's d = 1.237 (group difference in observed-trial learning rate; observed power 0.985). Correlations between model fit and behavior: r = 0.82, r = 0.47, r = 0.84, r = -0.48. GLME standardized betas: 0.137 (SE 0.126), 0.192 (SE 0.092), 0.053 (SE 0.086). ROI one-sample t-test effect sizes, observed trials: d = 0.366, 0.298, 0.270, 0.326; experienced trials (all non-significant): d = 0.362, 0.344, 0.285, 0.295. Parameter recovery correlations: r = 0.925 (learning rate 1), r = 0.896 (learning rate 2), r = 0.440 (inverse temperature). All ANOVA results are reported as F statistics only, with no accompanying effect size (eta-squared or partial eta-squared is never given).

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own choices and outcomes) and other (the 'second player', in fact a computerized simulation) -- marked joint. Source content (joint; non-social + social): outcome (own monetary reward/no-reward feedback) and action/policy plus outcome (the other player's cue choice and the reward it produced) -- marked joint. Learning about: Target type (non-social): world (cue-reward contingencies of the fractal stimuli; in the incongruent pair these contingencies are agent-specific, so the participant must also decide whether the other's contingencies apply to the self). Target content (non-social): stimulus (expected value of each fractal cue) and outcome (probability of reward). Note: the target of learning is stimulus value in the world, not any property of the partner; the social element sits entirely on the source side. [joint; non-social self + social other] |
| Source content | outcome (own monetary reward/no-reward feedback) and action/policy plus outcome (the other player's cue choice and the reward it produced) -- marked joint. Learning about: Target type (non-social): world (cue-reward contingencies of the fractal stimuli; in the incongruent pair these contingencies are agent-specific, so the participant must also decide whether the other's contingencies apply to the self). Target content (non-social): stimulus (expected value of each fractal cue) and outcome (probability of reward). Note: the target of learning is stimulus value in the world, not any property of the partner; the social element sits entirely on the source side. [joint; non-social + social] |
| Target type | world (cue-reward contingencies of the fractal stimuli; in the incongruent pair these contingencies are agent-specific, so the participant must also decide whether the other's contingencies apply to the self). Target content (non-social): stimulus (expected value of each fractal cue) and outcome (probability of reward). Note: the target of learning is stimulus value in the world, not any property of the partner; the social element sits entirely on the source side. [non-social] |
| Target content | stimulus (expected value of each fractal cue) and outcome (probability of reward). Note: the target of learning is stimulus value in the world, not any property of the partner; the social element sits entirely on the source side. [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with two learning rates (alpha_experienced, alpha_observed) and a softmax inverse temperature beta; 3 free parameters ('twoAlphas exp/obs')

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_experienced -- learning rate applied when updating cue values from the participant's own outcomes; alpha_observed [S] -- learning rate applied when updating cue values from the observed player's choices and outcomes; beta -- softmax inverse temperature. Values of chosen and unchosen stimuli were both updated (Q_chosen and Q_unchosen, the latter using delta_uc = 1 - R - Q_uc), all Q values initialized at 0.5, reward R coded 1 for gain and 0 for neutral. Mean fitted values are NOT reported numerically anywhere in the main text or the supplement; Fig. 2E displays the learning rates graphically only.

**Update rule (LLM generated):**

```text
Q_c^{t+1} = Q_c^t + α · δ_c^t; δ^t = R^t − Q_c^t; Q_uc^{t+1} = Q_uc^t + α · δ_uc^t, where δ_uc^t = 1 − R^t − Q_uc^t; p^t(s = S) = e^{βQ_s^t} / Σ_{i∈s} e^{βQ_i^t} (Methods, 'Reinforcement learning model'; values initialized at 0.5, R = 1 for gains and 0 for neutral outcomes)
```

**Social term (LLM generated):**

```text
No separate equation: the winning 'two-alphas exp/obs' model applies the same update with a distinct learning rate α_observed on trials where the participant watched the other player's choice and outcome and α_experienced on the participant's own trials (Results, 'Computational modeling'; Methods)
```

**Social parameter(s):** alpha_observed [S] -- the learning rate governing how strongly cue values are updated from watching the other player's choices and outcomes. Its magnitude relative to alpha_experienced is the paper's operational index of social learning: the 'Social learning' group shows statistically indistinguishable alpha_experienced and alpha_observed, whereas the 'Social ignoring' group shows a substantially higher alpha_experienced (Group x Condition F(1,45) = 19.046; between-group d = 1.237 for alpha_observed). Numeric fitted means are not reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| one-alpha (uniform learning rate across all trial types) | Rescorla-Wagner | 2 | CBM hierarchical Bayesian model frequency = 0.07 (whole sample); 0.084 Social learning; 0.0130 Social ignoring |
| twoAlphas exp/obs (separate learning rates for experienced and observed trials) - WINNER | Rescorla-Wagner | 3 | model frequency = 0.93 (whole sample); 0.913 Social learning; 0.984 Social ignoring |
| twoAlphas cong/incong (separate learning rates for congruent and incongruent cue pairs) | Rescorla-Wagner | 3 | model frequency = 0 (whole sample); near-zero in both groups |
| fourAlphas (experienced/observed x congruent/incongruent) | Rescorla-Wagner | 5 | model frequency = 0 (whole sample); near-zero in both groups |

**Comparison metric:** Hierarchical Bayesian model comparison using the CBM package (Piray et al., 2019); models ranked by mean model frequency at the population level, computed for the whole sample and for each group separately. Individual-level BIC was used for model assignment in the earlier behavioral/thesis version but not in this published fMRI report. Protected exceedance probability is not reported.

**Fitting method:** group-level-fit yielding individual-level parameters -- hierarchical Bayesian inference (CBM package), described as maximum likelihood estimation of each participant's choices embedded within a hierarchical Bayesian inference procedure

**Fitted data:** choice behavior (trial-by-trial cue choices on experienced trials); the resulting trial-by-trial expected values were then used as parametric fMRI regressors and as predictors in a GLME of trial-by-trial memory success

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

**fMRI model type:** univariate GLM plus model-based fMRI (parametric regressors for trial-by-trial expected value derived from the Rescorla-Wagner model), with follow-up ROI analyses on clusters defined by an independent whole-brain contrast

**Analysis type:** both

**Contrasts:**

- Observed > Experienced trials at fractal/cue presentation (bilateral angular gyrus/TPJ, bilateral middle temporal gyrus, vmPFC
- whole-brain FWE p < 0.05, k > 20
- peak t = 8.25)
- Experienced > Observed trials at fractal/cue presentation (cerebellum, motor/premotor/somatosensory cortex, precuneus, right FEF/dorsal ACC, bilateral insula and anterior insula, bilateral caudate/ventral striatum, right DLPFC, left VLPFC
- peak t = 15.18)
- Subsequently remembered > non-remembered pictures at picture presentation (bilateral superior, lateral and middle occipital cortex
- p < 0.001, FWE cluster-corrected p < 0.05)
- Parametric modulation by expected value of the maximum-reward stimulus vs baseline, experienced trials (vmPFC, t = 4.69)
- Parametric modulation by expected value vs baseline, observed trials (bilateral lateral occipital cortex, left superior occipital gyrus, right fusiform gyrus, posterior cingulate cortex, vmPFC)
- Same parametric contrast split by group: significant only in the 'Social ignoring' group and only on observed trials (vmPFC and right extrastriate cortex)
- ROI parameter estimates from the four subsequent-memory occipital clusters: observed > experienced trials in all four
- different from baseline on observed trials only (d = 0.270-0.366)

**Key regions:** Observing another's choices engaged the social cognition network (bilateral angular gyrus/TPJ, middle temporal gyrus) plus vmPFC, whereas acting oneself engaged motor and premotor cortex, dorsal ACC/FEF, anterior insula and caudate/ventral striatum. Successful picture encoding was supported by bilateral extrastriate occipital cortex, and expected value parametrically modulated vmPFC on both trial types and additionally occipital cortex, right fusiform and posterior cingulate on observed trials, with the group-specific expected-value effect confined to the Social ignoring group during observation.

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, vmPFC, PCC/precuneus, ACC, insula, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| L angular gyrus (BA39) | -60 | -50 | 22 |
| R angular gyrus (BA39) | 54 | -46 | 16 |
| L middle temporal gyrus (BA21) | -52 | -24 | -8 |
| R middle temporal gyrus (BA21) | 52 | -4 | -20 |
| vmPFC (BA11) | -2 | 46 | -14 |
| R cerebellum hemisphere | 18 | -52 | -16 |
| L cerebellum hemisphere | -48 | -56 | -32 |
| L motor and somatosensory cortex (BA1/4) | -40 | -30 | 46 |
| L premotor area (BA6) | -54 | 6 | 34 |
| R precuneus (BA7) | 10 | -70 | 52 |
| R FEF (BA8) / dorsal ACC (BA32) | 2 | 28 | 34 |
| L insula (BA13) | -40 | -4 | 12 |
| L anterior insula (BA13) | -32 | 13 | 8 |
| R anterior insula (BA13) | 40 | 16 | 0 |
| L caudate / ventral striatum | -12 | 6 | 0 |
| R caudate / ventral striatum | 14 | 14 | -4 |
| R DLPFC (BA9) | 38 | 40 | 28 |
| L VLPFC (BA10) | -36 | 50 | 6 |
| R superior occipital gyrus (BA19) | 34 | -90 | 16 |
| L superior occipital gyrus (BA19) | -38 | -66 | 4 |
| L lateral occipital cortex (BA18) | -32 | -82 | 0 |
| L middle occipital cortex (BA18) | -28 | -94 | 10 |
| vmPFC (BA11) | 6 | 42 | -16 |
| L lateral occipital cortex (BA18) | -32 | -84 | 10 |
| L superior occipital gyrus (BA19) | -34 | -86 | 24 |
| R lateral occipital cortex (BA18) | 36 | -88 | 10 |
| R fusiform gyrus (BA37) | 30 | -56 | -10 |
| Posterior cingulate cortex (BA23) | 8 | -56 | 16 |
| vmPFC (BA10) | 4 | 46 | -10 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T; whole-brain GLM plus model-based parametric regressors) with behavioral choice data and a post-scan recognition memory test

**Population:** Healthy adults (general population; fluent Hebrew speakers, no self-reported neurological or psychiatric disorder) (Adults; mean age 27.8 +/- 5.3 years (exact minimum and maximum ages are not reported))

**Sample size:** N = 47 (53 recruited, 6 excluded for excessive head motion during scanning); 21 female; mean age 27.8 +/- 5.3 years. Median split of the incongruent/congruent performance ratio produced a 'Social learning' group (n = 24) and a 'Social ignoring' group (n = 23). Healthy fluent Hebrew speakers with no self-reported neurological or psychiatric disorder.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- None. The paper contains no limitations section and the Discussion does not state any limitation of the study
- the only forward-looking statements are framed as open questions in the field (for example, that it is 'unknown, however, whether and how one's propensity to learn from others' behavioral outcomes interacts with neural signatures related to declarative memory formation') rather than as constraints on the present findings.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params -- MEDIUM: parameter names, update equations, initialization (Q = 0.5) and reward coding are all stated explicitly, but the mean fitted values of alpha_experienced, alpha_observed and beta are never given numerically in the main text or the supplement (Fig. 2E is graphical only), so the field records the structure without values. all_models_tested (n_params) -- MEDIUM: parameter counts are inferred from the described model structures (number of learning rates plus one softmax beta); the paper never states them. how_model_fit -- MEDIUM: the paper describes 'maximum likelihood estimation of the choices in a hierarchical Bayesian inference' using the CBM package, which mixes two estimation descriptions; coded as a hierarchical Bayesian group-level fit yielding individual parameters, consistent with CBM. model_comparison_metric -- MEDIUM: mean model frequency is reported, but the paper does not say whether protected exceedance probability (the other standard CBM output) was computed. effect_size (ROI Cohen's d values) -- LOW: the reported d values for the experienced-trial ROI tests are internally inconsistent with their t statistics and are reproduced here as printed, not corrected. learning_mode target coding -- MEDIUM: the target of learning is coded as non-social (stimulus value in the world) because the paper models value updating of fractal cues, not inference about the partner; an alternative reading is that participants in the incongruent condition must also infer that the partner's contingencies differ from their own, which would introduce a social target. The paper never models such an inference, so the non-social coding follows the model. eligibility_flag duplicate direction -- HIGH: sample identity with the thesis fMRI chapter is confirmed by matching recruitment, exclusion, N, sex and age figures. coordinates_peak -- HIGH for Tables 1 and 2; the absence of coordinates for the group-wise Fig. 5D maps is confirmed against the full supplement.

---

Study ID `a7252eee21ec96c61_s1` · [Open this study on the review website](../index.html#paper/yifrah2025a)
