# Leong & Zaki (2017), Study 2 of 3

**Unrealistic optimism in advice taking: A computational account**

Leong, Y. C., & Zaki, J. (2017). Unrealistic optimism in advice taking: A computational account. *Journal of Experimental Psychology: General*, 0(999), 000. http://dx.doi.org/10.1037/xge0000382

2017 · peer-reviewed journal · [DOI: 10.1037/xge0000382](https://doi.org/10.1037/xge0000382) · [code/repository](https://github.com/ycleong/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](leong2017a.md) · Study 2 · [Study 3](leong2017c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Two advisers who perform identically come to be trusted very differently if they were introduced with different reputations. Because updating favors confirming evidence, an arbitrary initial reputation is entrenched by subsequent experience rather than corrected by it.

**Research question (LLM generated):** Whether prior reputation information changes the beliefs people end up holding about advisers who are in fact equally accurate.

**Study focus (LLM generated):** Learning from advice; manipulation of initial expectations on optimism bias; learning about advisor expertise

**Task description:** Participants were given star ratings (1–4 stars) for four advisors before observing them predict stock fluctuations. The 4-star (75% accurate) and 1-star (25%) advisors differed in accuracy, while the 3-star and 2-star advisors were both at chance (50%). Participants bet on advisors' predictions and later made stock predictions using advisor recommendations.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (financial advisor); advisor's prediction accuracy outcomes |
| Target (learns about) | Other (financial advisor); advisor's expertise/competence |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α and β for each of 4 advisors (4-star, 3-star, 2-star, 1-star), κ |
| θ, social parameter | Same as Experiment 1 |
| Y, fit to | choice behavior (binary bets) (confidence: HIGH) |

## Computational level

**Players:** Single agent (participant), multi-target (4 advisors: 4-star/75%, 3-star/50%, 2-star/50%, 1-star/25%)

**Agent constellation:** Dyadic-observation (Same structure as Study 1 with 4 advisors (star ratings instead of accuracy feedback); multiple simultaneous targets, no network/hierarchy structure, no live exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Advice taking; Social cue integration

**Agent goal:**

- Prediction: Predicting whether each advisor's next stock call will be correct, and predicting the stock's direction in the Joint Prediction phase.
- Inference: Inferring each advisor's true accuracy starting from a star-rating-induced prior (fitted separately per advisor as Beta parameters alpha and beta), with the fitted priors showing the 3-star advisor was entered with more optimistic beliefs than the equally accurate 2-star advisor.

**Partner type:** artificial (Four scripted 'financial advisors' shown as face photographs, with experimenter-set accuracies (4-star 75%, 3-star 50%, 2-star 50%, 1-star 25%) and experimenter-assigned star ratings that misrepresented the two chance-level advisors.)

**Setting:** lab

**Stimuli:** Photographs of White male faces (IASLab Face Set), star ratings (1–4), fictitious stock price fluctuations, binary feedback

**Keywords:** advice-taking, computational modeling, confirmation bias, optimism bias, social learning

### Main results and effect sizes

- 3-star advisor bet for more than 2-star advisor (M_Diff = 34%, 95% HDI [18%, 51%]) despite identical 50% accuracy
- 3-star advisor bets >50% (M = 76%, 95% HDI [69%, 84%]); 2-star advisor not different from chance (M = 42%, 95% HDI [31%, 52%])
- Confirmation Bias model better fit (27/30 participants; M_CB-BL = 0.044, 95% HDI [0.025, 0.063]; effect size = 0.93, 95% HDI [0.49, 1.39])
- Star ratings biased initial beliefs: 4-star αhat_1 = 0.72; 3-star αhat_1 = 0.69; 2-star αhat_1 = 0.45; 1-star αhat_1 = 0.43
- Joint Prediction: 3-star advisor followed 74% (95% HDI [67%, 80%]) vs 2-star 48% (95% HDI [38%, 58%])
- 3-star advisor β = 0.55, 95% CI [0.48, 0.63]; 2-star advisor β = −0.04 (ns)
- Explicit ratings: 3-star rated 57.4% (95% HDI [53%, 62%]); 2-star rated 50.4% (95% HDI [45%, 55%])

**Effect sizes:**

- CB vs BL model: effect size = 0.93 (95% HDI [0.49, 1.39])
- Mixed effects logistic regression: stock trend β = 0.52, 95% CI [0.44, 0.62]; 4-star β = 1.04, 95% CI [0.93, 1.17]; 1-star β = −0.50, 95% CI [−0.58, −0.42]; 3-star β = 0.55, 95% CI [0.48, 0.63]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (financial advisor) [social] |
| Source content | outcomes (prediction accuracy) [social] |
| Target type | other (financial advisor) [social] |
| Target content | state (mental state; expertise/competence) [social] |

## Algorithmic level

**Winning model:** Confirmation Bias model (Bayesian belief updating with confirmation bias; separate α, β per advisor + 1 κ) (confidence: HIGH)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (confidence: HIGH)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- α_4star: 4.22 (SE = 0.15); β_4star: 1.69 (SE = 0.18); αhat_1 = 0.72 [S]
- α_3star: 4.21 (SE = 0.19); β_3star: 1.83 (SE = 0.17); αhat_1 = 0.69 [S]
- α_2star: 2.64 (SE = 0.29); β_2star: 3.32 (SE = 0.31); αhat_1 = 0.45 [S]
- α_1star: 2.95 (SE = 0.33); β_1star: 3.64 (SE = 0.23); αhat_1 = 0.43 [S]
- κ: 8.4 (SE = 0.74)

**Update rule (LLM generated):**

$$
p(a_t, v_t | y_{1:t}) \propto  p(y_t | a_t) \int  p(a_{t-1}, v_{t-1} | y_{1:t-1}) p(a_t | a_{t-1}, v_t) da_{t-1}; \alpha _1 \sim  Beta(\alpha , \beta ); \alpha _1 = \alpha /(\alpha +\beta ); p(bet_i = FOR) = 1 / (1 + e^{-\tau (\alpha _i - 0.5)})
$$

**Social term (LLM generated):**

```text
Confirmation Bias model likelihood: if α̂_i > 0.5, p_bi(outcome = 0 | expertise) ∝ b_i × p(outcome = 1 | expertise) + (1 − b_i) × p(outcome = 0 | expertise); if α̂_i < 0.5, p_bi(outcome = 1 | expertise) ∝ b_i × p(outcome = 0 | expertise) + (1 − b_i) × p(outcome = 1 | expertise); b_t = |α̂_t − 0.5| (p. 6)
```

**Social parameter(s):** Same as Experiment 1: b_t = |αhat_t − 0.5| confirmation bias weight [S]; additionally, separate α/β priors per advisor capture different initial expectations about each advisor's social expertise [S] (confidence: HIGH)

**Social parameter, fitted value:** Same as Experiment 1 = 4.22 (SD = SE=0.15)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian Learning model | Bayesian belief updating | 9 | AICc |
| Confirmation Bias model | Bayesian belief updating (biased) | 9 | AICc |

**Comparison metric:** AICc; corrected average likelihood per trial; Robust Bayesian estimation (confidence: HIGH)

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

**Method:** behavioral (confidence: HIGH)

**Population:** healthy adults (19–49)

**Sample size:** N = 30 (14 male, 16 female; ages 19–49, mean = 26.3) (confidence: HIGH)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (confidence: HIGH)

**Role of modeling:** mediator / correlate (Model-estimated initial priors were optimistic and a confirmation-bias likelihood best fit choices; in Exp2 experimentally manipulating participants' initial expectations shifted the model-derived prior and correspondingly altered the optimism bias, causally linking the prior parameter to the manipulation.)

**Code / repository:** [https://github.com/ycleong/](https://github.com/ycleong/)

**Limitations (from the paper):**

- Same as general discussion limitations
- simplified and controlled setting with binary recommendations and immediate explicit feedback (confidence: HIGH)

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
| Computational | source: social; target: social; context: partly |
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

Study ID `ac114abb9dde87831_s2` · [Open this study on the review website](../index.html#paper/leong2017b)
