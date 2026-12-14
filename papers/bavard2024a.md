# Bavard et al. (2024)

**Humans can infer social preferences from decision speed alone**

Bavard, S., Stuchly, E., Konovalov, A., & Gluth, S. (2024). Humans can infer social preferences from decision speed alone. PLoS Biology, 22(6), e3002686. https://doi.org/10.1371/journal.pbio.3002686

2024 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.3002686](https://doi.org/10.1371/journal.pbio.3002686)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether observers can learn another person's social preference (preferred self-other point allocation) from observing that person's response times alone, compared with observing choices alone, both, or neither, and which computational model (observational RL versus Bayes-optimal) captures this learning.

**Study focus (LLM generated):** Observational learning of another person's social preference (preferred self-other monetary allocation) from observing that person's choices and/or decision speed (response times) in a Dictator Game; trait/preference inference about others

**Task description:** In a Dictator Game variant, 16 dictators repeatedly chose between two two-color circles representing point splits between themselves and another anonymous person, and their choices and response times were recorded. A separate sample of 46 observers first played the same Dictator Game themselves and then watched 12 pre-recorded trials from each of the 16 dictators under a 2x2 within-subject design (dictator's choice shown or hidden x dictator's RT shown or hidden), estimating that dictator's preferred allocation on a slider before observation and after every 4 trials, then predicting the dictator's choices on 4 previously unseen decision problems.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (an observed dictator); their allocation choices and/or their response times in a Dictator Game |
| Target (learns about) | other (the dictator); their social preference, i.e. their preferred self-other point allocation |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | P0 (initial preference estimate), α (learning rate), ω (weight on RT-derived vs choice-derived outcome), beta_p (softmax inverse temperature for prediction trials), σ (SD of the normal likelihood on slider estimates) |
| Y, fit to | self-report ratings (slider estimates of the dictator's preferred allocation, 4 per dictator) and choice behavior (observers' choices on the 4 prediction trials per dictator). Observers' own response times were analyzed with GLMMs but were not fitted or simulated by the model (the authors state RTs are not simulated by their model). |

## Computational level

**Players:** Single agent (observer), multi-target (16 pre-recorded dictators observed one at a time); observation is non-interactive, and the dictators' allocations affected a third anonymous person

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Learning strategies, modalities and selection; Affective, moral and prosocial learning; Preference learning; Observational learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting which allocation each dictator would choose in four previously unseen binary decision problems after 12 observed trials.
- Inference: Inferring each dictator's hidden social preference (their most preferred self-other allocation on a slider) from observed choices, response times, both, or the option sets alone.
- Simulation / planning: Simulating the dictator's decision process when predicting their choices: observers' prediction RTs tracked the dictator's trial difficulty rather than their own, interpreted as putting themselves in the dictator's shoes.

**Partner type:** human (Sixteen real dictators (University of Basel students) whose choices and RTs were pre-recorded in a separate Dictator Game session and replayed to 46 observers; no live interaction.)

**Setting:** lab

**Stimuli:** Two-color (blue/red) circles whose segments represent the proportion of points allocated to self versus another person; observed choice indicated by a black square around the chosen option; observed RT indicated by the time interval between allocation onset and choice onset; continuous slider with a matching allocation display for preference estimates; monetary bonus points

### Main results and effect sizes

- Dictators' RT decreased with the subjective-value difference between the two allocations (negative regression coefficient of difficulty on RT in all conditions, all 16 dictators; Fig 1D, coefficient values not given numerically in the text)
- Dictators' social preference estimated from choices alone (softmax) correlated with the preference estimated from RT alone (DDM): Spearman rho(14) = 0.83
- Observers' estimation accuracy exceeded the empirical chance level (0.65) in every condition: overall t(45) = 22.59, d = 3.33; none d = 1.02; RT only d = 2.20; choice only d = 2.95; both d = 3.51
- Accuracy ordering across conditions: none < RT only (d = 0.64), none < choice only (d = 1.37), none < both (d = 1.51), RT only < choice only (d = 0.90), RT only < both (d = 1.06), choice only vs both not different (d = 0.09)
- Correlation between the dictator's true preference and the observer's final estimate: none rho(182) = 0.13 (not significant), RT only rho(182) = 0.41, choice only rho(182) = 0.84, both rho(182) = 0.84
- ANOVA condition x estimation number: main effect of condition F(3,135) = 36.84, eta-squared = 0.45; main effect of estimation number F(3,135) = 80.71, eta-squared = 0.64; interaction F(9,405) = 13.58, eta-squared = 0.23 (Huynh-Feldt corrected)
- Prediction phase accuracy: main effect of choice visibility F(1,45) = 91.52, partial eta-squared = 0.67; no effect of RT visibility F(1,45) = 2.07, partial eta-squared = 0.04; no interaction (partial eta-squared = 0.05). Accuracy and consistency both above 0.5 (accuracy t(45) = 23.11, d = 3.41; consistency t(45) = 36.01, d = 5.31); consistency showed a small effect of choice visibility (F(1,45) = 5.61, partial eta-squared = 0.11)
- Observers' own prediction RT tracked the observed dictator's RT: GLMM main effect of trial duration estimate = 0.32 (SE = 0.086); choice visibility estimate = -0.26 (SE = 0.086); RT visibility estimate = 0.19 (SE = 0.091); duration x RT visibility estimate = 0.37 (SE = 0.090). When choosing for themselves the duration effect was present only for trials shared with similar dictators (estimate = 0.40, SE = 0.079) and not dissimilar ones (estimate = 0.066, SE = 0.037)
- Observers' own preference correlated with their pre-observation first estimate (rho(44) = 0.38) and with their average estimate per condition (none rho(44) = 0.56; RT only 0.48; choice only 0.31; both 0.27, not significant), indicating self-anchoring that decreased as information increased
- The modified RL model reproduced observers' accuracy, learning curves and estimated trial difficulty (RL-derived difficulty vs behavioral difficulty rho = 0.75); the Bayes-optimal benchmark did not (rho = 0.63 for difficulty, and BO predictions did not track observers' last estimates: rho(44) = 0.10, not significant, versus RL rho(44) = 0.47; Fisher's z = 1.89)

**Effect sizes:**

- Cohen's d: 3.33 (overall accuracy vs empirical chance); per condition vs chance d = 1.02 (none), 2.20 (RT only), 2.95 (choice only), 3.51 (both); pairwise d = 0.64, 1.37, 1.51, 0.90, 1.06, 0.09; prediction accuracy vs chance d = 3.41; consistency vs chance d = 5.31. Generalized eta-squared: 0.45 (condition), 0.64 (estimation number), 0.23 (interaction). Partial eta-squared: 0.67 (choice visibility on prediction accuracy), 0.04 (RT visibility), 0.05 (interaction), 0.11 (choice visibility on consistency), 0.00 (RT visibility on consistency). Spearman rho: 0.83 (dictator preference from choices vs from RT), 0.13/0.41/0.84/0.84 (true vs estimated preference by condition), 0.38/0.56/0.48/0.31/0.27 (observers' own preference vs estimates), 0.47 (RL predictions vs behavior), 0.10 (BO predictions vs behavior), 0.75/0.63 (RL/BO estimated difficulty). GLMM unstandardized estimates with SEs as listed in main_result. No model-fit effect sizes (no R-squared, BIC or pseudo-R-squared) are reported for the computational models.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a pre-recorded dictator, one of 16) [social] |
| Source content | action/policy (the dictator's observed allocation choice) AND decision speed (the dictator's response time). NEW CATEGORY: response time does not map onto stimulus / state / action-policy / outcome, so a new source-content category is created here: 'process signal (decision speed)', i.e. a by-product of the other agent's decision process rather than the action itself. In the 2x2 design the two source contents are crossed (choice visible or not x RT visible or not), so in the 'both' condition the source content is joint (action/policy + process signal) and in the 'none' condition no source content is provided beyond the option set itself. [social] |
| Target type | other (the observed dictator) [social] |
| Target content | state (the dictator's hidden mental state / stable trait: their preferred allocation of points between self and another person, i.e. their social preference) [social] |

## Algorithmic level

**Winning model:** Modified delta-rule RL on the estimated social preference P: P_t = P_(t-1) + alpha * delta_t, delta_t = O_t - P_(t-1), with a mixed outcome O_t = O_choice, t * (1 - omega) + O_RT, t * omega; O_choice = 1/0 for selfish/prosocial chosen option, O_RT = midpoint of the two allocations if the trial was slow, else the higher-subjective-value option coded 1/0. Free parameters: P0, alpha, omega, beta_p (softmax inverse temperature for prediction trials), sigma (SD of the normal likelihood on slider estimates). No fitted parameter values are reported anywhere in the main text.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning (applied to a scalar preference estimate rather than option values). Supporting models of a different mathematical form: drift-diffusion model (used to estimate each dictator's preference from RT alone, and as the assumed generative model inside the Bayes-optimal benchmark) and softmax/logit choice model (used to estimate each dictator's preference from choices alone); the losing benchmark is Bayesian posterior updating over a DDM parameter space.

**Class:** prediction error learning about another agent's latent preference (social inference by trial-by-trial error correction); the rejected benchmark is optimal belief updating / inverse inference over a generative model of the other's decision process

**MB / MF / Bayesian:** MF (the winning model is a model-free delta-rule updater), although its outcome term embeds a simple assumption about how the dictator's choices and speed relate to their preferred allocation; the rejected benchmark is Bayesian (posterior updating over a DDM generative model)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- P0 = initial estimated preference of the observed dictator, free parameter [S]; alpha = learning rate for updating the estimated social preference [S]; omega = weight (0 < omega < 1) on RT-derived versus choice-derived outcome information [S]; beta_p = softmax inverse temperature governing the observer's choices on prediction trials; sigma = standard deviation of the normal likelihood linking model estimate to the observer's slider estimate (Eq 13 calls sigma a free parameter, while the fitting paragraph says a fixed number was used for its starting value). No mean fitted values are reported for any parameter anywhere in the main text.

**Update rule (LLM generated):**

```text
P_t = P_{t−1} + α ∗ δ_t (6); δ_t = O_t − P_{t−1} (7); O_t = O_{Ch, t} ∗ (1 − ω) + O_{RT, t} ∗ ω (12); choice-only outcome O_t = 1 if choice_t = max{left_t, right_t}, 0 otherwise (9); RT-only outcome O_t = (left_t + right_t)/2 if RT_t > mean(RT_{1:t}), else 1 if max{s(left_t), s(right_t)} = max{left_t, right_t}, 0 otherwise (10); prediction-trial likelihood ll_t = −1/(1 + e^{β_p ∗ (s(unchosen_t) − s(chosen_t))}) (14) with s(right) = 1 − (right − P)² (2) (Materials and Methods, 'Reinforcement learning models', pp. 18-20)
```

**Social term (LLM generated):**

```text
The whole learned quantity is social: P_t is the estimated social preference (preferred self-allocation) of the observed dictator, and O_t (Eqs. 8-12) is built from the dictator's observed choice and/or decision speed, with ω the weight on RT-derived information (Materials and Methods, pp. 18-20)
```

**Social parameter(s):** omega: the weight placed on response-time information relative to choice information when updating a belief about another person's social preference; alpha: the rate at which the belief about the other person's preferred allocation is updated by prediction error; P0: the observer's prior belief about a newly encountered dictator's preference (empirically anchored on the observer's own preference)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Modified RL model with choice/RT outcome weighting (winning model, main text) | delta-rule RL (Rescorla-Wagner form) on a preference estimate | 5 | qualitative model comparison: simulated learning curves and accuracy superimposed on behavior (Fig 4A, 4B, S6A), Spearman correlation of model-predicted vs observed last estimates (rho(44) = 0.47) and of model-derived vs behavioral estimated difficulty (rho = 0.75) |
| Basic RL model (delta-rule without the omega choice/RT weighting; reported only in S6 Fig B and S3 Text) | delta-rule RL | 4 | qualitative model comparison (S6 Fig); no numbers available in the main text and the supplement was not accessible |
| Bayes-optimal (BO) model with informative priors over a DDM generative model of the dictator | Bayesian posterior updating over drift-diffusion model parameters (Wiener first-passage-time likelihood) | 5 | qualitative comparison: failed to match observers' accuracy in all conditions (S5 Fig), model-predicted vs observed last estimates rho(44) = 0.10 (not significant), difficulty rho = 0.63; Fisher's z = 1.89 for the RL-vs-BO correlation difference |
| Bayes-optimal model with uninformative uniform priors (S6 Fig D) | Bayesian posterior updating over DDM parameters | 5 | qualitative model comparison (S6 Fig); no numbers in main text, supplement not accessible |
| Drift-diffusion model fitted to the 16 dictators' RTs only (measurement model for the dictators, not a model of observer learning) | drift-diffusion model with drift a linear function of the subjective-value difference | 3 | maximum likelihood over both choice boundaries; validated by simulation against dictators' choices and RTs (S9 Fig); preference estimate correlated with the choice-based estimate at rho(14) = 0.83 |
| Softmax/logit choice model fitted to the 16 dictators' choices only (measurement model for the dictators) | softmax over subjective values of allocations | 2 | maximum likelihood; preference estimate correlated with the RT-based DDM estimate at rho(14) = 0.83 |

**Comparison metric:** Qualitative model comparison only: simulated data superimposed on behavioral learning curves and accuracy, Spearman correlations between model-predicted and observed final estimates, Spearman correlations for model-derived versus behavioral estimated difficulty, and a Fisher's z test comparing the RL and BO correlations (z = 1.89). No BIC, AIC, LOOIC, exceedance probability, cross-validation accuracy or likelihood-ratio test is reported anywhere in the main text (S3 Text is titled 'Qualitative model comparison favors the RL model'; the supplement file was not available locally, so its contents are unverified).

**Fitting method:** individual-level-fit (maximum likelihood estimation minimizing deviance, 50 random starting values drawn from prior distributions: Beta(1.1,1.1) for alpha, Gamma(1.2,5) for beta_p, fixed start for sigma), plus simulate-and-compare for model comparison

**Fitted data:** self-report ratings (slider estimates of the dictator's preferred allocation, 4 per dictator) and choice behavior (observers' choices on the 4 prediction trials per dictator). Observers' own response times were analyzed with GLMMs but were not fitted or simulated by the model (the authors state RTs are not simulated by their model).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging). The Discussion speculates that theory-of-mind regions (dmPFC, TPJ, pSTS) and timing regions (pre-SMA, intraparietal sulcus) should be involved, but no data were collected.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (lab, PsychoPy; two samples: dictators and observers)

**Population:** Healthy adults, university student samples (psychology students at the University of Hamburg for observers; students at the University of Basel for dictators) (Observers: mean 21.89 years, SD 4.05 (exact range not reported). Dictators: age not reported.)

**Sample size:** N=46 observers in the main experiment (38 female, 8 male, mean age 21.89 +/- 4.05 years; psychology students, University of Hamburg; 5 additional participants excluded for not understanding the task) plus N=16 dictators (students, University of Basel; age and sex not reported) whose pre-recorded decisions were the observed stimuli

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Open Science Framework, https://osf.io/tz4dq, preregistered prior to completion of data collection; design, recruitment and three hypotheses preregistered, with a power analysis in G*Power specifying n = 46; the 4 x 4 ANOVA on learning dynamics is explicitly flagged as an amendment to the preregistered analysis)

**Code / repository:** not reported

**Limitations (from the paper):**

- We cannot rule out that there might have been an aleatoric uncertainty effect, already achieved in the choice only condition, meaning that natural constraints (such as some noise in the dictator's responses, or some sort of representational noise on the observer's end), prevented the addition of RT information on top of choice to improve participants' performance beyond this limit
- since this latter result is not in line with recent literature, which suggests that people sometimes use RT on top of choice-only information to improve their inferences and predictions, further research is needed to dig deeper into these mechanisms
- contrasting choice and RT as conflicting pieces of information would be more informative to answer this specific question, which was not the main goal of the current study
- participants showed improvement in their social preference estimation when no information was displayed, an unanticipated behavioral pattern that might reflect a form of higher-order inference, and although we implemented this idea in our specification of the RL model for the 'none' condition and obtained support for it, future research should investigate this further
- a second potential reason for suboptimal performance in the RT only condition is the need to perceive the decision speed accurately for classifying an observed decision as being either fast or slow, and making incorrect classification or being uncertain in this regard will slow down learning substantially
- an open question for future research is to elucidate the neural mechanisms that underlie the ability to learn from observing decision speed

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- n_params for the winning RL model (5) - MEDIUM: P0, alpha, omega and beta_p are unambiguously free, but sigma is called a free parameter in Eq 13 and a fixed number in the fitting paragraph, so the count could be 4. n_params for the basic RL model (4) - LOW: the basic RL model is described only as a second modified version of the standard RL model and its specification lives in the inaccessible supplement; the count is inferred as the main model minus omega. n_params for the two BO models (5) - MEDIUM: the text states that belief distributions over a total of 5 parameters of the generative model must be updated (P, beta, boundary separation, drift rate, non-decision time), but these are inferred quantities of a benchmark rather than fitted free parameters. wc_rule3 (Partial) - MEDIUM: model simulations are reported (Fig 4, S6 Fig) and a fitting-based procedure was run before the experiment to choose trials and trial order, but no pre-fitting simulation of the models' behavior for design validation is described as such. wc_rule7 (Partial) - MEDIUM: four models were compared against real data, but only qualitatively, with no quantitative model-comparison metric in the main text. wc_rule9 (Partial) - MEDIUM: model-derived latent quantities (estimated preference trajectories, estimated difficulty) are analyzed, but no fitted parameter is reported or related to any individual difference. model_mb_mf - MEDIUM: the delta-rule form is model-free, but the outcome construction encodes assumptions about the dictator's generative process, so a strict MB/MF label is a simplification. Dictator sample demographics - HIGH that they are unreported (only recruitment source and payment are given).

---

Study ID `8a602df092a7d2ff5_s1` · [Open this study on the review website](../index.html#paper/bavard2024a)
