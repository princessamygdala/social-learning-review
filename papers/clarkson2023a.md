# Clarkson (2023)

**Learning to Fear Social Interactions: Dysregulated Neural Mechanisms of Social Learning in Adolescent Social Anxiety**

Clarkson, T. (2023). Learning to fear social interactions: Dysregulated neural mechanisms of social learning in adolescent social anxiety [Doctoral dissertation, Temple University]. Temple University Graduate Board. ProQuest Dissertations Publishing (PQDT No. 85136846). No DOI reported in the document.

2023 · thesis (doctoral dissertation, Temple University, August 2023; not peer reviewed)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Clinical or lesion, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do the valence and predictability of peer feedback modulate the computational and neural bases of learning about peers' reputations in adolescents, and how do these learning parameters and neural responses differ with social anxiety symptom severity.

**Study focus (LLM generated):** Experiential reputation learning about individual peers in adolescents spanning a full range of social anxiety (SA) symptom severity. The dissertation asks how two features of the social context, the valence of a peer's reputation (nice vs mean) and the predictability of that reputation (80% vs 60% consistent), together with the associability placed on an existing reputation belief, shape reinforcement and associative learning about peers, and how model-derived reputation prediction errors modulate activity in reward, salience, and shared cognitive-control regions as a function of SA severity.

**Task description:** In the fMRI LEARN task (Learning from Evaluation And Recall of iNteractions, a variant of the Virtual School Task), adolescents entered four virtual classrooms, each containing four purported peers whose feedback was in fact pre-programmed, and on each trial predicted whether the peer about to speak would say something nice or mean, then received that peer's nice or mean message and chose a reply ("You're Right", "You're Wrong", "You're Nice", "You're Mean"). Each peer had a hidden reputation defined by the proportion of nice feedback it gave (Nice80, Nice60, Mean60, Mean80), and each peer was encountered 8 times per run across 4 runs, giving 32 interactions per peer and 128 trials in total.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; valenced verbal feedback (nice vs mean messages) received from four purported peers |
| Target (learns about) | other; each individual peer's reputation, i.e. the probability that that peer will give nice feedback |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w_Mean80, w_Mean60, w_Nice80, w_Nice60 (reputation-specific associability weights), k (shared scaling parameter), lambda_pos, lambda_neg (feedback-valence-specific diffusion parameters), τ (softmax temperature) |
| Y, fit to | choice behavior (trial-by-trial binary nice/mean predictions about the upcoming peer feedback, 128 trials per participant). Model-derived latent variables (reputation-based and accuracy-based prediction errors, learning rates, associative values) were then used as parametric modulators in the fMRI GLM and as dependent variables in the behavioral ANOVAs; no neural data or response times were fit by the models themselves. |

## Computational level

**Players:** Single agent (participant), multi-target (4 purported peers, each with a distinct reputation, encountered across 4 classrooms). The peers are not real interaction partners: their feedback schedule was fixed in advance and identical in order for every participant, so there is no reciprocal influence of the participant on the peers.

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Uncertainty and change; Reputation; Trait and impression learning; Evaluative feedback from an agent; Uncertainty and change

**Agent goal:**

- Prediction: Predicting on each trial whether the peer about to speak will say something nice or mean, with the expected probability of nice feedback for each peer updated by reputation-based prediction errors with dynamic, associability-scaled learning rates.
- Inference: Inferring each purported peer's hidden reputation (Nice80, Nice60, Mean60, Mean80), operationalized as the peer-specific expected value of receiving nice feedback.

**Partner type:** artificial (Sixteen purported peers (4 per virtual classroom) whose nice/mean feedback was pre-programmed with a fixed order identical for every participant; participants believed they were interacting in real time (96% reported believing they interacted with peers at debriefing).)

**Setting:** lab

**Stimuli:** Peer avatars in a virtual-school interface (participants first built their own Avatoon avatar and a personal-interest profile at a prior visit, which they were told was shared with the peers); typing-bubble cue over the speaking peer; written nice or mean verbal feedback messages; four fixed reply options. Task programmed in Presentation v23.0.

### Main results and effect sizes

- Model comparison: the parsimonious variant M10 lambda_pos/neg (reputation-specific dynamic weighting parameters, a single scaling parameter, and two feedback-valence diffusion parameters) won on every Bayesian model selection metric (Dirichlet parameter 15.246; estimated model frequency 0.258; exceedance probability 0.547; protected exceedance probability 0.547), ahead of full M10 (0.342) and M4, the feedback-valence RL model (0.097); Bayesian omnibus risk 0.000.
- Model validation: simulated prediction proportions over the last 8 trials per peer reproduced the observed pattern and fell within the observed error bars. Observed vs true nice-prediction proportions: Mean80 24% (high SA) / 44% (low SA) vs 20% true; Mean60 45% / 55% vs 40%; Nice80 72% / 68% vs 80%; Nice60 69% / 59% vs 60%. Youth with subclinical or no SA over-predicted nice feedback in every context except Nice60.
- Parameter analyses: only the positive-feedback diffusion parameter (lambda_pos) differed by SA, being larger in youth with clinically relevant SA (p = 0.048), indicating that they weight prediction errors from unexpected positive feedback less than their existing expectations. All other parameters, including the scaling parameter k, the four dynamic weighting parameters w, and lambda_neg, did not differ by SA (all p > 0.151). No effect sizes and no fitted parameter means are reported for any of these tests.
- Model-simulated learning rates differed by peer reputation and SA (F(1,3) = 7.750, p < 0.001): youth with clinically relevant SA had higher learning rates for Mean60, Nice60 and Nice80 peers (all p < 0.001) but not for Mean80 peers (p > 0.95).
- Model-simulated associative values differed by peer reputation and SA (F(1,3) = 23.891, p < 0.001): higher for Nice80 (p = 0.001) and lower for Mean80 (p = 0.001) in clinically relevant SA, with no difference for the unpredictable peers (p > 0.21).
- Model-based fMRI: the reputation-based prediction error modulated activity in seven clusters inside the a priori learning-network mask in a valence x predictability x SA interaction (F(1,256) range 5.100-12.150; bilateral vmPFC, right vmPFC, left anterior insula, left anterior dACC, right posterior dACC, left and right ventral striatum). The interaction was driven by a valence x SA interaction within predictable contexts in vmPFC and right ventral striatum (both p < 0.039), with trends in left anterior insula, left anterior dACC and left ventral striatum (p < 0.062).
- Direction of the neural effect: more severe SA was associated with decreased activation to unexpected negative feedback in predictably nice contexts (Nice80; partial r's > -0.299) and in unpredictably mean contexts (Mean60, bilateral vmPFC only; partial r's > -0.067), and with increased activation to unexpected positive feedback in predictably mean contexts (Mean80; partial r's > 0.215). Nothing emerged for unpredictably nice contexts (Nice60).
- Dichotomized decomposition: youth with vs without clinically relevant SA showed reduced activation to unexpected negative feedback in Nice80 contexts in bilateral vmPFC, right vmPFC, left anterior dACC, and left and right ventral striatum (all p < 0.045), and in Mean60 contexts in bilateral vmPFC only (p = 0.037).
- The accuracy-based prediction error did not modulate activity in any region of interest in the three-way interaction.

**Effect sizes:**

- partial r's > -0.299 (SA x activation to unexpected negative feedback, Nice80 context); partial r's > -0.067 (Mean60 context, bilateral vmPFC); partial r's > 0.215 (SA x activation to unexpected positive feedback, Mean80 context). Bayesian model selection: Dirichlet parameter 15.246, model frequency 0.258, exceedance probability 0.547, protected exceedance probability 0.547 for M10 lambda_pos/neg (M10 = 0.342; M4 = 0.097; M10 1w lambda_pos/neg = 0.013; all other models <= 0.001); Bayesian omnibus risk 0.000. Correlation between reputation-based and accuracy-based prediction-error regressors r's > 0.402. Everything else is reported as test statistics only: cluster-level F(1,256) values 5.100-12.150, behavioral ANOVA F(1,3) = 7.750 and F(1,3) = 23.891, and p-values for the parameter t-tests. No Cohen's d, eta-squared, R-squared, standardized beta, Bayes factor or odds ratio is reported anywhere, and no fitted parameter means or SDs are given numerically.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four purported same-age peers, each learned about independently; the four peers are encountered inside four virtual classrooms) [social] |
| Source content | outcome (the valence of the social feedback message received from that peer on that trial, coded 1 = nice, 0 = mean); the feedback is the outcome that generates the prediction error [social] |
| Target type | other (each individual peer, tracked separately; four separate expected values) [social] |
| Target content | state (mental/trait state, i.e., the peer's 'reputation', operationalized as the expected probability of receiving nice feedback from that peer). A second, non-winning modulator (accuracy-based prediction error) instead targets the correctness of one's own prediction, i.e., Target type (non-social): self; Target content (non-social): outcome; this accuracy-based variant produced no significant neural effects. [social] |

## Algorithmic level

**Winning model:** M10 lambda_pos/neg: Pearce-Hall-style associability-modulated Rescorla-Wagner model with reputation-specific dynamic weighting. Expected value update V_t+1(s, c) = V_t(s, c) + alpha_t * delta_t, with delta_t = r_t - V_t(s, c); dynamic learning rate alpha_t = k * s_t where s_t = w * A_t-1 + (1 - w); associability A_t = lambda * A_t-1 then A_t+1 = A_t + (1 - lambda) * delta_t^2; softmax choice rule with temperature. Free parameters: four reputation-specific weighting parameters (w_Mean80, w_Mean60, w_Nice80, w_Nice60), one shared scaling parameter k, two feedback-valence-specific diffusion parameters (lambda_pos, lambda_neg), plus softmax temperature. Expected values initialized at 0.5, associability initialized at 0.5, nice feedback coded 1 and mean feedback coded 0. No fitted parameter values are reported numerically anywhere in the document; they are shown only as ungraphed group comparisons and in Figure 4, so mean fitted values cannot be recovered.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner reinforcement learning with a Pearce-Hall associability term (hybrid RW/Pearce-Hall dynamic learning rate), with softmax action selection

**Class:** prediction error learning with dynamic attentional (associability) control of the learning rate; surprise-weighted updating of a probabilistic belief about a partner's reputation

**MB / MF / Bayesian:** MF (model-free delta-rule value learning with an attentional/associability modulation of the learning rate; no transition model or forward simulation of the peers' minds is estimated). The associability term is a Pearce-Hall surprise mechanism, not a model-based one.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- w_Mean80, w_Mean60, w_Nice80, w_Nice60 [S] - reputation-specific dynamic weighting parameters, each bounded [0,1], determining how far the learning rate is driven by the running associability of that particular peer (w = 0 gives a constant learning rate). k - scaling parameter bounded [0,1], sets the upper bound of the learning rate; single shared value in the winning model. lambda_pos, lambda_neg - feedback-valence-specific diffusion (decay) parameters bounded [0,1]; larger lambda means slower decay of associability and less weight on the current prediction error, i.e. learning biased toward the peer's existing reputation. Temperature (tau) - softmax inverse-temperature-style parameter with a Gamma(1.2, scale = 5) prior. Latent trial-level quantities generated from the model: expected value V_t (initialized 0.5), reputation-based prediction error delta_t, accuracy-based prediction error, dynamic learning rate alpha_t, and associative value A_t (initialized 0.5). NO MEAN FITTED VALUES ARE REPORTED for any parameter; the dissertation gives only significance tests and figures (Figure 4).

**Update rule (LLM generated):**

$$
\delta _t = O_t - X_t(S_t, C_t); X_{t+1}(S_t, C_t) = X_t(S_t, C_t) + \alpha _t \delta _t
$$

**Social term (LLM generated):**

```text
No separate social parameter: O_t is the peer's social feedback (1 = nice, 0 = mean), S_t is the peer stimulus (Mean80, Mean60, Nice60, Nice80) and X_t(S_t, C_t) is the expected probability of nice feedback from that peer; in the winning M10 λ_pos/neg the weight w is estimated separately per peer reputation (w_m8, w_m6, w_n8, w_n6) and λ separately for positive vs negative feedback (Methods, 'M10' and 'Model Parsimony Analyses', pp. 23-25)
```

**Social parameter(s):** The four reputation-specific dynamic weighting parameters w_Mean80, w_Mean60, w_Nice80, w_Nice60 [S] are the key social parameters: they let the rate of learning be tuned separately to each peer's social reputation, defined jointly by the valence (nice/mean) and predictability (80%/60%) of that peer's feedback, and their presence in the winning model is the evidence that social learning is context-dependent. The valence-specific diffusion parameters lambda_pos and lambda_neg are social in content in this task (they govern how much unexpected positive vs negative social feedback shifts the learning rate) and lambda_pos is the single parameter that differed with social anxiety severity, though structurally they index feedback valence rather than a social-vs-nonsocial distinction.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 RL Non-individuation Model | Rescorla-Wagner, single constant learning rate for all peers | 2 | Dirichlet 1.021; model frequency 0.017; exceedance probability 0.000; protected exceedance probability 0.000 |
| M2 Predictability RL Model | Rescorla-Wagner, separate constant learning rates for predictable (Nice80, Mean80) vs unpredictable (Nice60, Mean60) peers | 3 | Dirichlet 1.013; model frequency 0.017; exceedance probability 0.000; protected exceedance probability 0.000 |
| M3 Valenced RL Model | Rescorla-Wagner, separate constant learning rates for mean vs nice peer reputations | 3 | Dirichlet 1.022; model frequency 0.017; exceedance probability 0.000; protected exceedance probability 0.000 |
| M4 Feedback RL Model | Rescorla-Wagner, separate constant learning rates for positive vs negative feedback trials, regardless of peer reputation | 3 | Dirichlet 10.631; model frequency 0.180; exceedance probability 0.097; protected exceedance probability 0.097 |
| M5 Predictability-Valence RL Model | Rescorla-Wagner, one constant learning rate per peer reputation (Mean80, Mean60, Nice80, Nice60) | 5 | Dirichlet 1.405; model frequency 0.024; exceedance probability 0.000; protected exceedance probability 0.000 |
| M6 Associative Value-RL Model | Rescorla-Wagner with a single Pearce-Hall associability-driven dynamic learning rate (w, k, lambda) | 4 | Dirichlet 1.026; model frequency 0.017; exceedance probability 0.000; protected exceedance probability 0.000 |
| M7 Associative Value-Predictability RL Model | Rescorla-Wagner with Pearce-Hall associability, separate (w, k, lambda) for predictable vs unpredictable peers | 7 | Dirichlet 1.194; model frequency 0.020; exceedance probability 0.000; protected exceedance probability 0.000 |
| M8 Associative Value-Valence RL Model | Rescorla-Wagner with Pearce-Hall associability, separate (w, k, lambda) for mean vs nice peer reputations | 7 | Dirichlet 1.117; model frequency 0.019; exceedance probability 0.000; protected exceedance probability 0.000 |
| M9 Associative Value-Feedback RL Model | Rescorla-Wagner with Pearce-Hall associability, separate (w, k, lambda) for positive vs negative feedback trials | 7 | Dirichlet 4.290; model frequency 0.073; exceedance probability 0.001; protected exceedance probability 0.001 |
| M10 Associative Value-Predictability-Valence RL Model | Rescorla-Wagner with Pearce-Hall associability, separate (w, k, lambda) for each of the four peer reputations | 13 | Dirichlet 13.750; model frequency 0.233; exceedance probability 0.342; protected exceedance probability 0.342 |
| M10 lambda_pos/neg (WINNING, parsimonious variant of M10) | Rescorla-Wagner with Pearce-Hall associability: four reputation-specific weighting parameters w, one shared scaling parameter k, two feedback-valence diffusion parameters lambda_pos and lambda_neg | 8 | Dirichlet 15.246; model frequency 0.258; exceedance probability 0.547; protected exceedance probability 0.547 |
| M10 1w lambda_pos/neg (parsimonious variant of M10) | Rescorla-Wagner with Pearce-Hall associability: one shared weighting parameter w, four reputation-specific scaling parameters k, two feedback-valence diffusion parameters | 8 | Dirichlet 7.286; model frequency 0.123; exceedance probability 0.013; protected exceedance probability 0.013 |

**Comparison metric:** Random-effects Bayesian model selection (bmsR package in R, Stephan et al. 2009) applied to the Laplace approximation of the Bayesian model evidence computed from the best-fitting parameters of each model: Dirichlet parameters, estimated model frequencies, exceedance probabilities, Bayesian omnibus risk, and protected exceedance probabilities. No BIC, AIC, LOOIC or cross-validation accuracy is reported.

**Fitting method:** individual-level-fit by maximum a posteriori (MAP) estimation in RStudio 1.4.1106 using the optim function with finite-difference gradient approximation; priors Gamma(1.2, scale = 5) on the temperature parameter and Beta(1.1, 1.1) on learning rates and the weighting parameter. Optimization was repeated 100 times from different starting points and the best parameter set retained. Group-level random-effects Bayesian model selection was then applied on top of the individual fits. Note that the fMRI regressors were NOT generated from individual fits: the winning model was simulated for each participant using the GROUP MEAN of the best-fitting parameters together with that participant's own choices and feedback, which the author justifies as stabilizing noisy individual estimates (citing Friston et al., 1998).

**Fitted data:** choice behavior (trial-by-trial binary nice/mean predictions about the upcoming peer feedback, 128 trials per participant). Model-derived latent variables (reputation-based and accuracy-based prediction errors, learning rates, associative values) were then used as parametric modulators in the fMRI GLM and as dependent variables in the behavioral ANOVAs; no neural data or response times were fit by the models themselves.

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

**fMRI model type:** model-based fMRI (parametric regressors) within a univariate GLM: AFNI 3dDeconvolve first level with feedback onset (fixed 3 s duration) split into four peer-specific regressors, each parametrically modulated by the model-derived prediction error for that peer; two separate first-level models were run, one using the reputation-based prediction error and one using the accuracy-based prediction error, because the two regressors were too collinear (r's > 0.402) to enter the same model. Group level: AFNI 3dMVM three-way (valence x predictability x continuous SA) analyses restricted to an a priori network mask.

**Analysis type:** ROI (all group-level inference was confined to an a priori combined network mask of 1334 voxels comprising bilateral vmPFC, anterior and posterior dACC spheres, bilateral anterior insula, and bilateral ventral striatum; whole-brain percent-signal-change maps were generated at the individual level but no whole-brain inference was performed)

**Contrasts:**

- Reputation-based prediction error x valence x predictability x SA (continuous SCARED social anxiety, centered at 7): seven significant clusters in the a priori learning-network mask (F(1,256) = 5.100-12.150)
- Reputation-based prediction error x valence x SA within predictable contexts: significant in bilateral vmPFC (F(1,256) = 4.292), right vmPFC (F(1,256) = 8.042), right ventral striatum (F(1,256) = 6.834)
- trend-level in left anterior insula (3.663), left ventral striatum (3.811), left anterior dACC (3.494)
- not in right posterior dACC (1.831)
- SA x reputation-based prediction error to unexpected negative feedback in predictably nice contexts (Nice80): negative association (partial r's > -0.299)
- SA x reputation-based prediction error to unexpected negative feedback in unpredictably mean contexts (Mean60): negative association, bilateral vmPFC only (partial r's > -0.067)
- SA x reputation-based prediction error to unexpected positive feedback in predictably mean contexts (Mean80): positive association (partial r's > 0.215)
- Accuracy-based prediction error x valence x predictability x SA: no significant clusters in any region of interest

**Key regions:** Reputation-based (but not accuracy-based) prediction error modulated activity across reward, salience, and shared cognitive-control hubs as a function of peer reputation and social anxiety: bilateral and right vmPFC, bilateral ventral striatum, left anterior insula, left anterior dACC, and right posterior dACC. More severe social anxiety went with weaker modulation by unexpected negative feedback from predictably nice peers across all of these regions, weaker modulation by unexpected negative feedback from unpredictably mean peers in vmPFC alone, and stronger modulation by unexpected positive feedback from predictably mean peers.

**Regions, atlas parcels of the reported peaks (LLM generated):** hippocampus, ACC, vmPFC, insula, dmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Bilateral vmPFC | -10.5 | -52.5 | -10.5 |
| Left anterior insula | 31.5 | -19.5 | -7.5 |
| Right vmPFC | -7.5 | -37.5 | -22.5 |
| Left anterior dACC | 10.5 | -25.5 | 37.5 |
| Left ventral striatum | 13.5 | -13.5 | -7.5 |
| Right ventral striatum | -13.5 | -16.5 | -7.5 |
| Right posterior dACC | -7.5 | 1.5 | 37.5 |

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI (3T Siemens MAGNETOM Prisma, 20-channel head coil, multiband T2*-weighted EPI, TR/TE 1750/29 ms, 3 mm isotropic) with model-based parametric modulation, combined with behavioral computational modeling; deception-based paradigm with post-scan debriefing. Preceded by a 15-min mock scan.

**Population:** Community and clinic-recruited adolescents spanning the full range of social anxiety severity, from none to clinically diagnosed. Recruited from the greater Philadelphia area and from the Child and Adolescent Anxiety Disorders Clinic at Temple University. 17 of 47 (36%) met ADIS-5 criteria for an anxiety disorder (Clinical Severity Rating >= 4 on parent and/or child report); 12 of 47 (26%) exceeded the clinical SCARED social-anxiety cutoff. Exclusions: MRI contraindications, neurological or physical impairment, primary mental health diagnoses other than anxiety, head injury with loss of consciousness, unstable medication within 2 months. (10-15 years; mean 12.53 (SD 1.42) in the modeling sample (N=47) and 12.73 (SD 1.38) in the neuroimaging sample (N=33))

**Sample size:** N=59 youth enrolled; 4 withdrew. N=47 in the computational modeling analyses (mean age 12.53, SD 1.42; 26 male : 21 female; 33 White, 8 multi-racial, 4 Black/African American, 2 Asian/Pacific Islander; mean family income \$71,867, range \$0-\$285,000; 17 met ADIS criteria for an anxiety disorder, 36%; SCARED social anxiety mean 4.89, SD 3.97; 12 (26%) at or above the clinical SCARED social-anxiety cutoff of 8 and 7 (15%) subclinical at 5-7). N=33 of those 47 in the model-based fMRI analyses (mean age 12.73, SD 1.38; 18 male : 15 female; 14 met ADIS anxiety criteria, 42%; SCARED social anxiety mean 5.00, SD 4.24). Exclusions from modeling: technical/behavioral data loss (4), >40% missed responses (2), single-option responding (2); further fMRI exclusions: scan technical failures (9), motion or artifact (5). Age range 10-15 years. The two subsamples did not differ on age, gender, family income or race (all p > 0.319).

**Publication type:** thesis (doctoral dissertation, Temple University, August 2023; not peer reviewed)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample size was small due to complications with collecting data during the COVID-19 pandemic
- thus, results should be interpreted with caution in generalizing to the broader population
- our study also modeled feedback across each social context, paring prediction-errors with their respective social contexts, and this method confounded accuracy and reputation-based predictions when correctly predicting nice feedback, making it difficult to simultaneously test accuracy and reputation-based learning in the same model
- future studies should model feedback within each social context separately using both accuracy and reputation-based modulators to determine unique contributions of accuracy and reputation-derived learning in various social contexts
- longitudinal and/or cross sectional studies should test developmental effects of learning across time to understand SA onset, symptom trajectories, and course, to better understand the causal nature of differences in social learning and SA

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target+context |
| Neural | shared |

## Fields flagged low or medium confidence

- ["coordinates_peak - MEDIUM. The printed Table 4 values are transcribed exactly, but as printed they contradict their own region labels and hemisphere assignments. The RAI-to-LPI conversion offered alongside them is the extractor's inference from AFNI's default orientation and from the anatomical plausibility of the converted values, not the author's statement; the author never names a coordinate convention. Treat the converted set as probable but unconfirmed.", "all_models_tested n_params - MEDIUM. The dissertation never tabulates the number of free parameters per model. Counts here are derived from the verbal model descriptions plus one softmax temperature per model (the temperature is described as belonging to every model's choice equation and is given a prior in the fitting section). If the temperature was fitted separately per context in some models, several counts would be higher.", "model_params fitted values - HIGH confidence that they are absent. No mean or SD is printed for any parameter; only Figure 4 and significance tests carry that information.", "winning_model equations - MEDIUM. The PDF-to-text conversion replaced most Greek symbols and subscripts with ASCII placeholders (alpha rendered as '1', associability as 'R', diffusion parameter as 'V', the scaled quantity as 'S', the scaling parameter as 'U'). The equations reconstructed here follow the surrounding verbal descriptions and the Table 2 / Figure 3 headers, which do print lambda. The structure is certain; the exact symbol assignment for the scaling parameter (given as k in prose) is inferred.", "effect_size - MEDIUM. The author reports partial r's only as lower bounds ('partial r's > -0.299'), never as point estimates per region, so no per-region effect size is recoverable.", "publication_type - HIGH. Clearly a Temple University doctoral dissertation dated August 2023.", "doi - HIGH confidence that none exists in the document.", "eligibility_flag duplicate ruling - MEDIUM. The duplicate #5443 was identified from the project's own papers.csv (identical abstract, same source PDF), not from anything in the dissertation itself."]

---

Study ID `54c494c13257d29ef_s1` · [Open this study on the review website](../index.html#paper/clarkson2023a)
