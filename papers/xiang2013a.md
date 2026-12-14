# Xiang et al. (2013)

**Computational substrates of norms and their violations during social exchange**

Xiang, T., Lohrenz, T., & Montague, P. R. (2013). Computational substrates of norms and their violations during social exchange. The Journal of Neuroscience, 33(3), 1099-1108. https://doi.org/10.1523/JNEUROSCI.1642-12.2013

2013 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.1642-12.2013](https://doi.org/10.1523/JNEUROSCI.1642-12.2013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How is a fairness norm acquired and updated during repeated social exchange, and whether brain regions that encode reward and risk prediction errors (ventral striatum, anterior insula) also encode norm prediction errors and variance prediction errors that signal norm violations and relate to subjective feelings.

**Study focus (LLM generated):** Norm learning: how a fairness norm (the expected distribution of offers) is acquired and updated during repeated social exchange, and how deviations from that norm (norm prediction errors and variance prediction errors) drive rejection behavior, subjective feelings, and neural responses

**Task description:** Participants played the Responder in 60 rounds of a one-shot ultimatum game, told they were matched with a new Proposer each round who offered a split of \$20, and chose to accept (both get the split) or reject (both get \$0). Offers were covertly drawn from Gaussian distributions (\$4, \$8, or \$12 mean, SD \$1.5) that switched halfway through, so four groups (LM, ML, HM, MH) were pre-adapted to different norms before receiving otherwise identical offers; on 60% of trials participants also rated their feelings about the offer on a 1-9 emoticon scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group; monetary offers made by successive (purportedly human) proposers |
| Target (learns about) | group/social structure; the prevailing fairness norm (mean and variance of the expected offer distribution) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α (envy), β (guilt), τ (softmax temperature) |
| Y, fit to | choice behavior (accept/reject over 60 trials) for the utility/softmax model; self-report ratings (emoticon ratings) for the feeling Bayesian observer; model-derived PEs were then regressed against neural activity |

## Computational level

**Players:** Single agent (participant as Responder), dyadic per trial with a new anonymous Proposer each round (60 successive proposers); Proposer offers were in fact drawn from Gaussian distributions, not from real partners

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Self in the social world; Norm learning; Fairness and inequity; Own affective state

**Agent goal:**

- Prediction: Predicting the offer to be received on each trial from the running Bayesian estimate of the mean and variance of the offer distribution (the norm), generating norm prediction errors and variance prediction errors.
- Evaluation: Evaluating each offer's utility as its monetary value discounted by its negative (envy) and positive (guilt) deviation from the learned norm, and deciding whether to accept or reject.

**Partner type:** artificial (Participants were told they faced a new, randomly matched Proposer on each of 60 trials; offers were in fact sampled from Gaussian distributions (\$4, \$8 or \$12 mean, SD \$1.5) that switched after trial 30.)

**Setting:** lab

**Stimuli:** Colored squares representing self (green) and partner (blue), monetary offer amounts out of \$20, yellow arrow response cursor, self-assessment-manikin emoticons (sad-to-happy, 1-9)

### Main results and effect sizes

- Norm-training manipulation shifted behavior: for the identical medium (\$8 mean) offer distribution in the second half, group LM (pre-adapted to low offers) rejected \$6-\$8 offers less frequently than group HM (pre-adapted to hyper-fair offers) (group difference reported as significant; no effect size reported)
- Group LM rated \$6-\$9 offers as happier than group HM on the emoticon scale (no effect size reported)
- Emoticon ratings correlated linearly with norm prediction errors across pooled trials (r = 0.62)
- Mixed-effects regression of feelings on prediction errors (N = 123): norm prediction error estimate = 0.616 (SE 0.025, t = 24.51); variance prediction error estimate = -0.003 (SE 0.006, t = -0.55), i.e. feelings tracked norm PE but not variance PE
- mOFC/vmPFC activity covaried with norm prediction errors (peak 4, 40, -16; t = 4.38) and with emoticon ratings at the same peak voxel (t = 4.75)
- Bilateral anterior insula and ventral striatum tracked variance (risk) prediction errors (right anterior insula 32, 24, -4, t = 8.70; right striatum 12, 4, -8, t = 7.10); right anterior insula ROI showed a U-shaped BOLD response to norm prediction errors
- Ventromedial striatum tracked positive norm PEs whereas a more dorsolateral striatal region tracked negative norm PEs; mOFC correlated positively with positive norm PEs and negatively with negative norm PEs
- Group LM > group HM during the shared fair condition showed greater nucleus accumbens and vmPFC activation (p < 0.001 uncorrected; NAcc 35 voxels, cluster-level FDR p < 0.05)
- Individual envy coefficient (alpha) negatively correlated with the dACC response to negative norm PEs (peak 8, 24, 36; r = -0.36 in text, r = -0.39 in the Figure 7 legend)
- Feeling norm prediction errors tracked vmPFC (4, 40, -16; t = 5.01), nucleus accumbens (8, 12, -8; t = 3.96) and posterior cingulate (-4, -32, 40; t = 4.65); feeling variance prediction errors tracked bilateral anterior insula (40, 20, 0, t = 4.69; -32, 28, 4, t = 4.30) but not striatum

**Effect sizes:**

- r = 0.62 (pooled emoticon ratings vs norm PE); mixed-effects regression estimates: norm PE beta = 0.616 (SE 0.025), variance PE beta = -0.003 (SE 0.006); r = -0.36 (dACC beta at 8,24,36 vs envy coefficient; reported as r = -0.39 in the Fig. 7 legend). Behavioral group differences in rejection rate and emoticon rating are reported only with asterisked significance (p < 0.05), with no effect size. Imaging results are reported as t values at peak voxels only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a new, purportedly human Proposer on each trial; across trials, effectively the population/group of proposers) [social] |
| Source content | action/policy (the proposed split), which simultaneously constitutes the participant's own monetary outcome (non-social outcome) -- mark as **joint** (social action / non-social outcome carried by the same event) [social] |
| Target type | group / social structure (the fairness norm, i.e. the shared expectation about what proposers offer) [social] |
| Target content | action/policy (the expected offer, tracked as the mean and variance of the offer distribution) [social] |

## Algorithmic level

**Winning model:** Bayesian ideal observer over offers (Normal-inverse-chi-squared conjugate updating of mean and variance; fixed hyperparameters mu0=10, k0=4, v0=10, sigma0^2=4) generating norm PE and variance PE, combined with a norm-based utility function U(x_t) = x_t - alpha*max(E[u_t] - x_t, 0) - beta*max(x_t - E[u_t], 0) and a softmax choice rule with temperature tau

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (conjugate Normal-inverse-chi-squared updating of mean and variance) combined with a norm-referenced utility/value function and softmax choice

**Class:** belief updating and prediction error generation (norm PE and variance/risk PE) feeding utility maximization over accept/reject choices

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- alpha [S] -- envy coefficient, sensitivity to negative norm prediction errors (unfair offers); constrained alpha >= 0, grid-searched over 0 to 10 in 0.1 increments; mean 3.38, median 1.75, SD 3.69. beta [S] -- guilt coefficient, sensitivity to positive norm prediction errors (hyper-fair offers); constrained 0 <= beta <= 1, 0.1 increments; mean 0.46, median 0, SD 0.47. tau -- softmax temperature, range (0, 10), 0.1 increments; mean 1.84, median 0.96, SD 2.15. Reported log likelihood: mean 8.71, median 6.01, SD 9.37 (N = 123). Bayesian observer hyperparameters were FIXED, not fitted: mu_hat_0 = 10, k_0 = 4, v_0 = 10, sigma_hat_0^2 = 4 (offers); mu_hat_0 = 5, k_0 = 4, v_0 = 8, sigma_hat_0^2 = 2 (feelings).

**Update rule (LLM generated):**

```text
p(u_t | x_t) = p(x_t | u_t) p(u_{t−1}) / p(x_t); conjugate updating: k_t = k_{t−1} + 1, v_t = v_{t−1} + 1; μ̂_t = (k_{t−1}/k_t) μ̂_{t−1} + (1/k_t) x_t; v_t σ̂²_t = v_{t−1} σ̂²_{t−1} + (k_{t−1}/k_t)(x_t − μ̂_{t−1})²; with μ̂_0 = 10, k_0 = 4, v_0 = 10, σ̂²_0 = 4; norm prediction error δ_t = x_t − E[u_{t−1}] = x_t − μ_{t−1}; variance prediction error (x_t − E[u_{t−1}])² − E[σ²_{t−1}] = δ_t² − (v_{t−1}/(v_{t−1} − 2)) σ̂²_{t−1} (Materials and Methods, 'Bayesian observer model', p. 1101)
```

**Social term (LLM generated):**

```text
U(x_t) = x_t − α · max(E[u_t] − x_t, 0) − β · max(x_t − E[u_t], 0), α > 0 the sensitivity to negative norm prediction errors (envy), 0 ≤ β ≤ 1 the sensitivity to positive norm prediction errors (guilt); P_accept = e^{U(x_t)/τ} / (1 + e^{U(x_t)/τ}) (Materials and Methods, p. 1101)
```

**Social parameter(s):** alpha (envy): individual sensitivity to negative deviations of an offer from the learned fairness norm, i.e. how strongly an unfair offer is devalued; used as a second-level covariate on the negative-norm-PE beta images and negatively correlated with dACC. beta (guilt): sensitivity to positive deviations from the norm, i.e. devaluation of hyper-fair offers; near zero for most subjects (median 0), so this arm was not analyzed neurally.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian ideal observer of offers + norm-based utility (envy alpha, guilt beta) with softmax | Bayesian belief updating + norm-referenced utility | 3 | log likelihood of choices over 60 trials (no formal model comparison performed) |
| Bayesian ideal observer of feelings (same conjugate updating applied to emoticon ratings; hyperparameters mu0=5, k0=4, v0=8, sigma0^2=2) | Bayesian belief updating | 0 | not fitted; hyperparameters fixed a priori and PEs used as fMRI regressors |
| Fehr-Schmidt inequity aversion | inequity-aversion utility |   | discussed and argued to be inadequate, but NOT implemented, fitted or quantitatively compared |

**Comparison metric:** None. Only per-subject maximized log likelihood (Table 2) and average negative log likelihood by training group (Table 3: LM 13.57, ML 11.15, HM 5.44, MH 4.12) are reported. No BIC/AIC/LOOIC/exceedance probability and no comparison against an alternative model.

**Fitting method:** individual-level-fit (per-subject maximum likelihood over a discretized grid of alpha, beta and tau in 0.1 increments); the Bayesian observer itself was not fitted -- its hyperparameters were fixed a priori and its trial-wise PEs were computed and used as regressors (params-calculated-independently)

**Fitted data:** choice behavior (accept/reject over 60 trials) for the utility/softmax model; self-report ratings (emoticon ratings) for the feeling Bayesian observer; model-derived PEs were then regressed against neural activity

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) with additional ROI analyses (6-mm-radius spherical masks of mOFC/vmPFC, anterior insula, ventral striatum via MarsBaR) and a second-level covariate regression using the envy coefficient

**Analysis type:** both

**Contrasts:**

- Norm prediction error parametric regressor at offer onset > baseline (mOFC/vmPFC
- p < 0.05 whole-brain FDR)
- Emoticon rating parametric regressor at offer onset > baseline (vmPFC/ACC, nucleus accumbens, posterior cingulate
- p < 0.01 whole-brain FDR)
- Positive norm PE regressor > baseline (ventral striatum, vmPFC, anterior insula
- p < 0.05 whole-brain FDR)
- Negative norm PE regressor > baseline (striatum, anterior insula positive
- mOFC negative
- p < 0.05 whole-brain FDR)
- Variance (risk) prediction error regressor, entered in the same GLM as norm PE without orthogonalization (bilateral anterior insula, ventral striatum
- p < 0.05 whole-brain FWE)
- Group LM > group HM at offer revelation in the last 30 (medium-offer) trials (nucleus accumbens, vmPFC
- p < 0.001 uncorrected, NAcc cluster-level FDR p < 0.05)
- Second-level regression of negative-norm-PE beta images on individual envy coefficient alpha (dACC negative
- p < 0.05 FDR)
- Feeling norm PE regressor > baseline (vmPFC, nucleus accumbens, posterior cingulate
- p < 0.01 FDR)
- Feeling variance PE regressor > baseline (bilateral anterior insula
- p < 0.05 FDR)

**Key regions:** Norm prediction errors and subjective feelings converge on medial OFC/vmPFC; variance (risk) prediction errors in bilateral anterior insula and ventral striatum, with anterior insula showing a U-shaped response to norm PE; positive norm PEs in ventromedial striatum versus negative norm PEs in more dorsolateral striatum; envy sensitivity negatively related to dACC; feeling variance PEs in anterior insula but not striatum.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, insula, ACC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| mOFC/vmPFC (norm prediction error) | 4 | 40 | -16 |
| mOFC/vmPFC (emoticon ratings) | 4 | 40 | -16 |
| mOFC/vmPFC ROI mask center taken from Harvey et al. (2010), not an own peak | 4 | 50 | -16 |
| Right anterior insula (variance prediction error) | 32 | 24 | -4 |
| Right striatum (variance prediction error) | 12 | 4 | -8 |
| dACC (negative norm PE beta regressed on envy coefficient) | 8 | 24 | 36 |
| Nucleus accumbens (feeling norm prediction error) | 8 | 12 | -8 |
| vmPFC (feeling norm prediction error) | 4 | 40 | -16 |
| Posterior cingulate (feeling norm prediction error) | -4 | -32 | 40 |
| Right anterior insula (feeling variance prediction error) | 40 | 20 | 0 |
| Left anterior insula (feeling variance prediction error) | -32 | 28 | 4 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adults (community sample; no history of neurological or psychiatric disorders) (18-59 years (mean 30.0, SD 8.9))

**Sample size:** N = 127 scanned (71 female; age 30.0 +/- 8.9 years, range 18-59). Training groups as stated in Methods: HM n = 31, LM n = 34, MH n = 30, ML n = 32. Imaging analyses N = 123 (4 excluded for excessive movement: 2 LM, 2 HM); subjective-rating analysis N = 122 (1 further HM subject excluded for unrecorded ratings). Group Ns are reported inconsistently across the paper: Results text gives LM n = 32 in one place and n = 34 in another, HM n = 31; Table 3 gives LM 32, ML 32, HM 29, MH 30.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper contains no dedicated limitations section. The only limitation the authors explicitly acknowledge is: "the anterior insula may respond to emotional arousal evoked by deviations from norm, which we did not assess in this study"
- they also note of prior work that Chang and Sanfey (2011) "established the subjects' expectations beforehand and did not dynamically model changes in expectations", framed as a contrast to their own approach rather than as a limitation of it.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- sample_size (MEDIUM): group Ns conflict between Methods (HM 31, LM 34, MH 30, ML 32), Results text (LM given as 32 in one sentence and 34 in another) and Table 3 (LM 32, ML 32, HM 29, MH 30); the total analyzed N = 123 is consistent. effect_size (MEDIUM): the dACC-envy correlation is r = -0.36 in the text and r = -0.39 in the Fig. 7 legend; behavioral group differences carry no effect sizes at all. coordinates_peak (MEDIUM): coordinates come from figure legends only, not an activation table, and cover only a subset of the reported clusters; no supplement exists to check. model_params (MEDIUM): the Table 2 row labeled 'Loglikelihood' (mean 8.71) is almost certainly negative log likelihood given Table 3's 'average negative log-likelihood', but the sign convention is not stated. wc_rule2 (MEDIUM): scored Partial because an alternative account (Fehr-Schmidt inequity aversion) is articulated and argued against, but never implemented or fitted. wc_rule8 (MEDIUM): scored No because only raw goodness-of-fit log likelihoods are reported, with no posterior predictive check or simulated-behavior comparison. model_mb_mf (MEDIUM): the model is Bayesian belief updating plus a static utility function, not an RL agent, so MB/MF does not apply cleanly. learning_mode_description source content (MEDIUM): the offer is simultaneously the proposer's social action and the participant's own monetary outcome, so it is coded as joint. eligibility_flag (HIGH): partners were explicitly described to subjects as new human proposers but offers were drawn from Gaussians.

---

Study ID `1c07b4d817f86b328_s1` · [Open this study on the review website](../index.html#paper/xiang2013a)
