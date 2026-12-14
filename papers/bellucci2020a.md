# Bellucci & Park (2020), Study 1 of 3

**Honesty biases trustworthiness impressions**

Bellucci, G., & Park, S. Q. (2020). Honesty biases trustworthiness impressions. *Journal of Experimental Psychology: General, 149*(8), 1567--1586. http://dx.doi.org/10.1037/xge0000730

2020 · peer-reviewed journal · [DOI: 10.1037/xge0000730](https://doi.org/10.1037/xge0000730)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](bellucci2020b.md) · [Study 3](bellucci2020c.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Honesty is learned about in its own right rather than as a proxy for reward, and the resulting reputation transfers to a new setting in which the adviser must simply be trusted with money. The revision is asymmetric: a dishonest adviser could redeem themselves by becoming truthful, while an honest adviser's standing was not much damaged by becoming untruthful.

**Research question (LLM generated):** Whether people track an adviser's honesty separately from how much money taking their advice earns, and whether a reputation for honesty carries over to a different trust situation.

**Study focus (LLM generated):** Trust learning: whether people take truthful, informative advice independently of the reward associated with taking it, and whether a reputation for honesty generalizes to a new trust situation

**Task description:** Participants played a Trust-and-Advice Game in which advisers gave advice of varying honesty, then played a Trust Game with the same advisers and rated their trustworthiness, so that a reputation for honesty could be tested for transfer to a new trust-based situation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); adviser's truthful or untruthful advice (social information about honesty) |
| Target (learns about) | Other (adviser); adviser's trustworthiness/honesty (reputation) |
| f, model | regression or descriptive (no learning rule) |
| θ, parameters | no computational model fitted in this experiment (RL modeling reported for Experiment 3 only) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (advice-taking decisions: trust/distrust) |

## Computational level

**Players:** Single agent (participant as advisee/investor), multi-target (2 advisers; computer-programmed)

**Agent constellation:** Dyadic-interactive [medium confidence] (Task combines a Take Advice Game phase (participant receives advice from 2 computer-programmed advisers, sequentially, no back-and-forth from adviser to participant) with a one-shot Trust Game phase played with each adviser (participant as investor sends money, adviser/trustee reciprocates, a genuine two-way exchange). Coded as Dyadic-interactive on the strength of the reciprocal TG exchange, repeated across 2 sequential (not simultaneous) adviser-partners; advisers are computer-programmed rather than live humans.)

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Affective, moral and prosocial learning; Advice taking; Source credibility and expertise; Trust and trustworthiness; Trait and impression learning; Reputation; Moral learning

**Agent goal:**

- Prediction: Predicting whether the number a given adviser reports is the true value on the card, i.e. whether the next piece of advice from that adviser will be truthful.
- Inference: Inferring each adviser's latent honesty/trustworthiness (their character) from the truthfulness of the advice revealed in the feedback phase.
- Evaluation: Assigning a trustworthiness value to each adviser, expressed as 7-point trustworthiness ratings and as the amount of the 10 MU endowment entrusted to that adviser in the Trust Game.
- Action / policy: Choosing on each trial whether to follow the adviser's advice (pick the advised card under a '>5' rule) or to discount it.

**Partner type:** artificial (Participants were led to believe the advisers were other participants assigned roles by ball draw in adjacent cubicles, with a staged connection procedure; in reality 'the advisers were computer-programmed' and represented by abstract Greeble avatars.)

**Setting:** lab

**Stimuli:** Abstract card numbers (1-9 except 5), Greeble avatars representing advisers, binary feedback (win/lose), monetary outcomes

**Keywords:** good reputation, honesty, social decision-making, trust, trust game

### Main results and effect sizes

- Experiment 1 (N = 28) used a take-advice card game in which advisers differed only in honesty (100%, 0% or an inconsistent 50% truthful), with truthful advice deliberately made unpredictive of the winning card so that honesty carried no reward value
- Advice-taking still differed sharply by honesty (F(2,54) = 15.51, eta_p2 = .365, BF10 = 3520.80): participants took honest advisers' advice more than dishonest (t(27) = 4.65, d = 0.88, BF10 = 326.61) and more than inconsistently honest advisers' (t(27) = 4.27, d = 0.81, BF10 = 130.56), while inconsistent and dishonest advisers did not differ (t(27) = 1.53, p = .139, BF10 = 0.56)
- Trial-by-trial logistic regression confirmed the dissociation: advice-taking was predicted by the adviser's honesty (honest beta = 0.53, dishonest beta = -0.29) and by the advised card number (beta = 0.05), but not at all by the reward received on the previous trial (beta = 0.005, p = .934), and the ratio of positive to negative feedback did not differ across advisers (F(2,54) = 1.34, p = .271, BF10 = 0.34)
- Honesty carried into a subsequent one-shot trust game and into ratings: participants entrusted more money to honest advisers (M = 6.04 vs 4.32, F(2,54) = 7.44, eta_p2 = .216) and rated them more trustworthy (M = 4.86 vs 3.29, F(2,54) = 11.65, eta_p2 = .301), with inconsistently honest advisers falling in between and rated above dishonest ones (t(27) = -2.47, p = .020), so even small signs of honesty raise trustworthiness
- Advice-taking correlated with trust-game investment (honest r(26) = 0.53; dishonest r(26) = 0.53) and with trustworthiness ratings (r(26) = 0.57 and 0.44) but not with winnings (r(26) = -0.07 and 0.23), indicating that trust reciprocated honesty rather than payoff

**Effect sizes:**

- F(2,54) = 15.51, eta_p2 = .365, BF10 = 3520.80; t(27) = 4.65, d = 0.88, BF10 = 326.61; t(27) = 4.27, d = 0.81, BF10 = 130.56; t(27) = 1.53, p = .139, BF10 = 0.56; honest beta = 0.53, dishonest beta = -0.29; beta = 0.05; beta = 0.005, p = .934; F(2,54) = 1.34, p = .271, BF10 = 0.34; M = 6.04 vs 4.32, F(2,54) = 7.44, eta_p2 = .216; M = 4.86 vs 3.29, F(2,54) = 11.65, eta_p2 = .301; t(27) = -2.47, p = .020; honest r(26) = 0.53; dishonest r(26) = 0.53; r(26) = 0.57 and 0.44; r(26) = -0.07 and 0.23

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (truthful vs. untruthful advice-giving behavior) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; character trait -- honesty/trustworthiness) [social] |

## Algorithmic level

**Winning model:** No learning model was fitted to this experiment; advice taking was analyzed with a static regression. The Rescorla-Wagner two-learning-rate model belongs to Experiment 3.

**Family:** regression or descriptive (no learning rule)

**Family, as the paper names it (from the paper):** Static regression (no learning model fitted)

**Class:** descriptive

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Social term (LLM generated):**

```text
Experiment 1 'Analyses', equation (1) (p. 1571): AT_t = β_0 + β_1 HA_t + β_2 DA_t + β_3 AN_t + β_4 AC_t + β_5 FB_{t−1} (mixed-effects logistic regression of advice taking on honest-adviser and dishonest-adviser indicators, advised number, advised card and previous feedback); Experiment 2 uses a variant with an adviser-type indicator ('1 = honest adviser; 0 = dishonest adviser'), equation (2)
```

**Social parameter(s):** alpha (honesty learning rate) -- learning rate for integrating truthful advice from adviser; gamma (dishonesty learning rate) -- learning rate for integrating untruthful advice from adviser. The asymmetry between alpha and gamma for honest advisers explains the reputation-induced learning impairment.

**Social parameter, fitted value:** alpha = 0.25

### Model comparison

[{"name": "RL with 2 learning rates (honesty/dishonesty), social information only", "family": "Rescorla-Wagner", "n_params": 3, "metric": "BIC/AIC"}] -- Paper states 12 models were tested (varying nonsocial information, social information, or both), detailed in Supplementary Methods (Table S2). Supplement not accessible.

**Comparison metric:** BIC, AIC (Bayesian model comparison; group-level summed BIC/AIC)

**Fitting method:** individual-level-fit (MLE; maximized likelihood of model given participants' advice-taking behavior)

**Fitted data:** choice behavior (advice-taking decisions: trust/distrust)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (adviser reputation/honesty (honest, dishonest, inconsistently honest advisers) in a take-advice game)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (M=22.27)

**Sample size:** N = 28 (18 female; mean age 21.43 +/- 3.47). Sample size determined by G*Power 3.1 power analysis.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Reinforcement-learning modeling revealed an asymmetry in information integration when interacting with honest (good-reputation) advisers, formalizing why trustworthiness beliefs about established-honest partners were updated less readily after signs of dishonesty.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors do not have a dedicated limitations section. From the discussion: the positivity bias may have gone overlooked in previous studies because participants in those tasks are often provided with some information about the task structure
- future studies are needed to investigate whether and how this learning impairment for partners with a good reputation can be overcome
- the study uses uninformed decision-makers, which may not generalize to informed contexts.

**Future directions (from the paper):**

- Future studies are needed to investigate whether and how this learning impairment for partners with a good reputation can be overcome
- for instance, another trustworthy source might provide competing information about the intentions and behavior of the partner.
- It is of pivotal importance for future investigations on advice-taking behaviors to take these social aspects of advisers into consideration.
- This work contributes to a better understanding of how interpersonal interactions unfold, pointing to new testable hypotheses for future investigations in a wide range of scientific fields from psychology and experimental economics to political sciences and neuroscience.
- It is still an open question whether participants would take the advice of an honest partner even if they were not able to estimate the current honesty of the partner and whether they would be more willing to take advice from those with an established reputation than from those whose reputation is still unknown.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: LOW -- only winning model described in main text; 12 models referenced but details in supplement Table S2, which is not accessible
- model_params (beta mean): MEDIUM -- beta is a free parameter but mean fitted value not reported
- wc_guidelines rules 3, 5, 6: MEDIUM -- these may be addressed in the supplement but cannot verify from main text alone
- winning_model formula: HIGH -- equation 3 is explicitly provided

## Task figure

![Task figure](../task_figures/a9314fd573def5ba4.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9314fd573def5ba4_s1` · [Open this study on the review website](../index.html#paper/bellucci2020a)
