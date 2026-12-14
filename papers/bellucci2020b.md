# Bellucci et al. (2020), Study 2 of 3

**Honesty biases trustworthiness impressions**

Bellucci, G., & Park, S. Q. (2020). Honesty biases trustworthiness impressions. *Journal of Experimental Psychology: General, 149*(8), 1567--1586. http://dx.doi.org/10.1037/xge0000730

2020 · peer-reviewed journal · [DOI: 10.1037/xge0000730](https://doi.org/10.1037/xge0000730)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](bellucci2020a.md) · Study 2 · [Study 3](bellucci2020c.md)

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Prior reputation continued to determine how much advice was taken and how much money the adviser was entrusted with once feedback was removed, so the effect does not depend on trial-by-trial confirmation. Impressions of honesty function as durable expectations that people carry into new dealings with the same person.

**Research question (LLM generated):** Whether a reputation for honesty guides advice-taking in the absence of any ongoing feedback about whether the adviser is currently telling the truth.

**Study focus (LLM generated):** Whether advice-taking follows from first impressions of honesty without feedback, and whether inconsistent honesty is judged more negatively than no reputation at all

**Task description:** Participants played a Trust-and-Advice Game in which advisers gave advice of varying honesty, then played a Trust Game with the same advisers and rated their trustworthiness, so that a reputation for honesty could be tested for transfer to a new trust-based situation. A new version of the task removed feedback about current honesty and added advisers with no reputation.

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

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Affective, moral and prosocial learning; Advice taking; Source credibility and expertise; Trust and trustworthiness; Trait and impression learning; Reputation; Moral learning

**Agent goal:**

- Prediction: Predicting whether an adviser's current advice is truthful when no feedback about its truthfulness will be given, on the basis of that adviser's previously established reputation.
- Inference: Inferring the honesty/trustworthiness of advisers, including advisers encountered for the first time with no behavioral history (advisers without reputation).
- Evaluation: Valuing each adviser as a trust partner, indexed by Trust Game investment (honest M = 5.89 vs no-reputation M = 4.89) and by 7-point trustworthiness ratings.
- Action / policy: Deciding, in the absence of any feedback, whether to follow or discount each adviser's advice on a given trial.

**Partner type:** artificial (As in Experiment 1, advisers were presented as other participants in adjacent cubicles but were computer-programmed and shown as Greeble avatars.)

**Setting:** lab

**Stimuli:** Abstract card numbers (1-9 except 5), Greeble avatars representing advisers, binary feedback (win/lose), monetary outcomes

**Keywords:** good reputation, honesty, social decision-making, trust, trust game

### Main results and effect sizes

- Experiment 2 (N = 28) added a second block in which no feedback about advice truthfulness was given and new advisers of unknown reputation were introduced, testing whether reputation guides advice-taking once its quality can no longer be checked
- The feedback block replicated Experiment 1 (honest > dishonest t(27) = 3.32, d = 0.63, BF10 = 14.64; honesty beta = 0.57, advised number beta = 0.06, p = .036, previous-trial reward beta = 0.25, p = .072)
- In the no-feedback block, trust levels held at the levels learned earlier (F(2,54) = 4.76, p = .013, eta_p2 = .15; honest vs dishonest t(27) = 2.31, p = .029, d = 0.44), and only reputation predicted advice-taking (good reputation beta = 0.26, p = .002; bad reputation beta = -0.40) while the actual advice content no longer had any effect (beta = 0.006, p = .650)
- Advisers without any reputation were treated close to honest ones: participants took their advice more than dishonest advisers' (t(27) = 2.12, p = .044, d = 0.40) and not reliably less than honest advisers' (t(27) = -1.71, p = .099, BF10 = 0.73), and more than the inconsistently honest advisers of Experiment 1 (t = 2.09, p = .042, d = 0.56)
- The trust game showed the same asymmetry from the other side (F(2,54) = 3.95, p = .025; honest vs no-reputation t(27) = 2.70, p = .012; dishonest vs no-reputation t(27) = -0.52, p = .606), and attractiveness ratings did not differ across advisers, ruling out a general impression confound

**Effect sizes:**

- honest > dishonest t(27) = 3.32, d = 0.63, BF10 = 14.64; honesty beta = 0.57, advised number beta = 0.06, p = .036, previous-trial reward beta = 0.25, p = .072; F(2,54) = 4.76, p = .013, eta_p2 = .15; honest vs dishonest t(27) = 2.31, p = .029, d = 0.44; good reputation beta = 0.26, p = .002; bad reputation beta = -0.40; beta = 0.006, p = .650; t(27) = 2.12, p = .044, d = 0.40; t(27) = -1.71, p = .099, BF10 = 0.73; t = 2.09, p = .042, d = 0.56; F(2,54) = 3.95, p = .025; honest vs no-reputation t(27) = 2.70, p = .012; dishonest vs no-reputation t(27) = -0.52, p = .606

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (truthful vs. untruthful advice-giving behavior) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; character trait -- honesty/trustworthiness) [social] |

## Algorithmic level

**Winning model:** No learning model was fitted to this experiment; the feedback block establishes reputation and the transfer block tests it. The Rescorla-Wagner two-learning-rate model belongs to Experiment 3.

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

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (M=22.27)

**Sample size:** N = 28 (18 female; mean age 24.54 +/- 4.0). Powered on the smallest effect size from Experiment 1.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors do not have a dedicated limitations section. From the discussion: the positivity bias may have gone overlooked in previous studies because participants in those tasks are often provided with some information about the task structure
- future studies are needed to investigate whether and how this learning impairment for partners with a good reputation can be overcome
- the study uses uninformed decision-makers, which may not generalize to informed contexts.

**Future directions (from the paper):**

None recorded.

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

Study ID `a9314fd573def5ba4_s2` · [Open this study on the review website](../index.html#paper/bellucci2020b)
