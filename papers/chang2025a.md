# Chang (2025), Study 1 of 2

**The impact of phrasing on advice-taking under gain and loss frames in a reinforcement learning paradigm**

Chang, X. (2025). The impact of phrasing on advice-taking under gain and loss frames in a reinforcement learning paradigm. Frontiers in Psychology, 16, 1693546. https://doi.org/10.3389/fpsyg.2025.1693546

2025 · peer-reviewed journal (Frontiers in Psychology, open access) · [DOI: 10.3389/fpsyg.2025.1693546](https://doi.org/10.3389/fpsyg.2025.1693546)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](chang2025b.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether positively phrased advice is weighted more heavily than negatively phrased advice, both in choice behaviour and in the modelled advice reference weight, when people combine a fixed-reliability adviser's recommendations with their own reward feedback.

**Study focus (LLM generated):** Learning from advice (advice-taking): how advice phrasing (positive vs negative) and task framing (gain vs loss) shape the weight given to a fixed-reliability adviser's recommendations during probabilistic reward learning

**Task description:** On each of 100 trials the participant read one sentence of advice from a computer adviser (60 percent accurate; phrased positively, 'choose the green card, you will receive a reward', or negatively, 'choose the blue card, you will incur a loss', on half the trials each) and then chose between a green and a blue card whose reward probability alternated across blocks (e.g. 70 vs 30 percent). Correct choices earned and incorrect choices lost money, tracked on a progress bar that set the participant's bonus.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (adviser): recommendation on each trial and whether it turned out correct; world/self: reward feedback on the chosen card |
| Target (learns about) | other: value of following vs not following the adviser (advice reliability); world: reward probability of each card |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_c+ and alpha_c- (chosen-card learning rates for positive vs negative PE), alpha_cn (unchosen-card fictitious learning rate), tau_c (self-learning inverse temperature), alpha_a (advice learning rate, estimated separately for positive and negative phrasing), alpha_an (unfollowed-advice learning rate), tau_a (advice inverse temperature), ω (advice weight, estimated separately for positive and negative phrasing) |
| Y, fit to | choice behavior (trial-by-trial card choice) |

## Computational level

**Players:** Single agent (participant), dyadic (one computer-generated adviser; participants were told the adviser is computer-generated and correct more than 50 percent of the time)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Advice taking; Social cue integration

**Agent goal:**

- Prediction: Predicting which card (green or blue) will win on each trial, from own feedback history and from the adviser's recommendation.
- Evaluation: Evaluating the value of following versus not following the adviser (advice-learning value, updated from whether the advice turned out correct) and weighting it against own card values (omega).
- Action / policy: Selecting the green or blue card on each trial by combining self-learned card values with the advice-following value.

**Partner type:** artificial (Adviser was simulated by the program (60% accurate, stable helpful intent); participants were told the adviser had more information and was correct more than 50% of the time; the paper does not state whether participants were told it was a computer.)

**Setting:** lab

**Stimuli:** green and blue cards; written advice sentences (positive or negative phrasing); monetary feedback shown as a red progress bar (yuan bonus thresholds)

### Main results and effect sizes

- Advice-choice consistency was higher for positively phrased advice (M = 0.78) than negatively phrased advice (M = 0.70) (eta-squared = 0.181)
- Task accuracy did not differ between phrasing conditions (0.57 vs 0.54; eta-squared = 0.040)
- Model comparison: the full model M4 (ChoiceFictRL+-_AdviceFictRL) had the lowest LOOIC (4836.8) among 8 models; posterior predictive check reproduced trial-by-trial choice
- Advice reference weight omega was lower for negatively phrased (M = 0.12) than positively phrased advice (M = 0.18) (dz = 1.288)
- Advice learning rate alpha_a was reported as higher for positively phrased advice (dz = 0.424); the printed means (0.46 positive vs 0.48 negative) contradict the stated direction

**Effect sizes:**

- eta-squared = 0.040 (accuracy, phrasing; 95% CI 0.00-0.17); eta-squared = 0.181 (advice-choice consistency, phrasing; 95% CI 0.02-0.42); dz = 1.288 (omega, positive vs negative; 95% CI 0.84-1.73); dz = 0.424 (alpha_a, positive vs negative; 95% CI 0.08-0.77). LOOIC differences: M4 4836.8 vs next best M3a 5052.0

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer-generated adviser); Source type (non-social): world (card outcome feedback) [social] |
| Source content | action/policy (adviser's recommendation) and outcome (whether the advice was correct); Source content (non-social): outcome (reward/loss on chosen card) [social] |
| Target type | other (adviser); Target type (non-social): world (cards) [social] |
| Target content | state (adviser's reliability, value of following vs not following advice); Target content (non-social): state (reward probability of each card) [social] |

## Algorithmic level

**Winning model:** M4 ChoiceFictRL+-_AdviceFictRL: two parallel delta-rule learners combined by an advice weight. Self-learning (card values): fictitious update of the chosen card V_c(i)_{t+1} = V_c(i)_t + alpha_c (R_c_t - V_c(i)_t) and of the unchosen card V_cn(i)_{t+1} = V_cn(i)_t + alpha_cn (-R_c_t - V_cn(i)_t), with separate learning rates for positive and negative prediction errors (alpha_c+, alpha_c-). Advice-learning: fictitious update of the value of following the advice V_a(F)_{t+1} = V_a(F)_t + alpha_a (R_a_t - V_a(F)_t) and of not following it V_a(U)_{t+1} = V_a(U)_t + alpha_an (-R_a_t - V_a(U)_t), symmetric learning rates. Choice: P_c(green) = softmax(tau_c [V_c(G) - V_c(B)]); P_a(follow) = softmax(tau_a [V_a(F) - V_a(U)]); final P(green) = beta * omega * P_a(follow) + (1 - omega) * P_c(green), beta = 1 if advice is green, -1 otherwise (Equation 5 as printed). omega and alpha_a estimated per phrasing condition. Exact M4 equations are not written out (supplement: 'not elaborated here'); the form above is assembled from the M2c and M3 component equations.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning (fictitious/counterfactual updating; asymmetric learning rates), hierarchical Bayesian estimation

**Class:** prediction error learning with weighted integration of a social (advice) and an individual (experience) value estimate

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Self-learning: alpha_c+ and alpha_c- (learning rates for chosen card, positive vs negative PE), alpha_cn (unchosen-card fictitious learning rate; whether it is also split by PE sign is not stated), tau_c (inverse temperature, self-learning). Advice-learning: alpha_a [S] (learning rate for followed advice; estimated per phrasing condition), alpha_an [S] (learning rate for unfollowed advice), tau_a [S] (inverse temperature, advice-learning). Integration: omega [S] (advice reference weight, 0-1; estimated per phrasing condition). Fitted posterior means (Exp 1): omega positive phrasing = 0.18 (95% CI 0.17-0.20), omega negative phrasing = 0.12 (0.11-0.13); alpha_a positive = 0.46 (0.45-0.47), alpha_a negative = 0.48 (0.47-0.49) as printed (the text states positive > negative, so the two means are probably swapped). Other parameter means not reported. Priors: mu_alpha ~ Uniform(0,1), mu_tau ~ Uniform(0,3), mu_omega ~ Uniform(0,1); sigma ~ half-Cauchy(0,1)/(0,3); individual parameters truncated Normal. Total number of free parameters not stated.

**Update rule (LLM generated):**

```text
Component equations printed in the main text (Methods, 'Computational modeling'): V(i)c t+1 = V(i)c t + αc · (Rc t − V(i)c t) (1); V(i)a t+1 = V(i)a t + αa · (Ra t − V(i)a t) (2); P(C = G)c t = 1 / (1 + e^(−τc ∗ (V(G)c t − V(B)c t))) (3); P(C = F)a t = 1 / (1 + e^(−τa ∗ (V(F)a t − V(U)a t))) (4); P(C = G)t = β · ω · P(C = F)a t + (1 − ω) · P(C = G)c t (5). Fictitious (counterfactual) updates for the unchosen option, from Supplementary 'Construction of Models', Fict+RL Models: chosen card V(i)c t+1 = V(i)c t + αc (Rc t − V(i)c t); unchosen card V(i)cn t+1 = V(i)cn t + αcn (−Rc t − V(i)cn t); following advice V(i)a t+1 = V(i)a t + αa (Ra t − V(i)a t); not following advice V(i)an t+1 = V(i)an t + αan (−Ra t − V(i)an t). Asymmetric learning rates, from Supplementary 'RL± Models': V(i)c t+1 = V(i)c t + ac+ · PEc t (PEc t ≧ 0); V(i)c t+1 = V(i)c t + ac− · PEc t (PEc t < 0). The winning M4 model is not written out: "The ChoiceFictRL±_AdviceFictRL model combines the winning models from the previous two types: ChoiceFict_AdviceFict and ChoiceRL±_AdviceRL... The modeling process is not elaborated here" (Supplementary, 'M4 Model'), so the M4 form is assembled from the component equations above.
```

**Social term (LLM generated):**

$$
P(C = G)t = \beta  \cdot  \omega  \cdot  P(C = F)a t + (1 - \omega ) \cdot  P(C = G)c t
$$

**Social parameter(s):** omega, advice reference weight (0-1) on the advice-based choice probability, interpreted by the author as reliance on or trust in the adviser; alpha_a, advice learning rate (update from whether followed advice was correct). Both estimated per advice-phrasing condition.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 ChoiceRL_AdviceRL (basic RL) | delta-rule RL (Rescorla-Wagner) for card values and for advice values, combined by advice weight omega | not stated (alpha_c, tau_c, alpha_a, tau_a, omega implied by Equations 1-5) | LOOIC = 5334.1 |
| M2a ChoiceFict_AdviceRL | fictitious (counterfactual) RL for card values; delta-rule RL for advice values | not stated | LOOIC = 5230.7 |
| M2b ChoiceRL_AdviceFict | delta-rule RL for card values; fictitious RL for advice values | not stated | LOOIC = 5230.1 |
| M2c ChoiceFict_AdviceFict | fictitious RL for both card and advice values | not stated | LOOIC = 5106.4 |
| M3a ChoiceRL+-_AdviceRL | asymmetric-learning-rate (positive vs negative PE) RL for card values; delta-rule RL for advice values | not stated | LOOIC = 5052.0 |
| M3b ChoiceRL_AdviceRL+- | delta-rule RL for card values; asymmetric-learning-rate RL for advice values | not stated | LOOIC = 5314.9 |
| M3c ChoiceRL+-_AdviceRL+- | asymmetric-learning-rate RL for both card and advice values | not stated | LOOIC = 5290.6 |
| M4 ChoiceFictRL+-_AdviceFictRL (full; winning) | fictitious RL with asymmetric learning rates for card values; fictitious RL with symmetric learning rates for advice values; softmax choice per source, combined by advice weight omega | not stated (author writes that the M4 modeling process 'is not elaborated'; supplement) | LOOIC = 4836.8 |

**Comparison metric:** LOOIC (R package loo, PSIS-LOO), lower is better

**Fitting method:** individual-level-fit within a hierarchical Bayesian model (rstan 2.34; MCMC, 4 chains x 4000 iterations, half warm-up; Rhat < 1.01); posterior means used as point estimates

**Fitted data:** choice behavior (trial-by-trial card choice)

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (lab, MATLAB)

**Population:** healthy adults (university students, South China Normal University) (18-25 years)

**Sample size:** N = 38 (24 women, 14 men); university students aged 18-25; a priori power analysis required 34

**Publication type:** peer-reviewed journal (Frontiers in Psychology, open access)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- real-life decisions often involve multiple options, where the informational value of positive versus negative advice may differ
- our binary-choice design did not capture this complexity
- the adviser was simulated as a computer with stable, helpful intentions and fixed accuracy, whereas in reality advisers may hold varying or even malicious intentions
- we modeled the advice weight (omega) as a fixed trait-level parameter, and more dynamic models (state-based advice evaluation or Bayesian updates) may better capture individual learning trajectories
- two of the four advice conditions used grammatical negation, potentially confounding motivational valence with syntactic form
- behavioral measures such as the advice-choice consistency rate have limitations, as selecting the same option as the advice does not necessarily indicate true adoption
- future studies could investigate the neural mechanisms underlying advice taking

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model (M4 equations assembled from the M2c and M3 component equations; M4 itself is not written out; MEDIUM); model_params (parameter list inferred from component models; total count and whether unchosen-card rates are split by PE sign unknown; MEDIUM); all_models_tested n_params (not stated for any model; LOW); model_params fitted alpha_a means (printed values contradict stated direction; LOW); how_model_fit (hierarchical model, condition-specific estimation structure unclear; MEDIUM); outcome_modality base fee (10 vs 12 yuan discrepancy; MEDIUM); learning_mode_description (source/target coding is my inference; the author describes 'self-learning' and 'advice-learning' processes; MEDIUM); wc_rule10 (availability statement claims data are 'included in the article/Supplementary material' but none are; scored No; MEDIUM)

---

Study ID `8068e32c244d4dc80_s1` · [Open this study on the review website](../index.html#paper/chang2025a)
