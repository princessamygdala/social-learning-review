# Boorman et al. (2013)

**The behavioral and neural mechanisms underlying the tracking of expertise**

Boorman, E. D., O'Doherty, J. P., Adolphs, R., & Rangel, A. (2013). The behavioral and neural mechanisms underlying the tracking of expertise. Neuron, 80(6), 1558-1571. https://doi.org/10.1016/j.neuron.2013.10.024

2013 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2013.10.024](https://doi.org/10.1016/j.neuron.2013.10.024)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 10

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How people form and update beliefs about the expertise of other agents through observation of their predictions, which learning algorithm best characterizes this expertise tracking, and whether learning about people and computer algorithms involves distinct computational and neural processes.

**Study focus (LLM generated):** Tracking and updating beliefs about other agents' expertise/ability (competence inference) from observation of their predictions, with matched human and computer-algorithm agents; social credit assignment (attributing performance to ability versus chance) and whether learning about people differs from learning about non-human agents.

**Task description:** Participants observed eight agents (four described as real people shown as faces, four described as computer algorithms shown as fractals) who each predicted whether a hypothetical financial asset would rise or fall, and on each agent trial had to bet for or against that agent before seeing the agent's prediction and then the outcome (winning or losing \$1 for correct or incorrect bets). Interleaved asset trials required participants to predict the asset's movement themselves for the same \$1 stake; each agent had a fixed, undisclosed probability of predicting correctly that was independent of the asset's actual performance.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the observed agent's prediction relative to the participant's own belief about the asset (simulation-based update) and whether that prediction proved correct (evidence-based update). Also world; asset outcomes in condition 3. |
| Target (learns about) | other; the agent's latent expertise/ability (constant probability of predicting the asset correctly), separately for human and algorithm agents. Also world; the asset's probability of rising in condition 3. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β (choice sensitivity mapping mean posterior ability onto bets) |
| Y, fit to | choice behavior (trial-by-trial bets for or against each agent in conditions 1 and 2, and up/down asset predictions in condition 3); model-derived latent variables were then regressed against neural activity but the models were not fit to BOLD data |

## Computational level

**Players:** Single agent (participant), multi-target (8 observed agents: 4 human agents and 4 algorithm agents, 3 presented per block); no interaction between participant and agents (observation and betting only)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Uncertainty and change; Competence and reliability as attributes; Credit assignment in social settings; Self-other distinction; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether each agent's forthcoming forecast of the asset will be correct (bet for or against), and on asset trials whether the asset will go up or down.
- Inference: Inferring each agent's latent expertise, the constant probability that the agent predicts the asset's movement correctly, separately for human and algorithm agents.
- Evaluation: Updating Bayesian expertise beliefs twice per trial (simulation-based update at the agent's choice and evidence-based update at feedback; unsigned ability prediction errors), and computing expected value of the bet from the ability estimate.
- Action / policy: Choosing to bet for or against the presented agent on each agent trial (softmax with inverse temperature over ability-based expected value).
- Simulation / planning: Simulating one's own likely asset prediction in order to judge whether the observed agent's choice was the better one (simulation-based ability update at the time the agent's prediction is revealed).

**Partner type:** mixed (Eight observed agents: four presented as real people (male face photographs, described as prior participants whose predictions were recorded in an earlier session, with the choices predetermined by fixed accuracy probabilities) and four presented as computerized algorithms (fractal images). No interaction; participants only bet for or against each agent.)

**Setting:** lab

**Stimuli:** Male face photographs (human agents), 2D fractal images (algorithm agents), a hypothetical financial asset with up/down price movements, binary up/down prediction cues, and monetary feedback (+\$1 / -\$1)

### Main results and effect sizes

- Bayesian sequential model best fit bets (BIC sum = 6,253.0; NlogL sum = 3,018.8), beating Bayes evidence (BIC 6,531.3), Bayes simulation (BIC 6,789.0), the full Bayes model (BIC 7,043.6) and all seven Rescorla-Wagner RL variants (best RL sequential 2P, BIC 6,446.0); best-fitting model in 18/25 subjects (evidence model 4/25, simulation model 3/25)
- Bayesian asset-tracking model outperformed an RL asset model (BIC sum 1,207.9 vs 1,460.8) and predicted 80.0% (SE 2.0%) of subjects' own asset predictions
- Agreement boost for people on correct trials: subjects bet for human agents more after correct predictions they agreed with than disagreed with (t(24) = 2.1); absent for algorithms (t(24) < 1); people > algorithms (t(24) = 2.0)
- Agreement effect after incorrect predictions was present for people (t(24) = 2.75) and larger for algorithms (t(24) = 6.29); people vs algorithms difference t(24) = -2.06
- Outcome type (AC-DC vs AI-DI) x agent type (people vs algorithms) interaction: F(24,1) = 7.65; robust across first half (t(24) = 1.75) and second half (t(24) = 2.58) of trials, halves not different (t(24) = 0.11)
- Expected value of the chosen option at decision in vmPFC; reward prediction error at feedback in ventral and dorsal striatum (rPE cluster Z-max 6.25, extent 10,394 voxels)
- Expertise estimates at decision, independent of agent type, in rmPFC (Z-max 4.39), ACCg/PCC/precuneus (Z-max 3.77) and dlPFC (Z-max 4.05); no region differed significantly between people and algorithms
- Simulation-based unsigned ability prediction errors at the observed agent's prediction in rTPJ (Z-max 3.99), dmPFC (4.05), rSTS/MTG (4.18) and premotor cortex (3.91)
- Evidence-based unsigned ability prediction errors at feedback in rdlPFC (Z-max 3.73) and lateral precuneus (3.95)
- Between-subject correlation of sequential-model fit with the expertise effect in independently defined rmPFC ROIs: people r = 0.49, algorithms r = 0.54
- Between-subject correlation of the relative weight on evidence-based updating with the evidence-based aPE effect in rdlPFC ROIs: people r = 0.58, algorithms r = 0.48
- Behavioral people-vs-algorithm interaction correlated with the same neural interaction in independently defined lOFC ROIs (r = 0.55); whole-brain interaction contrast significant in left lOFC (Z-max 3.55) and mPFC (Z-max 3.33)
- Model fit did not differ between people and algorithms (NlogL 49.69 for people vs 49.24 for algorithms, t(24) = -0.27); beta MLEs people 4.12 (SD 2.81) vs algorithms 4.41 (SD 3.11), t(24) = 0.78
- Unsigned aPEs and the model's signed Bayesian belief updates were highly correlated (mean r = 0.74) and not dissociable; unsigned aPEs correlated with agent surprise at mean r = 0.98

**Effect sizes:**

- Correlations (between-subject, independently defined ROIs): rmPFC expertise x model fit r = 0.49 (people), r = 0.54 (algorithms); rdlPFC evidence-aPE x evidence weighting r = 0.58 (people), r = 0.48 (algorithms); lOFC neural x behavioral interaction r = 0.55. Model comparison: summed BIC across 11 ability models, winner Sequential Bayes BIC = 6,253.0 (next best RL sequential 2P = 6,446.0); asset model Bayes BIC = 1,207.9 vs RL = 1,460.8. Regressor correlations: unsigned aPE vs Bayesian update mean r = 0.74; unsigned aPE vs surprise mean r = 0.98. NO standardized effect sizes (Cohen's d, eta-squared, R-squared, BF) are reported for the behavioral contrasts; those are reported only as t and F statistics with p-values (t(24) = 2.1, 2.0, 2.75, 6.29, -2.06; F(24,1) = 7.65), which are reproduced in main_result rather than converted.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a human agent, condition 1) / other, non-social (a computer algorithm agent, condition 2). Condition 3 (asset-only prediction trials) has Source type (non-social): world. [social] |
| Source content | action/policy (the agent's stated up/down prediction, evaluated against the participant's own belief about the asset = simulation-based update) AND outcome (whether the agent's prediction turned out correct = evidence-based update). Both are used sequentially within a trial. [social] |
| Target type | other (the specific human agent) / other, non-social (the specific algorithm agent). Condition 3: Target type (non-social): world (the asset). [social] |
| Target content | state (mental/dispositional state; the agent's latent ability or expertise parameter alpha, a stable trait-like attribute) [social] |

## Algorithmic level

**Winning model:** Sequential Bayesian expertise model: Beta-binomial posterior over agent ability p(alpha_t+1 | g_1:t) = Beta(s(g_1:t), f(g_1:t)) with s = 1 + #good guesses and f = 1 + #bad guesses, updated TWICE per trial (first when the agent's prediction is seen, judged good if it matches the participant's own asset belief q_t; second at feedback, judged good if the prediction was correct), and bets drawn from a softmax P(b_t = for) = 1 / (1 + exp(-beta(mean(alpha_t) - 0.5))); 1 free parameter per subject (beta, mean 4.45). Paired with a separate Bayesian asset-tracking model with volatility (1 free parameter, beta_s mean 6.73).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (Beta-binomial conjugate posterior over a latent ability parameter; hierarchical Bayesian volatility-tracking model with Beta and Normal transition kernels for the asset) with a softmax choice rule

**Class:** Latent-trait (expertise) inference with sequential simulation-based and evidence-based updates; credit assignment / prediction error learning about another agent's competence, feeding value-based choice

**MB / MF / Bayesian:** Bayesian (model-based; the winning model builds an explicit generative model of the agent's ability and uses the participant's own simulated asset belief to evaluate the agent's choice). Alternatives tested included MF Rescorla-Wagner variants.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning sequential Bayesian model: beta [choice sensitivity / inverse temperature mapping mean posterior ability onto bets], 1 free parameter per subject, mean = 4.45 (per-agent-type MLEs reported in supplement: people mean 4.12, SD 2.81; algorithms mean 4.41, SD 3.11). Latent (non-free, computed) quantities: alpha [S] = agent-specific posterior ability parameter with Beta(s, f) counts of good and bad guesses; g_t = trial-wise binary judgment of guess quality; unsigned ability prediction error aPE [S] = abs(1 - alpha_t) when g = 1 and abs(-alpha_t) when g = 0, computed twice per trial. Separate asset model: beta_s [choice sensitivity for own asset predictions] mean = 6.73; v = volatility, k = rate of change of volatility, q_t = probability the asset rises (estimated within full Bayesian inference, not fitted as free per-subject parameters). Supplementary weighted semi-Bayesian variant adds rho [S] = weight on the simulation-based update and sigma [S] = weight on the evidence-based update (example subject rho = 1.49, sigma = 0.87; normalized index sigma/(rho+sigma) used as a between-subject fMRI covariate). Supplementary differential RL model adds eight learning rates: gamma_p, eta_p, phi_p, lambda_p [S] (people, on AC/DC/AI/DI trials) and gamma_a, eta_a, phi_a, lambda_a (algorithms), plus beta.

**Update rule (LLM generated):**

```text
p(α_{t+1} | g_{1:t}) = Beta(s(g_{1:t}), f(g_{1:t})), where s(g_{1:t}) = 1 + #correct guesses in g_{1:t} and f(g_{1:t}) = 1 + #incorrect guesses in g_{1:t}; P(b_t = for) = 1 / (1 + exp(−β(mean(α_t) − 0.5))), P(b_t = against) = 1 − P(b_t = for) (Experimental Procedures, 'Computational Models', p. 1569)
```

**Social term (LLM generated):**

```text
g_t = 1 if the agent's choice is judged to be of good quality, 0 otherwise; in the sequential model g_t is set first by whether the agent's choice conforms to the subject's own asset belief (g_t = 1 if the agent chooses up when q_t > 0.5, or down when q_t < 0.5) and second by correctness c_t at feedback; both enter the Beta counts s and f (Experimental Procedures, p. 1569)
```

**Social parameter(s):** The winning sequential Bayesian model contains NO parameter that is formally social: it has a single beta and applies identically to human and algorithm agents (alpha, the posterior expertise estimate, is the social quantity but is a latent inferred variable rather than a free parameter). The social/non-social contrast is instead carried by (a) the supplementary group-level differential RL model, whose separate learning rates for people (gamma_p, eta_p, phi_p, lambda_p) versus algorithms (gamma_a, eta_a, phi_a, lambda_a) on Agree-Correct, Disagree-Correct, Agree-Incorrect and Disagree-Incorrect trials capture the credit-assignment asymmetry, and (b) rho and sigma in the weighted semi-Bayesian variant, which quantify reliance on simulating one's own belief (a mentalizing-like operation) versus on observed evidence.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Sequential Bayes (winning model) | Bayesian belief updating | 1 | BIC (sum) = 6253.0; NlogL (sum) = 3018.8; mean beta = 4.45 |
| RL sequential 2P | Rescorla-Wagner | 2 | BIC (sum) = 6446.0; NlogL = 3007.7; mean lambda = 0.06; mean beta = 6.78 |
| Bayes evidence (pure evidence model) | Bayesian belief updating | 1 | BIC (sum) = 6531.3; NlogL = 3158.0; mean beta = 3.52 |
| RL sequential 3P | Rescorla-Wagner | 3 | BIC (sum) = 6763.3; NlogL = 3058.7; lambda_people = 0.06, lambda_algorithms = 0.06; mean beta = 7.18 |
| Bayes simulation (pure simulation model) | Bayesian belief updating | 1 | BIC (sum) = 6789.0; NlogL = 3286.8; mean beta = 2.79 |
| RL evidence 2P | Rescorla-Wagner | 2 | BIC (sum) = 6922.1; NlogL = 3245.7; mean lambda = 0.05; mean beta = 6.84 |
| RL simulation 2P | Rescorla-Wagner | 2 | BIC (sum) = 6981.4; NlogL = 3275.4; mean lambda = 0.045; mean beta = 6.47 |
| RL evidence 3P | Rescorla-Wagner | 3 | BIC (sum) = 7034.8; NlogL = 3194.5; lambda_p = 0.064, lambda_a = 0.063; mean beta = 6.97 |
| Full model (joint Bayesian inference over asset predictability and agent ability) | Bayesian belief updating | 1 | BIC (sum) = 7043.6; NlogL = 3414.1; mean beta = 6.56 |
| RL simulation 3P | Rescorla-Wagner | 3 | BIC (sum) = 7154.5; NlogL = 3254.3; lambda_p = 0.054, lambda_a = 0.045; mean beta = 7.22 |
| RL evidence 4P | Rescorla-Wagner | 4 | BIC (sum) = 7384.5; NlogL = 3261.6; lambda_p = 0.095, lambda_a = 0.087, lambda_asset = 0.20; mean beta = 4.51 |
| Asset-tracking: Bayesian volatility model (Behrens-style) | Bayesian belief updating | 1 | BIC (sum) = 1207.9; NlogL = 516.4; mean beta_s = 6.73 (Table S1) |
| Asset-tracking: Rescorla-Wagner | Rescorla-Wagner | 2 | BIC (sum) = 1460.8; NlogL = 555.3; mean beta = 3.75, lambda_s = 0.22 (Table S1) |
| Weighted semi-Bayesian sequential model (supplementary variant, used only to derive an individual-difference covariate) | Bayesian belief updating with free weights | 3 | Not entered into the BIC table; parameters rho (weight on simulation-based update) and sigma (weight on evidence-based update) estimated per subject (example subject rho = 1.49, sigma = 0.87) |
| Differential RL model with 8 outcome-type-specific learning rates (supplementary, group fixed-effects only) | Rescorla-Wagner | 9 | Not entered into the BIC table; MLEs computed at group fixed-effects level because the model was not identifiable in individual subjects; gamma_people > gamma_algorithms on AC trials, phi_people < phi_algorithms on AI trials |

**Comparison metric:** Bayesian information criterion (BIC), summed over participants, alongside summed negative log likelihood; per-subject relative fits also inspected (Figure S1). No random-effects Bayesian model selection or exceedance probabilities were reported.

**Fitting method:** individual-level-fit (per-subject maximum likelihood estimation of beta for each ability model and of beta_s for the asset model); the supplementary differential RL model with eight learning rates was fit only at the group level via fixed-effects MLE because it was not identifiable in individual subjects

**Fitted data:** choice behavior (trial-by-trial bets for or against each agent in conditions 1 and 2, and up/down asset predictions in condition 3); model-derived latent variables were then regressed against neural activity but the models were not fit to BOLD data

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

**fMRI model type:** model-based fMRI (parametric regressors derived from the sequential Bayesian model: expertise estimate at decision, simulation-based unsigned aPE at observed agent prediction, evidence-based unsigned aPE at feedback, chosen expected value at decision, signed rPE at feedback), within a univariate GLM with 28 regressors per run and temporal derivatives; fixed-effects combination across runs then FLAME mixed-effects group analysis; leave-one-out ROI time course extraction

**Analysis type:** both (whole-brain cluster-corrected analyses at Z = 2.3, FWE p = 0.05, plus leave-one-out independently defined ROI extractions for time courses and between-subject correlations, and one small-volume correction within a 725-voxel anatomical rTPJ mask from Mars et al., 2012)

**Contrasts:**

- Chosen expected value at decision (positive
- vmPFC, planum polare
- voxel-wise Z > 3.1, p < 0.001, did not survive cluster correction)
- Signed reward prediction error at feedback (positive
- ventral and dorsal striatum, vmPFC, PCC, superior lateral occipital cortex, anterior STS
- cluster-forming Z = 3.1, FWE p = 0.01)
- Expertise estimate at decision, agent-type independent, (people + algorithms) contrast (rmPFC, ACCg, PCC/precuneus, dlPFC
- Z = 2.3, whole-brain cluster corrected p = 0.05)
- Simulation-based unsigned aPE at the observed agent's prediction, agent-type independent (rTPJ, dmPFC, rSTS/rMTG, PMv/PMd)
- Evidence-based unsigned aPE at feedback, agent-type independent, ((AC+DC)+(AI+DI)) x people + ((AC+DC)+(AI+DI)) x algorithms (rdlPFC, lateral precuneus)
- Differential social updating: ((AC - DC) - (AI - DI)) x people - ((AC - DC) - (AI - DI)) x algorithms at feedback (left lOFC, mPFC
- Z = 2.3, whole-brain cluster corrected p = 0.05), replicated with regressors from the differential RL model (Z > 3.1, p < 0.001 uncorrected, Figure S4B)
- Between-subject: sequential-model fit x expertise effect (rmPFC, dmPFC, PCC)
- model fit x simulation-based aPE (rTPJ, small-volume corrected in a 725-voxel rTPJ mask)
- model fit x evidence-based aPE (rdlPFC, ldlPFC, PMd, rCaudate, temporo-occipital cortex)
- relative evidence weighting sigma/(rho+sigma) x evidence-based aPE (rdlPFC)
- Direct people minus algorithms contrasts on expertise estimates and on simulation-based aPEs: no significant differences anywhere

**Key regions:** Expertise estimates at decision in rmPFC, ACCg and precuneus/PCC; simulation-based ability prediction errors in rTPJ, dmPFC, rSTS/MTG and premotor cortex; evidence-based ability prediction errors in rdlPFC and lateral precuneus; expected value in vmPFC and reward prediction errors in ventral and dorsal striatum; the people-versus-algorithm credit-assignment asymmetry in left lOFC and mPFC. No region distinguished people from algorithms for expertise estimates or simulation-based aPEs.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, striatum, PCC/precuneus, ACC, dlPFC, TPJ, STS, dmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Chosen value at decision - vmPFC | 8 | 38 | -14 |
| Chosen value at decision - planum polare | -44 | -10 | -12 |
| Reward prediction error at feedback - ventral striatum (L) | -10 | 6 | -12 |
| Reward prediction error at feedback - ventral striatum (R) | 10 | 10 | -8 |
| Reward prediction error at feedback - vmPFC | -4 | 44 | -12 |
| Reward prediction error at feedback - dorsal striatum (R) | 16 | 6 | 16 |
| Reward prediction error at feedback - PCC | 4 | -36 | 38 |
| Reward prediction error at feedback - superior lateral occipital cortex | -18 | -60 | 46 |
| Reward prediction error at feedback - anterior STS | 58 | -4 | -10 |
| Expertise at decision - PCC/precuneus | 6 | -44 | 20 |
| Expertise at decision - ACCg | 2 | 14 | 30 |
| Expertise at decision - rmPFC | 10 | 56 | 4 |
| Expertise at decision - dlPFC | -30 | 42 | 20 |
| Simulation-based expertise PE at observed agent choice - PMv | 44 | 12 | 16 |
| Simulation-based expertise PE at observed agent choice - PMd | 44 | 8 | 46 |
| Simulation-based expertise PE at observed agent choice - rTPJ | 52 | -58 | 34 |
| Simulation-based expertise PE at observed agent choice - dmPFC | 10 | 38 | 34 |
| Simulation-based expertise PE at observed agent choice - rSTS/MTG | 60 | -34 | -10 |
| Evidence-based expertise PE at feedback - lateral precuneus | -20 | -56 | 28 |
| Evidence-based expertise PE at feedback - rdlPFC | 28 | 48 | 26 |
| Differential evidence-based aPEs (people vs algorithms) at feedback - lOFC | -30 | 44 | -12 |
| Differential evidence-based aPEs (people vs algorithms) at feedback - mPFC | 14 | 44 | 4 |
| Between-subject, sequential model fit x expertise - rmPFC/dmPFC | 0 | 46 | 44 |
| Between-subject, sequential model fit x expertise - rmPFC | 8 | 58 | -2 |
| Between-subject, sequential model fit x expertise - PCC | -6 | -22 | 28 |
| Between-subject, sequential model fit x simulation-based aPE - rTPJ | 48 | -66 | 30 |
| Between-subject, sequential model fit x evidence-based aPE - temporo-occipital cortex | -58 | -58 | -22 |
| Between-subject, sequential model fit x evidence-based aPE - PMd | -20 | 2 | 58 |
| Between-subject, sequential model fit x evidence-based aPE - rdlPFC | 30 | 46 | 24 |
| Between-subject, sequential model fit x evidence-based aPE - rCaudate | 18 | 20 | 0 |
| Between-subject, sequential model fit x evidence-based aPE - ldlPFC | -34 | 38 | 20 |
| Between-subject, sequential relative to evidence model fit x simulation-based aPE - occipital pole | -10 | -98 | -19 |
| Between-subject, sequential relative to evidence model fit x simulation-based aPE - rdlPFC | 30 | 44 | 24 |
| Between-subject, sequential relative to evidence model fit x simulation-based aPE - temporo-occipital cortex | -58 | -56 | -24 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens TIM-TRIO; FSL analysis) with concurrent behavioral betting; model-based fMRI

**Population:** Healthy adults (community/university sample; non-fluent English speakers and anyone with a psychiatric or neurological history excluded) (18-30 years (mean 25))

**Sample size:** N = 25 analyzed (8 female / 17 male; mean age 25 years, range 18-30). 31 recruited; 2 excluded for excessive head motion, 1 for experimenter error during data collection, 3 for showing no behavioral evidence of learning. Trials per subject: 88 observing people, 88 observing algorithms, 44 asset-prediction trials, across four runs of 55 trials.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (2013 publication; no preregistration statement in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- The authors state that 'subjects' behavior is not fully optimal for the task' because the sequential model updates on simulation as well as evidence, whereas 'only evidence-based updating is optimal' given the task's generative process
- they note this 'may be because participants believed that agents were tracking the asset in a similar way to themselves'
- regarding the people/algorithm difference they write 'A key open question concerns what factors control the construction of the prior categories that lead to this behavioral difference' and only 'speculate that one source of the difference between people and algorithms may be related to the perceived similarity of the agent to the subject'
- 'there was a tendency for the neural interaction effects to be driven by people in mPFC ... and algorithms in lOFC, although the difference was not significant'
- 'we did not find any clear differences between these regions in tracking expertise, although multivariate approaches may prove more sensitive to any such differences'
- 'unsigned aPEs at choice and feedback were indistinguishable from the surprise about the agent's prediction or outcome ... (mean correlation, r = 0.98)' and the alternative interpretations 'may reflect (1) content-selective attentional weighting or surprise signals
- (2) within- and/or between-subject variation in the direction of signed aPEs
- or (3) spatial intermixing of signed and unsigned aPE neurons at a spatial scale that cannot be resolved with fMRI'
- 'the objective of this study is not to make a strong claim about whether or not computations about expertise necessarily involve a Bayesian updating mechanism'
- 'we use the term expertise loosely to refer to the participants' beliefs about the performance level of an agent within a specified domain. This is most likely to be an oversimplification in the real world, where an agent's expertise is likely to depend on context'
- 'the difficulty of the setting will modulate real-world agent performance and likely expertise judgments. Determining the role of these contextual factors in evaluating others will provide a richer characterization of social learning in naturalistic settings'
- in the supplement, 'These two related variables were too highly correlated to differentiate in the current study' and 'the current study cannot determine if the identified neural signals reflect the attentional weighting proposed by such models, or the prediction errors themselves'
- 'it is unlikely that subjects uncovered the full structure of the process underlying the agents' predictions'
- also 'It may also be important that our algorithm possessed agency in that they made explicit predictions, just as people did', qualifying the interpretation of the shared human/algorithm neural signals

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | general; source+target+context |
| Neural | dissociated |

## Fields flagged low or medium confidence

- effect_size (MEDIUM): the paper reports almost no standardized effect sizes for behavior; only between-subject Pearson r values from ROI analyses and model-comparison BIC/NlogL values qualify. Behavioral effects are reported as t and F statistics, which I have transcribed rather than converted.
- social_param (MEDIUM): the winning model has no formally social free parameter; my designation of the differential RL learning rates and of rho/sigma as the social parameters is an interpretation of the paper's own framing, not a label the authors apply.
- model_class (MEDIUM): the authors describe their model as Bayesian belief updating about ability; 'latent-trait inference / credit assignment' is my functional categorization.
- model_mb_mf (MEDIUM): the paper calls the winning model 'a model-based sequential learning algorithm' and 'a model-based learning algorithm', but it is Bayesian rather than an MB/MF RL hybrid in the Daw sense; I have recorded it as Bayesian/model-based.
- wc_rule8 (MEDIUM): scored Yes on the basis of Figure 2C (model-predicted versus actual choice frequencies overall and separately for people and algorithms) and Figure 2A (model ability estimates against true agent probabilities), which constitute a posterior predictive check; the authors do not use that term and report no formal simulated-data validation.
- wc_rule2 (HIGH but note): 11 ability-tracking models plus 2 asset models were compared, spanning four conceptually distinct hypotheses (full, evidence, simulation, sequential) in both Bayesian and RL implementations.
- n_params for the weighted semi-Bayesian and differential RL models (MEDIUM): counts are my arithmetic from the described parameters (beta + rho + sigma; beta + 8 learning rates); the paper does not state them numerically.
- players (HIGH for structure, LOW for whether the human agents should count as social partners): the pictured people never actually made the predictions attributed to them.
- ecological_validity (MEDIUM): my synthesis, though closely based on the authors' own caveats about the term 'expertise'.
- analysis_type (HIGH): whole-brain cluster correction plus leave-one-out ROIs and one SVC are all explicitly described.

---

Study ID `bfd5449763c31dc93_s1` · [Open this study on the review website](../index.html#paper/boorman2013a)
