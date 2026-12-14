# Suzuki et al. (2016)

**Behavioral contagion during learning about another agent's risk-preferences acts on the neural representation of decision-risk**

Suzuki, S., Jensen, E. L. S., Bossaerts, P., & O'Doherty, J. P. (2016). Behavioral contagion during learning about another agent's risk-preferences acts on the neural representation of decision-risk. Proceedings of the National Academy of Sciences, 113(14), 3755-3760. https://doi.org/10.1073/pnas.1600092113

2016 · peer-reviewed journal · [DOI: 10.1073/pnas.1600092113](https://doi.org/10.1073/pnas.1600092113)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 11

Tags: fMRI, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Watching someone else gamble shifts your own risk preference toward theirs, and model comparison locates the shift in the risk preference itself rather than in probability weighting, a constant utility bias or a choice bias. The contagion was not a by-product of the incentivized prediction task and occurred with computer as well as human observees, with decision risk encoded in caudate.

**Research question (LLM generated):** Whether observing another agent's choices shifts one's own attitude to risk by changing how decision risk is represented.

**Study focus (LLM generated):** Social influence learning / behavioral contagion of risk-preference: how observing and learning about another agent's risk-related choices shifts one's own risk-preference, and how the other agent's risk-preference is learned (Bayesian belief updating with one's own preference as the prior). Trait inference about another's risk attitude combined with contagion onto the self.

**Task description:** Participants repeatedly chose between a risky gamble (probability and magnitude shown as a pie chart) and a sure \$10 (Self trials) across five sessions; in Sessions 2 and 4 they also observed the accept/reject choices of another person (the observee, actually a computer algorithm presented as a real previous participant, one risk-averse and one risk-seeking) and predicted the observee's choices on other gambles for a \$10 bonus. Gamble outcomes were never revealed trial by trial; one Self choice and one prediction were randomly selected and paid at the end.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (observee); observed accept/reject choices on described risky gambles, no outcome feedback |
| Target (learns about) | other's risk-preference (alpha_O, a latent trait); secondarily own risk-preference (shifted by contagion) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | prior variance over alpha_O, beta_O, beta_S (Session 2 self-projection model; prior mean fixed at own α) |
| Y, fit to | choice behavior (Self-trial accept/reject choices for the risk-preference models; Predict-trial predictions of the observee's choice for the Bayesian learning models) |

## Computational level

**Players:** Single agent (participant), multi-target (2 observees, one per social session: one risk-averse, one risk-seeking; order counterbalanced). No interaction: the participant observes and predicts but never affects the observee.

**Agent constellation:** Dyadic-observation (Manifest players/task_description were blank, so coded from full text: participants alternated Self trials (own gambles) with Observe/Predict trials involving a single confederate ('observee') per session (a different one in session 2 vs. 4); the observee's pre-recorded choices do not respond to the participant, so this is one-way observation of a single other agent.)

**Topic (LLM generated):** Mentalizing and social inference; Preference learning; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting on Predict trials whether the observee will accept or reject the currently displayed gamble.
- Inference: Inferring the observee's risk preference (risk-seeking versus risk-averse attitude) from their sequence of observed accept/reject choices over gambles varying in probability and magnitude.
- Evaluation: Valuing the gamble on Self trials by its risk (reward variance, encoded in caudate) and expected value (frontoparietal/mPFC), with the risk representation itself shifted by what has been learned about the observee.

**Partner type:** artificial (Participants were told the observed choices had been recorded from a real person in a previous experiment; in fact the two 'observees' (one risk-averse, one risk-seeking) were computer algorithms. A separate follow-up behavioral experiment explicitly compared a human and a computer observee and found contagion for both.)

**Setting:** lab

**Stimuli:** Pie charts showing reward probability (green area) and magnitude (digits) of monetary gambles vs a sure \$10; back-view photographs of two male observees; yellow frame highlighting the chosen/observed option; no outcome feedback.

### Main results and effect sizes

- Behavioral contagion: participants' risk-preference (proportion of gambles accepted relative to a risk-neutral agent) shifted toward the observee's; the degree of contagion (sum of the shifts after Sessions 2 and 4) was significantly positive (P < 0.01, n = 24), significant for both the risk-averse and the risk-seeking observee (P < 0.01 each), and replicated in an independent behavioral sample (n = 12, P < 0.01).
- Contagion was not correlated with prediction accuracy on Predict trials (P > 0.05); no evidence that participants became more rational across sessions (ANOVA P = 0.59 for choosing risk-free gambles; P = 0.18 for risk-neutrality) or regressed to baseline (P = 0.30, P = 0.47).
- Model comparison of static choice models (per-participant, BIC-based Bayesian model selection): a model with session-varying risk-preference and a common probability-weighting parameter beat the reverse (exceedance probability 0.94 with mean-variance utility, 0.99 with exponential utility); session-varying risk-preference also beat session-varying utility bias (0.99 / 1.00) and session-varying choice-probability bias (0.98 / 1.00).
- Contagion was present for both a human and a computer observee in a separate behavioral experiment (n = 11; P < 0.01 for both sessions; no difference between sessions, P = 0.20).
- Learning about the observee: prediction accuracy rose over Observe/Predict blocks and post-experiment ratings distinguished the risk-averse from the risk-seeking observee (P < 0.01); learning was faster when the participant's own preference was congruent with the observee's.
- Fixed-effects model comparison on aggregated prediction data (Table S2): Session 2 best fit by a Bayesian (self-projection) model whose prior mean is the participant's own risk-preference (BIC 477 vs 488 for the Bayesian model with free prior mean, 595 Random, 599 Fixed Probability); Session 4 best fit by a Bayesian (self-projection + carry-over) model (BIC 407 vs 429 carry-over, 437 Bayesian, 446 self-projection, 591 Random, 597 Fixed Probability).
- fMRI: gamble risk (SD of reward) at the time of self-decision correlated with BOLD in the caudate nucleus (bilateral head, left tail; P < 0.05 whole-brain cluster-level FWE; right caudate also voxel-level FWE); the effect survived inclusion of response time, decision and motor covariates (anatomical caudate ROI P < 0.05; whole-brain at P < 0.005 uncorrected, k > 45).
- The neural risk effect in the caudate covaried with the behavioral risk-preference across sessions (within-participant regression slope significantly positive, P < 0.01; same with Sessions 1, 3, 5 only); a whole-brain search for this covariation found only the caudate. Expected value (mPFC, PCC/TPJ/IPL, visual cortex, insula, precentral gyrus, IFG, IPL), utility, reward probability, magnitude and squared magnitude signals did not covary with the behavioral shift (P > 0.05 for all clusters).
- Belief updating about the observee's risk-preference (KL divergence between posterior and prior from the winning Bayesian model) at confirmation in Observe trials correlated with BOLD in bilateral dlPFC, bilateral IPL, dmPFC, left insula and V1 (P < 0.05 whole-brain cluster-level FWE; right dlPFC also voxel-level FWE), robust to observee response time, decision and motor covariates (GLM V-2).
- PPI: dlPFC-caudate coupling at the time of self-decision correlated with the degree of behavioral contagion across participants (Spearman rho = 0.38, P = 0.035; robust to partial correlation, jackknife outlier removal, and separate left/right dlPFC seeds); the PPI effect was negative in low-contagion participants and near zero in high-contagion participants; main effect of dlPFC activity positive (P < 0.01).

**Effect sizes:**

- PPI dlPFC-caudate coupling vs degree of contagion: Spearman rho = 0.38 (n = 24)
- Bayesian model selection exceedance probabilities for session-varying risk-preference vs session-varying probability weighting: 0.94 (mean-variance utility), 0.99 (exponential utility); vs session-varying utility bias: 0.99 / 1.00; vs session-varying choice-probability bias: 0.98 / 1.00
- Learning-model BIC (fixed effects, aggregated data): Session 2 winner 477 vs next best 488; Session 4 winner 407 vs next best 429
- Cross-correlations of the three risk-preference measures (rho, alpha, P(gamble)): r > 0.94 for all sessions
- Peak t statistics for fMRI clusters: caudate head t = 6.26, caudate tail t = 4.21; right dlPFC t = 6.70, left dlPFC t = 5.16, left IPL t = 5.94, dmPFC t = 5.38
- No Cohen's d, eta-squared or standardized betas reported for the behavioral contagion effect; only P values are given for the one-sample tests, ANOVAs and the within-participant regression slope

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the observee, one per session; two observees in total) [social] |
| Source content | action/policy (the observee's accept/reject choices on described gambles; no outcomes are shown) [social] |
| Target type | other (the observee); secondary target: self (own risk-preference, which is altered by contagion) [social] |
| Target content | state (mental state; the observee's risk-preference trait, alpha_O); secondary content (non-social): own risk-preference (alpha) as expressed in Self-trial choices [social] |

## Algorithmic level

**Winning model:** Bayesian (self-projection) learner, Session 2: p'(alpha_O) proportional to p(alpha_O) * p_O(C_O | alpha_O), with p_O(C_O = gamble | alpha_O) = 1/(1 + exp(-beta_O (E(X) + alpha_O V(X) - 10))); normal prior over alpha_O with mean fixed at the participant's own alpha from the previous session and free variance; prediction p_S(C_S = gamble) = 1/(1 + exp(-beta_S (p_O(gamble) - p_O(sure)))) (3 free params: prior variance, beta_O, beta_S). Session 4: Bayesian (self-projection + carry-over), prior mean = weighted sum of own alpha and the Session-2 posterior mean, weight free (4 params). Static choice model: mean-variance utility U(X) = E(X) + alpha V(X) with E = p r, V = r^2 p(1-p), softmax with beta; per-session alpha.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (normal prior over the observee's mean-variance risk-preference parameter, likelihood from a softmax mean-variance utility model of the observee's choice); static choice models are mean-variance and exponential utility functions with softmax

**Class:** belief updating / inverse inference of another agent's preference (trait inference), with self-projection (own preference as prior); utility maximisation for the participant's own choices

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning Bayesian (self-projection) model, Session 2 (3 free parameters): variance of the normal prior over the observee's risk-preference alpha_O [S]; beta_O, stochasticity of the observee's choice in the learner's internal model of the observee [S]; beta_S, stochasticity of the participant's prediction. Prior mean fixed (not free) at the participant's own alpha from Session 1 [S]. Winning Bayesian (self-projection + carry-over) model, Session 4 (4 free parameters): the same three plus w, the weight of own risk-preference (Session 3) vs the Session-2 posterior mean in the prior mean [S]. Static choice model: alpha (risk-preference; negative = averse, positive = seeking; per session), beta (choice stochasticity), and in the control models gamma (probability weighting), delta (utility bias) or delta in [-1, 1] (choice-probability bias); exponential-utility alternative rho (< 1 averse, > 1 seeking). Fitted values: NOT reported for any parameter (Table S2 reports only -LL, number of parameters and BIC; Fig. 1C and Fig. S1F show risk-preference distributions graphically only). Observee generative parameters: risk-averse alpha = -0.013, beta = 5; risk-seeking alpha = 0.03, beta = 5.

**Update rule (LLM generated):**

```text
SI Text 5 'Bayesian Learning Models' (Supplement p. 3-4 of 9): p′(α_O) ∝ p(α_O) p_O(C_O | α_O), 'where C_O and p_O denote the observee's choice and the choice probability, respectively'; p_O(C_O = gamble | α_O) = 1/{1 + exp[−β_O (U(gamble) − U(sure))]} = 1/{1 + exp[−β_O (E(X) + α_O V(X) − 10)]}; prediction: p_O(C_O) = ∫ p_O(C_O | α_O) p(α_O) dα_O; p_S(C_S = gamble) = 1/{1 + exp[−β_S (p_O(C_O = gamble) − p_O(C_O = sure))]}
```

**Social term (LLM generated):**

```text
SI Text 5 (Supplement p. 4): 'At the beginning of each session, we assume that the Bayesian learner has a normally distributed prior belief about the observee's risk-preference, α_O ... in the Bayesian (self-projection) model, the mean of the prior is extracted from the participant's own risk-preference in the last session (i.e., Session 1 for Session 2; and Session 3 for Session 4), whereas the variance is a free parameter'; 'In the Bayesian (carry-over + self-projection) model, the mean prior is a weighted sum of the participant's own risk-preference and the mean of the posterior in Session 2, where the weight is a free parameter' (prose; no separate equation)
```

**Social parameter(s):** Prior over the observee's risk-preference alpha_O, with the prior mean anchored to the participant's own risk-preference (self-projection); in Session 4 the weight w between own preference and the carried-over Session-2 posterior. The update signal D_KL(posterior || prior) derived from this model is the neural regressor for learning about the other. The behavioral contagion measure (change in own risk-preference, Delta = Delta_2 + Delta_4, or change in fitted per-session alpha) is the social outcome variable rather than a model parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random Prediction (null) | null | 0 | BIC 595 (S2), 591 (S4); -LL 297/295 |
| Fixed Probability (null; observee accepts with a fixed probability) | null | 1 | BIC 599 (S2), 597 (S4); -LL 296/295 |
| Bayesian (simple; free prior mean and variance) | Bayesian belief updating | 4 | BIC 488 (S2), 437 (S4); -LL 232/206 |
| Bayesian (self-projection; prior mean = own risk-preference in previous session) - WINNER Session 2 | Bayesian belief updating | 3 | BIC 477 (S2), 446 (S4); -LL 229/214 |
| Bayesian (carry-over; prior mean = Session-2 posterior mean) - Session 4 only | Bayesian belief updating | 3 | BIC 429 (S4); -LL 206 |
| Bayesian (self-projection + carry-over; prior mean = weighted sum of own preference and Session-2 posterior) - WINNER Session 4 | Bayesian belief updating | 4 | BIC 407 (S4); -LL 191 |
| Static: session-varying risk-preference alpha + common probability weighting gamma (mean-variance and exponential utility versions) - WINNER vs varying gamma | mean-variance / exponential utility with softmax and Prelec-type probability weighting pi(p) = 1/exp((log(1/p))^gamma) | not stated (5 session-specific alphas + gamma + beta implied) | BMS exceedance probability 0.94 (MV), 0.99 (exponential) |
| Static: session-varying probability weighting gamma + common alpha | utility with probability weighting | not stated | BMS exceedance probability 0.06 / 0.01 |
| Static: session-varying alpha + common utility bias delta (U = E + alpha V + delta; exponential version equivalent to the OCU model of Chung et al. 2015) - WINNER vs varying delta | utility with additive bias | not stated | BMS exceedance probability 0.99 (MV), 1.00 (exponential) |
| Static: session-varying utility bias delta + common alpha | utility with additive bias | not stated | BMS exceedance probability 0.01 / 0.00 |
| Static: session-varying alpha + common choice-probability bias delta (parametric approach-avoidance model of Rutledge et al. 2015) - WINNER vs varying delta | utility with choice-probability bias | not stated | BMS exceedance probability 0.98 (MV), 1.00 (exponential) |
| Static: session-varying choice-probability bias delta + common alpha | utility with choice-probability bias | not stated | BMS exceedance probability 0.02 / 0.00 |

**Comparison metric:** BIC (log model evidence approximated by BIC; fixed-effects fit to aggregated prediction data for the Bayesian learning models); Bayesian model selection exceedance probabilities (Stephan et al. 2009) over per-participant BIC for the static risk-preference vs probability-weighting / bias models

**Fitting method:** individual-level-fit (maximum likelihood) for the static utility/risk-preference models; group-level-fit (fixed-effects maximum likelihood on the data aggregated across all participants, justified by the small number of Predict trials) for the Bayesian learning models

**Fitted data:** choice behavior (Self-trial accept/reject choices for the risk-preference models; Predict-trial predictions of the observee's choice for the Bayesian learning models)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: risk and expected value of the gamble at decision in GLM I; probability and magnitude in GLM II; mean-variance utility in GLM III; squared magnitude and p(1-p) in GLM IV; model-derived KL-divergence belief update at Observe-trial confirmation in GLM V) plus PPI (dlPFC seed x Self-decision boxcar, on the caudate)

**Analysis type:** both (primary analyses whole-brain, P < 0.05 cluster-level FWE with k = 63 at voxel P < 0.005 estimated by AFNI AlphaSim; robustness check on an anatomically defined AAL caudate ROI; PPI with an 8 mm sphere seed at the dlPFC peak from GLM V)

**Contrasts:**

- GLM I: parametric effect of gamble risk (SD of reward) at Self decision (caudate
- P < 0.05 whole-brain cluster-level FWE, right caudate voxel-level FWE)
- GLM I: parametric effect of expected value at Self decision (visual cortex, PCC/TPJ/IPL, mPFC, left insula, right precentral, right IFG, left IPL)
- GLM I-2: risk effect with response time, decision and motor covariates (anatomical caudate ROI P < 0.05
- whole-brain P < 0.005 unc., k > 45)
- Session-wise caudate risk beta regressed on behavioral risk-preference across sessions (slope > 0, P < 0.01)
- whole-brain search for the same covariation (caudate only)
- GLM II / III / IV: probability, magnitude, utility, squared magnitude, uncertainty regressors
- none covaried with the behavioral shift (P > 0.05)
- GLM V: parametric effect of D_KL (posterior vs prior over alpha_O) at confirmation in Observe trials (bilateral dlPFC, bilateral IPL, dmPFC, left insula, V1
- P < 0.05 cluster-level FWE
- right dlPFC voxel-level FWE)
- GLM V-2 adds observee RT, decision and motor covariates
- PPI: dlPFC (8 mm sphere at the GLM V peak) x Self-decision interaction on caudate, correlated across participants with degree of contagion (Spearman rho = 0.38)

**Key regions:** Decision-risk encoded in the caudate nucleus (bilateral head, left tail), and the caudate risk signal tracks the session-by-session shift in risk-preference; expected value in mPFC, PCC/TPJ/IPL and other frontoparietal regions but unaffected by the shift; belief updating about the observee's risk-preference in bilateral dlPFC, dmPFC and bilateral IPL (plus left insula, V1); dlPFC-caudate functional coupling at self-decision indexes susceptibility to contagion.

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, hippocampus, insula, vmPFC, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Caudate (head), bilateral, BA n/a | 9 | 20 | 7 |
| Caudate (tail), left | -27 | -37 | 4 |
| Visual cortex, bilateral (BA 17/18/19) | -6 | -70 | 16 |
| PCC/TPJ/IPL, bilateral (BA 23/39/40) | 9 | -40 | 37 |
| mPFC, bilateral (BA 8/9/10/32) | -12 | 41 | 40 |
| Insula, left (BA 13) | -33 | 11 | -8 |
| Precentral gyrus, right (BA 4) | 51 | -19 | 46 |
| IFG, right (BA 47) | 27 | 29 | -11 |
| IPL, left (BA 40) | -30 | -43 | 40 |
| dlPFC, right (BA 9) | 54 | 17 | 34 |
| dlPFC, left (BA 9) | -45 | 8 | 34 |
| IPL, left (BA 40) | -36 | -52 | 40 |
| IPL, right (BA 40) | 42 | -49 | 43 |
| dmPFC (BA 8; table lists hemisphere as R although x = -3) | -3 | 35 | 49 |
| Insula, left (BA 13) | -30 | 20 | -5 |
| V1, left (BA 17) | -12 | -76 | 13 |

## Study methodology, limitations and future directions

**Study design:** experiment (observing a risk-averse vs risk-seeking observee's choices across sessions (contagion of risk-preference))

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Tim Trio; model-based fMRI) with computational modeling of choice and prediction behavior; plus two behavioral-only samples reported in the SI (independent replication n = 12; human-vs-computer observee experiment n = 11)

**Population:** healthy adults (recruited from the general population; preassessed to exclude any history of neurological/psychiatric illness; no clinical group) (22-38 years (mean 29.50, SD 4.85) for the 24 analyzed fMRI participants)

**Sample size:** fMRI sample: 26 recruited (11 female; ages 22-38, mean 29.35, SD 4.71); 2 excluded for stating in the post-experiment questionnaire that they doubted the observees' choices were real; N = 24 analyzed (10 female; ages 22-38, mean 29.50, SD 4.85). Additional behavioral samples in the SI (not separate rows): independent replication N = 12 (6 female; 18-43 y; mean 27.42, SD 7.48); human-vs-computer observee experiment N = 11 (5 female; 19-48 y; mean 29.36, SD 8.08).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Observing risk-seeking/averse observees shifted participants' own risk-preference toward the observee; the model-derived belief-update (D_KL) correlated with dlPFC activity, and dlPFC-caudate functional coupling tracked individual susceptibility to the contagion effect on the caudate risk representation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The present findings do not exclude the possibility that insular cortex and/or other structures could also play a role in encoding risk signals at the time of decision-making, above and beyond a role in anticipation risk, particularly under conditions where an outcome is imminent
- participants were monetarily incentivized to learn others' risk-preference and predict their future choices, and one possibility is that the learning with an explicit incentive for correct prediction leaked over to influence the participants' own choices (argued against by the absence of an association between contagion and prediction performance)
- an important direction for future studies will be to identify the specific contextual elements that give rise to the emergence of a contagion effect on risk-preference
- the conclusions differ from Chung et al. (2015), and such task differences (repeated observation of one specific agent vs multiple anonymous agents) could potentially account for the difference in the overall findings between the studies

**Future directions (from the paper):**

- An important direction for future studies will be to identify the specific contextual elements that give rise to the emergence of a contagion effect on risk-preference.
- The present findings do not exclude the possibility that insular cortex and/or other structures could also play a role in encoding risk signals at the time of decision-making, particularly when an outcome is imminent.
- We know little about which components of the value computation are affected by contagion, an open question about whether valuation works at the level of specific decision attributes or an integrated utility signal.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params - MEDIUM: parameter names and roles are stated in SI Text 5, but no fitted values exist anywhere in the main text or SI; the prior-variance and beta_S/beta_O labels are taken from the SI equations (Greek subscripts partly garbled in the text conversion, verified against the PDF layout).
- all_models_tested (static models) - MEDIUM: the number of free parameters for the six session-varying static models is not stated; the count 'implied' is my reading of the SI description.
- winning_model - MEDIUM: the paper reports different winners in Session 2 and Session 4; I record both and name the Session-2 self-projection model first because the main text summarizes the result as 'own risk-preference as a prior'.
- model_class - MEDIUM: 'inverse inference of another agent's preference' is my functional label; the authors call it 'a simple Bayesian learning algorithm'.
- coordinates_peak dmPFC hemisphere - MEDIUM: Table S3 lists dmPFC as R but the x coordinate is -3; reproduced as printed with a note.
- analysis_type - HIGH for 'both', but the ROI use is only a robustness check.
- limitations_reported - MEDIUM: the paper has no dedicated limitations section; the entries are the caveats the authors raise in the Discussion, paraphrased closely.
- effect_size - HIGH that only rho = 0.38, BICs, exceedance probabilities and t statistics are reported; no standardized effect sizes exist for the contagion effect.
- eligibility_flag - MEDIUM: whether an algorithm presented as a human counts as an 'automated social agent' is a judgment call; flagged to match the convention used for Suzuki et al. (2012).
- other_notes (SI correction) - LOW: the content of the 2017 correction to the SI could not be retrieved.
- wc_rule8 - MEDIUM: the D_KL regressor and the below-chance start of Session 4 explained by the carry-over model are used as evidence for the model, but no posterior predictive check or simulated-vs-observed comparison is presented, so scored No.

## Task figure

![Task figure](../task_figures/a4e38a51c7a61c0bf.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a4e38a51c7a61c0bf_s1` · [Open this study on the review website](../index.html#paper/suzuki2016a)
