# Rojek-Giffin et al. (2023), Study 3 of 4

**Learning rules of engagement for social exchange within and between groups**

Rojek-Giffin, M., Lebreton, M., Daunizeau, J., Fariña, A., Gross, J., & De Dreu, C. K. W. (2023). Learning rules of engagement for social exchange within and between groups. Proceedings of the National Academy of Sciences of the United States of America, 120(19), e2218443120. https://doi.org/10.1073/pnas.2218443120

2023 · peer-reviewed journal · [DOI: 10.1073/pnas.2218443120](https://doi.org/10.1073/pnas.2218443120)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](rojekgiffin2023a.md) · [Study 2](rojekgiffin2023b.md) · Study 3 · [Study 4](rojekgiffin2023d.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how proposers learn the implicit rules of engagement (group-specific acceptance thresholds) of responders from different groups through repeated ultimatum bargaining, and how their own inequality aversion shapes this learning and the beliefs they form about what these groups require to agree (online experiment with two social and two nonsocial blocks of 12 trials per group followed by belief estimation).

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

**Setting:** online

**Stimuli:** Neutral abstract shapes as group markers (Experiments 2 and 5) or colored gender-neutral human silhouettes versus colored slot machines (Experiments 3 and 4); numeric offer slider 0-20 monetary units; accept/reject text feedback and trial earnings

### Main results and effect sizes

- Pooled multilevel regression across Experiments 2-5 (N = 420; SI Table S1), unstandardized b (SE); the paper reports no standardized effect sizes anywhere:
- Higher offers to human than to computer responders: initial offer b = 0.416 (0.040); average offer b = 0.212 (0.009); final offer b = 0.173 (0.039); payoff b = -0.055 (0.019). (The main text reports the same contrast, collapsed across experiments, as initial offer b = 0.732 (0.139) and average offer b = 0.296 (0.032). These do not equal the SI Table S1 values or exactly twice them, and the paper does not explain the difference in scaling between the two reports; treat the discrepancy as unresolved.)
- Offers converge on group-specific acceptance thresholds (responder group main effect): average offer b = -0.937 (0.011); final offer b = -1.343 (0.047); payoff b = 2.910 (0.024); initial offer b = 0.068 (0.049), not significant, i.e. groups are not distinguished before learning.
- Social x responder group interaction: convergence on the threshold is impeded for human responders; average offer b = 0.088 (0.011); final offer b = 0.103 (0.047); payoff b = -0.178 (0.024).
- Model comparison (fitted to the pooled N = 420): the model with inequality aversion beat the null model, Protected Exceedance Probability = 100%.
- Model falsification (SI Table S6): synthetic data from the winning model reproduced every key regression coefficient (social-vs-nonsocial initial offer b = 0.163 (0.046); average offer b = 0.190 (0.009); final offer b = 0.118 (0.038); payoff b = -0.067 (0.010); social x group on average offer b = 0.071 (0.011)), whereas the null model reproduced none of the social effects (all |b| <= 0.059, none significant).
- Modeled latent beliefs (mu1, t) converged toward the true group intercepts in both conditions, but for the most lenient group (C) the belief was more negative (an overestimate of what it takes to agree) in the social than the non-social condition.
- Experiment 4 contributes to the pooled belief results:
- Elicited posterior beliefs (Experiments 3-5 pooled, N = 364): estimated acceptance probability increased with offer size, b = 5.794 (0.022), and with the group's true leniency, b = 5.114 (0.132); social vs non-social main effect b = -0.154 (0.108), not significant; social x responder group interaction b = -0.319 (0.132).
- Sigmoid intercepts fitted to elicited beliefs (SI Table S3): participants believed the most lenient group C required more than it did when that group was human rather than computer, social mean -3.038 (0.154) vs non-social -2.741 (0.145), t(363) = -2.290. No such difference for group A (t = -0.771) or group B (t = 0.991). Slopes did not differ for any group (SI Table S4, all |t| <= 1.524).
- Experiment 4 is the only experiment with 12 rather than 24 trials per responder group, and therefore defines the trial range over which all 420 participants can be plotted together (the white region of the learning curves in Figs. 4B and 5B).
- Experiment-level behavioral effects are shown only as forest plot entries in SI Figs. S3 and S4; the authors state that analyzing experiments separately gave the same direction and significance for all parameters.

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this experiment)

**Key regions:** N/A (no neuroimaging in this experiment)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** online (behavioural, web-based)

**Population:** Healthy adults (general population; no clinical or developmental sample) (Not reported for this experiment)

**Sample size:** N = 169 recruited for Experiment 4 (online, Prolific platform); 5 participants excluded as preregistered outliers in the learning task and a further 4 excluded for outlying belief intercepts; final N = 164 for the learning analyses and 165 for the belief analyses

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
| Neural | no imaging |

## Fields flagged low or medium confidence

- main_result and effect_size (MEDIUM — all reported coefficients are pooled across Experiments 2-5; no numeric per-experiment values exist, only forest plots in SI Figs. S3 and S4, so the results attached to this row are the paper's pooled results and not this experiment's own); model_params fitted values (LOW — mean fitted parameter values are never reported numerically, only as violin plots in SI Fig. S7, and the numbers given in the figure captions are simulation inputs); all_models_tested n_params for the null model (MEDIUM — SI Section II.2 says five parameters but lists six symbols; five is correct because the null model omits omega); partner_type (MEDIUM — the paper says responders were human and that their earnings depended on the offer, but the accept/reject events themselves were generated from the Experiment 1 acceptance functions, and the payment mechanism for those responders is not described); population_age_range for the behavioral experiments (LOW — not reported); preregistered (HIGH that Experiments 2-5 were preregistered, LOW as to which OSF link belongs to which experiment).

---

Study ID `82a80169a19f559d3_s4` · [Open this study on the review website](../index.html#paper/rojekgiffin2023c)
