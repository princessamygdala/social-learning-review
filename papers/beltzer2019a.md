# Beltzer et al. (2019)

**Social anxiety and dynamic social reinforcement learning in a volatile environment**

Beltzer, M. L., Adams, S., Beling, P. A., & Teachman, B. A. (2019). Social anxiety and dynamic social reinforcement learning in a volatile environment. Clinical Psychological Science, 7(6), 1372-1388. https://doi.org/10.1177/2167702619858425

2019 · peer-reviewed journal · [DOI: 10.1177/2167702619858425](https://doi.org/10.1177/2167702619858425)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How individual differences in social anxiety symptoms predict how people learn and update probabilities of social reward (inclusion) and punishment (exclusion) in a volatile social environment.

**Study focus (LLM generated):** Social reinforcement learning and dynamic updating of learned probabilities of social reward (inclusion) and punishment (exclusion) in a volatile social environment, and how trait social anxiety symptoms relate to throw choices and to learning rate after role switches

**Task description:** Participants played a modified Cyberball game (the Volatile Social Learning Task, VSLT) with three computerized avatars, choosing which avatar to throw the ball to and aiming to receive the ball as often as possible. One avatar returned the ball with probability .7 (rewarder), one with .33 (neutral) and one with .1 (punisher), and these role assignments switched after each block of 100 trials across four blocks (400 trials total).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (three computerized avatars); whether they throw the ball to the participant (social inclusion) or to another avatar (social exclusion) |
| Target (learns about) | other; each avatar's current probability of including the participant, i.e. the expected future reward of throwing to that avatar |
| f, model | Q-learning or temporal-difference |
| θ, parameters | α (learning rate); δ (softmax inverse gain) and γ (discount) fixed to 1 |
| Y, fit to | choice behavior (which avatar the participant threw the ball to on each trial, given the state defined as the current location of the ball) |

## Computational level

**Players:** Single agent (participant), multi-target (3 computerized avatar co-players occupying rewarder/neutral/punisher roles)

**Agent constellation:** Group

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Social affiliation and relational value; Social approval as reinforcement; Social exclusion and isolation; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the expected future reward (being thrown the ball) of throwing to each avatar and of each ball location, updated by Q-learning with a learning rate estimated over 25-trial sliding windows.
- Action / policy: Choosing which of the three avatars to throw the ball to on each trial so as to be included as often as possible, and re-adjusting after role switches.

**Partner type:** artificial (Three computerized avatars (rewarder 0.7, neutral 0.33, punisher 0.1 probability of throwing to the participant); the main text and supplement describe them as computerized players, and the paper does not report a cover story that they were human.)

**Setting:** online

**Stimuli:** Simple computerized avatars in a virtual ball-toss display (left, top, right positions); social outcome is receiving vs not receiving the ball; no monetary or face stimuli

### Main results and effect sizes

- Task validation: participants threw to the rewarder more than to the neutral avatar (unstandardized beta = 7.97, t = 41.60) and to the punisher less than to the neutral avatar (beta = -5.08, t = -26.49)
- Task performance (number of catches) was not predicted by social anxiety (SIAS beta = -0.03, t = -0.39) or depression (DASS-D beta = 0.05, t = 0.81); catches increased with position of bin within block (beta = 0.14, t = 7.83) and showed a cubic block effect (beta = -0.32, t = -3.34)
- In the role x social anxiety model, higher social anxiety predicted fewer throws to the avatar that had been the punisher in the previous block relative to the previously neutral avatar (Prev role P vs N x SIAS beta = -0.25, t = -2.56); the equivalent interaction for the previously rewarding avatar was not significant (beta = 0.11, t = 1.10)
- No main effect of SIAS on throws (beta = 7.18 x 10^-5, t = 0.001); current avatar role x SIAS interactions were not significant
- Learning rate was higher in the volatile blocks 2-4 (M = 0.78, SD = 0.11) than in the stable block 1 (M = 0.72, SD = 0.17; beta = 0.063); social anxiety did not predict base learning rate and did not interact with volatility
- In the sliding-window learning rate model, a three-way SIAS x position-in-block x previous-role-of-punisher interaction was significant for the contrast rewarder-became-punisher vs punisher-stayed-punisher (beta = -1.70 x 10^-4, t = -2.46); the authors note this was driven largely by less socially anxious participants showing a larger decrease in learning rate when the punisher role did not change
- Position x previous role of punisher (N vs P) was significant (beta = 4.42 x 10^-4, t = 2.21); main effect of position (beta = -7.41 x 10^-4, t = -5.63) and SIAS x position (beta = 1.92 x 10^-4, t = 2.07)
- Model comparison: -2LL was identical for the single- and dual-learning-rate models for every participant, and BIC was lower for the single-learning-rate model for all participants; in the dual model the negative learning rate was estimated at the lower bound (0.01) for all blocks and participants
- Questionnaire correlation: SIAS and DASS-D correlated r = .59; neither stable nor volatile learning rate correlated with SIAS (r = .01 and r = -.07, supplement Table S1)

**Effect sizes:**

- Paper reports unstandardized mixed-effects regression coefficients and t statistics only; no standardized effect sizes (no d, eta-squared, R-squared or BF) are given for the main analyses. Available magnitudes: throws to rewarder vs neutral beta = 7.97 (t = 41.60); throws to punisher vs neutral beta = -5.08 (t = -26.49); prev-punisher role x SIAS beta = -0.25 (t = -2.56); SIAS x position x prev-role-of-punisher (R vs P) beta = -1.70 x 10^-4 (t = -2.46); volatility effect on learning rate beta = 0.063; learning rate volatile M = 0.78 (SD = 0.11) vs stable M = 0.72 (SD = 0.17); correlations SIAS-DASS-D r = .59, SIAS-LR stable r = .01, SIAS-LR volatile r = -.07

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three computerized avatar co-players) [social] |
| Source content | outcome (whether the participant receives the ball, i.e. social inclusion vs exclusion), produced by the avatars' throwing actions [social] |
| Target type | other (each avatar co-player) [social] |
| Target content | action/policy (each avatar's current probability of throwing the ball back to the participant, encoded as the expected future reward of throwing to that avatar) [social] |

## Algorithmic level

**Winning model:** Q-learning with a single learning rate over state-action pairs (1 free parameter: alpha; softmax inverse gain delta fixed to 1 and discount gamma fixed to 1); alpha refit within 25-trial sliding windows (5-trial overlap). Q(s, a) = Q(s, a) + alpha * (R + gamma * max_a' Q(s', a') - Q(s, a)); P(s, a) = exp(Q(s, a)/delta) / sum_over_avatars exp(Q(s, .)/delta). Fitted alpha: stable block M = 0.72 (SD = 0.17), volatile blocks M = 0.78 (SD = 0.11); sliding-window model intercept 0.96.

**Family:** Q-learning or temporal-difference

**Family, as the paper names it (from the paper):** Q-learning (temporal-difference, state-action value learning) with softmax action selection

**Class:** prediction error learning / reward value estimation under volatility

**MB / MF / Bayesian:** MF (the supplement explicitly describes Q-learning as a model-free RL algorithm)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] = learning rate for social reward/punishment prediction errors, the only free parameter, fitted by brute-force grid search from .01 to 1 in steps of .01 (stable block M = 0.72, SD = 0.17; volatile blocks M = 0.78, SD = 0.11); delta = softmax inverse gain, FIXED to 1, not fitted; gamma = temporal discount factor, FIXED to 1 (no discounting), not fitted. In the losing dual-rate model, alpha_positive and alpha_negative, with alpha_negative estimated at the 0.01 lower bound throughout.

**Update rule (LLM generated):**

```text
Q(s, a) = Q(s, a) + α × (R + γ × max_{a′} Q(s′, a′) − Q(s, a)) (Method, 'Data analysis', p. 1376); choice: P(s, a) = e^{Q(s, A)/δ} / (e^{Q(s, A)/δ} + e^{Q(s, B)/δ} + e^{Q(s, C)/δ}) with δ fixed to 1 (p. 1376)
```

**Social term (LLM generated):**

```text
No separate social term: R in Q(s, a) = Q(s, a) + α × (R + γ max_{a′} Q(s′, a′) − Q(s, a)) is the social reward (R = 1 when the avatar throws the ball back to the participant, 0 otherwise) and the state s is the location of the ball among the avatars (p. 1376)
```

**Social parameter(s):** alpha (learning rate) is the key parameter and is social by virtue of the outcome it operates on: it indexes how heavily a participant weights new evidence about an avatar's probability of including versus excluding them relative to previously learned social probabilities. The paper does not include any parameter that is formally social in structure (no separate self/other terms, no mentalizing or social-influence weight); the model is a standard non-social Q-learner applied to socially framed outcomes.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Single learning rate Q-learning (winning model) | Q-learning (temporal difference) with softmax | 1 | -2LL and BIC; BIC lower for all participants |
| Dual learning rate Q-learning (separate alpha for positive and negative prediction errors) | Q-learning (temporal difference) with softmax | 2 | -2LL identical to the single-rate model for every participant; higher BIC; negative-PE alpha hit the 0.01 lower bound for all blocks and participants |

**Comparison metric:** -2 log likelihood (-2LL) and Bayesian information criterion (BIC), compared per participant

**Fitting method:** individual-level-fit; maximum likelihood estimation via brute-force grid search over alpha (.01 to 1, step .01) maximizing the summed log likelihood of the participant's action sequence given the state sequence, computed separately within each 25-trial sliding window (5-trial overlap) and also over the stable vs volatile portions; implemented in MATLAB

**Fitted data:** choice behavior (which avatar the participant threw the ball to on each trial, given the state defined as the current location of the ball)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- the study is behavioral/online only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural; online (Amazon Mechanical Turk, Qualtrics)

**Population:** Nonclinical adult online community sample (Amazon Mechanical Turk) with continuously measured trait social anxiety symptoms (SIAS M = 24.93, SD = 18.38) and depression symptoms (DASS-D M = 4.65, SD = 5.66); no clinical diagnosis or treatment-seeking status (Adults 18 years and older; mean age 34.89 years (SD = 10.95); exact range not reported)

**Sample size:** N=222 analyzed (mean age = 34.89 years, SD = 10.95; 107 female, 114 male, 1 prefer not to answer). 292 recruited via Amazon Mechanical Turk (18+); 51 excluded for being outside Pacific/Mountain/Central/Eastern time zones before analysis; 19 further removed by a Mclust mixture-distribution analysis for almost exclusively targeting a single avatar. Nonclinical sample; social anxiety analyzed continuously (SIAS M = 24.93, SD = 18.38).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (design and analysis plans preregistered at https://osf.io/uvm7d; article carries Preregistration, Open Data and Open Materials badges)

**Code / repository:** not reported

**Limitations (from the paper):**

- The VSLT design could be improved: between Blocks 2 and 3 all role shifts held one avatar role constant and switched the roles of the other two, which arguably would create less volatility between Blocks 2 and 3, and this was unintentional
- because the role shifts occurred at fixed intervals (every 100 trials), it is possible that some participants learned to anticipate when roles would shift, limiting perceptions of volatility (or unexpected uncertainty)
- an important limitation of the VSLT is that it is not possible to distinguish computationally between effects on reward sensitivity versus learning, so the authors cannot conclude whether the observed effects are due to biased valuation of social rewards and punishments or to biased updating of learned values
- there are limitations in the calculation of learning rate, in that a 25-trial window was selected for calculating each learning rate but 25 trials may be insufficient to estimate a valid learning rate
- to reduce noise the temporal discounting parameter in the Q-learning algorithm was fixed, eliminating the ability to detect differences in this parameter
- although the brute-force search used a very small step size, it did not test all possible parameter values
- although trait social anxiety was measured with the SIAS, no markers of state social anxiety or perceived exclusion during the task were collected (ethnicity and socioeconomic status also were not assessed), and inclusion of psychophysiological measures and/or subjective distress ratings would improve the ability to detect state effects
- a nonclinical sample was recruited, so using a sample seeking treatment for social anxiety disorder might find different results
- collecting data online is another possible limitation given that the setting in which participants complete the study cannot be controlled and participants may become distracted
- punishment in the modified Cyberball task is a relatively minimal rejection experience, whereas real social interactions are much richer, with information communicated through facial expressions, body language, vocal tone, words, and timing of responses
- the correlational design of this first study means the claim that update bias contributes to avoidance behavior and maintenance of social anxiety disorder cannot be established.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_mb_mf: HIGH. The supplement states explicitly that Q-learning is a model-free RL algorithm, so MF is directly supported. | social_param: MEDIUM. The paper has no parameter that is formally social in structure; alpha is labeled here as the key social parameter only because it operates on socially valenced outcomes. This is an interpretive call, not a claim in the paper. | model_params fitted values: HIGH for the block-level means (M = 0.72 stable, M = 0.78 volatile, stated in the Results) but MEDIUM for the characterization of the sliding-window values, which are given only as a model intercept (0.96) and a figure axis rather than as a reported mean and SD. | effect_size: HIGH that no standardized effect sizes are reported; all main-analysis magnitudes are unstandardized betas with t statistics. | eligibility_flag (automated agent): HIGH. The main text and supplement both describe three computerized avatars. | learning_mode target content: MEDIUM. Coded as the avatars' action/policy because participants learn each avatar's return probability, but formally the Q-values are attached to the participant's own state-action pairs (state = ball location), so the model represents this as the value of the participant's own throw rather than as an explicit representation of the partner. | winning_model sliding-window mean: MEDIUM, see above. | ecological_validity: MEDIUM, an assessment rather than a quoted claim.

---

Study ID `cc1218f4f1e6695f5_s1` · [Open this study on the review website](../index.html#paper/beltzer2019a)
