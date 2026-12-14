# Bellucci et al. (2020), Study 3 of 3

**Honesty biases trustworthiness impressions**

Bellucci, G., & Park, S. Q. (2020). Honesty biases trustworthiness impressions. *Journal of Experimental Psychology: General, 149*(8), 1567--1586. http://dx.doi.org/10.1037/xge0000730

2020 · peer-reviewed journal · [DOI: 10.1037/xge0000730](https://doi.org/10.1037/xge0000730)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](bellucci2020a.md) · [Study 2](bellucci2020b.md) · Study 3

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Beliefs about an honest person were revised more readily by further honest behavior than by dishonest behavior, which protects a good reputation against occasional lapses, while no such asymmetry applied to someone already judged dishonest. Reputational learning is therefore biased in a way that makes established good standing sticky.

**Research question (LLM generated):** How quickly beliefs about someone's honesty are revised when their behavior changes, and whether good and bad reputations are revised at the same rate.

**Study focus (LLM generated):** How reputational beliefs about another's honesty are revised over time, and whether an honest reputation is revised faster than a dishonest one

**Task description:** Participants played a Trust-and-Advice Game in which advisers gave advice of varying honesty, then played a Trust Game with the same advisers and rated their trustworthiness, so that a reputation for honesty could be tested for transfer to a new trust-based situation. A modified version in which each adviser's honesty changed over the course of the interaction, with reinforcement-learning models fitted to formalize how social information is integrated to update reputation beliefs.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); adviser's truthful or untruthful advice (social information about honesty) |
| Target (learns about) | Other (adviser); adviser's trustworthiness/honesty (reputation) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (honesty learning rate), γ (dishonesty learning rate), β (inverse temperature); fitted separately for the initially honest and initially dishonest adviser (3 x 2) |
| θ, social parameter | alpha |
| Y, fit to | choice behavior (advice-taking decisions: trust/distrust) |

## Computational level

**Players:** Single agent (participant as advisee/investor), multi-target (2 advisers; computer-programmed)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Advice taking; Source credibility and expertise; Trust and trustworthiness; Reputation; Belief and knowledge inference; Moral learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether each adviser will share truthful information on the current trial, given that honesty is probabilistic (75% vs 25%) and reverses between blocks.
- Inference: Inferring and revising each adviser's current honest or dishonest character as their behavior changes over the three blocks.
- Evaluation: Updating V_trust, the subjective value of trusting the adviser's advice, separately for truthful and untruthful information (learning rates eta = 0.25 vs delta = 0.10 for the initially honest adviser).
- Action / policy: Choosing on each trial whether to take or discount the adviser's advice, modeled with a softmax over V_trust and V_distrust.

**Partner type:** artificial (Two advisers presented as other participants (role assignment shown via ostensibly live but pre-recorded video of coplayers drawing balls) and in fact computer-programmed with fixed probabilistic honesty schedules.)

**Setting:** lab

**Stimuli:** Abstract card numbers (1-9 except 5), Greeble avatars representing advisers, binary feedback (win/lose), monetary outcomes

**Keywords:** good reputation, honesty, social decision-making, trust, trust game

### Main results and effect sizes

- Experiment 3 (N = 33) made honesty probabilistic and reversed it: one adviser was 75% truthful and the other 25% in block 1, the two swapped in block 2, and both behaved at about 83% truthful in block 3
- Revision was asymmetric (adviser x block interaction F(2,64) = 4.27, p = .018, eta_p2 = 0.12, BF10 = 10.06): in block 1 participants took the honest adviser's advice more (0.83 vs 0.73, t(32) = 3.28, d = 0.57), and by block 2 the difference had vanished (0.81 vs 0.79, t(32) = 1.37, p = .181, BF10 = 0.44) entirely because trust in the initially dishonest adviser rose (0.73 to 0.79, t(32) = -2.98, d = 0.52) while trust in the initially honest adviser did not fall (0.83 to 0.81, t(32) = 0.95, p = .347, BF10 = 0.28)
- Across all blocks advice-taking was predicted by the adviser's initial honesty (beta = 0.32) but not by the gains obtained (beta = 0.05, p = .356), and the initially honest adviser was still entrusted with more money afterwards (M = 6.06 vs 5.52, t(32) = 2.21, p = .034)
- Bayesian comparison of twelve computational models selected a reinforcement-learning model with two separate learning rates weighting truthful (tau) and untruthful (delta) information, updating independently of reward, whose choice probabilities reproduced the observed pattern across blocks (beta = 4.53 in a mixed-effects logistic regression; model-based interaction F(2,64) = 5.88, p < .005)
- The learning rates carried the asymmetry (learning rate x adviser interaction F(1,32) = 8.67, p < .006, eta_p2 = 0.21): for the initially honest adviser truthful advice was weighted much more than untruthful (0.25 vs 0.10, t(32) = 2.99, d = 0.52), whereas for the initially dishonest adviser the weights were low and if anything reversed (0.08 vs 0.13)
- A good reputation as an honest partner therefore impairs subsequent belief updating about that person's character, while a bad reputation does not, which the authors read as a positivity prior on others' honesty

**Effect sizes:**

- adviser x block interaction F(2,64) = 4.27, p = .018, eta_p2 = 0.12, BF10 = 10.06; 0.83 vs 0.73, t(32) = 3.28, d = 0.57; 0.81 vs 0.79, t(32) = 1.37, p = .181, BF10 = 0.44; 0.73 to 0.79, t(32) = -2.98, d = 0.52; 0.83 to 0.81, t(32) = 0.95, p = .347, BF10 = 0.28; beta = 0.32; beta = 0.05, p = .356; M = 6.06 vs 5.52, t(32) = 2.21, p = .034; beta = 4.53 in a mixed-effects logistic regression; model-based interaction F(2,64) = 5.88, p < .005; learning rate x adviser interaction F(1,32) = 8.67, p < .006, eta_p2 = 0.21; 0.25 vs 0.10, t(32) = 2.99, d = 0.52

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (truthful vs. untruthful advice-giving behavior) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; character trait -- honesty/trustworthiness) [social] |

## Algorithmic level

**Winning model:** RW with 2 social learning rates (alpha_honest, gamma_dishonest; 1 beta) -- separate learning rates for truthful and untruthful social information, independent of reward

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (honesty learning rate) [S]: weighting of truthful social information; mean fitted value for initially honest adviser = 0.25; for initially dishonest adviser = 0.08
- gamma (dishonesty learning rate) [S]: weighting of untruthful social information; mean fitted value for initially honest adviser = 0.10; for initially dishonest adviser = 0.13
- beta (inverse temperature): participant-specific softmax parameter; mean not reported

**Update rule (LLM generated):**

```text
Experiment 3 'Procedure', Eq. 3 (p. 1578): V_(t) = V_{t−1} + τ(I_t − V_{t−1})I_t + δ(I_t − V_{t−1})(1 − I_t); τ = τ_honest if advice from honest adviser, τ_dishonest if advice from dishonest adviser; δ = δ_honest if advice from honest adviser, δ_dishonest if advice from dishonest adviser; I_t = 1 if truthful information, 0 if untruthful information; 'V_t is the subjective value of trusting the adviser's advice on trial t, I_t is the type of social information (truthful or untruthful advice) received on trial t, τ is the honesty learning parameter, and δ is the dishonesty learning parameter'; choice Eq. 4: p_trust = 1 / (1 + e^{−β(V_trust − V_distrust)})
```

**Social term (LLM generated):**

```text
Eq. 3 (p. 1578): the whole update is driven by social information only, I_t (truthful vs untruthful advice), 'separately and independently of reward information': τ(I_t − V_{t−1})I_t weights truthful advice and δ(I_t − V_{t−1})(1 − I_t) weights untruthful advice, with separate τ and δ per adviser reputation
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

**Sample size:** N = 33 (23 female; mean age 22.27 +/- 3.13). Targeted a sample size similar to Experiments 1 and 2.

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

Study ID `a9314fd573def5ba4_s3` · [Open this study on the review website](../index.html#paper/bellucci2020c)
