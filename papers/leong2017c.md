# Leong & Zaki (2017), Study 3 of 3

**Unrealistic optimism in advice taking: A computational account**

Leong, Y. C., & Zaki, J. (2017). Unrealistic optimism in advice taking: A computational account. *Journal of Experimental Psychology: General*, 0(999), 000. http://dx.doi.org/10.1037/xge0000382

2017 · peer-reviewed journal · [DOI: 10.1037/xge0000382](https://doi.org/10.1037/xge0000382) · [code/repository](https://github.com/ycleong/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](leong2017a.md) · [Study 2](leong2017b.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Aggregated peer ratings carry the first group's optimism forward instead of averaging it out, so socially transmitted reputation preserves a bias rather than washing it away. This provides a route by which inflated reputations can persist in a population even though everyone has access to the adviser's actual record.

**Research question (LLM generated):** Whether passing one group's ratings of advisers to a later group corrects or propagates overly optimistic beliefs about expertise.

**Study focus (LLM generated):** Social transmission of optimism bias; crowd-sourced ratings propagating biased expectations about advisor expertise

**Task description:** Generation 1 participants performed the standard FAC task (3 advisors: 75%, 50%, 25%) and rated each advisor 1–5 stars. These averaged ratings were provided to Generation 2 participants before they performed the same task, to test whether crowd-sourced ratings propagate or correct optimism bias.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (financial advisor) + group (crowd-sourced peer ratings); advisor's prediction accuracy outcomes |
| Target (learns about) | Other (financial advisor); advisor's expertise/competence |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α, β (Beta prior shape parameters), κ (logistic gain) |
| θ, social parameter | 75% advisor αhat_1 = 0.78 |
| Y, fit to | choice behavior (binary bets) (confidence: HIGH) |

## Computational level

**Players:** Multi-agent (two generations of participants), multi-target (3 advisors: 75%, 50%, 25%)

**Agent constellation:** Cascade [medium confidence] (Generation 1 participants perform the same multi-advisor (Group) task and rate advisors; averaged crowd ratings are then passed to Generation 2 participants who perform the same task. Authors themselves liken this to 'information cascades', but the design involves only 2 generations (not a chain of 3+ sequential agents as required for the Cascade category), so coded as Group (crowd-sourced feedback from multiple advisors) with a generational crowd-transmission element noted.)

**Topic (LLM generated):** Advice, instruction and communicated information; Norms, conformity and collective influence; Source credibility and expertise; Advice taking; Social transmission and cascades

**Agent goal:**

- Prediction: Predicting whether each advisor's stock call will be correct, and predicting the stock's direction given the advisor's recommendation.
- Inference: Inferring advisor accuracy, with Generation 2's prior seeded by the mean star ratings that Generation 1 assigned to the 75%, 50% and 25% advisors.

**Partner type:** mixed (The three advisors were scripted face stimuli with fixed accuracies (75%, 50%, 25%), but the star ratings shown to Generation 2 were genuine averaged judgments produced by the real Generation 1 participants.)

**Setting:** online

**Stimuli:** Photographs of White male faces (from 18-photo set), star ratings (1–5, crowd-sourced from Generation 1), fictitious stock price fluctuations, binary feedback

**Keywords:** advice-taking, computational modeling, confirmation bias, optimism bias, social learning

### Main results and effect sizes

- Generation 1 replicates Experiment 1: 50% advisor bet for >50% (M = 58%, 95% HDI [54%, 64%]); optimism bias confirmed
- Generation 1 ratings: 75% advisor = 3.95 stars; 50% advisor = 2.97 stars; 25% advisor = 1.98 stars
- Generation 2: 50% advisor still bet for >50% (M = 65%, 95% HDI [60%, 70%]); crowd-sourced ratings propagated (did not correct) optimism
- Generation 2 initial expectations (CB model): 75% advisor αhat_1 = 0.78; 50% advisor αhat_1 = 0.63; 25% advisor αhat_1 = 0.35
- Generation 2 followed 50% advisor >50% in Joint Prediction (M = 65%, 95% HDI [60%, 70%]) with positive β = 0.70, 95% CI [0.60, 0.80]
- Optimism asymmetry: 75% advisor initial expectations more extreme than 25% advisor (M_Diff = 0.10, 95% HDI [0.07, 0.13])

**Effect sizes:**

- Generation 1: CB model provided better fit (see supplement Table S3; not reported in main text for Gen 1)
- Generation 2 Joint Prediction: 50% advisor β = 0.70, 95% CI [0.60, 0.80]; 75% vs 25% asymmetry β = −2.1, 95% CI [−2.46, −1.72]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (financial advisor) + group (crowd-sourced ratings from Generation 1) [social] |
| Source content | outcomes (prediction accuracy) + state (aggregated peer ratings) [social] |
| Target type | other (financial advisor) [social] |
| Target content | state (mental state; expertise/competence) [social] |

## Algorithmic level

**Winning model:** Confirmation Bias model (same architecture as Experiments 1–2) (confidence: HIGH)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (confidence: HIGH)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- (Generation 2, Confirmation Bias model, from main text)
- 75% advisor αhat_1 = 0.78 (95% HDI [0.76, 0.79]) [S]
- 50% advisor αhat_1 = 0.63 (95% HDI [0.60, 0.66]) [S]
- 25% advisor αhat_1 = 0.35 (95% HDI [0.32, 0.38]) [S]
- Full parameter values (α, β, κ) reported in supplement Table S4 (not accessible)

**Update rule (LLM generated):**

$$
p(a_t, v_t | y_{1:t}) \propto  p(y_t | a_t) \int  p(a_{t-1}, v_{t-1} | y_{1:t-1}) p(a_t | a_{t-1}, v_t) da_{t-1}; \alpha _1 \sim  Beta(\alpha , \beta ); \alpha _1 = \alpha /(\alpha +\beta ); p(bet_i = FOR) = 1 / (1 + e^{-\tau (\alpha _i - 0.5)})
$$

**Social term (LLM generated):**

```text
Confirmation Bias model likelihood: if α̂_i > 0.5, p_bi(outcome = 0 | expertise) ∝ b_i × p(outcome = 1 | expertise) + (1 − b_i) × p(outcome = 0 | expertise); if α̂_i < 0.5, p_bi(outcome = 1 | expertise) ∝ b_i × p(outcome = 0 | expertise) + (1 − b_i) × p(outcome = 1 | expertise); b_t = |α̂_t − 0.5| (p. 6); the star ratings enter only through the fitted prior α̂_1 per advisor
```

**Social parameter(s):** Same confirmation bias mechanism b_t = |αhat_t − 0.5| [S]; additionally, crowd-sourced star ratings serve as a social prior that biases initial expectations [S] (confidence: HIGH)

**Social parameter, fitted value:** 75% advisor αhat_1 = 0.78 = 0.78 (range 0.76–0.79)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian Learning model | Bayesian belief updating | 3 | AICc |
| Confirmation Bias model | Bayesian belief updating (biased) | 3 | AICc |

**Comparison metric:** AICc; corrected average likelihood per trial (detailed results in supplement Tables S3, S4) (confidence: MEDIUM)

**Fitting method:** individual-level-fit (MAP estimation) (confidence: HIGH)

**Fitted data:** choice behavior (binary bets) (confidence: HIGH)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (advisor accuracy level (75%/50%/25%); Exp2 manipulated participants' initial expectations via false information about advisors; Exp3 manipulated shown crowdsourced star ratings)

**Field of study:** Psychology

**Method:** behavioral / online (Amazon Mechanical Turk) (confidence: HIGH)

**Population:** healthy adults (19–61)

**Sample size:** Generation 1: N = 86 (14 excluded; 58 male, 41 female, 1 did not indicate; ages 19–61, mean = 32.56; AMT). Generation 2: N = 92 (8 excluded; 52 male, 46 female, 2 did not indicate; ages 19–69, mean = 33.26; AMT) (confidence: HIGH)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (confidence: HIGH)

**Role of modeling:** mediator / correlate (Model-estimated initial priors were optimistic and a confirmation-bias likelihood best fit choices; in Exp2 experimentally manipulating participants' initial expectations shifted the model-derived prior and correspondingly altered the optimism bias, causally linking the prior parameter to the manipulation.)

**Code / repository:** [https://github.com/ycleong/](https://github.com/ycleong/)

**Limitations (from the paper):**

- Simplified and controlled setting with binary recommendations and immediate feedback
- crowd-sourced ratings propagated rather than corrected optimism bias (confidence: HIGH)

**Future directions (from the paper):**

- Would the current results generalize to more realistic decision-making scenarios, where advisors can embellish their recommendations and feedback is often delayed and complex?
- This hypothesis can be tested in future experiments, and would provide us with greater insights into the cognitive operations that lead to confirmation bias.
- We hope to take the current work in three directions: (1) investigate the relationship between biased priors and implicit attitudes, (2) investigate the interaction between motivation and expectation in advice-taking, (3) use our computational models to generate trial-by-trial estimates of participants' learning and regress these estimates against neuroimaging data to search for neural correlates of biased updating.
- Would participants be optimistically biased if the advisors had not been described as financial advisors?
- This research highlights the importance of tabulating and making public quantitative metrics of advisor accuracy, such that decision-makers can consider them when deciding whether to utilize a piece of advice.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- WSLS and TD model n_params: not reported in main text (MEDIUM confidence; details may be in supplement)
- Experiment 3 Generation 1 model comparison details: referenced as Table S3 in supplement (MEDIUM; supplement not accessible)
- Experiment 3 Generation 2 full model parameters: referenced as Table S4 in supplement (MEDIUM; supplement not accessible)
- Model recovery (WC Rule 6): described as parameter recovery in supplement (MEDIUM; cannot confirm confusion matrix exists)

## Task figure

![Task figure](../task_figures/ac114abb9dde87831.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac114abb9dde87831_s3` · [Open this study on the review website](../index.html#paper/leong2017c)
