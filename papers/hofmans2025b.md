# Hofmans et al. (2025)

**Developmental differences in social information use under uncertainty: A neurocomputational approach**

Hofmans, L., & van den Bos, W. (2025). Developmental differences in social information use under uncertainty: A neurocomputational approach. Developmental Cognitive Neuroscience, 75, 101604. https://doi.org/10.1016/j.dcn.2025.101604

2025 · peer-reviewed journal · [DOI: 10.1016/j.dcn.2025.101604](https://doi.org/10.1016/j.dcn.2025.101604)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how the cognitive and neural processes of social information use under uncertainty, in particular sensitivity to one's own certainty and to a peer's reported confidence, differ between adolescents and adults.

**Study focus (LLM generated):** Developmental (adolescent vs adult) differences in social information use: how a peer's reported confidence and one's own certainty are precision-weighted when revising a perceptual/numerosity estimate, and how those precision signals are represented in the brain across age groups

**Task description:** Participants played a mushroom-estimation game in which they first viewed 5 fields containing either 1 mushroom each (uncertain condition) or 9 mushrooms each (certain condition) and submitted an initial estimate of the percentage of blue mushrooms in the forest on a 0-100 slider. They were then shown an anonymous peer's confidence rating (low, medium or high) followed by the peer's estimate, and could revise their own estimate; no feedback on accuracy was given, and a bonus was paid on one randomly selected estimate.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; an anonymous peer's estimate together with the peer's reported confidence level, integrated with one's own sampled perceptual evidence |
| Target (learns about) | world; the true percentage of blue mushrooms in the forest on that trial |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | alpha_uncertain, alpha_certain (weights on own evidence per certainty condition), theta_IC, theta_slope (peer-evidence weight intercept and slope on peer confidence), β (stay bias) |
| Y, fit to | choice behavior (each participant's second estimate E2 on the 0-100 slider, modeled as a beta density over social information use mixed with a point mass at zero adjustment) |

## Computational level

**Players:** Single agent (participant), dyadic (one anonymous peer per trial; peer estimates and confidence ratings taken from real previous participants who had played a non-social version of the game). Two age groups compared: adolescents (12-18) and adults (22-45).

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Social cue integration; Source credibility and expertise; Confidence and information weighting; Individual versus social learning trade-off

**Agent goal:**

- Inference: Inferring the true percentage of blue mushrooms in the forest by combining one's own sampled evidence with the peer's estimate, modeled as a Beta posterior over the second estimate.
- Evaluation: Evaluating the precision (reliability) of the peer's estimate from their reported confidence and of one's own estimate from the amount of evidence seen (alpha and theta parameters), which sets the weight given to each source.

**Partner type:** human (Peer estimates and confidence ratings were drawn from real previous participants who had played a non-social version of the game; the peer was described as a previous participant from a village on the other side of the forest, with no further information and no interaction.)

**Setting:** lab

**Stimuli:** Cartoon fields of blue and red mushrooms (5 or 45 total), a 0-100 percentage slider, a peer's numeric estimate and a categorical peer confidence label (low / medium / high)

### Main results and effect sizes

- Participants relied more on their own than on the peer's estimate (egocentric discounting): mean social information use s = 0.37 across all trials, significantly below 0.5
- Social information use was higher when participants were uncertain (b = -0.12, standardized beta = -0.22) and higher with increasing peer confidence (b = 0.16, standardized beta = 0.49), with an own certainty x peer confidence interaction (b = -0.02, standardized beta = -0.03)
- Mixed model fit: adjusted ICC = 0.505; marginal R2 = 0.286; conditional R2 = 0.647
- No main effect of age group on overall social information use (M adults = 0.39, M adolescents = 0.36; b = -0.03, standardized beta = -0.06)
- Age group did modulate the effect of own certainty (b = 0.09, standardized beta = 0.08): adolescents were less sensitive to their own certainty, driven by lower social information use than adults in the uncertain condition. Age did not modulate the model-free effect of peer confidence (b = -0.02, standardized beta = -0.03) and there was no three-way interaction (b = 0.02, standardized beta = 0.02)
- On a second, non-scanned task performed ~30 min later without certainty/confidence cues (Berlin Estimate Adjustment Task), adolescents did use more social information than adults (M adults = 0.31, M adolescents = 0.38; b = 0.07, standardized beta = 0.17), with a positive cross-task correlation in social information use (r = 0.23)
- Model comparison: M3d (Bayesian precision weighting + stay bias exponentially decreasing with peer confidence) won in both age groups; next-best model M3c was worse by delta BIC = 21 (adolescents) and 55 (adults)
- Fitted medians (whole sample): alpha_uncertain = 29.4, alpha_certain = 5.3, theta_IC = 54.8, theta_slope = 79.0, so participants behaved as if the peer had seen 54.8 / 133.9 / 212.9 mushrooms for low / medium / high peer confidence
- Model-based certainty was lower in the uncertain (median 146.8) than the certain condition (median 239.3; V = 1178), i.e. participants behaved as if only ~2x more certain although the real evidence ratio was 9
- Age group parameter differences (Mann-Whitney U, Benjamini-Hochberg corrected): lower alpha_certain in adolescents (median 4.9) than adults (5.9), W = 1629 (survives correction); lower theta_slope in adolescents (median 62.0) than adults (89.2), W = 1604.5 (survives correction); no difference in alpha_uncertain (28.4 vs 29.5, W = 2095) or in the stay bias beta (0.22 vs 0.15, W = 2527.5). The model-based certain-minus-uncertain difference was smaller in adolescents (W = 1482)
- Parameter recovery for M3d: all Pearson correlations between simulated and fitted parameters r >= 0.60
- fMRI, whole sample: model-based own certainty at the first estimate correlated positively with right inferior/middle frontal gyrus, bilateral dlPFC, bilateral anterior insula and left caudate (max z = 6.43), and negatively with mPFC, SMA/mid-cingulate, Rolandic operculum/posterior insula and bilateral TPJ (max z = 5.94)
- fMRI, whole sample: model-based peer confidence correlated positively with left caudate nucleus (z = 4.98) and left precentral gyrus (z = 4.06), and negatively with right middle frontal gyrus (z = 4.27)
- Age differences to own certainty at the first estimate: adolescents showed a stronger negative correlation than adults in anterior cingulate cortex, mPFC, right Rolandic operculum and SMA; this difference was absent when own certainty was modeled at the time of the social information
- Age differences to peer confidence at the time of social information: stronger responses in adults than adolescents in anterior mPFC, vmPFC and mid-cingulate cortex; separate group analyses showed a significant positive peer-confidence correlation in mPFC for adults only
- Brain-behavior correlations with model-derived theta_slope differed by age group (vmPFC Fisher's z = 2.72; anterior mPFC Fisher's z = 1.92; mid-cingulate Fisher's z = 2.18), with adults showing positive correlations (vmPFC r = 0.29; anterior mPFC r = 0.22; mid-cingulate r = 0.25) and adolescents non-significant negative ones (r = -0.24, -0.16, -0.19)
- Control analyses: no age difference in task performance (deviance of E1 from truth; b = 0.04) and no age difference in the alignment of confidence with performance (R2 adolescents = 0.119, R2 adults = 0.118). Adolescents reported higher confidence than adults in the uncertain condition specifically (group x own certainty on confidence rating b = -0.473)

**Effect sizes:**

- Standardized betas from linear mixed models: own certainty on social information use beta = -0.22; peer confidence beta = 0.49; own certainty x peer confidence beta = -0.03; age group beta = -0.06; age x own certainty beta = 0.08; age x peer confidence beta = -0.03; three-way beta = 0.02; BEAST age effect beta = 0.17. Variance explained: marginal R2 = 0.286, conditional R2 = 0.647; ICC = 0.505 (0.499 in the age-group model, marginal R2 = 0.297, conditional R2 = 0.648). Cross-task correlation r = 0.23. Parameter recovery r >= 0.60 (all). Brain-behavior correlations: vmPFC r = 0.29 (adults) vs r = -0.24 (adolescents), Fisher's z = 2.72; anterior mPFC r = 0.22 vs r = -0.16, Fisher's z = 1.92; mid-cingulate r = 0.25 vs r = -0.19, Fisher's z = 2.18. Confidence-performance alignment R2 = 0.119 (adolescents) and 0.118 (adults). Model comparison in delta BIC (relative to M3d): adolescents M3c = 21, M3a = 167, M2b = 394, M0 = 3968; adults M3c = 55, M2b = 143, M3a = 246, M0 = 4693. Group parameter comparisons are reported as Mann-Whitney W statistics only (W = 1629 for alpha_certain, 1604.5 for theta_slope, 2095 for alpha_uncertain, 2527.5 for beta, 1482 for model-based certainty difference), with no standardized effect size; the age x own certainty behavioral contrasts are reported as t statistics only (adolescents t(130) = 3.82; adults t(130) = 8.65; group difference in the uncertain condition t(130) = 2.50).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (an anonymous peer, a previous participant) **joint** with self/world (own sampled evidence: 5 or 45 mushrooms seen across 5 fields) [joint; social AND non-social] |
| Source content | action/policy plus state (the peer's submitted estimate and their reported metacognitive confidence, low/medium/high) **joint** with stimulus (the number and color ratio of mushrooms the participant themselves observed) [joint; social AND non-social] |
| Target type | world (the true percentage of blue mushrooms in the forest on that day) [non-social] |
| Target content | state (world state; the underlying proportion of blue vs red mushrooms) [non-social] |

## Algorithmic level

**Winning model:** M3d: Bayesian beta-binomial belief updating with dual alpha weighting of own evidence (alpha_uncertain, alpha_certain), linear peer-confidence modulation of the peer's evidence weight (theta_IC, theta_slope) and a stay bias beta that decreases exponentially with peer confidence (5 free parameters)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (beta-binomial conjugate prior/posterior over the proportion, with a mixture component for the stay bias)

**Class:** precision-weighted evidence integration plus a heuristic response bias

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha_uncertain: multiplier converting the actual number of mushrooms seen into a subjective count in the uncertain condition (bounds 0.1-100; median 29.4 overall; adolescents 28.4, adults 29.5). alpha_certain: same multiplier in the certain condition (bounds 0.1-100; median 5.3 overall; adolescents 4.9, adults 5.9). theta_IC [S]: intercept giving the subjective number of mushrooms attributed to the peer when peer confidence is lowest (bounds 0.1-500; median 54.8 overall; adolescents 54.2, adults 55.3). theta_slope [S]: increase in the peer's subjective mushroom count per step of peer confidence (bounds 0.1-500; median 79.0 overall; adolescents 62.0, adults 89.2). beta [S]: stay bias, the probability of keeping the first estimate without processing the peer's estimate, decaying exponentially with peer confidence (bounds 0.01-0.99; median adolescents 0.22, adults 0.15; whole-sample median not reported).

**Update rule (LLM generated):**

```text
E1blue = 1 + (E1/100) × N; E1red = 1 + (1 − E1/100) × N (Eqs. 1-2); Pblue = (P/100) × Npeer; Pred = (1 − P/100) × Npeer, Npeer = 25 (Eq. 3); E2blue = E1blue + Pblue; E2red = E1red + Pred (Eq. 4); f(x; E2blue, E2red) = x^{E2blue−1}(1−x)^{E2red−1} / B(E2blue, E2red) (Eq. 5); Nperceived = N × α_uncertain if uncertain condition, N × α_certain if certain condition (Eq. 7); mixture: (1 − β^{confidence_peer}) × Beta(E2blue, E2red) + β^{confidence_peer} × δ(0) (Section 2.7-2.9, pp. 6-7)
```

**Social term (LLM generated):**

```text
Npeer = θ_IC + θ_slope × (confidence_peer − 1) (Eq. 9), the subjective number of mushrooms attributed to the peer, which sets the weight of the peer's estimate P in Pblue = (P/100) × Npeer and E2blue = E1blue + Pblue; stay bias = β^{confidence_peer} for M3d (Eq. 11) (Section 2.8-2.9, pp. 6-7)
```

**Social parameter(s):** theta_IC and theta_slope [S]: the subjective precision (in units of 'mushrooms the peer must have seen') assigned to the peer's estimate at the lowest confidence level and its increase per step of reported peer confidence; theta_slope was significantly lower in adolescents than adults, meaning adolescents up-weighted a confident peer less. beta [S]: a peer-confidence-dependent stay bias capturing trials on which the peer's estimate was ignored entirely.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M0 (base model) | Bayesian beta-binomial belief updating | 0 | delta BIC = 3968 (adolescents) / 4693 (adults) |
| M1a (M0 + single alpha modulating weight of E1) | Bayesian beta-binomial belief updating | 1 | delta BIC = 3174 / 3644 |
| M1b (M0 + dual alpha, separately for the uncertain and certain condition) | Bayesian beta-binomial belief updating | 2 | delta BIC = 1906 / 2940 |
| M2a (M1b + single theta modulating weight of the peer estimate) | Bayesian beta-binomial belief updating | 3 | delta BIC = 1570 / 2152 |
| M2b (M1b + theta linearly dependent on peer confidence: theta_IC, theta_slope) | Bayesian beta-binomial belief updating | 4 | delta BIC = 394 / 143 |
| M2c (M1b + separate theta per peer confidence level: theta_low, theta_medium, theta_high) | Bayesian beta-binomial belief updating | 5 | delta BIC = 725 / 364 |
| M3a (M2b + overall stay bias beta) | Bayesian belief updating + heuristic stay bias | 5 | delta BIC = 167 / 246 |
| M3b (M2b + separate stay bias per own certainty condition) | Bayesian belief updating + heuristic stay bias | 6 | delta BIC = 482 / 632 |
| M3c (M2b + stay bias linearly dependent on peer confidence) | Bayesian belief updating + heuristic stay bias | 5 | delta BIC = 21 / 55 |
| M3d (M2b + stay bias exponentially dependent on peer confidence) - WINNING | Bayesian belief updating + heuristic stay bias | 5 | delta BIC = 0 / 0 (best fitting in both age groups) |

**Comparison metric:** BIC (summed across participants per model, reported as delta BIC relative to the best-fitting model), separately for adolescents and adults; complemented by a model-recovery confusion matrix

**Fitting method:** individual-level-fit (per-participant grid search followed by maximum likelihood estimation with the L-BFGS-B algorithm in R's optim; parameter bounds set from pilot data)

**Fitted data:** choice behavior (each participant's second estimate E2 on the 0-100 slider, modeled as a beta density over social information use mixed with a point mass at zero adjustment)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors)

**Analysis type:** both

**Contrasts:**

- Parametric effect of model-based own certainty (N x alpha_owncertainty) at the first 500 ms of the first estimate, positive and negative correlations (whole sample)
- Parametric effect of model-based peer confidence (theta_IC + theta_slope x (confidence_peer - 1)) over the 4000 ms of social information presentation, positive and negative correlations (whole sample)
- Adults > adolescents and adolescents > adults two-sample t-tests on each of the above
- Supplementary model-free GLM: certain - uncertain at E1, and the parametric effect of the peer confidence level (low/medium/high) at social information
- Control analysis modeling own certainty at the time of social information rather than at E1 (no age differences)
- Brain-behavior correlation of model-free peer-confidence BOLD estimates from 3 mm spherical ROIs at the three age-difference peaks with each participant's theta_slope

**Key regions:** Own certainty at the first estimate correlated positively with right inferior/middle frontal gyrus, left middle/inferior frontal gyrus, bilateral anterior insula and left caudate, and negatively with mPFC, SMA/mid-cingulate, Rolandic operculum, posterior insula and bilateral TPJ (supramarginal and superior temporal gyrus). Peer confidence tracked positively in left caudate and left precentral gyrus and negatively in right middle frontal gyrus. Adolescents showed stronger negative own-certainty responses than adults in anterior cingulate cortex, mPFC, right Rolandic operculum and SMA at the first estimate but not at integration; adults showed stronger peer-confidence responses than adolescents in anterior mPFC, vmPFC and mid-cingulate cortex, and only in adults did vmPFC/anterior mPFC signal track individual theta_slope.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dlPFC, insula, striatum, TPJ, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| inferior/middle frontal gyrus (R) | 60 | 16 | 34 |
| middle frontal gyrus (L) | -49 | 42 | 20 |
| supplementary motor area / medial frontal gyrus (R) | 8 | 12 | 52 |
| inferior frontal gyrus (L) | -59 | 16 | 24 |
| anterior insula (R) | 30 | 24 | 10 |
| anterior insula (L) | -31 | 30 | -3 |
| caudate nucleus (L) | -17 | -1 | 20 |
| supplementary motor area (L) | -11 | 12 | 66 |
| mPFC (L) | -1 | 50 | -7 |
| supplementary motor area / mid-cingulate cortex (L) | -1 | -9 | 62 |
| precentral gyrus (L) | -29 | -23 | 78 |
| postcentral gyrus (L) | -63 | -21 | 48 |
| Rolandic operculum (L) | -53 | -3 | 4 |
| precentral gyrus (R) | 42 | -13 | 54 |
| superior frontal gyrus (L) | -23 | 44 | 42 |
| supramarginal gyrus (TPJ) (R) | 54 | -45 | 30 |
| Rolandic operculum (R) | 48 | 2 | 12 |
| supramarginal gyrus (TPJ) (L) | -71 | -31 | 34 |
| superior frontal gyrus (R) | 12 | 50 | 48 |
| precentral gyrus (L) | -63 | 4 | 34 |
| supramarginal gyrus (TPJ) (R) | 56 | -37 | 30 |
| posterior insula (L) | -39 | 2 | -13 |
| superior temporal gyrus (TPJ) (R) | 44 | -35 | 22 |
| Rolandic operculum (R) | 38 | -19 | 18 |
| caudate nucleus (L) | -7 | 10 | -1 |
| precentral gyrus (L) | -29 | -5 | 58 |
| middle frontal gyrus (R) | 34 | 60 | 24 |
| anterior cingulate cortex (R) | 14 | 44 | 6 |
| Rolandic operculum (R) | 60 | 4 | -1 |
| mPFC (R) | 10 | 50 | 26 |
| mid-cingulate cortex (R) | 2 | -29 | 54 |
| precentral gyrus (R) | 24 | -27 | 70 |
| supplementary motor area (R) | 4 | -13 | 64 |
| inferior frontal gyrus (L) | -27 | 34 | -13 |
| anterior cingulate cortex (R) | 2 | 34 | 14 |
| precentral gyrus (L) | -49 | 4 | 42 |
| mid-cingulate cortex (R) | 2 | -25 | 50 |
| anterior mPFC (R) | 6 | 60 | 10 |
| ventromedial PFC (R) | 14 | 44 | -7 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adolescents and healthy adults (developmental comparison) (12-18 (adolescents, mean 16.4) and 22-45 (adults, mean 24.8))

**Sample size:** N=132 in the behavioral analysis and N=105 in the fMRI analysis. Adults: 104 recruited, 74 completed the fMRI session, 68 in the behavioral analysis (27 men, 40 women, 1 non-binary; mean age 24.8, SD 3.7, range 22-45) and 58 in the fMRI analysis (22 men, 35 women, 1 non-binary; mean age 24.3, SD 3.5). Adolescents: 105 recruited, 70 completed the fMRI session, 64 in the behavioral analysis (23 men, 39 women, 2 non-binary; mean age 16.4, SD 1.5, range 12-18) and 47 in the fMRI analysis (18 men, 27 women, 2 non-binary; mean age 16.4, SD 1.5).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- One limitation is the order of the presentation of personal and peer information: it is hard to distinguish the distinct neurocognitive contributions of one's own certainty, peer confidence, and the integration of the two at the second time point, as participants may begin integrating the information as soon as they see the peer's input
- Another limitation of our study is how information was presented across conditions: in the uncertain condition, participants were given a small amount of clear and easily memorable information, while in the certain condition, they received a larger volume of more reliable information, presented rapidly, which introduces a potential confound between inferential certainty and perceptual certainty and could have influenced the neural signals of certainty or uncertainty, potentially explaining why some of our findings contrast with the directions reported in other neuroimaging studies
- our model may be too simplistic to capture the entire decision-making process
- while we did not directly assess how participants interpreted the peer confidence ratings, we cannot be sure whether participants interpreted higher peer confidence as better informational resources, general expertise, or even trait characteristics, which makes it difficult to determine whether social information use in our task was driven primarily by informational influence or by normative influence
- future studies could employ a neuroimaging design in which the timings are optimized to model neural activity in response to each successive piece of personal or social information
- this could be combined with a larger and more varied range of ages within the adolescent sample to assess any continuous effects of age, and ideally a longitudinal design would be employed to preclude any cohort effects
- a related question is how individuals gradually learn about the confidence or trustworthiness of a peer, rather than being provided with an explicit rating as in the current study.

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

- eligibility_flag - MEDIUM. Two judgment calls: (a) whether within-trial Bayesian cue integration without feedback counts as 'learning over time', and (b) how to treat the adult sample's overlap with Hofmans & van den Bos (2025, Cerebral Cortex). Both are stated explicitly rather than resolved; a human should decide.
- wc_rule3 - MEDIUM. Scored Partial. Simulation is described (model recovery, parameter recovery, and posterior predictive simulations in Fig. 3E-F), and parameter bounds were chosen from pilot data to avoid edge effects, but there is no description of simulating the models a priori to check they produce qualitatively sensible behavior before fitting real data.
- wc_rule10 - MEDIUM. Scored No because no data or code availability statement appears anywhere in the extracted full text; the article is open access (CC BY) and a statement may exist on the journal page that the PDF-to-text conversion did not capture.
- model_params (beta) - MEDIUM. Only group medians are reported for the stay bias (adolescents 0.22, adults 0.15); no whole-sample median is given.
- model_class - MEDIUM. Inferred from the model's function (precision-weighted integration of two evidence sources plus a heuristic response bias); the paper does not use this label.
- learning_mode_description source content - MEDIUM. The peer's estimate is coded as action/policy plus state because it is simultaneously an overt response and a communicated metacognitive state; the paper does not decompose it this way.
- players / partner_type - HIGH for the fact (peer responses came from real previous participants who played a non-social version), MEDIUM for the label, since participants were told the peer was a previous participant but the specific estimate shown was algorithmically selected to fall 15-18 points from their own.
- model_mb_mf - HIGH. Bayesian; not an RL model, so MB/MF does not apply.
- effect_size - HIGH for the standardized betas and correlations transcribed; note that the age-group parameter comparisons are reported only as Mann-Whitney W statistics with no standardized effect size.

---

Study ID `c48457df2b13b917d_s1` · [Open this study on the review website](../index.html#paper/hofmans2025b)
