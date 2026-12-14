# Cooper et al. (2010)

**When giving is good: Ventromedial prefrontal cortex activation for others' intentions**

Cooper, J. C., Kreps, T. A., Wiebe, T., Pirkl, T., & Knutson, B. (2010). When giving is good: Ventromedial prefrontal cortex activation for others' intentions. Neuron, 67(3), 511-521. https://doi.org/10.1016/j.neuron.2010.06.030

2010 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2010.06.030](https://doi.org/10.1016/j.neuron.2010.06.030)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 11

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does the brain, in particular ventromedial prefrontal cortex, integrate representations of others' intentions (the same contributions framed as donations versus savings) with their monetary outcomes when observing and evaluating others' decisions in a public goods game.

**Study focus (LLM generated):** Observational learning about other people's generosity: how observers track each of six players' average contribution in a public goods game they merely watch, and how the framing of identical contributions (donations to a group vs individual savings) changes whether those contributions are read as intentions to help or harm, changing liking, friendliness ratings and VMPFC responses. Covers observational/impression-formation learning, trait inference, prosocial/generosity evaluation, and situational-norm consistency.

**Task description:** Participants observed, with no personal stake, six other people playing a repeated six-person public goods game in which each player decided how much of a \$10 endowment to contribute to a common investment that was doubled and split among the four players active that round. On each of 60 trials the participant saw the four faces for that round, inferred whether the group total would be 'High' (\$20 or more) or 'Low', and then saw each player's actual amount; instructions framed the same amounts either as donations to the group (Donation condition) or as individual savings (Savings condition), between subjects.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; six observed players' trial-by-trial dollar contributions (framed as donations or as savings) and the correct High/Low group outcome |
| Target (learns about) | other/group; each player's average contribution level, and (Donation framing only) that player's intention to help or harm, i.e. likability and friendliness |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | θ (initial estimated contribution level), α (learning rate), β (decay rate of the learning rate) |
| Y, fit to | choice behavior (trial-by-trial binary High/Low inferences); the resulting latent estimates and inferential errors were then used as parametric regressors for neural activity, but neural data were not themselves fitted |

## Computational level

**Players:** Single agent (participant as a non-playing observer), multi-target (six observed players, four shown per trial); no interaction with the observed players and no personal monetary stake

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Norms, conformity and collective influence; Trait and impression learning; Intention and goal inference; Moral learning; Norm learning

**Agent goal:**

- Prediction: Predicting on each trial whether the four players shown will together contribute (Donation) or save (Savings) \$20 or more ('High') or less ('Low').
- Inference: Inferring each player's intention to help or harm the group from their contributions, measured as changes in liking (fMRI study) and friendliness/dominance ratings, and inferring each player's average contribution level.
- Evaluation: Updating an estimated average contribution level for each of the six players from feedback via a Rescorla-Wagner rule with decaying learning rate (theta, alpha, beta), generating player-specific inferential errors used as fMRI regressors.

**Partner type:** artificial (Six 'players' shown as neutral face photographs and described as participants in an earlier experiment; their contributions were pre-designed by the experimenters (each player fixed within a three-dollar range on 90% of appearances) and randomized per participant. No interaction with the players.)

**Setting:** lab

**Stimuli:** Color photographs of neutral-expression European-American faces aged 18-25 from the Productive Aging Laboratory Face Database (cropped 120 x 140 px, gray background); dollar contribution/savings amounts displayed under each face; group total; 'High'/'Low' words shown in green (correct) or red (incorrect); 9-point Interpersonal Judgment Scale liking items

### Main results and effect sizes

- Inference accuracy rose across blocks (59.67% to 68.00% in Donation, 59.63% to 68.15% in Savings) with a significant linear trend, F(1, 36) = 10.28; no main effect of condition, F(1, 36) = 0.004; no condition x time interaction, F(3, 108) = 0.09 (no standardized effect sizes reported)
- Reaction time fell across blocks (linear F(1, 36) = 8.65; quadratic F(1, 36) = 5.47) and did not differ by condition, F(1, 36) = 2.17
- Explicit learning was accurate and equivalent across conditions: actual contribution predicted post-task estimated contribution, F(1, 228) = 458.79, with model intercept \$4.90 (95% CI \$4.68-\$5.09, not different from the ideal \$5.00) and slope \$0.88 (95% CI \$0.80-\$0.96, significantly below the ideal \$1.00); no effect of condition (F(1, 228) = 0.03) or interaction (F(1, 228) = 1.37)
- Participants' own hypothetical contributions were higher in the Donation (\$5.85, SEM 0.43) than the Savings condition (\$3.56, SEM 0.53), t(36) = 3.40
- Liking change tracked a player's estimated contribution in the Donation condition, F(1, 37.05) = 34.07, and this was qualified by a condition interaction, F(1, 36.60) = 10.82, i.e. the effect was reduced under the Savings framing; no main effect of condition on average liking, F(1, 37.93) = 2.53
- VMPFC distinguished High from Low inferences more in the Donation than the Savings condition (0, 42, -8; peak Z = 3.75; 58 voxels; whole-brain cluster-corrected), driven by increased activation for High and decreased activation for Low inferences in the Donation condition only; the cluster survived (smaller) when RL-derived inferential certainty and estimated contribution sum were added as regressors (0, 42, -6; Z = 3.48; 10 voxels)
- Rostromedial PFC was more active for High than Low inferences in both conditions (-10, 62, 18; Z = 4.03; 29 voxels, exploratory threshold), despite High corresponding to opposite monetary outcomes across conditions
- Dorsomedial PFC/anterior cingulate (-2, 18, 44; Z = 4.04; 124 voxels, whole-brain corrected), right DLPFC, anterior insula/putamen and cuneus were more active for Low than High inferences in both conditions
- Model-derived inferential errors at feedback correlated with activation more in the Donation than the Savings condition in right parahippocampal gyrus (32, -38, -16; Z = 4.25), left DLPFC (-40, 6, 30; Z = 3.92), cuneus (4, -68, 18; Z = 3.74) and right temporoparietal junction (48, -74, 20; Z = 3.72); the reverse contrast gave only left middle frontal gyrus (-30, 22, 18; Z = 4.28). Authors state none of these clusters met the whole-brain corrected threshold
- Across both conditions, inferential errors correlated positively with lateral parietal cortex (44, -24, 48; Z = 4.15) and negatively with posterior cingulate (34, -64, 12) and cuneus (18, -80, 24), again exploratory only
- No between-condition striatal difference was detected; within the Donation condition only, putamen (-24, 16, 2) correlated with inferential error (Supplemental Table 3)
- RL model fit (classification rate for participants' inferences): Donation 56.67-86.67% (M = 71.50%, SEM 1.74%); Savings 61.67-85.00% (M = 75.93%, SEM 1.69%); the difference was marginal, t(36) = 1.82

**Effect sizes:**

- No standardized effect sizes are reported anywhere in the paper or supplement: the authors report only F and t statistics, means with SEMs, and mixed-linear-model coefficients. The quantitative estimates available are: post-task estimation model intercept \$4.90 (95% CI \$4.68-\$5.09) and actual-contribution slope \$0.88 (95% CI \$0.80-\$0.96); peak Z scores for imaging clusters (VMPFC Z = 3.75, 58 voxels; dorsomedial PFC/ACC Z = 4.04, 124 voxels; rostromedial PFC Z = 4.03; parahippocampal Z = 4.25; rTPJ Z = 3.72); RL model classification rates M = 71.50% (Donation) and M = 75.93% (Savings); liking-scale internal consistency alpha = 0.79. No d, r, eta-squared, R-squared, BF or OR is given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (six observed players; four presented per trial as a set) -- the group total is produced by several players at once, so the feedback the participant is scored against is **joint** [social] |
| Source content | action/policy (each player's chosen dollar contribution), which simultaneously constitutes that player's and the group's monetary outcome -- mark as **joint** (social action carrying a non-social monetary outcome) [social] |
| Target type | other (each individual player) and group (the four-player total on that round) -- **joint** [social] |
| Target content | action/policy (each player's average contribution level, the quantity the model tracks), and derivatively state (mental state: the player's perceived intention to help or harm, indexed by post-task liking and friendliness ratings) [social] |

## Algorithmic level

**Winning model:** Modified Rescorla-Wagner delta rule with a time-decaying learning rate, fitted per participant (3 parameters: theta, alpha, beta). E_{p,0} = theta; E_{p, t+1} = E_{p, t} + (alpha / t^beta) * (C_{p, t} - E_{p, t}), where E_{p, t} is the estimated average contribution level for player p at that player's t-th appearance and C_{p, t} is the actual contribution. The probability of inferring High vs Low on a trial is a logistic function of the summed estimated contribution levels of the four players shown. NOTE: the supplement prints the update as 'E_{p, t+1} = E_{p, t} + (alpha / t^beta)'; the prediction-error term (C_{p, t} - E_{p, t}) is stated only in the accompanying prose ('updated ... by a fraction of the difference between the actual and estimated contributions') and may have been lost in text extraction. No fitted parameter values (theta, alpha, beta) are reported anywhere in the paper or supplement.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta rule with a time-decaying learning rate (alpha / t^beta), plus a logistic (softmax-equivalent) choice rule on the summed estimates

**Class:** prediction error learning -- error-driven updating of an estimate of each observed agent's average behavior, feeding a binary categorization decision

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- theta = initial estimated contribution level, set identically for all players; alpha = learning rate; beta = decay rate governing how fast the effective learning rate alpha/t^beta falls with a player's appearance number t. All three were fitted per participant. No fitted mean values are reported for any parameter. Model-derived latent quantities used as fMRI regressors: estimated average contribution level per player per trial; inferential certainty (absolute difference between a player's estimated contribution and the grand mean estimate, at the face phase, and the absolute difference between the summed estimate and 19.5, at the inference phase); player-specific inferential error at feedback (actual minus estimated contribution).

**Update rule (LLM generated):**

$$
E_{p,0} = \theta ; E_{p,t+1} = E_{p,t} + (\alpha  / t^\beta )
$$

**Social term (LLM generated):**

```text
No separate social term: E_{p, t} is a per-player (p) estimate of that person's average contribution, updated from the observed contribution C_{p, t} (supplement p. 9)
```

**Social parameter(s):** None specific to sociality. The model has no parameter that distinguishes social from non-social learning: theta, alpha and beta are generic delta-rule parameters. What is social is the content they operate on -- alpha [S in content only] governs how fast the observer updates the estimate of an individual person's contribution level, and one estimate is carried per observed player (six agent-specific estimates), which is the only agent-referential structure in the model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Modified Rescorla-Wagner with decaying learning rate (final/winning model) | Rescorla-Wagner delta rule with alpha/t^beta decay + logistic choice | 3 | classification rate of participants' High/Low inferences (M = 71.50% Donation, M = 75.93% Savings); no BIC/AIC/BMS reported |
| Constant-learning-rate Rescorla-Wagner (implied only) | Rescorla-Wagner delta rule + logistic choice | 2 | not reported -- the supplement says only that 'initial fitting suggested that participants learned faster at the beginning of the experiment than at the end', which motivated adding the decay parameter; no formal comparison of the two models is presented |

**Comparison metric:** None. No BIC, AIC, LOOIC, exceedance probability, cross-validation or likelihood-ratio test is reported; model quality is reported only as the classification rate of participants' inferences (range 56.67-86.67% Donation; 61.67-85.00% Savings).

**Fitting method:** group-level-fit yielding participant-level parameters: mixed-level (hierarchical) estimation with the nlmefit function in MATLAB 7.7, treating individual inferences as the lower-level unit within participants, estimated by maximum likelihood with diagonal covariance; parameter values yielding impossible estimates (> \$10 or < \$0) were disallowed and missing inferences removed before fitting

**Fitted data:** choice behavior (trial-by-trial binary High/Low inferences); the resulting latent estimates and inferential errors were then used as parametric regressors for neural activity, but neural data were not themselves fitted

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from the reinforcement learning model: estimated contribution level, inferential certainty, inferential error) alongside a univariate GLM 'standard model' with categorical regressors for High/Low inferences crossed with correct/incorrect

**Analysis type:** whole-brain (voxelwise p < 0.001 with Gaussian-random-field cluster-size correction, thresholds 41-65 voxels; clusters >= 10 voxels also reported as exploratory). An 8-mm spherical ROI centered on the VMPFC functional peak was used only to extract the timecourse shown in Figure 3B, not for inference.

**Contrasts:**

- High > Low inference, Donation > Savings (interaction): VMPFC 0, 42, -8 (Z = 3.75, 58 voxels, whole-brain cluster-corrected)
- also right middle temporal gyrus, medial precuneus, rostromedial PFC, thalamus
- High > Low inference, Savings > Donation: medial parietal cortex only (-8, -28, 66)
- High > Low inference, both conditions: right rostromedial PFC (-10, 62, 18
- exploratory threshold)
- Low > High inference, both conditions: dorsomedial PFC/ACC (-2, 18, 44
- Z = 4.04, 124 voxels, corrected), right DLPFC, anterior insula/putamen, cuneus
- Inferential error at feedback, Donation > Savings: right parahippocampal gyrus, left DLPFC, right TPJ, cuneus (all exploratory threshold only)
- Inferential error at feedback, Savings > Donation: left middle frontal gyrus
- Inferential error, both conditions: positive in lateral parietal cortex
- negative in posterior cingulate and cuneus
- Control: the VMPFC interaction survived, in reduced extent, after adding RL-derived inferential certainty and estimated contribution sum as regressors

**Key regions:** VMPFC tracked inferred generosity only when contributions were framed as donations; rostromedial PFC responded to norm-consistent (High) inferences and dorsomedial PFC/ACC, DLPFC and anterior insula to norm-inconsistent (Low) inferences regardless of monetary framing; right TPJ, parahippocampal gyrus and left DLPFC tracked inferential errors more strongly under the donation framing (exploratory threshold).

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, vmPFC, dmPFC, ACC, dlPFC, STS, TPJ, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Middle temporal gyrus | 62 | -24 | -14 |
| Medial precuneus | 14 | -54 | 60 |
| Ventromedial PFC | 0 | 42 | -8 |
| Rostromedial PFC | 4 | 62 | 0 |
| Thalamus | 8 | -6 | 8 |
| Medial parietal cortex | -8 | -28 | 66 |
| Rostromedial PFC | -10 | 62 | 18 |
| Dorsolateral PFC | 24 | 22 | 46 |
| Dorsomedial PFC | -2 | 18 | 44 |
| Anterior cingulate (subpeak of the dorsomedial PFC cluster) | 8 | 26 | 36 |
| Anterior insula/putamen | -24 | 22 | -8 |
| Cuneus | 21 | -78 | 14 |
| Cuneus | 16 | -68 | 16 |
| Dorsolateral PFC | 40 | 24 | 34 |
| Parahippocampal gyrus | 32 | -38 | -16 |
| Dorsolateral PFC | -40 | 6 | 30 |
| Cuneus | 4 | -68 | 18 |
| Temporoparietal junction | 48 | -74 | 20 |
| Dorsolateral PFC | -20 | 16 | 54 |
| Middle frontal gyrus | -30 | 22 | 18 |
| Lateral parietal cortex | 44 | -24 | 48 |
| Posterior cingulate | 34 | -64 | 12 |
| Cuneus | 18 | -80 | 24 |
| Posterior inferior frontal gyrus | 52 | -10 | 22 |
| Medial precuneus | 14 | -54 | 62 |
| Inferior temporal cortex | -40 | -2 | -28 |
| Posterior superior temporal gyrus | -50 | -48 | 10 |
| Middle frontal gyrus | -42 | 30 | 10 |
| Ventromedial PFC | 0 | 42 | -6 |
| Ventromedial PFC | -2 | 46 | -4 |
| Superior temporal sulcus | 60 | -18 | -10 |
| Angular gyrus | -52 | -62 | 36 |
| Rostromedial PFC | -12 | 60 | 18 |
| Rostromedial PFC | 14 | 58 | 12 |
| Ventromedial PFC | 12 | 52 | -2 |
| Medial parietal cortex | 16 | -56 | 62 |
| Lingual gyrus | 24 | -70 | 8 |
| Dorsomedial PFC | -6 | 16 | 44 |
| Precentral gyrus | 22 | -24 | 74 |
| Precentral gyrus | 62 | -6 | 22 |
| Thalamus | -30 | -28 | 6 |
| Superior frontal gyrus | 16 | 26 | 62 |
| Superior frontal gyrus | 24 | 6 | 68 |
| Medial frontal gyrus | 10 | -10 | 74 |
| Dorsolateral PFC | 24 | 24 | 44 |
| Inferior frontal gyrus | 46 | 28 | -10 |
| Putamen | 36 | -16 | -6 |
| Dorsomedial PFC | 0 | 12 | 46 |
| Putamen | -24 | 16 | 2 |
| Parahippocampal gyrus | 34 | -36 | -16 |
| Inferior frontal gyrus | -30 | 22 | 20 |
| Rostromedial PFC | 0 | 58 | 28 |
| Lingual gyrus | 2 | -70 | 12 |
| Posterior cingulate | 34 | -64 | 12 |
| Dorsomedial PFC | -10 | 12 | 58 |
| Lateral occipital cortex (Table 1, Z = 4.50, k = 32) | 30 | -58 | -15 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adults from the Stanford community, recruited online; right-handed fluent English speakers with no metal implants, no neurological or cardiovascular history, and no current psychiatric diagnosis or psychotropic prescription (18-46 years (mean 21.34, SEM 1.01); young adults)

**Sample size:** N = 38 analyzed (20 Donation: 10 women, 10 men; 18 Savings: 8 women, 10 men); ages 18-46, M = 21.34, SEM = 1.01; right-handed fluent English speakers from the Stanford community. Two further Savings-condition participants were scanned but not analyzed due to self-reported drowsiness.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- One caution about these conclusions is that the VMPFC is involved in social cognitive processing beyond simple evaluation of outcome preferences
- Although the Donation and Savings conditions were designed to be matched on social cognitive demands as closely as possible, differences in features of the social context beyond perceived intentions may also have contributed to differences in VMPFC activation
- We did not detect between-condition differences in the striatum ... Another possibility is that the study lacked sufficient power to detect a between-condition difference ... providing speculative evidence for this possibility
- An important qualifier on all of the inferential error conclusions is that these clusters were activated only at the exploratory cluster threshold
- future research will be needed to determine how robustly these models account for brain activation and behavior during learning about others

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- winning_model (MEDIUM): the update equation in the supplement .txt is missing its prediction-error term; the delta form was reconstructed from the supplement's prose. Cannot rule out a conversion artifact.
- model_family (MEDIUM): the supplement calls the learning-rate decay 'exponential' but writes alpha/t^beta, a power law; family recorded from the formula.
- model_params (HIGH for parameter identity, but fitted values are genuinely absent from paper and supplement).
- all_models_tested (MEDIUM): the constant-learning-rate variant is inferred from the sentence 'initial fitting suggested that participants learned faster at the beginning of the experiment than at the end'; it is never named or compared formally.
- wc_rule2 = Partial (MEDIUM): scored Partial rather than No only because that sentence indicates an alternative model was fitted at some point; no comparison statistics exist.
- wc_rule8 = Partial (MEDIUM): the classification rates (percentage of a participant's inferences predicted correctly) function as a predictive check on choices, but no posterior predictive simulation is reported.
- coordinates_peak (MEDIUM for the main-text Tables 2 and 3 rows): those tables were rendered mirror-reversed in the .txt conversion and had to be decoded character by character. The decoding was validated against the three coordinates quoted in the running text (VMPFC 0/42/-8, Z = 3.75, 58 voxels; dorsomedial PFC/ACC -2/18/44, Z = 4.04, 124 voxels), which matched exactly. Supplemental Table 2 and 3 coordinates were read from clean text and are HIGH confidence.
- coordinates_peak, temporoparietal junction row specifically (LOW): decoded as 48, -74, 20, which is more posterior than typical rTPJ reports. The decoding is internally consistent with the neighboring rows, but this single row could not be cross-checked against the running text and was not repeated in the supplement.
- model_mb_mf = MF (MEDIUM): the model is a model-free error-driven estimator of an observed quantity rather than a reward-value learner, so the MB/MF distinction fits it only loosely.
- effect_size (HIGH): the absence of standardized effect sizes was verified across main text and supplement.
- eligibility_flag (MEDIUM): whether pre-scripted contribution sequences count as an 'automated social agent' is a judgment call; participants believed the players were real people.

---

Study ID `311f8a9733519d9cf_s1` · [Open this study on the review website](../index.html#paper/cooper2010a)
