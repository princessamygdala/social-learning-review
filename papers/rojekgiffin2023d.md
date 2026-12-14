# Rojek-Giffin et al. (2023), Study 4 of 4

**Learning rules of engagement for social exchange within and between groups**

Rojek-Giffin, M., Lebreton, M., Daunizeau, J., Fariña, A., Gross, J., & De Dreu, C. K. W. (2023). Learning rules of engagement for social exchange within and between groups. Proceedings of the National Academy of Sciences of the United States of America, 120(19), e2218443120. https://doi.org/10.1073/pnas.2218443120

2023 · peer-reviewed journal · [DOI: 10.1073/pnas.2218443120](https://doi.org/10.1073/pnas.2218443120)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](rojekgiffin2023a.md) · [Study 2](rojekgiffin2023b.md) · [Study 3](rojekgiffin2023c.md) · Study 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how proposers learn the implicit rules of engagement (group-specific acceptance thresholds) of responders from different groups through repeated ultimatum bargaining, and how their own inequality aversion shapes this learning and the beliefs they form about what these groups require to agree, and whether neural activity during bargaining reflects the model's belief-updating and inequality-aversion components (fMRI experiment).

**Study focus (LLM generated):** Learning group-specific implicit rules of engagement (fairness norms / acceptance thresholds) in repeated ultimatum bargaining as a proposer, and how the proposer's own inequality aversion biases both the offers made and the beliefs formed about what members of other groups require in order to agree. The paper's claim is that inequality aversion makes proposers sample the offer space inefficiently, so that they never learn that lenient groups would have accepted less, and end up with a systematically wrong stereotype about those groups.

**Task description:** Participants acted as proposers in repeated single-shot ultimatum games, splitting an endowment of 20 monetary units with a responder drawn on each trial from one of three responder groups, each marked by an arbitrary neutral symbol (or, in Experiments 3 and 4, a colored silhouette or slot machine) and each with a different, undisclosed acceptance threshold; after each offer they saw whether it was accepted or rejected and what they earned. Blocks alternated between a social condition, in which responders were human and their earnings were affected, and a non-social condition, in which responders were computer lotteries programmed to behave identically.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; a responder group member's accept/reject decision on one's own offer (human in the social block, computer lottery in the non-social block) |
| Target (learns about) | group; the responder group's acceptance threshold, i.e. the group's implicit norm for what offer is acceptable |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | β, mu1, mu2, Sigma1, Sigma2, ω (inequality-aversion weight, social condition only) |
| Y, fit to | choice behavior (the trial-by-trial ultimatum offer, 0-20, treated as a categorical choice among 21 options under a softmax) |

## Computational level

**Players:** Single agent (participant as proposer), multi-target (three anonymous responder groups; one responder per trial, never re-encountered, identifiable only by group marker)

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Groups, identity and social structure; Norms, conformity and collective influence; Mentalizing and social inference; Fairness and inequity; Group attributes and stereotypes; Norm learning; Preference learning

**Agent goal:**

- Prediction: Predicting the probability that a responder from a given group will accept each possible offer (0-20 MU), from the current belief mean over the group's acceptance-function intercept and slope.
- Inference: Inferring each responder group's acceptance-function parameters (intercept theta1 and slope theta2, the group's 'trait' or acceptance threshold) by variational Bayesian belief updating driven by a choice prediction error after each accept/reject decision.
- Evaluation: Evaluating the expected utility of each possible offer as expected monetary gain (endowment minus offer times acceptance probability) minus an inequality-aversion penalty omega x (offer - endowment/2)^2 applied in the social condition only.
- Action / policy: Selecting how much of the 20 MU endowment to offer to the current responder on each trial, by softmax over expected utility across the offer space.
- Rule acquisition: Acquiring each group's implicit rule of engagement, i.e. the group-level norm of what offer is acceptable, generalized across one-shot responders who are identifiable only by their group marker.

**Partner type:** mixed (In social blocks participants were told, without deception, that they faced human responders from groups with different starting endowments whose earnings depended on the offer; accept/reject feedback was derived from the acceptance functions of real responders collected by strategy method in Experiment 1. In non-social blocks responders were computer lotteries that participants knew were programmed to behave identically.)

**Setting:** lab

**Stimuli:** Neutral abstract shapes as group markers (Experiments 2 and 5) or colored gender-neutral human silhouettes versus colored slot machines (Experiments 3 and 4); numeric offer slider 0-20 monetary units; accept/reject text feedback and trial earnings

### Main results and effect sizes

- Pooled multilevel regression across Experiments 2-5 (N = 420; SI Table S1), unstandardized b (SE); the paper reports no standardized effect sizes anywhere:
- Higher offers to human than to computer responders: initial offer b = 0.416 (0.040); average offer b = 0.212 (0.009); final offer b = 0.173 (0.039); payoff b = -0.055 (0.019). (The main text reports the same contrast, collapsed across experiments, as initial offer b = 0.732 (0.139) and average offer b = 0.296 (0.032). These do not equal the SI Table S1 values or exactly twice them, and the paper does not explain the difference in scaling between the two reports; treat the discrepancy as unresolved.)
- Offers converge on group-specific acceptance thresholds (responder group main effect): average offer b = -0.937 (0.011); final offer b = -1.343 (0.047); payoff b = 2.910 (0.024); initial offer b = 0.068 (0.049), not significant, i.e. groups are not distinguished before learning.
- Social x responder group interaction: convergence on the threshold is impeded for human responders; average offer b = 0.088 (0.011); final offer b = 0.103 (0.047); payoff b = -0.178 (0.024).
- Model comparison (fitted to the pooled N = 420): the model with inequality aversion beat the null model, Protected Exceedance Probability = 100%.
- Model falsification (SI Table S6): synthetic data from the winning model reproduced every key regression coefficient (social-vs-nonsocial initial offer b = 0.163 (0.046); average offer b = 0.190 (0.009); final offer b = 0.118 (0.038); payoff b = -0.067 (0.010); social x group on average offer b = 0.071 (0.011)), whereas the null model reproduced none of the social effects (all |b| <= 0.059, none significant).
- Modeled latent beliefs (mu1, t) converged toward the true group intercepts in both conditions, but for the most lenient group (C) the belief was more negative (an overestimate of what it takes to agree) in the social than the non-social condition.
- Experiment 5 contributes to the pooled belief results:
- Elicited posterior beliefs (Experiments 3-5 pooled, N = 364): estimated acceptance probability increased with offer size, b = 5.794 (0.022), and with the group's true leniency, b = 5.114 (0.132); social vs non-social main effect b = -0.154 (0.108), not significant; social x responder group interaction b = -0.319 (0.132).
- Sigmoid intercepts fitted to elicited beliefs (SI Table S3): participants believed the most lenient group C required more than it did when that group was human rather than computer, social mean -3.038 (0.154) vs non-social -2.741 (0.145), t(363) = -2.290. No such difference for group A (t = -0.771) or group B (t = 0.991). Slopes did not differ for any group (SI Table S4, all |t| <= 1.524).
- Neuroimaging (N = 49), whole-brain, cluster-corrected at Z > 3.1 and p < 0.01:
- Choice prediction error correlated positively with BOLD in VMPFC, PCC, hippocampus, OFC and lateral occipital cortex, and negatively in dACC/SFG, bilateral anterior insula/IFG, bilateral TPJ and bilateral STG.
- In an independent Neurosynth ventral striatum ROI, BOLD correlated negatively with the model's choice prediction, t(48) = -2.354, and positively with the responder's accept/reject decision, t(48) = 6.894, the signature of a prediction error; the corresponding reward prediction error was only marginal, t(48) = 1.829. This is the paper's evidence that the learning signal is a choice prediction error and not a reward prediction error.
- Expected utility correlated positively with VMPFC, VS and STG and negatively with precuneus, ACC/SFG, DLPFC, insula and OFC.
- Decomposing expected utility (SI Table S12): expected gain was encoded in all four ROIs in both conditions (VMPFC t = 2.971 non-social and 3.245 social; VS t = 3.350 and 5.237; dACC t = -5.609 and -4.768; anterior insula t = -5.288 and -7.238), whereas inequality aversion was encoded only in dACC, t = 2.242, and anterior insula, t = 4.829, and not in VMPFC, t = 0.504, or VS, t = -0.084. This dissociation is the paper's evidence that expected gain and inequality aversion are separable components of the utility function.
- The univariate social versus non-social contrast produced no significant BOLD differences; a searchlight MVPA did discriminate the two conditions, more widely during decision-making (including dACC, STS, bilateral TPJ, IFG, insula, putamen and VS) than during feedback (precuneus, dACC and occipital regions), consistent with the model's placement of the social effect in the utility function rather than the update rule.
- Experiment-specific behavior: the Eckel-Grossman risk task again ruled out risk aversion, with a treatment effect on initial offers (p = 0.009), no effect of risk preference (p = 0.96) and no interaction (p = 0.75).

**Effect sizes:**

- Unstandardized multilevel regression coefficients with standard errors only (see main_result). The paper reports no Cohen's d, r, eta-squared, R-squared for the behavioral models, odds ratios or Bayes factors; the only model-comparison quantity is a Protected Exceedance Probability of 100% for the inequality-aversion model, and the only R-squared in the paper (R2 = 0.986) describes the linear relation between responder endowment and the acceptance-function intercept in Experiment 1. Belief tests are reported as t statistics without effect sizes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | group — an anonymous responder sampled on that trial from one of three responder groups, identified only by an arbitrary group marker (neutral shape or colored silhouette). The individual responder is never re-encountered and carries no identity beyond group membership, so the learnable unit is the group, not the individual. Matched non-social block: Source type (non-social): world — computer-generated lotteries that participants were told mimic those human groups. [social, in the social block] |
| Source content | action/policy — the responder's binary accept/reject decision on the participant's offer. This decision jointly determines the trial outcome (payoff), so the feedback is **joint** action-plus-outcome, but the learning signal in the model is the choice prediction error on the accept/reject decision, not a reward prediction error (the paper shows explicitly that ventral striatum tracks the choice, not the reward, prediction error). [social] |
| Target type | group — the responder group as a category (its acceptance function), not any individual partner and not a relational structure between groups. Matched non-social block: Target type (non-social): world (a computer agent class). [social] |
| Target content | state — a latent, stable, group-level mental/normative state: the parameters (intercept theta1, slope theta2) of the group's acceptance function, which the authors call the responders' 'trait' and gloss as the group's implicit fairness norm or expectation about what an acceptable offer is. Matched non-social block: Target content (non-social): state (world state; the lottery's acceptance function). [social] |

## Algorithmic level

**Winning model:** Bayesian preference learner (variational-Laplace) over the responder group's logistic acceptance function, with an inequality-aversion utility term applied only in the social condition, and a softmax over offers. 6 free parameters: beta (inverse temperature), mu1 and mu2 (prior means of the acceptance-function intercept and slope), Sigma1 and Sigma2 (prior variances), and omega [S] (weight of inequality aversion). Key equations: p(accept | theta, O) = s(theta1 + theta2*O) with s(x) = 1/(1+exp(-x)); belief update Sigma_t = (Sigma_{t-1}^-1 + s(1-s) grad_f^T grad_f)^-1 and mu_t = mu_{t-1} + Sigma_t grad_f (a_t - s(f(mu_{t-1}, O_t))), i.e. driven by a choice prediction error a_t - s(f(mu_{t-1}, O_t)); expected utility EU[O] = (e - O)*s(f(mu_t, O)) - omega * I_S * (O - e/2)^2, where I_S = 1 in the social condition and 0 in the non-social condition; choice p(O = x_i) = exp(beta*EU[x_i]) / sum_j exp(beta*EU[x_j]).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Variational Bayesian belief updating (variational-Laplace approximation to a Bayesian preference learner) over the parameters of a logistic acceptance function, combined with a linear-plus-quadratic expected-utility function and a softmax choice rule

**Class:** Belief updating driven by a choice prediction error, feeding expected-utility maximization over the offer space; social preference (inequality aversion) enters the utility function, not the update rule

**MB / MF / Bayesian:** Bayesian (model-based: the agent maintains and updates an explicit generative model of the partner group's acceptance function; not model-free reinforcement learning, and the paper shows the ventral striatum tracks the choice prediction error rather than a reward prediction error)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- beta = softmax inverse temperature; mu1 = prior mean of the belief about the responder group's acceptance-function intercept; mu2 = prior mean of the belief about the acceptance-function slope; Sigma1 = prior variance on the intercept belief; Sigma2 = prior variance on the slope belief; omega [S] = weight of inequality aversion, applied only in the social condition via the indicator I_S. Mean fitted values are NOT reported numerically anywhere: SI Fig. S7 shows only violin plots and histograms of the MAP and nLL parameter distributions for the n = 420 sample, with no table of means, medians or SDs. The values beta = 2, mu1,0 = -3, mu2,0 = 0.5, Sigma1,0 = 10, Sigma2,0 = 0.01, omega = 3 that appear in the paper are the hand-set values used for the a priori SIMULATIONS (Figs. 2 and 3), not fitted values. MAP prior distributions were: beta ~ Gamma(a=1.2, b=1); mu1 ~ Normal(mean -3, SD 1); mu2 ~ Gamma(a=2, b=0.25); Sigma1 ~ Gamma(a=1.2, b=1); Sigma2 ~ Gamma(a=1.2, b=0.1); omega ~ Gamma(a=1.2, b=0.1).

**Update rule (LLM generated):**

```text
p(a_t = 1 | θ, O) ≜ s(f(θ, O)) [1]; p(θ | a_→t) ∝ p(a_t | θ) p(θ | a_→t−1) [2]; variational-Laplace update: Σ_t = (Σ_{t−1}^{−1} + s(f(μ_{t−1}, O_t))(1 − s(f(μ_{t−1}, O_t))) ∇f_{μ_{t−1}}^T ∇f_{μ_{t−1}})^{−1}, μ_t = μ_{t−1} + Σ_t ∇f_{μ_{t−1}} (a_t − s(f(μ_{t−1}, O_t))) [3]; EG[O_{t+1}, a_→t] = (e − O_{t+1}) × s(f(μ_t, O_{t+1})) [5] (Materials and Methods, 'Computational Model: Bayesian Preference Learner', p. 10 of the PNAS article)
```

**Social term (LLM generated):**

```text
EU[O_{t+1}, a_→t] = (e − O_{t+1}) × s(f(μ_t, O_{t+1})) − ω × I_S × (O − e/2)² [8], with IA(O) = −(O − e/2)² [6] and I_S = 1 in the social condition (human responders) and 0 in the nonsocial condition (computer agents) (Materials and Methods, 'Inequality Aversion'); the belief update [3] itself is identical across conditions, its input a_t being the responder group's accept/reject decision
```

**Social parameter(s):** omega — the weight of inequality aversion in the expected-utility function, entering as -omega * I_S * (O - e/2)^2, i.e. a quadratic penalty on deviating from an equal split of the proposer's endowment that is switched on (I_S = 1) only when the responder is human and the responder's earnings are affected, and switched off (I_S = 0) for the behaviorally identical computer responders. It is the single parameter that carries the social manipulation: the belief-updating algorithm itself is identical across the social and non-social conditions.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Null model: Bayesian preference learner without inequality aversion (expected-gain maximization only) | Variational Bayesian belief updating over a logistic acceptance function + softmax | 5 | Laplace approximation to model evidence (LAME), random-effects Bayesian model selection (VBA toolbox) |
| Alternative / winning model: Bayesian preference learner with inequality aversion in the social condition | Variational Bayesian belief updating over a logistic acceptance function + quadratic inequality-aversion utility + softmax | 6 | Laplace approximation to model evidence (LAME); Protected Exceedance Probability = 100% |

**Comparison metric:** Laplace approximation to model evidence (LAME), entered into random-effects Bayesian model selection in the VBA toolbox, yielding expected frequency, exceedance probability and protected exceedance probability (PEP = 100% for the inequality-aversion model)

**Fitting method:** individual-level fit (maximum a posteriori estimation minimizing the negative log posterior probability, L-BFGS-B via MATLAB fmincon, 10 random restarts, with Gamma and Normal priors on parameters), followed by group-level random-effects Bayesian model comparison; fitting was done once on the pooled N = 420 sample, not separately per experiment

**Fitted data:** choice behavior (the trial-by-trial ultimatum offer, 0-20, treated as a categorical choice among 21 options under a softmax)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from the Bayesian preference learner: expected utility at the decision phase, choice prediction error at feedback, and in GLM4 expected gain and inequality aversion separately), plus searchlight MVPA (LDA classifier, 27-voxel searchlight) and anatomical/independent ROI analyses

**Analysis type:** both — whole-brain cluster-corrected GLMs (FSL FLAME 1, cluster-forming Z > 3.1, cluster significance p < 0.01), whole-brain searchlight MVPA (TFCE, FWE-corrected, Z > 1.6449), and ROI analyses (an independent Neurosynth ventral striatum mask for the prediction-error comparison, plus VMPFC, VS, dACC and anterior insula ROIs taken from GLM1 for the expected-utility decomposition)

**Contrasts:**

- Choice prediction error, positive (GLM1, whole-brain): main text reports VS, VMPFC, OFC and precuneus
- SI Table S7 lists VMPFC, PCC, bilateral hippocampus, bilateral LOC, L/R OFC and L caudate (see concerns: the table does not contain a VS or precuneus label)
- Choice prediction error, negative (GLM1, whole-brain): dACC/SFG, bilateral anterior insula/IFG, bilateral TPJ, bilateral STG, bilateral caudate
- Choice prediction versus reward prediction error in an independent Neurosynth ventral striatum ROI (GLM2 vs GLM3): VS correlated negatively with the choice prediction, t(48) = -2.354, and positively with the responder's accept/reject outcome, t(48) = 6.894
- the reward prediction error was only marginal, t(48) = 1.829
- Expected utility, positive (GLM1, whole-brain): VMPFC, VS, STG
- negative: precuneus, ACC/SFG, bilateral DLPFC, R insula, L OFC, thalamus, caudate
- Expected gain versus inequality aversion in ROIs (GLM4, SI Table S12): expected gain encoded in all four ROIs in both conditions (VMPFC t = 2.971 non-social / 3.245 social
- VS t = 3.350 / 5.237
- dACC t = -5.609 / -4.768
- anterior insula t = -5.288 / -7.238), whereas inequality aversion was encoded only in dACC (t = 2.242) and anterior insula (t = 4.829), not VMPFC (t = 0.504) or VS (t = -0.084)
- Social versus non-social, univariate: no significant differences in BOLD
- Social versus non-social, searchlight MVPA: classifiable at decision (dACC, STS, bilateral TPJ, IFG, insula, putamen, VS, PCC/precuneus) and, more sparsely, at feedback (precuneus, dACC, occipital regions)

**Key regions:** Choice prediction error tracked positively in VMPFC, PCC and hippocampus and negatively in dACC, anterior insula and TPJ; ventral striatum encodes the choice prediction error rather than a reward prediction error; expected utility positive in VMPFC and VS and negative in dACC and insula, with the inequality-aversion component carried specifically by dACC and anterior insula; the social versus non-social distinction is decodable multivariately in dACC and STS during decision-making but produces no univariate difference.

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, vmPFC, hippocampus, dlPFC, insula, STS, striatum, TPJ, dmPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R Precentral Gyrus | 3 | -16.5 | 55.1 |
| PCC | -5.25 | -55 | 18.8 |
| VMPFC | -2.5 | 63.2 | -5.4 |
| R Hippocampus | 19.5 | -13.8 | -23.5 |
| L Postcentral Gyrus | -63 | -8.25 | 18.8 |
| R LOC | 27.8 | -82.5 | 46 |
| L Hippocampus | -24.5 | -22 | -17.5 |
| L LOC | -38.2 | -85.2 | 37 |
| L Frontal Pole | -49.2 | 44 | 9.73 |
| C Opercular Cortex | -38.2 | -2.75 | 18.8 |
| Occipital Fusiform | -16.2 | -77 | -11.4 |
| ITG | -57.5 | -55 | -14.5 |
| L SFG | -24.5 | 30.2 | 49.1 |
| L OFC | -38.2 | 38.5 | -11.4 |
| R LOC | 44.2 | -63.2 | 3.68 |
| L Occipital Pole | -13.5 | -93.5 | 24.9 |
| L LOC | -54.8 | -74.2 | 12.8 |
| L Caudate | -19 | 5.5 | 24.9 |
| L Occipital Pole | -24.5 | -85.2 | 46 |
| R Precentral Gyrus | 22.2 | -19.2 | 64.2 |
| R OFC | 27.8 | 38.5 | -11.4 |
| ACC/SFG | 0.25 | 13.8 | 64.2 |
| R Insula/IFG | 52.5 | 19.2 | -2.37 |
| R TPJ | 60.8 | -55 | 30.9 |
| L Insula/IFG | -38.2 | 22 | -8.42 |
| R STG | 55.2 | -22 | -8.42 |
| L TPJ | -63 | -46.8 | 37 |
| R Caudate | 11.2 | 13.8 | 12.8 |
| L Caudate | -13.5 | 2.75 | 9.73 |
| L STG | -52 | -27.5 | -5.4 |
| PCC | 5.75 | -33 | 3.68 |
| Temporal Pole | 52.5 | 8.25 | -20.5 |
| L DLPFC | -41 | 22 | 37 |
| Precuneus | 0.25 | -77 | 12.8 |
| L Frontal Pole | -30 | 57.8 | 21.8 |
| Precuneus | -10.8 | -77 | 12.8 |
| VMPFC | 5.75 | 55 | -11.4 |
| VS | 0.25 | 16.5 | -5.4 |
| STG | 63.5 | 5.5 | -5.4 |
| Precuneus | -2.5 | -74.2 | 55.1 |
| R Occipital Fusiform | 25 | -77 | -8.42 |
| ACC/SFG | 5.75 | 38.5 | 49.1 |
| L Temporal Fusiform | -38.2 | -46.8 | -23.5 |
| R DLPFC | 47 | 11 | 30.9 |
| L IFC | -41 | 2.75 | 24.9 |
| L OFC | -30 | 30.2 | -5.4 |
| L Thalamus | -2.5 | -24.8 | 9.73 |
| R Insula | 33.2 | 22 | 3.68 |
| L DLPFC | -35.5 | -2.75 | 64.2 |
| L Caudate | -10.8 | 11 | 9.73 |
| L Frontal Pole | -32.8 | 60.5 | 3.68 |
| R DLPFC | 44.2 | 5.5 | 55.1 |
| SFG | 19.5 | 16.5 | 67.2 |
| R Frontal Pole | 41.5 | 55 | -5.4 |
| ACC | -2.5 | -13.8 | 27.9 |
| L Occipital Fusiform | -13.5 | -82.5 | -5.4 |
| L OFC | -32.8 | 24.8 | -17.5 |
| R Insula | 30.5 | 24.8 | -5.4 |
| Brain Stem | 11.2 | -24.8 | -11.4 |
| R Caudate | 8.5 | 16.5 | 0.65 |
| L VS | -5.25 | 11 | -5.4 |
| R Occipital Fusiform | 38.8 | -71.5 | -14.5 |
| Occipital Pole | 3 | -88 | 6.7 |
| PCC/Precuneus | 0.25 | -19.2 | 27.9 |
| R IFG | 55.2 | 11 | 24.9 |
| R SFG | 27.8 | 2.75 | 55.1 |
| dACC | -5.25 | 0 | 67.2 |
| R TPJ | 49.8 | -41.2 | 58.1 |
| L Putamen | -32.8 | -2.75 | -5.4 |
| L Insula | -32.8 | 16.5 | -11.4 |
| L STS | -60.2 | -52.2 | 15.8 |
| L TPJ | -54.8 | -44 | 61.2 |
| VS | -8 | 8.25 | -8.42 |
| L STG | -46.5 | -41.2 | 9.73 |
| R TPJ | 63.5 | -38.5 | 46 |
| R Postcentral Gyrus | 36 | -30.2 | 52.1 |
| L LOC | -35.5 | -77 | -2.37 |
| R LOC | 38.8 | -60.5 | 40 |
| Precuneus | 3 | -63.2 | 24.9 |
| Occipital Pole | 11.2 | -96.2 | 24.9 |
| dACC | -5.25 | 19.2 | 33.9 |
| Occipital Pole | -5.25 | -99 | -5.4 |
| L LOC | -32.8 | -88 | 18.8 |
| Lingual Gyrus | -13.5 | -77 | -2.37 |
| Occipital Pole | 8.5 | -90.8 | 9.73 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (with concurrent behavioural and incentivized belief elicitation)

**Population:** Healthy adults (general population; no clinical or developmental sample) (18-35 years (the only experiment for which an age range is reported))

**Sample size:** N = 49 analyzed (50 invited; data for one participant lost to a scanner technical failure), 35 females, aged 18-35, Leiden University subject pool; no outliers were excluded in the learning task; N = 45 after outlier exclusion for the belief analyses. Paid EUR 20 plus a mean of about EUR 2.29 per block from decisions.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes — Experiments 2-5 were preregistered prior to data collection; SI Section I.1 gives four OSF links (osf.io/vcweq, osf.io/wreaq, osf.io/qv5g9, osf.io/3fwnt) but does not state which link corresponds to which experiment

**Code / repository:** not reported

**Limitations (from the paper):**

- estimating (generalizable) individual traits from behavioral tasks and fitted models is difficult as individuals do not consistently follow the same decision strategy across different tasks
- our participants originated from Western Europe and the United States, and inequality aversion may not be a universal human trait, so effects found may be specific to a particular sample
- future studies can incorporate other 'moral sentiments' than inequality aversion, like empathy and guilt aversion, which may be nonseparable from inequality aversion when people make more or less selfish ultimatum offers
- activations of the negative (or 'salience') network (Insula, dACC) were more robust than those of the positive network, which was not anticipated
- we did not anticipate that BOLD activity in the Insula and dACC correlated with the two components of the expected utility function

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | dissociated |

## Fields flagged low or medium confidence

- main_result and effect_size (MEDIUM — all reported coefficients are pooled across Experiments 2-5; no numeric per-experiment values exist, only forest plots in SI Figs. S3 and S4, so the results attached to this row are the paper's pooled results and not this experiment's own); model_params fitted values (LOW — mean fitted parameter values are never reported numerically, only as violin plots in SI Fig. S7, and the numbers given in the figure captions are simulation inputs); all_models_tested n_params for the null model (MEDIUM — SI Section II.2 says five parameters but lists six symbols; five is correct because the null model omits omega); partner_type (MEDIUM — the paper says responders were human and that their earnings depended on the offer, but the accept/reject events themselves were generated from the Experiment 1 acceptance functions, and the payment mechanism for those responders is not described); population_age_range for the behavioral experiments (LOW — not reported); preregistered (HIGH that Experiments 2-5 were preregistered, LOW as to which OSF link belongs to which experiment). Additionally: contrast and key_regions (MEDIUM — the main text's claim that choice prediction error correlated positively with ventral striatum and precuneus is not supported by SI Table S7, which lists caudate and PCC instead; the VS result rests on the separate Neurosynth ROI analysis); coordinates_peak labels for 'ACC/SFG' at z = 64.2 and 'dACC' at z = 67.2 (MEDIUM — these coordinates are in supplementary motor territory, not anterior cingulate); analysis_type (HIGH).

---

Study ID `82a80169a19f559d3_s5` · [Open this study on the review website](../index.html#paper/rojekgiffin2023d)
