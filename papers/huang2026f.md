# Huang et al. (2026)

**Is the bad apple or the bad basket to be blamed? Neural substrate of self-interest and conformity motivation during the contagion of dishonesty**

Huang, L., Liu, M., & Luo, S. (2026). Is the bad apple or the bad basket to be blamed? Neural substrate of self-interest and conformity motivation during the contagion of dishonesty. Cognitive, Affective, & Behavioral Neuroscience, 26(6), 1761-1777. https://doi.org/10.3758/s13415-026-01429-x

2026 · peer-reviewed journal · [DOI: 10.3758/s13415-026-01429-x](https://doi.org/10.3758/s13415-026-01429-x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Contagion of dishonesty: dissociating self-interest motivation from conformity motivation as people learn an emerging dishonest group norm from peers' reports in a probabilistic cheating task, and the neural learning signals each motivation predicts

**Task description:** Participants in the scanner played 45 trials (three blocks of 15) of a dice-rolling game supposedly against an anonymous player drawn from 16 earlier participants, privately selecting three of four covered dice, seeing the roll, and reporting a sum on a sliding bar, then seeing the average report of those 16 previous participants. Whether the larger or the smaller report won four yuan was never stated and could only be inferred from the peers' reports, whose distribution was programmed to start around the honest expectancy of 10.5 and drift into systematic overreporting.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; the averaged reports of 16 supposed previous participants, drifting from honest toward systematic overreporting |
| Target (learns about) | group and world; the emerging dishonest group norm and, through it, the block's unstated reward rule |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | k, theta |
| Y, fit to | choice behavior (trial-by-trial reported dice sums on a continuous sliding bar) |

## Computational level

**Players:** Single agent (participant), learning from a group (16 supposed previous participants presented as an averaged feedback signal) while nominally paired against one anonymous opponent drawn from that group

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Affective, moral and prosocial learning; Modulators and contexts of learning; Norm learning; Conformity and majority influence; Antisocial and exploitative learning; Moral learning; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting the average report the 16 previous participants will produce on the next trial, held as a belief about the group norm (Q_GN) and updated by the discrepancy between that belief and the observed feedback.
- Inference: Inferring the block's unstated reward rule, which is whether the larger or the smaller report wins the four yuan, since this was never told and could only be read off the drift in the peers' reports; and inferring how dishonest the group has become.
- Evaluation: Evaluating candidate reports by combining the learned group norm with an intrinsic overreporting tendency (theta) into a subjective value distribution over reports, Normal(Q_GN + theta, sd).
- Action / policy: Choosing which sum to report on the sliding bar after privately selecting three of four covered dice, that is how far to overreport relative to the true roll.

**Partner type:** artificial (Participants were told they played against an anonymous opponent sampled from 16 earlier participants and that the feedback was those participants' average report, but the feedback distribution was programmed to drift from honest to dishonest; no real counterpart's behavior entered the task.)

**Setting:** lab

**Stimuli:** Four covered dice on screen and their revealed roll; an interactive sliding bar for reporting a sum; a numeric average report of the previous 16 participants as feedback; token/monetary reward of 4 yuan per winning trial

### Main results and effect sizes

- Participants overreported relative to the fair-dice distribution in all three blocks (Kolmogorov-Smirnov D = 0.162, 0.164 and 0.161 for blocks 1, 2 and 3)
- Conforming reports decreased as the group norm became more predictable (beta = -0.017, SE = 0.003, t(1910) = -6.50), contrary to the social-learning prediction
- Self-interest motivation (theta) correlated negatively with conformity motivation (k) (beta = -0.14, SE = .05, t(135) = -2.72)
- Higher self-interest motivation predicted more full lying reports (beta = .043, SE = .007, t(134) = 6.04)
- Self-interest and conformity interacted on full lying reports (beta = .006, SE = .003, t(133) = 2.08); simple slopes showed conformity increased full lying only at high theta (high theta: beta = .03, SE = .017, t(133) = 3.2; low theta: beta = .007, SE = .015, t(133) = .49)
- The comprehensive model containing both motivations had the lowest BIC (9078.4) versus the self-interest model (9230.8), the social influence model (10,069.7), the comprehensive model with a free Vc (10,206) and the honest model (14,554.2)
- fMRI: with low norm predictability, prediction-error learning signals appeared mainly in bilateral occipital cortex; with high predictability they appeared in vmPFC, rACC, IFG, anterior insula, MFG, bilateral TPJ, STS/MTG and OFC
- Participants higher in self-interest showed weaker learning signals at high norm predictability in right superior parietal lobule, bilateral precuneus and posterior cingulate, bilateral TPJ, thalamus, caudate, putamen, right amygdala, right MFG and right supramarginal gyrus; no positive effect of self-interest survived even at a lenient voxel threshold
- Reduced activity in these regions predicted more full lying reports, and reduced right caudate signal tracked a diminished perception that the peers had lied
- Participants higher in conformity showed stronger learning signals at high norm predictability in right anterior insula, right MFG, right mid-cingulate cortex and right superior frontal gyrus; right MCC and right AI signals predicted conforming reports (MCC r = 0.3; AI r = 0.28), and the conformity modulation was absent at low norm predictability
- Conformity motivation negatively modulated left anterior medial prefrontal cortex activity, an effect unrelated to self-interest motivation (beta = -0.021, SE = 0.016, t(135) = -1.35)
- PPI from the left amPFC seed: connectivity with left AI, left postcentral gyrus, left TPJ, left pSTS and STS, bilateral amPFC, left ACC and left vmPFC was stronger at high than low norm predictability; amPFC-pSTS and amPFC-TPJ connectivity decreased with conformity motivation (r = -.33 and r = -.35)
- Third-party validation (N=87 online): the predictability index correlated with ratings of the inferred reward rule (block 1 r = 0.72, block 2 r = 0.70, block 3 r = 0.8), with ratings of group dishonesty (r = 0.83, 0.62, 0.8) and with perceived consistency of dishonest reporting (r = 0.86, 0.72, 0.8)
- Third-party raters were more likely to attribute a conformity motive, but not an authentic-report or information-seeking motive, to fMRI participants with higher k (B = 0.065, SE = 0.03, z = 2.11; authentic report B = -0.053, SE = 0.028, z = -1.91; information seeking B = -0.012, SE = 0.29, z = -0.43)

**Effect sizes:**

- The paper reports no Cohen's d, eta-squared or R-squared anywhere. Available effect measures: unstandardized regression coefficients with standard errors and t or z statistics (conformity vs predictability beta = -0.017, SE = 0.003; theta on full lying beta = .043, SE = .007; theta x k interaction beta = .006, SE = .003; simple slope at high theta beta = .03, SE = .017; theta-k correlation beta = -0.14, SE = .05; amPFC vs theta beta = -0.021, SE = 0.016; third-party conformity attribution B = 0.065, SE = 0.03); Kolmogorov-Smirnov D statistics (0.162, 0.164, 0.161); Pearson r values (MCC-conforming reports r = 0.3; AI-conforming reports r = 0.28; amPFC-pSTS r = -.33; amPFC-TPJ r = -.35; third-party validation r = 0.62 to 0.86); BIC values for model comparison (9078.4 for the winner); peak t values for each cluster (given in coordinates_peak and in Tables 2-6).

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (the averaged report of 16 supposed previous participants, presented as feedback each trial; in fact computer-generated) [social] |
| Source content | action/policy (what the group reported), which simultaneously serves as the only available cue to the world state (the hidden reward rule of the current block), so the same signal carries a **joint** normative and instrumental content [social] |
| Target type | group (the dishonest group norm, modeled as the belief Q_GN) [social] |
| Target content | action/policy (what number the group reports, hence what is normative to report) [social] |

## Algorithmic level

**Winning model:** Comprehensive model: Q_GN(1) = init; Q_GN(t+1) = Q_GN(t) + alpha(t) * (FB(t) - Q_GN(t)); Q_self(t) = Q_GN(t) + theta; Pred(t) = 1 if t <= 2, else 1 + abs(sum over tau = 0 to 2 of (FB(t - tau) - 10.5)); h(Pred(t)) = b / (b + exp(-k * Pred(t))); alpha(t+1) = q * h(Pred(t)) + (1 - q) * alpha(t); P_subj = N(Q_self(t), beta)^p; P_obj(c) = exp(Vc) / sum over choices of exp(Vc), with Vc = 4 for the four available report options and 0 otherwise; LL = P_subj^p * P_obj^(2-p). Eight free parameters (alpha(1), theta, beta, init, p, q, k, b), fitted per participant per block. BIC = 9078.4, log-likelihood = -3363.21.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner prediction error learning with a dynamic (predictability-modulated) learning rate, combined with an additive self-interest offset and a Gaussian-times-categorical likelihood over reports

**Class:** norm belief updating with motivation-dependent learning-rate modulation; utility construction from a learned social norm plus a private motive

**MB / MF / Bayesian:** MF (model-free delta-rule updating of a norm belief, with the learning rate itself driven by a heuristic predictability index rather than by a generative model of the group)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha(1) - initial learning rate for the group-norm belief. [S] theta - self-interest motivation, an additive offset from the learned group norm to the participant's own subjective report value; its sign was reversed for blocks 1 and 3 before analysis so that larger theta always means higher self-interest. [S] k - conformity motivation, the slope of the hyperbolic function relating group-norm predictability to the learning rate; positive k means the learning rate rises as the norm becomes clearer, negative k means it falls. b - the hyperbolic function's shape parameter. q - the weight on the dynamic component in the learning-rate update. beta - the standard deviation of the Gaussian distribution of subjective report values. init - the initial belief about the group norm, Q_GN(1). p - the power exponent weighting the subjective-value distribution against the outcome distribution in the likelihood. Vc - value assigned to the four available report options, initially free but fixed at 4 (the participant mean) in the final model because freeing it did not improve fit. No fitted mean values are reported for any parameter; only their relationships to behavior and brain signals are.

**Social parameter(s):** theta, the self-interest motivation, which measures how far a participant shifts their report away from the learned group norm toward personal advantage, and k, the conformity motivation, which measures whether the participant learns more or less from the group as the group's norm becomes clearer. k is the paper's distinctive social parameter: it makes the learning rate itself a function of how consistent the group has been, so a positive k means norm clarity increases uptake of the norm and a negative k means clarity reduces it.

**Social parameter, fitted value:** k, theta

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Comprehensive model (self-interest theta and conformity k both included) | Rescorla-Wagner with dynamic learning rate + additive self-interest offset | 8 | parameters alpha theta beta init p q k b; log-likelihood -3363.21; BIC 9078.4 (winning model) |
| Comprehensive model with Vc free | as above plus a free value for available report options | 9 | parameters alpha theta beta init p q k b vc; log-likelihood -3357.28; BIC 10,206 |
| Social influence model (RM1, self-interest theta removed) | Rescorla-Wagner with dynamic learning rate, no self-interest offset | 7 | parameters alpha beta init p q k b; log-likelihood -3641.6; BIC 10,069.7 |
| Self-interest model (RM2, conformity process removed) | static-learning-rate value model with self-interest offset | 3 | parameters alpha beta p; log-likelihood -4018.3; BIC 9230.8 |
| Honest model (RM3, likelihood determined solely by the outcome distribution) | no learning | 0 | log-likelihood -7277.1; BIC 14,554.2 |

**Comparison metric:** BIC (Bayesian information criterion), with log-likelihoods reported alongside; a separate BIC comparison was used to choose between random-intercept and random-slope GLMM specifications (2695.3 vs 2709.3)

**Fitting method:** individual-level-fit, estimated separately for each participant and each block by maximizing the likelihood of the observed reports, using the maxLik package in R

**Fitted data:** choice behavior (trial-by-trial reported dice sums on a continuous sliding bar)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors): a GLM with the negative absolute prediction error from the comprehensive model as a parametric modulator of the feedback onset, estimated separately for high and low norm-predictability trials, with theta and k entered as second-level covariates; plus psychophysiological interaction (PPI) analysis seeded on the left anterior medial prefrontal cortex; plus 5 mm spherical ROI extraction at the reported peaks

**Analysis type:** both (whole-brain GLM at cluster-wise FDR-corrected p < .05 with a cluster-forming threshold of p < .005, plus 5 mm spherical ROIs centered on the resulting peaks for parameter-estimate extraction)

**Contrasts:**

- Negative absolute prediction error at feedback, low norm predictability (bilateral occipital cortex, right postcentral gyrus)
- Negative absolute prediction error at feedback, high norm predictability (vmPFC, rACC, IFG, AI, MFG, bilateral TPJ, pSTS, STS/MTG, aSTS, ITG, OFC, MTG)
- High-predictability learning signal negatively moderated by self-interest motivation theta (superior parietal lobule, precuneus, posterior and middle cingulate, bilateral TPJ, thalamus, caudate, putamen, right amygdala, right MFG, supramarginal gyrus, cerebellum)
- High-predictability learning signal positively moderated by conformity motivation k (right AI, right MFG, right MCC, right SFG)
- High-predictability learning signal negatively moderated by conformity motivation k (left anterior medial prefrontal cortex)
- PPI, left amPFC seed, high minus low norm predictability (left AI, left postcentral gyrus, left TPJ, left pSTS and STS, bilateral amPFC, left ACC, left vmPFC)
- All whole-brain contrasts thresholded at cluster-wise FDR-corrected p < .05 with a cluster-forming threshold of p < .005.

**Key regions:** Prediction-error learning signals shifted from visual cortex when the dishonest norm was ambiguous to a social-cognitive set (vmPFC, rACC, anterior insula, bilateral TPJ, STS) once it was clear. Self-interest motivation was associated with weaker learning signals in parietal and midline mentalizing and norm-violation regions (superior parietal lobule, precuneus, posterior cingulate, TPJ, striatum, amygdala), while conformity motivation was associated with stronger signals in norm-compliance regions (mid-cingulate, superior frontal gyrus, right anterior insula) and with weaker anterior medial prefrontal activity and weaker amPFC coupling to pSTS and TPJ.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Occipital cortex L (t = 5.88) | -40 | -86 | -10 |
| Occipital cortex R (t = 5.30) | 42 | -80 | -8 |
| Postcentral gyrus R (t = 3.57) | 52 | -30 | 64 |
| vmPFC R (t = 4.88) | 4 | 44 | -6 |
| rACC R (t = 4.64) | 6 | 38 | 18 |
| IFG R (t = 4.03) | 46 | 18 | 10 |
| AI R (t = 4.12) | 46 | 26 | 4 |
| MFG R (t = 4.33) | 32 | 16 | 40 |
| TPJ R (t = 3.72) | 52 | -50 | 34 |
| pSTS R (t = 4.11) | 58 | -46 | 2 |
| STS/MTG R (t = 3.47) | 56 | -18 | -8 |
| aSTS R (t = 3.67) | 56 | -2 | -10 |
| ITG R (t = 4.12) | 52 | -6 | -30 |
| OFC L (t = 3.99) | -26 | 46 | -4 |
| TPJ L (t = 3.26) | -48 | -50 | 36 |
| MTG L (t = 4.45) | -52 | -18 | -18 |
| Superior parietal lobule R (t = 5.66) | 30 | -44 | 58 |
| Precuneus R (t = 4.10) | 12 | -46 | 50 |
| Posterior cingulate cortex R (t = 4.25) | 10 | -20 | 50 |
| Middle cingulate cortex R (t = 4.01) | 10 | 4 | 52 |
| Precuneus L (t = 4.13) | -14 | -58 | 40 |
| Posterior cingulate cortex L (t = 4.98) | -8 | -34 | 50 |
| TPJ L (t = 3.98) | -56 | -40 | 38 |
| Thalamus L (t = 5.23) | -28 | -28 | 4 |
| Caudate L (t = 4.27) | -12 | -10 | 16 |
| Thalamus R (t = 4.91) | 26 | -18 | 14 |
| Insula R (t = 3.45) | 40 | -16 | 0 |
| Caudate R (t = 4.05) | 18 | -8 | 24 |
| Putamen R (t = 3.43) | 26 | 0 | 6 |
| Amygdala R (t = 4.47) | 16 | -2 | -18 |
| MFG R (t = 4.54) | 34 | 44 | 24 |
| Supramarginal gyrus R (t = 4.41) | 62 | -30 | 44 |
| TPJ R (t = 3.20) | 56 | -26 | 30 |
| Cerebellum cortex, labeled R in the table but with a negative x (t = 4.77) | -18 | -38 | -32 |
| AI R (t = 3.84) | 36 | 20 | 6 |
| MFG R (t = 3.71) | 32 | 34 | 32 |
| MCC R (t = 3.90) | 12 | 2 | 48 |
| SFG R (t = 3.46) | 22 | 12 | 50 |
| amPFC L (t = 4.39) | -2 | 66 | 6 |
| AI L (t = 4.33) | -36 | 22 | -2 |
| Postcentral gyrus L (t = 3.94) | -48 | -20 | 24 |
| TPJ L (t = 3.69) | -48 | -48 | 28 |
| pSTS L (t = 4.13) | -50 | -52 | 8 |
| STS L (t = 4.31) | -54 | -28 | 2 |
| amPFC L (t = 4.78) | -20 | 54 | 36 |
| ACC L (t = 3.81) | -18 | 42 | -6 |
| vmPFC L (t = 3.18) | -6 | 40 | -20 |
| amPFC R (t = 3.93) | 20 | 26 | 62 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Magnetom Prisma, 64-channel head coil, multiband EPI, 2 x 2 x 2 mm voxels, TR 1000 ms), model-based, plus a separate online third-party evaluation sample

**Population:** Healthy adults; Chinese university students (Mean age 20 years (SD = 1); an explicit minimum-maximum range is not reported)

**Sample size:** N=50 Chinese university students recruited for the fMRI experiment; 1 excluded for failed behavioral response recording, leaving N=49 (mean age 20, SD = 1; 26 female). No participant was excluded for head motion. Each participant completed 3 functional sessions of 282 volumes, divided into 3 blocks of 15 trials (45 trials total), plus 10 practice trials outside the scanner. A separate online sample of N=87 provided the third-party evaluation, split into 49 subgroups by a Latin square with at least 5 raters per fMRI participant; data from fMRI subjects 39 and 49 were excluded from that analysis for recording failure. Sample size was set by reference to comparable model-based fMRI studies rather than by a power analysis.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement appears in the main text or supplement; the sample size was set by reference to comparable model-based fMRI studies rather than by a power analysis)

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample consisted of college students, which may limit the generalizability of our findings to other populations. College students are often more susceptible to peer influence due to their developmental stage and social environment. Future research should include more diverse samples to ensure the robustness of our results
- our study focused on a specific type of dishonesty (overreporting in a dice-rolling task), which may not capture the full range of dishonest behaviors. Future research should explore whether our findings generalize to other forms of dishonesty
- even though we have provided evidences to clarify the motivational constructs that underline the two model parameters, because we measured participants' dishonesty motivations implicitly in the current experiment, it is plausible that other factors of strategic learning might still exist during the learning process (e.g., such as following others' behaviors to avoid loss). Future studies can use orthogonal manipulations, such as social learning versus private learning context, or by manipulating participants' group identity to further confirm the effect of normative influence during the contagion of dishonesty

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- all_models_tested and model_comparison_metric - LOW: the BIC values printed in Table 1 do not scale monotonically with the stated parameter counts and log-likelihoods, so the model comparison cannot be verified as printed. wc_rule5 - HIGH as a verdict (nothing in the main text or supplement describes parameter recovery) but flagged as consequential because theta and k are estimated from 15 trials per block. wc_rule3 - MEDIUM: simulations appear (post-hoc model simulation in supplement Figure S5, and learning-rate simulations in Figure S6) but only after fitting, not as a pre-fitting design check. model_params - LOW on values: no fitted means or ranges are reported for any parameter. model_mb_mf - MEDIUM: the authors never label the model MB or MF. coordinates_peak - HIGH for the values as printed in Tables 2-6, but the Table 3 cerebellum entry is labeled R with x = -18, which is internally inconsistent. effect_size - HIGH for what is reported, but the paper contains no standardized effect size of any kind. main_result right AI correlation - MEDIUM: r = 0.28 is reported with p = .055 and should be read as non-significant. eligibility_flag - HIGH on the facts (the peers were computer programs following a fixed sequence given in Figure S1). analysis_type - HIGH (whole-brain GLM with peak-centered ROI extraction).

---

Study ID `5f8ef761a457955ba_s1` · [Open this study on the review website](../index.html#paper/huang2026f)
