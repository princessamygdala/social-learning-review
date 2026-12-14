# Wang et al. (2026)

**The mechanistic role of psychological expectations in human-humanoid robot cooperation**

Wang, X., Zuo, M., Schwieter, J. W., & Liu, H. (2026). The mechanistic role of psychological expectations in human-humanoid robot cooperation. Biological Psychology, 204, 109202. https://doi.org/10.1016/j.biopsycho.2026.109202

2026 · peer-reviewed journal · [DOI: 10.1016/j.biopsycho.2026.109202](https://doi.org/10.1016/j.biopsycho.2026.109202)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** How psychological expectations (trial-by-trial expected values of a potential partner's willingness to cooperate) are formed and updated when people choose between cooperation partners, and whether the behavioral and neural mechanisms of that updating differ when the candidate partners are humans versus humanoid robots. The authors define psychological expectations as internal predictive models built through social experience and ask whether people treat humanoid robots as social agents (CASA / Media Equation predictions) or as categorically different, non-social tools.

**Task description:** Participants in the scanner performed a partner-choice variant of the repeated prisoner's dilemma (adapted from Jin et al., 2023): on each trial two same-category, gender-matched images appeared (two male faces, two female faces, two black-eyed humanoid robots, or two yellow-eyed humanoid robots) and the participant chose one as a cooperation partner. One member of each pair was pre-set to have high willingness to cooperate (75% chance of an equal payoff) and the other low willingness (25%); participants then saw the chosen partner's cooperation decision and the resulting point split (self 200/other 200 or self 100/other 300).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (the chosen partner) - the partner's displayed cooperation decision, together with the non-social point payoff received on that trial; the winning model combines the two with the weight omega. |
| Target (learns about) | Other (the chosen partner) - that partner's latent willingness to cooperate, carried as a trial-by-trial expected cooperative value V. |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | omega |
| Y, fit to | choice behavior (trial-by-trial partner selections). Model-derived expected values were then used as parametric modulators of neural activity in the fMRI GLM and as a continuous predictor of reaction times in the mixed-effects models, but the model itself was fitted to choices. |

## Computational level

**Players:** Single agent (participant), multi-target (8 partner identities: 4 human faces, 2 male and 2 female, from the Tsinghua University Face Database; and 4 Midjourney-generated humanoid robots, 2 with black eyes and 2 with yellow eyes). No live co-players: partners are static images whose cooperation responses are generated at fixed probabilities.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Partner choice; Cooperation, collaboration and coordination; Trust and trustworthiness [medium confidence]

**Agent goal:**

- Prediction: Predicting whether the chosen partner will agree to cooperate on this trial, carried as the expected cooperative value V and updated by the prediction error PE = R - V, where R combines the cooperation feedback and the point payoff via the weight omega.
- Evaluation: Maintaining an expected cooperative value for each of the eight partner identities, which the fMRI analysis uses as a parametric modulator of the partner-selection response.
- Action / policy: Choosing which of the two simultaneously presented, same-category partner images to cooperate with on each trial, via a softmax over the two learned values.

**Partner type:** mixed (Eight partner identities, four human faces from the Tsinghua University Face Database (two male, two female) and four Midjourney-generated humanoid robots (two black-eyed, two yellow-eyed), with partner type manipulated within subjects. Note that all partners, human-depicted included, were static images with preprogrammed 75%/25% cooperation probabilities rather than real interaction partners, so 'mixed' records the depicted partner type rather than a real human counterpart.)

**Setting:** lab

**Stimuli:** Static neutral human face photographs (Tsinghua University Face Database; 2 male, 2 female) and four Midjourney-generated humanoid robot images; Chinese-language text feedback about the partner's cooperation decision; numerical point outcomes for self and partner. Pre-experiment 7-point Likert ratings of familiarity, preference, and willingness to cooperate were collected for the face stimuli, and a separate sample rated how well the robot images represented a humanoid robot.

### Main results and effect sizes

- Partner selection rate did not differ between human and humanoid robot conditions (mixed-effects model, agent type b = -0.06, SE = 0.13, z = -0.46); participants preferred the high-willingness partner in both (64.2% for humanoid robots, 65.6% for humans).
- Reaction times showed a significant agent type x willingness interaction (b = -124.789, SE = 56.905, t = -2.193): participants chose faster for a highly willing human (M = 1214 +/- 259 ms) than a less willing one (M = 1293 +/- 236 ms; b = -78.55, SE = 27.26, t = -2.88), and faster for a highly willing robot (M = 1210 +/- 232 ms) than a less willing one (M = 1313 +/- 294 ms; b = -102.62, SE = 28.88, t = -3.55).
- Significant willingness x expected value interaction on RT (b = -215.058, SE = 93.094, t = -2.310): higher expected value sped choices for high-willingness partners and slowed them for low-willingness partners. The three-way agent type x willingness x expected value interaction was only marginal (b = -246.488, SE = 140.038, t = -1.760).
- Split by agent type, the willingness x expected value interaction held for humanoid robots (b = -482.55, SE = 106.96, t = -4.511) and for humans (b = -200.17, SE = 95.42, t = -2.10).
- Model comparison: the combination model in which partner type modulated the learning rate and a weighting parameter omega combined willingness and outcome rewards won (WAIC = 5174.23, SE = 106.21, pWAIC = 23.1, Akaike weight = 0.95), beating the baseline (WAIC = 5181.10, weight = 0.03), the learning-rate-only Type alpha model (WAIC = 5182.41, weight = 0.02) and the Type alpha, tau model (WAIC = 5192.66, weight = 0.00).
- Fitted learning rates were lower for robot partners (M = 0.275, SD = 0.014) than for human partners (M = 0.305, SD = 0.019); paired t(24) = -6.66.
- fMRI full factorial (agent type x willingness, expected value as parametric modulator): main effect of agent type in right precentral/postcentral gyrus (33, -39, 60) and left rolandic operculum (-54, -6, 12); main effect of willingness in right inferior temporal gyrus (51, -60, -6); interaction in right precentral gyrus (45, -9, 54) and right putamen (33, -3, -3).
- ROI follow-up: in right precentral gyrus, higher expected value predicted greater activation for high-willingness robots and lower activation for low-willingness robots (b = 0.35, SE = 0.15, t = 2.35), with no such pattern for humans. In right putamen, higher expected value predicted lower activation for high-willingness humans and greater activation for low-willingness humans (b = 0.23, SE = 0.072, t = 3.20), with no such pattern for robots.
- gPPI: choosing a high- over a low-willingness humanoid robot increased right precentral gyrus connectivity with left middle temporal gyrus (peak -48, -57, 12, t = 3.13) and left superior temporal gyrus (-45, -3, -9, t = 3.18); choosing a low- over a high-willingness human increased right putamen connectivity with precentral gyrus (39, -18, 60, t = 3.20), cerebellum 4/5 (9, -45, 0, t = 3.65) and cerebellum 6 (27, -57, -18, t = 3.29).
- Correlations between individual learning rates and gPPI connectivity strength (Table S3) ranged from r = -0.21 to r = 0.45; none survived FDR correction (smallest FDR-corrected p = 0.37).

**Effect sizes:**

- No standardized effect sizes (Cohen's d, r for group effects, eta-squared, R-squared, odds ratio) are reported for the main behavioral, modeling or fMRI results. The paper reports unstandardized mixed-model coefficients with standard errors and t/z statistics (agent type on selection rate b = -0.06, SE = 0.13; agent type x willingness on RT b = -124.789, SE = 56.905; willingness x expected value on RT b = -215.058, SE = 93.094; three-way b = -246.488, SE = 140.038; robot simple effect b = -482.55, SE = 106.96; human simple effect b = -200.17, SE = 95.42), ROI betas (right precentral b = 0.35, SE = 0.15; right putamen b = 0.23, SE = 0.072), model-fit statistics (WAIC values and Akaike weights, winning model weight = 0.95), and fitted learning rates (robot M = 0.275, SD = 0.014; human M = 0.305, SD = 0.019). The only correlation coefficients in the paper are the supplement's learning rate x connectivity Pearson r values (-0.21 to 0.45, none surviving FDR). An a priori effect size of f = 0.25 was assumed for the power analysis but is not an observed effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the selected partner, a human face or a humanoid robot image; the robot condition is a social source only in the attributed sense, since the agent is artificial and its responses are pre-scripted). [social] |
| Source content | outcome. Two components enter the model's reward term explicitly: (a) the partner's cooperation decision displayed as social feedback ('The one you chose agrees to cooperate'), which is social outcome content, and (b) the point payoff for the trial (self 200/other 200 or self 100/other 300), which is non-social outcome content. The winning model weights these two with a free parameter omega, so the source content is **joint** across a social and a non-social stream. [joint; social and non-social components] |
| Target type | other (the specific partner identity chosen on that trial). Four partner identities per category are encountered repeatedly. [social] |
| Target content | state (the partner's latent willingness to cooperate), expressed in the model as an expected value V for that partner. The paper frames this expected value as simultaneously an estimate of the partner's cooperative willingness and of the potential payoff of interacting with them, so the target content mixes a social trait/disposition estimate with a value estimate. [social] |

## Algorithmic level

**Winning model:** Bayesian hierarchical Rescorla-Wagner model, 'combination' variant in which partner type modulates the learning rate and a weighting parameter combines the two reward streams: PE_t = R_t - V_t; V_{t+1} = V_t + alpha * PE_t; R_t = omega * Rw + (1 - omega) * Ro, where Rw is the reward of the final result (point payoff) and Ro is the reward of successful cooperation, and alpha differs by partner type (human vs humanoid robot). Choice is generated by a softmax with inverse temperature tau, which in the winning model does NOT vary with partner type. Initial values V(1) and V(2) set to zero. Fitted learning rates: robot alpha = 0.275 (SD 0.014), human alpha = 0.305 (SD 0.019).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating with a softmax choice rule), estimated as a Bayesian hierarchical model.

**Class:** Prediction error learning about a partner's cooperative value, with a reward-composition weight that mixes social cooperation feedback and monetary-style outcome into the teaching signal.

**MB / MF / Bayesian:** MF (model-free Rescorla-Wagner prediction error learning, estimated with Bayesian hierarchical fitting)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - learning rate, allowed to differ by partner type in the winning model; fitted means humanoid robot M = 0.275 (SD 0.014), human M = 0.305 (SD 0.019). tau - softmax inverse temperature, governing how strongly choices follow the value difference between the two partners; in the winning model it is NOT modulated by partner type and no fitted value is reported anywhere. omega [S] - weight combining the reward of the final point result (Rw) and the reward of successful cooperation (Ro) in the teaching signal R_t; no fitted value is reported. V(1), V(2) - partner expected values, initialized at zero (fixed, not free). No fitted values for tau or omega, no group-level hyperparameter values, no credible intervals and no number of free parameters per model are given in the main text or the supplement; the supplement contains only three tables of brain coordinates and connectivity correlations.

**Social parameter(s):** omega [S]: the weighting parameter that determines how much the trial's teaching signal is driven by the partner's cooperation decision (the social willingness signal, Ro) versus the point payoff obtained (Rw), in R_t = omega * Rw + (1 - omega) * Ro. Its inclusion is what makes the combination model win. A second, partner-type-indexed social component is the learning rate alpha, which the winning model allows to take different values for human and humanoid robot partners (0.305 vs 0.275). No fitted value of omega itself is reported.

**Social parameter, fitted value:** omega

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Baseline (null) hierarchical RL model - no difference between partner types; considers only whether cooperation was achieved | Rescorla-Wagner / hierarchical RL | Not stated; pWAIC = 18.50 (effective number of parameters) | WAIC = 5181.10, SE = 102.20, Akaike weight = 0.03 |
| Type alpha - partner type impacts the learning rate | Rescorla-Wagner / hierarchical RL | Not stated; pWAIC = 18.20 | WAIC = 5182.41, SE = 101.45, weight = 0.02 |
| Type alpha, tau - partner type impacts both learning rate and inverse temperature | Rescorla-Wagner / hierarchical RL | Not stated; pWAIC = 19.20 | WAIC = 5192.66, SE = 101.54, weight = 0.00 |
| Combination model, Type alpha, omega (WINNER) - partner type impacts the learning rate and a weight omega combines partner willingness and cooperation reward in the teaching signal | Rescorla-Wagner / hierarchical RL | Not stated; pWAIC = 23.1 | WAIC = 5174.23, SE = 106.21, weight = 0.95 |

**Comparison metric:** WAIC (widely applicable information criterion) with standard errors, effective parameter counts (pWAIC), and Akaike-style model weights. No BIC, AIC, LOOIC, exceedance probability, cross-validation accuracy or likelihood ratio test is reported.

**Fitting method:** group-level-fit (Bayesian hierarchical fitting across participants). The paper states that 'we applied a Bayesian hierarchical reinforcement learning algorithm to model the experimental data' and reports per-participant learning rates that were entered into a paired t-test, so individual-level posterior estimates were obtained within the hierarchical fit. The sampler, software, number of chains, iterations and convergence diagnostics (e.g. R-hat) are not reported anywhere in the main text or supplement.

**Fitted data:** choice behavior (trial-by-trial partner selections). Model-derived expected values were then used as parametric modulators of neural activity in the fMRI GLM and as a continuous predictor of reaction times in the mixed-effects models, but the model itself was fitted to choices.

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

**fMRI model type:** model-based fMRI (parametric regressors) plus generalized PPI. First-level GLMs included, per condition (human, humanoid robot), the onsets of trials where the high-willingness partner was chosen (R1) and where the low-willingness partner was chosen (R2), and the parametric modulation of each by the model-derived expected value (R3, R4), with six motion parameters as nuisance regressors and a double-gamma HRF. Second level was a full-factorial design with partner type (human vs humanoid robot) x cooperation willingness (high vs low) under expected-value modulation. gPPI models used the right precentral gyrus and right putamen as seeds, with partner type as the psychological variable, seed eigenvariate as the physiological variable, and six motion parameters plus first derivatives as covariates.

**Analysis type:** both

**Contrasts:**

- Main effect of agent type (Human > Humanoid robot): left rolandic operculum (-54, -6, 12
- peak intensity 21.54, 75 voxels) and right postcentral/precentral gyrus (33, -39, 60
- peak intensity 22.28, 538 voxels). No effect size beyond peak intensity is given.
- Main effect of willingness (High > Low): right inferior temporal gyrus (51, -60, -6
- peak intensity 14.38, 54 voxels).
- Agent type x willingness under expected-value modulation: right precentral gyrus (45, -9, 54
- peak intensity 11.50, 35 voxels) and right putamen (33, -3, -3
- peak intensity 17.12, 32 voxels). The main text describes this same contrast as a 'three-way interaction' including expected value, while supplement Table S1 labels it 'Agent Type x Willingness'.
- ROI post-hoc on extracted betas (6 mm spheres at peak voxels): right precentral gyrus, expected value x willingness within the robot condition (b = 0.35, SE = 0.15, t = 2.35)
- right putamen, expected value x willingness within the human condition (b = 0.23, SE = 0.072, t = 3.20).
- gPPI, human condition, Low willingness > High willingness, seed right putamen: precentral gyrus (39, -18, 60
- t = 3.20), cerebellum 4/5 (9, -45, 0
- t = 3.65), cerebellum 6 (27, -57, -18
- t = 3.29).
- gPPI, humanoid robot condition, High willingness > Low willingness, seed right precentral gyrus: middle temporal gyrus (-48, -57, 12
- t = 3.13), superior temporal gyrus (-45, -3, -9
- t = 3.18).
- All whole-brain maps used GRF correction with a voxel-level threshold of p < .01, cluster-level p < .05 and a minimum cluster size of 26 voxels
- the authors themselves label the whole-brain findings exploratory.

**Key regions:** Expected value modulated right putamen activity only for human partners (increasing for low-willingness humans, decreasing for high-willingness humans) and right precentral gyrus activity only for humanoid robot partners (increasing for high-willingness robots, decreasing for low-willingness robots). Human partners engaged reward-related striatum; robot partners engaged premotor/embodied-cognition cortex, which in turn coupled with left middle and superior temporal gyrus (framed by the authors as TPJ-adjacent mentalizing cortex) when a cooperative robot was chosen. Left rolandic operculum and right inferior temporal gyrus showed main effects of agent type and willingness respectively.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left rolandic operculum (Human > Humanoid robot) | -54 | -6 | 12 |
| Right postcentral gyrus (Human > Humanoid robot; called right precentral gyrus in the main text) | 33 | -39 | 60 |
| Right inferior temporal gyrus (High > Low willingness) | 51 | -60 | -6 |
| Right precentral gyrus (Agent type x willingness) | 45 | -9 | 54 |
| Right putamen (Agent type x willingness) | 33 | -3 | -3 |
| Precentral gyrus, seed right putamen, human Low > High willingness | 39 | -18 | 60 |
| Cerebellum 4/5, seed right putamen, human Low > High willingness | 9 | -45 | 0 |
| Cerebellum 6, seed right putamen, human Low > High willingness | 27 | -57 | -18 |
| Middle temporal gyrus, seed right precentral gyrus, robot High > Low willingness | -48 | -57 | 12 |
| Superior temporal gyrus, seed right precentral gyrus, robot High > Low willingness | -45 | -3 | -9 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (GE Discovery MR750 3T; EPI TR = 2000 ms, TE = 30 ms, 33 axial slices, voxel 3.5 x 3.5 x 4.2 mm; preprocessing in DPABI, DARTEL normalization to MNI, 6 mm FWHM smoothing; first-level SPM12) combined with behavioral analysis (linear and generalized linear mixed-effects models in R) and Bayesian hierarchical reinforcement learning modeling. Generalized psychophysiological interaction (gPPI) connectivity analysis was also run.

**Population:** Healthy young adults, university/community sample in China (Liaoning Normal University). No clinical, developmental or patient group. All participants reported prior experience with AI but used it for no more than 30 minutes per day over the preceding 3 months. (Mean 24.2 years, SD 2.8. The minimum and maximum ages are not reported.)

**Sample size:** N = 25 analyzed (15 female, 10 male; M = 24.2 +/- 2.8 years). 30 were recruited; 2 failed to finish the task and 3 were excluded for excessive head motion. All right-handed, normal or corrected-to-normal vision, no reported language or neurological problems, all with prior AI experience but no more than 30 min per day over the preceding 3 months. Task: 4 blocks x 30 trials = 120 trials, plus 16 practice trials. Two separate stimulus-rating samples are also described: paired t-tests on face ratings are reported with t(33), implying 34 raters (the N is never stated), and 37 independent participants rated how well the robot images represented a humanoid robot. An a priori G*Power analysis called for 241 participants; the authors acknowledge the realized N = 25 falls far short and label the whole-brain analyses exploratory.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our sample size (n = 25) was relatively small
- while such sample sizes are common and methodologically justified in computational social neuroscience, they may limit the generalizability of our findings to broader populations
- future studies with larger, more diverse samples are needed to replicate and extend these results, particularly to examine potential individual differences in neural responses to human versus robotic partners
- a second limitation is the design of the repeated Prisoner's Dilemma (rPD) task, in that our version employs fixed cooperation rates (high approximately 75%, low approximately 25%) and deterministic feedback, which simplify the dynamic, context-dependent nature of real-world human-robot cooperation
- thirdly, our paradigm relied on static, image-based representations of humanoid robots rather than real-time, embodied interaction, and subsequent work should incorporate interactive tasks with physically embodied robots that enable bidirectional communication, mutual adaptation, and dynamic feedback
- finally, future studies should consider including a non-social control condition to more clearly distinguish social processing from general reward-learning mechanisms
- the reported power estimation may not fully capture the effective statistical power of the whole-brain analyses, and thus the whole-brain findings should be considered exploratory in nature.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params and social_param (MEDIUM): the equations for PE, V update and the reward composition are given in the main text, but no fitted values for tau or omega, no parameter counts and no priors appear anywhere; the supplement contains no modeling content. What is recorded is complete relative to what the paper reports, not complete in itself.
- all_models_tested n_params (LOW): the paper never states the number of free parameters for any model. I recorded pWAIC (the WAIC effective parameter count) instead and labeled it as such; pWAIC is not the same quantity as the number of free parameters.
- how_model_fit (MEDIUM): 'Bayesian hierarchical' is stated explicitly, so group-level fitting is HIGH confidence, but per-participant learning rates are also reported and analyzed, so the fit yielded individual estimates; the sampler and software are never named.
- contrast label for the interaction (MEDIUM): the main text calls it a three-way interaction including expected value; supplement Table S1 heads the same rows 'Agent Type x Willingness'. I reported both readings rather than choosing.
- coordinates_peak region label at 33, -39, 60 (LOW): main text says right precentral gyrus, Table S1 says right postcentral gyrus. Recorded as the supplement labels it, with the discrepancy noted.
- wc_rule2 (MEDIUM): four model variants were compared, so competing hypotheses are represented, but they are nested variants of a single Rescorla-Wagner architecture rather than structurally distinct hypotheses (e.g. no Bayesian or model-based alternative).
- effect_size (HIGH confidence that no standardized effect sizes are reported): verified across the full Results, both tables in the main text and all three supplement tables.
- sample_size for the stimulus-rating samples (LOW): the face-rating sample size is never stated; t(33) implies 34 raters, which is my inference.
- omega direction (MEDIUM): the text says 'Rw represents the reward of the final result, and Ro represents the reward of successful cooperation', so omega weights the point payoff and (1 - omega) the cooperation signal. That mapping is taken directly from the paper but the notation is not defined elsewhere, and Rw/Ro are not further explained.

---

Study ID `620d35d05a154fcae_s1` · [Open this study on the review website](../index.html#paper/wang2026e)
