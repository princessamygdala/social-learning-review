# Park et al. (2026)

**Neuroeconomic adaptation to norm shifts is preserved in borderline personality disorder**

Park, I. H., Campbell, N., Nolte, T., Lohrenz, T., Casas, B., Fonagy, P., Feigenbaum, J., Montague, P. R., & Fineberg, S. K. (2026). Neuroeconomic adaptation to norm shifts is preserved in borderline personality disorder. Acta Neuropsychiatrica, 38, e11, 1-11. https://doi.org/10.1017/neu.2025.10052

2026 · peer-reviewed journal · [DOI: 10.1017/neu.2025.10052](https://doi.org/10.1017/neu.2025.10052)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Clinical or lesion, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether adults diagnosed with borderline personality disorder differ from healthy controls in how they behaviourally and neurally adapt their internal fairness norm (and in inequality sensitivity) when ultimatum-game offer norms shift to disadvantageous or advantageous offers and then shift back.

**Study focus (LLM generated):** Social norm learning and adaptation: how responders in an ultimatum game update their internal fairness norm when the mean offer size shifts (to lower or higher offers) and shifts back, and whether norm adaptation, inequality sensitivity (envy alpha, guilt beta) and prefrontal norm prediction error signals differ between adults diagnosed with borderline personality disorder and healthy controls.

**Task description:** During fMRI, each participant played 60 rounds of an ultimatum game as responder, receiving on every round a proposed split of a \$20 endowment from a virtual proposer described as a different person each round, and chose to accept (both keep their share) or reject (neither is paid), rating their feelings about the proposal on a 1-9 scale every 1-3 rounds. Offers were drawn from a Gaussian whose mean shifted across three 20-round phases, either medium-low-medium (\$8, \$4, \$8; MLM) or medium-high-medium (\$8, \$12, \$8; MHM), with participants randomly assigned to one version.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (a different anonymous proposer each round); the size of each monetary offer received |
| Target (learns about) | group / social structure; the expected offer norm (internal fairness reference E_t) and thereby the norm prediction error of each new offer |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (envy), β (guilt), λ (norm adaptation rate), γ (softmax inverse temperature) |
| Y, fit to | choice behavior (trial-wise accept/reject decisions over 60 rounds) |

## Computational level

**Players:** Single agent (participant as responder), sequential dyadic (a new anonymous virtual proposer each round; 60 proposers in total); between-subjects factors: diagnostic group (BPD vs. healthy control) x task version (MLM vs. MHM)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Norm learning; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the expected offer (the internal offer norm E_t) updated round by round from received offers, with the norm prediction error as the key latent variable.
- Evaluation: Evaluating each offer's utility as its monetary value reduced by envy-weighted (disadvantageous) or guilt-weighted (advantageous) deviation from the internal norm, driving accept/reject.

**Partner type:** artificial (A virtual proposer described as a different person each round; offers were sampled from Gaussian distributions whose mean changed by phase (the abstract calls them one-shot games with unknown partners).)

**Setting:** lab

**Stimuli:** Screen introducing a new partner, text/numeric monetary offer (split of \$20), accept/reject response screen, 1-9 emotion rating scale; monetary outcomes (GBP 10 participation fee plus up to GBP 5 performance bonus)

### Main results and effect sizes

- Manipulation check: rejection rates shifted with the offer norm across phases in both task versions (main effect of phase, MLM F(1.66, 134.29) = 292.34; MHM F(1.63, 84.52) = 61.59); no group x phase interaction in either version.
- BPD participants rejected fewer offers than controls across the MLM task (main effect of group, F(1) = 5.79; mean rejection rate BPD = 0.39 vs. HC = 0.47) and rejected more in the MHM task at trend level (p = 0.05); no group x offer size interaction on rejection and no group effect on emotion ratings.
- In MLM, medium-offer rejection rates were lower in phase 3 than phase 1 (t(82) = 6.48), with recovery toward baseline in the late half of phase 3 (rounds 41-50 vs. 51-60, psi = -0.031); no phase 1 vs. 3 difference in MHM.
- Model comparison (HBI, n = 137): the Rescorla-Wagner norm-adaptation model won over the fixed-norm and Bayesian-observer models (model frequency 51.8%, protected exceedance probability 0.995) and was the most frequent per-individual model in both groups (HC 58.3%, BPD 55.8%).
- No group differences in HBI-estimated RW parameters alpha (envy) or beta (guilt); Wilcoxon effect sizes 0.51 (alpha) and 0.61 (beta); minimal detectable effect size 0.59 (latent space) at power 0.80.
- Posterior predictive checks: simulated and observed rejection rates by offer bin did not differ (no main effect of type or group x type); Bayesian p-values for 10-trial bins all within 0.05-0.95; McFadden's R-squared distributions did not differ between groups.
- fMRI: linear (valence-like) NPE modulation in rostral/ventral medial PFC (medial SFG, pregenual ACC/vmPFC) and left superior parietal lobule; quadratic (salience-like) NPE modulation in dorsomedial PFC, bilateral middle frontal gyrus (dlPFC), precuneus and right supramarginal gyrus; no effect of group or group x task on NPE-related activation (a task effect in left SPL for linear NPE only).
- Alpha (disadvantageous inequality sensitivity) correlated positively with NPE-modulated signal in rostromedial PFC (R = 0.267) and dorsomedial PFC (R = 0.270), and at trend level with left dlPFC (R = 0.236, Bonferroni-corrected p = 0.086); beta showed no significant correlations.

**Effect sizes:**

- Group difference in RW parameters: Wilcoxon effect size 0.51 (alpha/envy), 0.61 (beta/guilt); minimal detectable standardized effect 0.59 (Wilcoxon 0.66) at power 0.80. Parameter-brain correlations: R = 0.267 (alpha x rostromedial PFC linear NPE), R = 0.270 (alpha x dorsomedial PFC quadratic NPE), R = 0.236 (alpha x left dlPFC quadratic NPE, not significant after Bonferroni). Model comparison: RW model frequency 51.8%, protected exceedance probability 0.995 (FN 31.9%, 0.005; BO 16.4%, <0.001). Regression slopes: 0.58 emotion-rating units per \$1 offer; odds of rejection decrease 8.4% per \$1 increase in first offer size (b = -0.088, OR approx. 0.916). Robust post hoc trimmed-mean differences psi = -0.031 (rounds 41-50 vs. 51-60) and psi = -0.09 (rounds 11-20 vs. 51-60). Other behavioral results are given as F and t statistics only (MLM group effect F(1) = 5.79; phase effects F(1.66, 134.29) = 292.34 and F(1.63, 84.52) = 61.59; MLM phase 1 vs. 3 t(82) = 6.48); no d, eta-squared or R-squared reported for these.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a new anonymous proposer on each round; in aggregate, a population of proposers) [social] |
| Source content | action (the proposer's monetary offer, a proposed split of a \$20 endowment) [social] |
| Target type | group / social structure (the population of proposers whose behavior defines the offer norm) [social] |
| Target content | state (the expected offer norm E_t, an internal reference for fairness against which each offer is evaluated as a norm prediction error) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner norm adaptation inside a Fehr-Schmidt inequality-aversion utility with softmax choice: V(x_t) = x_t - alpha * max(E_t - x_t, 0) - beta * max(x_t - E_t, 0); E_t = E_{t-1} + lambda * (x_t - E_{t-1}); P(accept x_t) = 1 / (1 + exp(-gamma * V(x_t))). Fitted values not reported numerically; Figure 3 shows HBI medians of alpha approx. 2.7 and beta approx. -2.5 in both groups (read from figure).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule update of the expected offer norm) embedded in a Fehr-Schmidt inequality-aversion utility function with a softmax (logistic) choice rule

**Class:** Prediction error learning of a social norm (norm prediction error drives both norm updating and the fairness-discounted valuation of each offer)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] - sensitivity to disadvantageous inequality (envy), range extended to [-10, 10]; HBI median approx. 2.7 in both groups (from Figure 3, not stated numerically). beta [S] - sensitivity to advantageous inequality (guilt), range [-10, 10]; HBI median approx. -2.5 in both groups (from Figure 3). lambda [S] - norm adaptation rate, range [0, 1]; fitted values not reported. gamma - softmax inverse temperature (>0); fitted values not reported. Initial norm E_0 for the RW model not explicitly stated (FN model fixes E_0 = 10; the discussion describes the RW model as assuming a fixed prior).

**Update rule (LLM generated):**

```text
Supplementary Method (file '..._Supplements_S0924270825100525sup002.docx', equations stored as OMML objects), 'Rescorla-Wagner Model': 'E_t = E_{t-1} + λ∙(x_t - E_{t-1})', where 'adjustments in individuals' internal norm E_t are influenced by the discrepancy between the offer received x_t and the expected norm E_{t-1}... The extent to which the internal norm is influenced by this discrepancy is determined by the adaptation rate λ ∈ [0,1].' This sits inside the norm-based utility 'V(x_t) = x_t - α∙max(E_t - x_t, 0) - β∙max(x_t - E_t, 0)' and the choice rule 'P_t(x_t) = 1/(1 + e^{-γ∙V(x_t)})'.
```

**Social term (LLM generated):**

$$
\prime V(x_t) = x_t - \alpha max(E_t - x_t, 0) - \beta max(x_t - E_t, 0)\prime
$$

**Social parameter(s):** alpha (envy): sensitivity to offers below the expected norm; beta (guilt): sensitivity to offers above the expected norm; lambda: rate at which the internal social norm E_t is updated by the norm prediction error (x_t - E_{t-1}).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Fixed norm (FN): Fehr-Schmidt inequality aversion with a fixed expected norm E_t = E_0 = 10 | Fehr-Schmidt inequality-aversion utility, no learning | 3 | HBI model frequency 31.9%, protected exceedance probability 0.005; most responsible model for 18/60 HC and 21/77 BPD |
| Bayesian observer (BO): expected norm = posterior mean of a Gaussian with conjugate normal-inverse-chi-square prior (k_0 = 4, v_0 = 10, sigma_0^2 = 4), mu_0 free in [0, 20] | Bayesian belief updating (Gaussian conjugate prior) within Fehr-Schmidt utility | 4 | HBI model frequency 16.4%, protected exceedance probability <0.001; most responsible model for 7/60 HC and 13/77 BPD |
| Rescorla-Wagner (RW): E_t = E_{t-1} + lambda (x_t - E_{t-1}) within Fehr-Schmidt utility (winner) | Rescorla-Wagner delta rule within Fehr-Schmidt utility | 4 | HBI model frequency 51.8%, protected exceedance probability 0.995; most responsible model for 35/60 HC and 43/77 BPD |

**Comparison metric:** Hierarchical Bayesian inference (HBI; Piray et al., 2019): model frequency and protected exceedance probability at the whole-population level (n = 137), plus per-individual most-responsible model counts by group; absolute fit assessed with posterior predictive checks (ANOVA on binned actual vs. simulated rejection rates; Bayesian p-values from 1000 simulated datasets per game condition) and McFadden's R-squared per subject

**Fitting method:** individual-level-fit (Laplace approximation per subject) followed by hierarchical Bayesian inference (HBI) for group-level parameter estimation and model comparison

**Fitted data:** choice behavior (trial-wise accept/reject decisions over 60 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: 1st-order (linear) and 2nd-order (quadratic) polynomial modulation of decision onset by the model-derived norm prediction error), with cluster-level ROI correlations between mean beta values and fitted alpha/beta parameters

**Analysis type:** both

**Contrasts:**

- Linear NPE modulation at decision onset (whole-brain factorial design, group x task version): rostral/ventral mPFC, left SPL
- no group or group x task effect
- task effect (MLM > MHM) in left SPL
- Quadratic NPE modulation at decision onset: dmPFC, bilateral MFG/dlPFC, precuneus, right SMG
- no group, task or interaction effect
- Correlation of NPE-cluster mean signal with alpha: rostromedial PFC (R = 0.267), dorsomedial PFC (R = 0.270), left dlPFC (R = 0.236, n.s. after Bonferroni)
- no significant correlations with beta

**Key regions:** Linear (valence-like) norm prediction error signal in rostral and ventral medial PFC (medial superior frontal gyrus, pregenual ACC/vmPFC) and left superior parietal lobule; quadratic (salience-like) norm prediction error signal in dorsomedial PFC, bilateral dorsolateral PFC (middle frontal gyrus), precuneus and right supramarginal gyrus; disadvantageous inequality sensitivity (alpha) correlated with rostromedial and dorsomedial PFC NPE signals; no BPD vs. control differences.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, PCC/precuneus, dlPFC, striatum, dmPFC, ACC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Linear NPE, medial superior frontal gyrus / rostral medial PFC, L (cluster 3606 voxels) | -2 | 58 | 4 |
| Linear NPE, pregenual ACC / ventral medial PFC, R (same cluster, subpeaks) | -2 | 50 | -6 |
| Linear NPE, superior parietal lobule, L | -12 | -64 | 58 |
| Linear NPE, IFG pars opercularis / MFG, L (cluster not FWE-significant) | -46 | 12 | 30 |
| Linear NPE, caudate head, L (n.s.) | -10 | 14 | 12 |
| Linear NPE, posterior cingulate cortex (n.s.) | 2 | -40 | 36 |
| Linear NPE, IFG pars opercularis / MFG, R (n.s.) | 48 | 20 | 26 |
| Linear NPE, MFG / superior frontal gyrus BA10, L (n.s.) | -38 | 52 | 2 |
| Linear NPE, IFG pars triangularis / MFG (n.s.) | -48 | 40 | 12 |
| Linear NPE, task effect MLM > MHM, superior parietal lobule, L | -10 | -62 | 60 |
| Quadratic NPE, dorsal medial PFC (cluster 5049 voxels) | 0 | 32 | 50 |
| Quadratic NPE, middle frontal gyrus, L | -54 | 18 | 28 |
| Quadratic NPE, middle frontal gyrus, R | 46 | 6 | 48 |
| Quadratic NPE, precuneus | -2 | -68 | 42 |
| Quadratic NPE, supramarginal gyrus, R | 48 | -46 | 36 |
| Quadratic NPE, middle cingulate cortex (n.s.) | 4 | 6 | 26 |
| Quadratic NPE, IFG pars triangularis / orbitalis (n.s.) | 42 | 32 | 0 |
| Quadratic NPE, superior / inferior parietal lobule, L (n.s.) | -24 | -66 | 58 |
| Quadratic NPE, calcarine / lingual gyrus / cuneus (n.s.) | -12 | -72 | 8 |
| Quadratic NPE, anterior insula (n.s.) | -22 | 30 | 10 |
| Alpha correlation ROI, rostromedial PFC (Figure 4A label) | 4 | 50 | 26 |
| Alpha correlation ROI, dorsomedial PFC (Figure 4B label) | 0 | 32 | 50 |
| Alpha correlation ROI, dorsolateral PFC, L (Figure 4C label) | -54 | 18 | 28 |

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI

**Population:** Clinical (adults with a clinician-confirmed DSM-IV diagnosis of borderline personality disorder recruited from specialist NHS personality disorder services) and healthy community controls screened with the SAPAS (Adults; group means 27.4 (SD 11.4), 30.2 (SD 11.0), 29.8 (SD 10.0) and 29.5 (SD 10.6) years for Control/MLM, Control/MHM, BPD/MLM and BPD/MHM; age range not reported)

**Sample size:** N = 137 analyzed (77 BPD: 48 MLM, 29 MHM; 60 healthy controls: 35 MLM, 25 MHM), from 196 who completed the game (106 BPD, 90 HC) and 256 enrolled (142 BPD, 114 HC); 60 excluded for low Raven's score (17), missing/distorted imaging or head motion (14) and all-accept/all-reject responding (29). Adults; group mean ages 27.4-30.2 years (SD 10.0-11.4); predominantly female (95 of 137); 46 BPD participants (59.7%) on psychotropic medication.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (a priori hypotheses H1-H3 are listed in the introduction, but no preregistration or registered analysis plan is mentioned)

**Code / repository:** not reported

**Limitations (from the paper):**

- our study included approximately 25 participants per group and condition, limiting statistical power to detect small effects
- our findings may not generalise fully to the broader BPD population, as many participants with BPD were taking psychotropic medications that could directly or indirectly influence dopaminergic signalling during decision-making
- although we did not record specific details, many participants likely engaged in psychotherapy tailored to BPD, potentially influencing their responses toward societal norms
- consistent with many BPD studies, our sample was predominantly female, though matched by gender ratio in the control group
- neither behavioural nor neural responses to economic norm violations differed significantly between BPD and HC groups across one-shot games involving unknown partners. Future research could explore whether more personally relevant or higher-stress social contexts elicit differences not observed here
- Stronger social provocations (e.g., interaction with real or imagined partners) might elicit the predicted divergence in norm-shift responsiveness

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params (MEDIUM): alpha and beta medians (approx. 2.7 and -2.5) read from Figure 3 boxplots, not stated in text; lambda and gamma values not reported anywhere. all_models_tested n_params (MEDIUM): counts inferred from the supplementary equations (FN: alpha, beta, gamma; BO: alpha, beta, gamma, mu_0; RW: alpha, beta, gamma, lambda, assuming a fixed E_0), the paper never states parameter counts. winning_model / model_params E_0 (LOW): the RW model's initial norm is not specified in the supplement; the discussion says the RW model assumes a fixed prior, so E_0 = 10 as in the FN model is plausible but unconfirmed. coordinates_peak Figure 4A ROI (MEDIUM): the rostromedial PFC coordinate (4, 50, 26) printed in Figure 4 is not in Supplementary Table 1 and differs by 2 mm from a Supplementary Table 2 subpeak; recorded as printed. learning_mode_description target type (MEDIUM): the norm is coded as a group/social-structure-level state because each round's proposer is nominally a different person; an alternative coding is target = other (generic proposer). effect_size Wilcoxon values (MEDIUM): the paper reports 0.51 and 0.61 as 'Wilcoxon effect sizes' with Vargha-Delaney benchmarks; the exact statistic (A or r) is not named. population_age_range (MEDIUM): only group means and SDs are given, no range. wc_rule10 (HIGH): no data or code availability statement in main text or supplements.

---

Study ID `c879c6f03ab4bd26a_s1` · [Open this study on the review website](../index.html#paper/park2026a)
