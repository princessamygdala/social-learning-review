# Leong & Zaki (2017), Study 1 of 3

**Unrealistic optimism in advice taking: A computational account**

Leong, Y. C., & Zaki, J. (2017). Unrealistic optimism in advice taking: A computational account. *Journal of Experimental Psychology: General*, 0(999), 000. http://dx.doi.org/10.1037/xge0000382

2017 · peer-reviewed journal · [DOI: 10.1037/xge0000382](https://doi.org/10.1037/xge0000382) · [code/repository](https://github.com/ycleong/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](leong2017b.md) · [Study 3](leong2017c.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People start out assuming advisers are better than chance and then weight confirming evidence more heavily than disconfirming evidence, so an adviser who is no better than a coin flip continues to be followed. Learning about expertise is biased at both the prior and the updating rule, which explains why direct experience does not correct it.

**Research question (LLM generated):** Whether people form accurate beliefs about an adviser's competence, or begin optimistic and then update in a way that protects that optimism.

**Study focus (LLM generated):** Learning from advice; optimism bias in advice taking; learning about advisor expertise

**Task description:** Participants first predicted stock price fluctuations, then observed three financial advisors (75%, 50%, 25% accuracy) predicting a stock and bet on whether each advisor's predictions would be correct. Finally, participants predicted a third stock while receiving advisor recommendations.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (financial advisor); advisor's prediction accuracy outcomes |
| Target (learns about) | Other (financial advisor); advisor's expertise/competence |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α, β (Beta prior shape parameters for initial belief about advisor expertise), κ (logistic gain) |
| θ, social parameter | b_t = \|αhat_t − 0.5\| |
| Y, fit to | choice behavior (binary bets for/against advisor predictions) (confidence: HIGH) |

## Computational level

**Players:** Single agent (participant), multi-target (3 advisors varying in accuracy: 75%, 50%, 25%)

**Agent constellation:** Dyadic-observation (Participant is exposed to and bets on/learns about 3 advisors across the task; multiple targets without an explicit network or strict sequential-chain structure, no live exchange back from advisors.)

**Topic (LLM generated):** Advice, instruction and communicated information; Source credibility and expertise; Advice taking; Social cue integration

**Agent goal:**

- Prediction: Predicting whether a given advisor's next stock call will be correct or incorrect (the bet placed each time period in the Advisor Evaluation phase), and predicting whether the stock will rise or fall.
- Inference: Inferring each advisor's underlying accuracy (a Beta-distributed belief about the probability that the advisor is right), updated after each observed outcome either optimally or with a confirmation-bias asymmetry.

**Partner type:** artificial (Three 'financial advisors' represented by male Caucasian face photographs from a stimulus database, whose prediction accuracy was fixed by the experimenters at 75%, 50% and 25%.)

**Setting:** lab

**Stimuli:** Photographs of White male faces (IASLab Face Set), fictitious stock price fluctuations, binary feedback (correct/incorrect)

**Keywords:** advice-taking, computational modeling, confirmation bias, optimism bias, social learning

### Main results and effect sizes

- Participants bet for the 50% advisor >50% of trials (M = 67%, 95% HDI [60%, 78%]), indicating optimism bias
- Participants bet for 75% advisor more than against 25% advisor (M_Diff = 6%, 95% HDI [0%, 12%])
- Confirmation Bias model fit better than Bayesian Learning model (M_CB-BL = 0.03, 95% HDI [0.01, 0.05]; effect size = 0.61, 95% HDI [0.16, 1.06])
- Both models estimated optimistic initial beliefs (CB model: M αhat_1 = 0.62, 95% HDI [0.55, 0.70]; Bayesian model: M = 0.59, 95% HDI [0.56, 0.65])
- Participants followed 50% advisor's advice more than chance in Joint Prediction (M = 68%, 95% HDI [0.59, 0.79])
- Explicit ratings of 75% advisor optimistic (M = 81%, 95% HDI [78%, 87%]); 50% advisor optimistic (M = 58%, 95% HDI [53%, 61%])

**Effect sizes:**

- Confirmation Bias vs Bayesian Learning model: effect size = 0.61 (95% HDI [0.16, 1.06])
- Joint Prediction: stock trend β = 0.37, 95% CI [0.29, 0.45]; 50% advisor β = 0.45, 95% CI [0.39, 0.51]; 75% advisor β = 1.42, 95% CI [1.32, 1.52]; 25% advisor β = −0.97, 95% CI [−1.05, −0.90]
- Advisor × Advice interaction β = 0.84, 95% CI [0.63, 1.01]

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (financial advisor) [social] |
| Source content | outcomes (prediction accuracy) [social] |
| Target type | other (financial advisor) [social] |
| Target content | state (mental state; expertise/competence) [social] |

## Algorithmic level

**Winning model:** Confirmation Bias model (Bayesian belief updating with confirmation bias; 3 params: α, β, κ) (confidence: HIGH)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (confidence: HIGH)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- α (alpha): shape parameter of Beta prior distribution, defines initial beliefs about advisor expertise; best-fit mean = 3.23 (SE = 0.51)
- β (beta): shape parameter of Beta prior distribution; best-fit mean = 1.96 (SE = 0.28)
- κ (kappa): logistic function gain parameter, determines choice sensitivity; best-fit mean = 7.97 (SE = 0.84)
- Derived: αhat_1 = α/(α+β) = estimated initial belief about advisor expertise [S]; M = 0.62 (95% HDI [0.55, 0.70])
- b_t = |αhat_t − 0.5|: confirmation bias weight term, scales with current expectation [S]

**Update rule (LLM generated):**

$$
p(a_t, v_t | y_{1:t}) \propto  p(y_t | a_t) \int  p(a_{t-1}, v_{t-1} | y_{1:t-1}) p(a_t | a_{t-1}, v_t) da_{t-1}; \alpha _1 \sim  Beta(\alpha , \beta ); \alpha _1 = \alpha /(\alpha +\beta ); p(bet_i = FOR) = 1 / (1 + e^{-\tau (\alpha _i - 0.5)})
$$

**Social term (LLM generated):**

```text
Confirmation Bias model likelihood: if α̂_i > 0.5, p_bi(outcome = 0 | expertise) ∝ b_i × p(outcome = 1 | expertise) + (1 − b_i) × p(outcome = 0 | expertise); if α̂_i < 0.5, p_bi(outcome = 1 | expertise) ∝ b_i × p(outcome = 0 | expertise) + (1 − b_i) × p(outcome = 1 | expertise); b_t = |α̂_t − 0.5| (Confirmation Bias model, p. 6); a_t is the advisor's expertise and y_t whether the advisor's prediction was accurate
```

**Social parameter(s):** b_t = |αhat_t − 0.5|: confirmation bias term that scales with participant's current estimate of advisor expertise; modifies the likelihood function to underweight expectation-inconsistent information about the advisor [S] (confidence: HIGH)

**Social parameter, fitted value:** b_t = |αhat_t − 0.5| = 0.62 (range 0.55–0.70)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bayesian Learning model | Bayesian belief updating | 3 | AICc / corrected average likelihood per trial |
| Confirmation Bias model | Bayesian belief updating (biased) | 3 | AICc / corrected average likelihood per trial |
| Win-Stay-Lose-Shift (WSLS) | Heuristic | not specified | AICc |
| Temporal Difference (TD) RL | Reinforcement learning | not specified | AICc |
| Null model | Baseline | 1 | AICc |

**Comparison metric:** AICc (finite sample corrected AIC); corrected average likelihood per trial (derived from AICc); Robust Bayesian estimation comparing within-participant differences (confidence: HIGH)

**Fitting method:** individual-level-fit (MAP estimation with regularizing Gamma(2,3) priors) (confidence: HIGH)

**Fitted data:** choice behavior (binary bets for/against advisor predictions) (confidence: HIGH)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (advisor accuracy level (75%/50%/25%); Exp2 manipulated participants' initial expectations via false information about advisors; Exp3 manipulated shown crowdsourced star ratings)

**Field of study:** Psychology

**Method:** behavioral (confidence: HIGH)

**Population:** healthy adults (19–43)

**Sample size:** N = 26 (1 excluded for missing >10% trials; original N = 27; 18 male, 9 female; ages 19–43, mean = 24.2) (confidence: HIGH)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (confidence: HIGH)

**Role of modeling:** mediator / correlate (Model-estimated initial priors were optimistic and a confirmation-bias likelihood best fit choices; in Exp2 experimentally manipulating participants' initial expectations shifted the model-derived prior and correspondingly altered the optimism bias, causally linking the prior parameter to the manipulation.)

**Code / repository:** [https://github.com/ycleong/](https://github.com/ycleong/)

**Limitations (from the paper):**

- Our task was set in a simplified and controlled setting — in which advisors made binary recommendations and decision-makers received immediate and explicit feedback about the advisor's performance"
- authors acknowledge effects of expectations and confirmation bias would likely be stronger in more realistic decision-making scenarios with delayed/complex feedback
- limited to financial domain (confidence: HIGH)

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

Study ID `ac114abb9dde87831_s1` · [Open this study on the review website](../index.html#paper/leong2017a)
