# Zhou et al. (2022)

**Learning from Ingroup Experiences Changes Intergroup Impressions**

Zhou, Y., Lindström, B., Soutschek, A., Kang, P., Tobler, P. N., & Hein, G. (2022). Learning from ingroup experiences changes intergroup impressions. The Journal of Neuroscience, 42(36), 6931-6945. https://doi.org/10.1523/JNEUROSCI.0027-22.2022

2022 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.0027-22.2022](https://doi.org/10.1523/JNEUROSCI.0027-22.2022)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How are intergroup impressions dynamically shaped when people learn from intermixed experiences with ingroup and outgroup individuals, and whether learning-related impression change is driven mainly by ingroup or by outgroup prediction errors (testing ingroup-focused versus outgroup-focused theories)?

**Study focus (LLM generated):** Intergroup impression formation through associative learning; testing ingroup-focused versus outgroup-focused theories of intergroup impression change by estimating the weight given to ingroup versus outgroup prediction errors when participants have objectively identical, intermixed experiences with ingroup and outgroup members.

**Task description:** Male Swiss participants underwent a modified Pavlovian learning task in the scanner in which, on each trial, an individual from the ingroup (six other Swiss participants) or the outgroup (six Middle Eastern confederates) ostensibly could give up 5 CHF to save the participant from a painful electric shock; participants were in fact relieved from shock on 75% of trials equally for both groups. On every trial participants rated their closeness to the ingroup and the outgroup and their expectancy of receiving shock, and they completed an impression scale for both groups before and after the 72-trial learning phase.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; ingroup and outgroup members' ostensible decisions to give up money to prevent the participant's shock, and the resulting shock/no-shock outcome |
| Target (learns about) | group; the ingroup's and the outgroup's willingness to help (expectancy) and, via that, subjective closeness to and impressions of each group |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), beta_ingroup, beta_outgroup (response parameters), V1 (initial expectancy); second-stage Closeness Model 1 adds W and γ per group (2 per group, fitted separately for ingroup and outgroup closeness) |
| Y, fit to | self-report ratings (trial-by-trial expectancy-of-shock ratings for the learning model; trial-by-trial change in closeness ratings for the closeness model); model-derived prediction errors were then regressed against neural activity |

## Computational level

**Players:** Single agent (participant in scanner), multi-target (12 ostensible others: 6 ingroup Swiss, 6 outgroup Middle Eastern confederates; grouped into 2 social groups)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Self in the social world; Intergroup impression formation; Prejudice and intergroup bias; Trait and impression learning; Social identity

**Agent goal:**

- Prediction: Predicting on each trial whether the ingroup or outgroup member will give up money to save the participant from shock (trial-wise expectancy ratings modeled by a Rescorla-Wagner rule with one learning rate and group-specific response parameters).
- Evaluation: Evaluating closeness toward the ingroup and the outgroup on every trial (updated as a discounted sum of group-specific prediction errors) and rating impressions of both groups before and after learning.

**Partner type:** human (Six real Swiss co-participants (ingroup) and six real Middle Eastern male confederates (outgroup) were physically present in adjacent rooms, but the decisions attributed to them (give up 5 CHF to prevent the participant's shock on 75% of trials for both groups) were preprogrammed by the experimenters.)

**Setting:** lab

**Stimuli:** Room labels A/B standing for ingroup and outgroup, manikin-on-a-scale closeness rating displays, lightning-bolt / crossed-out-lightning-bolt symbols indicating the other person's decision, painful electric shock (individually calibrated to subjective intensity 8/10), monetary stake (5 CHF) for the other person

### Main results and effect sizes

- Ingroup favoritism in impression ratings was present before learning and gone after it: significant group x time interaction (beta = -0.49, SE = 0.18; chi-square(1) = 7.34), with a significant ingroup > outgroup difference before learning (beta = 0.44, SE = 0.18; chi-square(1) = 5.78) and no group difference after learning (beta = 0.06, SE = 0.13; BF = 0.21)
- Closeness ratings showed the same pattern: group x time interaction (beta = 1.44, SE = 0.55; chi-square(1) = 6.87), ingroup > outgroup at the first trial (beta = -0.82, SE = 0.41) and no group difference at the last trial (beta = 0.62, SE = 0.37; BF = 0.69)
- Expectancy ratings showed a group x time interaction (beta = 0.11, SE = 0.05; chi-square(1) = 5.32); mean expectancy of being helped fell for the ingroup (0.64 to 0.60) and rose for the outgroup (0.61 to 0.68), though neither within-group change was significant on its own
- Reduction of ingroup bias in impressions was uniquely predicted by the weight on ingroup prediction errors, W_ingroup (standardized beta = 0.74, SE = 0.29, t = 2.56, 95% CI [0.14, 1.34]); W_outgroup did not predict it (beta = -0.20, SE = 0.29, t = -0.68, 95% CI [-0.81, 0.40], BF = 0.42). The effect held with initial expectancy V1 in the model (W_ingroup beta = 0.79, SE = 0.27, t = 2.92, 95% CI [0.23, 1.34])
- Ingroup identification correlated with W_ingroup (r = 0.47, 95% CI [0.136, 0.712]) and with intergroup impression change (r = 0.44, 95% CI [0.100, 0.694]), but not with W_outgroup (r = 0.25, 95% CI [-0.120, 0.560], BF = 0.69). Modern Racism Scale scores correlated with neither weight (BFs = 0.36 and 0.27)
- Prediction errors, not experienced outcome alone, best explained closeness updating (Closeness Model 1 vs experienced-outcome-only model: delta BIC = 114 for ingroup, 181 for outgroup); winning closeness model mean r-squared = 0.20 (SD 0.17) ingroup and 0.20 (SD 0.18) outgroup; winning learning model mean r-squared = 0.37 (SD 0.27)
- Weight and discount parameters did not differ between groups (W: t(29) = 0.43, 95% CI [-0.26, 0.40], BF = 0.21; gamma: t(29) = 0.849, 95% CI [-0.08, 0.19], BF = 0.27), indicating outgroup feedback was fully processed
- Negative prediction errors correlated with dACC and bilateral anterior insula/IFG activity; positive prediction errors with caudate, dmPFC, vmPFC and lateral PFC (whole-brain, voxel p < 0.001 uncorrected, cluster FWE p <= 0.05). A model-independent prediction-error analysis reproduced the same regions
- Left IPL was the only region showing a group difference, coupling more strongly with negative prediction errors for the ingroup than the outgroup (MNI -24/-55/53, Z = 4.38, p_FWE = 0.012)
- gPPI: W_ingroup modulated left IPL to left anterior insula coupling during ingroup feedback (MNI -45/2/5, Z = 3.88, p_SVC-FWE = 0.016); no region survived for W_outgroup even at lenient thresholds. Weight parameter x group interaction on IPL-AI coupling: beta = 0.37, SE = 0.12, t = 3.08
- Left IPL to left AI coupling during ingroup feedback correlated with the decline in ingroup favoritism (r = 0.39, 95% CI [0.025, 0.661]); the same coupling during outgroup feedback did not (r = 0.10, 95% CI [-0.279, 0.448], BF = 0.38)
- Decomposing by valence, only unexpected negative ingroup experiences (Index neg-in) predicted the decrease in ingroup favoritism (beta = 1.09, SE = 0.318, t = 3.43, 95% CI [0.44, 1.75]) and the increase in left IPL-left AI coupling (beta = 1.13, SE = 0.31, t = 3.64, 95% CI [0.49, 1.77])
- Impression subscale breakdown: learning changed perceived likability (chi-square(1) = 5.92) and perceived group membership (chi-square(1) = 4.20) but not perceived similarity (chi-square(1) = 0.24)

**Effect sizes:**

- Standardized/model regression coefficients and correlations only; no Cohen's d or eta-squared reported. Key values: W_ingroup -> impression change beta = 0.74 (SE 0.29), 95% CI [0.14, 1.34]; W_outgroup beta = -0.20 (SE 0.29), BF = 0.42; W_ingroup with V1 controlled beta = 0.79 (SE 0.27). Ingroup identification x W_ingroup r = 0.47, 95% CI [0.136, 0.712]; ingroup identification x impression change r = 0.44, 95% CI [0.100, 0.694]. IPL-AI coupling x ingroup-bias reduction r = 0.39, 95% CI [0.025, 0.661]; outgroup r = 0.10, BF = 0.38. Weight x group interaction on coupling beta = 0.37 (SE 0.12). Index neg-in -> impression change beta = 1.09 (SE 0.318); -> coupling beta = 1.13 (SE 0.31). LMM coefficients: impression group x time beta = -0.49 (SE 0.18); closeness group x time beta = 1.44 (SE 0.55); expectancy group x time beta = 0.11 (SE 0.05). Model fit: learning model mean r-squared = 0.37 (SD 0.27); closeness model mean r-squared = 0.20 (SD 0.17 ingroup, 0.18 outgroup). Bayes factors for null findings range 0.20-0.69. Chi-square and t statistics are reported throughout but are test statistics, not effect sizes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (individual ingroup members and outgroup members, encountered as representatives of their social groups) [social] |
| Source content | **joint** - action/policy (the other person's ostensible decision to give up 5 CHF or keep it) and outcome (the resulting shock or shock omission delivered to the participant) [social] |
| Target type | group (the ingroup, Swiss; and the outgroup, Middle Eastern) - individual partners are treated as exchangeable members of their group [social] |
| Target content | **joint** - action/policy (expectancy of being saved from shock by each group) and state (mental state; subjective closeness to and impression of each group: likability, perceived group membership, perceived similarity) [social] |

## Algorithmic level

**Winning model:** Two-stage model. (1) Learning model: Rescorla-Wagner on trial-by-trial expectancy ratings with 1 learning rate, 2 response parameters (beta_ingroup, beta_outgroup) and 1 shared initial expectancy V1: V_i(t+1) = V_i(t) + alpha*delta_i; delta_i(t) = R(t) - V_i(t); ExpectancyRating_i = beta_i * V_i(t). (2) Closeness Model 1 (group-specific prediction-error weights), fitted separately to ingroup and outgroup closeness change: delta-Closeness_i(t) = W_i * sum_{j=1..t} gamma^(t-j) * delta_ij, i.e. 2 free parameters per group (W, gamma).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner reinforcement learning (expectancy stage); linear exponentially-discounted cumulative prediction-error weighting model (closeness stage)

**Class:** prediction error learning; evaluative/impression updating driven by weighted accumulated prediction errors

**MB / MF / Bayesian:** MF (Rescorla-Wagner model-free prediction error learning at the expectancy stage); the closeness/impression stage is a descriptive linear model of accumulated, exponentially discounted prediction errors rather than an RL controller

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Learning model (Table 4, mean (SD), N=30): alpha (learning rate, shared across groups) = 0.13 (0.10); beta_ingroup (response parameter) [S] = 1.27 (0.70); beta_outgroup (response parameter) [S] = 1.31 (0.76); V1 (initial expectancy, shared) = 0.35 (0.24, coded so that 0 = strongest expectation of being saved). Closeness model (Closeness Model 1): W_ingroup (weight on ingroup prediction errors) [S] = 1.68 (1.34); W_outgroup (weight on outgroup prediction errors) [S] = 1.61 (1.42); gamma_ingroup (discount factor) [S] = 0.16 (0.31); gamma_outgroup (discount factor) [S] = 0.10 (0.24). Values based on 29 participants are near-identical (Table 4, column Mean(SD)1). A supplementary variant model added a baseline parameter W0 for raw (rather than differenced) closeness ratings; its weights correlated with the main model's at r = 0.939 (ingroup) and r = 0.808 (outgroup).

**Update rule (LLM generated):**

$$
V_i(t + 1) = V_i(t) + \alpha _i \delta _i
$$

**Social term (LLM generated):**

```text
Group membership i (ingroup or outgroup of the interaction partner who decided whether to save the participant from pain) indexes V_i, β_i in Eqs. 1-3 and W_i, γ_i in Eq. 4: ΔCloseness_i(t) = W_i Σ_{j=1}^{t} γ^{t−j} δ_ij, where δ_ij are the prediction errors to outcomes from group i (pp. 4-5)
```

**Social parameter(s):** W_ingroup and W_outgroup: the group-specific weight (range -10 to 10) with which prediction errors arising from ingroup versus outgroup members drive updates in subjective closeness to that group. W_ingroup is the paper's central social parameter: it uniquely predicted the learning-related reduction in ingroup favoritism, scaled with trait ingroup identification, and modulated left IPL to left anterior insula coupling. Secondary social parameters: gamma_ingroup/gamma_outgroup (how steeply older group-specific prediction errors are discounted) and beta_ingroup/beta_outgroup (group-specific mapping of expected value onto expectancy ratings).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Learning: 1 learning rate, 1 response parameter, 1 initial expectancy | Rescorla-Wagner RL | 3 | BIC = -7915 (N=30); mean r-squared = 0.29 |
| Learning: 1 learning rate, 1 response parameter, 2 initial expectancies | Rescorla-Wagner RL | 4 | BIC = -8060; mean r-squared = 0.36 |
| Learning: 1 learning rate, 2 response parameters, 1 initial expectancy (WINNER) | Rescorla-Wagner RL | 4 | BIC = -8136; mean r-squared = 0.37 |
| Learning: 1 learning rate, 2 response parameters, 2 initial expectancies | Rescorla-Wagner RL | 5 | BIC = -8116; mean r-squared = 0.39 |
| Learning: 2 learning rates, 1 response parameter, 1 initial expectancy | Rescorla-Wagner RL | 4 | BIC = -7965; mean r-squared = 0.36 |
| Learning: 2 learning rates, 1 response parameter, 2 initial expectancies | Rescorla-Wagner RL | 5 | BIC = -7952; mean r-squared = 0.38 |
| Learning: 2 learning rates, 2 response parameters, 1 initial expectancy | Rescorla-Wagner RL | 5 | BIC = -8018; mean r-squared = 0.39 |
| Learning: 2 learning rates, 2 response parameters, 2 initial expectancies | Rescorla-Wagner RL | 6 | BIC = -7964; mean r-squared = 0.40 |
| Closeness Model 1: group-specific prediction-error weights (W, gamma) (WINNER) | linear discounted prediction-error weighting | 2 | BIC = 194 ingroup / 86 outgroup; mean r-squared = 0.20 / 0.20 |
| Closeness Model 2: outcome-specific (valence-split) prediction-error weights (W_pos, W_neg, gamma) | linear discounted prediction-error weighting | 3 | BIC = 280 ingroup / 185 outgroup; mean r-squared = 0.22 |
| Closeness Model 3: prediction-error weights from both groups (W_ingroup, W_outgroup, gamma; cross-group spillover) | linear discounted prediction-error weighting | 3 | BIC = 286 ingroup / 207 outgroup; mean r-squared = 0.21 |
| Closeness Model 4: experienced outcome only (no expectations) | linear discounted outcome weighting | 2 | BIC = 308 ingroup / 267 outgroup; mean r-squared = 0.19 ingroup / 0.17 outgroup |

**Comparison metric:** BIC (summed across participants; BIC = -2ln(L) + ln(n)k), with mean squared error / mean r-squared reported alongside as goodness-of-fit

**Fitting method:** individual-level-fit (maximum likelihood via least squares under a linear likelihood, Broyden-Fletcher-Goldfarb-Shanno optimization with five random start values per participant, implemented in R 4.1.1); accompanied by simulate-and-compare model identification and parameter recovery

**Fitted data:** self-report ratings (trial-by-trial expectancy-of-shock ratings for the learning model; trial-by-trial change in closeness ratings for the closeness model); model-derived prediction errors were then regressed against neural activity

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors for model-derived prediction errors within a univariate GLM) plus generalized PPI (gPPI toolbox)

**Analysis type:** both (whole-brain GLM and whole-brain gPPI regressions, plus small-volume correction within the negative-prediction-error network and MarsBaR beta extraction from the left AI PPI cluster for the brain-behavior correlations)

**Contrasts:**

- Negative prediction errors (regions negatively associated with model-derived PE at feedback revelation) > baseline: dACC, bilateral AI/IFG, bilateral TPJ, thalamus, right precentral (whole-brain, voxel p < 0.001 uncorrected, cluster FWE p <= 0.05)
- Positive prediction errors > baseline: right caudate, dmPFC, vmPFC, right lateral PFC, bilateral fusiform, right occipital (same threshold)
- Ingroup PE > outgroup PE (first-level contrast, second-level one-sample t test): left IPL, stronger association with negative prediction errors for the ingroup (MNI -24/-55/53, Z = 4.38, p_FWE = 0.012)
- Model-independent PE (outcome minus rated expectancy) analysis: same regions as the model-derived analysis (Fig. 8)
- gPPI, seed = left IPL 5 mm sphere at -24/-55/53, psychological regressor = ingroup feedback revelation, second-level regressor = W_ingroup controlling for W_outgroup: left AI (MNI -45/2/5, Z = 3.88, p_SVC-FWE = 0.016 within the negative-PE network)
- gPPI with W_outgroup at outgroup feedback revelation: no suprathreshold regions even at lenient thresholds
- Second-level regression of ingroup-PE activity on W_ingroup: no suprathreshold effects even at p_uncorrected < 0.05 whole-brain

**Key regions:** Group-independent prediction-error coding: dACC and bilateral anterior insula for negative prediction errors; caudate, dmPFC, vmPFC and lateral PFC for positive prediction errors. Left inferior parietal lobule is the only region showing an ingroup bias in negative prediction-error coding. Left IPL to left anterior insula coupling during ingroup feedback scales with the individual weight on ingroup prediction errors and with the reduction in ingroup favoritism.

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC, insula, TPJ, vmPFC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dACC | 6 | 11 | 32 |
| Right AI/IFG | 36 | 20 | 5 |
| Left AI/IFG | -48 | 2 | 8 |
| Left TPJ | -57 | -28 | 20 |
| Right precentral | 45 | -1 | 47 |
| Right TPJ | 60 | -31 | 23 |
| Thalamus | 9 | -25 | -10 |
| Right caudate | 27 | -19 | 32 |
| dmPFC | -12 | 35 | 47 |
| Right occipital | 36 | -88 | 8 |
| Right lateral PFC | 42 | 44 | -13 |
| Left fusiform | -24 | -73 | -7 |
| Right fusiform | 27 | -82 | -10 |
| vmPFC | 15 | 59 | 8 |
| Left IPL | -24 | -55 | 53 |
| Left anterior insula | -45 | 2 | 5 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adults (male, university-age, Swiss nationals; no clinical or developmental subgroup) (Mean 22.7 +/- 2.8 years (N=30); 22.8 +/- 2.8 for the 29 with usable imaging data. Minimum and maximum ages are not reported.)

**Sample size:** N=30 healthy males (mean age 22.7 +/- 2.8 years), all born and raised in Switzerland. Behavioral and computational results use all 30; imaging results use 29 (one participant's imaging data were lost to technical problems; mean age of the 29 = 22.8 +/- 2.8). Ostensible partners: 6 additional Swiss males (ingroup) and 6 Middle Eastern male confederates (outgroup). Sensitivity analysis (G*Power 3.1, four predictors) gives 80% power to detect f-squared = 0.28.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors provide no dedicated limitations section. The following hedges appear in the Discussion, reproduced faithfully: outgroup-related learning processes 'had less impact on intergroup impressions than ingroup-related learning processes, but it is conceivable that they may have had a stronger effect in the absence of the more salient ingroup experiences'
- 'It is thus plausible that the relevance of outgroup prediction errors on intergroup impression change could be modulated by the individual level of perceived outgroup homogeneity, a question that should be investigated in future studies'
- 'Because of the high salience of the ingroup category, participants may have perceived themselves as representatives of their ingroup, rather than as individuals', assigning the ingroup greater relevance, so the ingroup dominance may be specific to designs allowing direct ingroup-outgroup comparison
- in the Methods the authors state they chose 'an all-male instead of a gender-mixed group of participants so that we could also use all-male confederates and avoid the complications of gender-mixed pairing of participants and confederates', a design restriction they acknowledge but do not frame as a limitation
- the authors also note that 'Given the ingroup favoritism in impression ratings before the experiment, the comparable expectancy ratings may seem surprising', and explain it by participants being naive about whether anyone would help.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- wc_rule8 (Partial, MEDIUM confidence): the authors overlay fitted model estimates on observed trial-by-trial expectancy and closeness ratings (Figs. 4a, c, d and 5) and report mean r-squared per participant, which is a fit visualization rather than a simulation-based posterior predictive check on held-out or regenerated data. Scored Partial rather than Yes on that basis.
- model_mb_mf (MEDIUM): the paper never uses model-based/model-free terminology. The Rescorla-Wagner expectancy model is model-free by mathematical form; the closeness model is a descriptive linear mapping from accumulated prediction errors to rating change and is not an RL controller at all, so the MB/MF axis only partly applies.
- effect_size (MEDIUM): the paper reports regression coefficients, correlations, confidence intervals and Bayes factors but no standardized effect-size family (no d, no eta-squared). The LMM betas are on the raw rating scale; only the multiple-regression betas linking model parameters to impression change are explicitly standardized ('Both the predictors and the dependent variable were standardized').
- learning_mode_description target content (MEDIUM): the participant learns two things at once, an expectancy about the group's helping behavior and an evaluative closeness/impression state. Marked joint (action/policy and state) rather than forcing a single category.
- learning_mode_description target type (MEDIUM): coded as 'group' because ratings, impression scale and model parameters are all defined at the group level, though the trial-level source is an individual member. The paper itself treats individual members as exchangeable group representatives.
- coordinates_peak hemisphere labels (HIGH for values, MEDIUM for two labels): Table 6 labels the cluster at -12/35/47 as dmPFC (a left-lateralized peak) and the cluster at 15/59/8 as vmPFC despite z = +8 and y = +59, which is more anterior and superior than a typical vmPFC peak. Coordinates transcribed exactly as printed; the labels are the authors'.
- ecological_validity, concerns (MEDIUM): these are our assessments, not statements in the paper.
- population_age_range (HIGH for means, LOW for range): only means and SDs are reported (22.7 +/- 2.8); no minimum or maximum age is given anywhere in the paper.

---

Study ID `6ca6e7c7284a4967a_s1` · [Open this study on the review website](../index.html#paper/zhou2022a)
