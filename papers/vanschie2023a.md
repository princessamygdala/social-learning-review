# Schie et al. (2023)

**A boost in self-esteem after positive social evaluation predicts social and non-social learning**

van Schie, C., Cook, J. L., Elzinga, B., & Ly, V. (2023). A boost in self-esteem after positive social evaluation predicts social and non-social learning. *Royal Society Open Science*, *10*, 230027. https://doi.org/10.1098/rsos.230027

2023 · peer-reviewed journal · [DOI: 10.1098/rsos.230027](https://doi.org/10.1098/rsos.230027)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants whose self-esteem rose after positive evaluation leaned more on the advisor and less on their own outcome history, whereas no equivalent relationship appeared after negative evaluation. How a social encounter leaves people feeling about themselves shapes how much weight they subsequently give to other people's information.

**Research question (LLM generated):** Whether a change in self-esteem following social acceptance or rejection shifts the balance between learning from one's own outcomes and learning from another's advice.

**Study focus (LLM generated):** Social influence learning / learning from social advice modulated by self-esteem change following social acceptance vs. rejection

**Task description:** Participants first received standardized positive or negative social feedback from a confederate based on a personal interview, then performed a social-learning task where they chose between blue and green stimuli to earn points by combining individually experienced outcome history with advice putatively from a social advisor (second confederate).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social: other (social advisor's advice); Non-social: self (own reward outcomes) |
| Target (learns about) | World: probability of stimulus being correct; probability of social advice being correct |
| f, model | Bayesian belief updating (generic) |
| θ, social parameter | Social learner model |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 confederates: social feedback provider, social advisor); between-subjects design (positive N=43, negative N=44)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participants believed a single confederate ('social advisor') provided the social advice used in the learning task, but the paper's own methods figure indicates the social advice sequence was actually programmed in advance (not a live responding partner); the preceding one-off feedback from a separate confederate ('social feedback provider') is also a single non-interactive delivery. Coded as Dyadic-observation reflecting the single-source, one-directional information flow believed by participants to come from another person.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Advice taking; Social cue integration; Individual versus social learning trade-off; Stress and threat inductions

**Agent goal:**

- Prediction: Predicting which stimulus (blue or green) is currently correct, and separately how likely the advisor's advice is to be correct.
- Evaluation: Updating state self-esteem in response to standardized positive versus negative evaluation of one's personal characteristics, measured as pre-to-post change and used as the moderator of interest.
- Action / policy: Choosing between the two stimuli by combining individually experienced outcome history with the advisor's recommendation.

**Partner type:** human (Two confederates: a social feedback provider who interviewed the participant and delivered standardized positive or negative evaluation, and a social advisor whose advice appeared during the learning task.)

**Setting:** lab

**Stimuli:** Blue and green abstract stimuli, social advice (red frame indicating advisor's choice), reward feedback (correct/incorrect), social feedback words (positive, negative, intermediate adjectives)

**Keywords:** self-esteem, social learning, social acceptance, social rejection, self-verification

### Main results and effect sizes

- Main Results:
- Participants' choices predicted by both optimal individual and social learner models (M1: χ²(2) = 1413.45, p < 0.001)
- Feedback condition x learner model interaction (M3: χ²(2) = 7.59, p = 0.022)
- Three-way interaction: Δself-esteem x feedback condition x learner model (M7: χ²(2) = 49.32, p < 0.001)
- Increase in self-esteem after positive feedback associated with decreased individual learning (b = −0.21, s.e. = 0.05, Z = −4.30, 95% CI [−0.31, −0.12])
- Increase in self-esteem after positive feedback associated with increased social learning (b = 0.26, s.e. = 0.05, Z = 5.22, 95% CI [0.17, 0.37])
- Within positive condition: Δself-esteem x individual learner (b = −0.14, s.e. = 0.03, Z = −4.20, 95% CI [−0.21, −0.07])
- Within positive condition: Δself-esteem x social learner (b = 0.23, s.e. = 0.03, Z = 6.68, 95% CI [0.17, 0.30])
- Positive condition: correlation between self-esteem change and relative social vs. individual learning weight (r = 0.38, 95% CI [0.09, 0.62])
- Negative condition: no significant correlation (r = −0.14, 95% CI [−0.42, 0.17])
- State self-esteem increase after positive feedback (b = 12.11, s.e. = 3.49, t = 3.47, 95% CI [5.24, 19.00])

**Effect sizes:**

- Main Results:
- Participants' choices predicted by both optimal individual and social learner models (M1: χ²(2) = 1413.45, p < 0.001)
- Feedback condition x learner model interaction (M3: χ²(2) = 7.59, p = 0.022)
- Three-way interaction: Δself-esteem x feedback condition x learner model (M7: χ²(2) = 49.32, p < 0.001)
- Increase in self-esteem after positive feedback associated with decreased individual learning (b = −0.21, s.e. = 0.05, Z = −4.30, 95% CI [−0.31, −0.12])
- Increase in self-esteem after positive feedback associated with increased social learning (b = 0.26, s.e. = 0.05, Z = 5.22, 95% CI [0.17, 0.37])
- Within positive condition: Δself-esteem x individual learner (b = −0.14, s.e. = 0.03, Z = −4.20, 95% CI [−0.21, −0.07])
- Within positive condition: Δself-esteem x social learner (b = 0.23, s.e. = 0.03, Z = 6.68, 95% CI [0.17, 0.30])
- Positive condition: correlation between self-esteem change and relative social vs. individual learning weight (r = 0.38, 95% CI [0.09, 0.62])
- Negative condition: no significant correlation (r = −0.14, 95% CI [−0.42, 0.17])
- State self-esteem increase after positive feedback (b = 12.11, s.e. = 3.49, t = 3.47, 95% CI [5.24, 19.00])

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (social advisor / confederate) [social] |
| Source content | action/policy (advice about which stimulus is correct) [social] |
| Target type | world [non-social] |
| Target content | state (probability that blue/green stimulus is correct; probability that social advice is correct) [non-social] |

## Algorithmic level

**Winning model:** Bayesian learner model (Behrens et al., 2008) — two parallel Bayesian models: one tracking reward probability r (individual learning) and one tracking social advice accuracy (social learning), each with volatility estimation. Used as regressors in logistic multilevel model predicting choice.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- r: reward probability (probability blue is correct), estimated trial-by-trial
- v: volatility of reward probability
- k: rate of change of volatility
- Parallel parameters for social information probability
- No free parameters fitted at individual level; the Bayesian algorithm generates optimal estimates deterministically from the programmed schedules

**Update rule (LLM generated):**

```text
p(r_{i+1} | r_i, v_i) ~ β(r_i, V), where r_i and V = exp(v_i) define the mean and width of the distribution respectively; p(v_{i+1} | v_i, k) ~ N(v_i, K), where K = exp(k) controls the rate of change of volatility (Methods 2.4.3, p. 7; generative model only, the posterior update is not written out, 'documented in detail by Behrens et al. [6]')
```

**Social term (LLM generated):**

```text
No equation: 'The social learning model provides the estimated trial-by-trial probability of correct social information ... combining the probabilities with the social advice on each trial such that the value reflected the probability of a blue choice if social learning was optimal' (Methods 2.4.3, p. 8); the social learner model prediction then enters as a predictor in the multilevel logistic regression of choice
```

**Social parameter(s):** Social learner model — Bayesian estimate of trial-by-trial probability that social advice is correct, used as a regressor for social learning weight

**Social parameter, fitted value:** Social learner model

### Model comparison

- [{"name": "Bayesian learner model (individual + social)", "family": "Bayesian belief updating", "n_params": "not individually fitted — model generates optimal probability estimates used as regressors", "metric": "chi-squared model comparison of multilevel logistic models (M0–M7)"}]
- Note: The authors did not fit free parameters of the Bayesian model to individual subjects. They used the Bayesian learner algorithm (from Behrens et al., 2008) to generate optimal trial-by-trial probability estimates, which were then entered as fixed regressors in multilevel logistic regressions. The model comparison (M0–M7) pertains to the multilevel statistical models, not to alternative computational models.

**Comparison metric:** χ² likelihood ratio tests comparing nested multilevel logistic models (M0–M7), plus AIC and BIC

**Fitting method:** params-calculated-independently (Bayesian learner model generates optimal estimates from the objective probability schedules; no individual-level parameter estimation. Estimates used as regressors in multilevel logistic regression.)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — behavioral study only

## Study methodology, limitations and future directions

**Study design:** experiment (positive vs negative social evaluation (social feedback paradigm), between-subjects)

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults (18–30)

**Sample size:** N = 87 (43 positive feedback, 44 negative feedback); all female; M_age = 21.91, SD = 3.36, range 18–30 years

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (An increase in self-esteem following positive (vs negative) social evaluation was associated with increased reliance on social learning and decreased reliance on individual learning.)

**Code / repository:** not reported

**Limitations (from the paper):**

- A limitation to the study is that we did not include a neutral-only control group"
- "Since the effects of social acceptance are not necessarily the opposite or mirror image of social rejection, future research should include a neutral control group or include assessments of social learning at pre- and post-manipulation to allow more rigorous testing"
- "The fact that five out of six participants who reported doubts about the credibility of the social feedback at the debriefing were in the negative feedback condition may indicate that the manipulation was less successful in this condition"
- "we have investigated females only as males and females may value social feedback differently

**Future directions (from the paper):**

- Future research could benefit from employing neuroimaging and computational modeling to investigate how responses to social feedback change the neural representations of social versus individual learning.
- These methods could enable one to tease apart and test if responses to social feedback have an impact on how social and individual information are combined through changing the weights of social versus individual information directly, through influencing higher-order arbitration between different (social) learning strategies, and/or through affecting higher-order processes related to the social partner.
- Future research should include a neutral control group or include assessments of social learning at pre- and post-manipulation to allow more rigorous testing.
- Future studies should include male participants and test for gender differences to understand how the findings translate to males.
- Nevertheless, further research is needed to understand the effects of negative evaluations on social learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM): Borderline — computational model used as normative benchmark, not fitted to individuals
- model_params (MEDIUM): No free parameters fitted; the Bayesian model is deterministic given the schedules
- wc_guidelines rules 2–7 (HIGH): Scored as No because no alternative models tested and no individual fitting

---

Study ID `afacb782a99839f93_s1` · [Open this study on the review website](../index.html#paper/vanschie2023a)
