# Buritica et al. (2019)

**The computational basis of following advice in adolescents**

Rodriguez Buritica, J. M., Heekeren, H. R., & van den Bos, W. (2019). The computational basis of following advice in adolescents. *Journal of Experimental Child Psychology*, *180*, 39–54. https://doi.org/10.1016/j.jecp.2018.11.019

2019 · peer-reviewed journal · [DOI: 10.1016/j.jecp.2018.11.019](https://doi.org/10.1016/j.jecp.2018.11.019)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Advice behaved like a prior belief that is then revised by experience, and its two aspects followed different developmental courses: adolescents were the most swayed at the outset but the least persistent, while adults kept following good advice throughout. Initial susceptibility to advice and sustained use of it are separable, and only the first peaks in adolescence.

**Research question (LLM generated):** How advice from a peer combines with learning from one's own experience across childhood, adolescence, and adulthood.

**Study focus (LLM generated):** Learning from advice; developmental differences in how peer advice, experience-based learning, and exploration interact across childhood, adolescence, and adulthood.

**Task description:** Participants played a four-armed bandit task (modified Iowa Gambling Task) with 210 trials, selecting one of four card decks associated with gains and losses. Before starting, they received a recommendation for one of the two good decks from a purported same-aged peer (actually experimenter-controlled), and then learned from their own experience.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (same-aged peer providing deck recommendation) + self (own reward outcomes from chosen decks) |
| Target (learns about) | World; expected reward values of four card decks |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_gain, alpha_loss, θ (exploration), q (prior for recommended deck), b (bonus for recommended deck) |
| θ, social parameter | q |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single social source (anonymous same-aged peer advisor). Three age groups tested: children (8–10 years), adolescents (13–15 years), adults (18–22 years).

**Agent constellation:** Dyadic-observation [medium confidence] (Single anonymous same-aged peer advisor gives one recommendation before the task begins with fixed, experimenter-controlled contingencies; the advisor never responds to the learner again, so there is no live back-and-forth, but it is a one-time piece of advice rather than continuous observation of a demonstrator's behavior — closest fit is Dyadic-observation.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Individual versus social learning trade-off; Exploration and exploitation

**Agent goal:**

- Prediction: Predicting the expected payoff of each of the four card decks from gains and losses experienced so far (decision weights w updated by prediction error with separate positive and negative learning rates).
- Evaluation: Valuing the recommended deck by adding the socially derived components (an inflated initial prior q on the advised deck and/or a constant advice bonus b) to the experience-based value of that deck.
- Action / policy: Choosing one of four card decks on each of 210 trials, including whether to keep exploiting the advised deck or explore the other equally good deck.

**Partner type:** artificial (Advice was attributed to a same-aged peer who had supposedly played in a previous session, but the recommendation was experimenter-controlled and always pointed to one of the two good decks; participants were debriefed afterwards.)

**Setting:** lab

**Stimuli:** Four card decks (abstract), monetary feedback (gains and losses)

**Keywords:** Development, Advice taking, Social reinforcement learning, Learning from experience, Exploration, Adolescence

### Main results and effect sizes

- Adolescents showed highest initial susceptibility to peer advice (quadratic age pattern in prior parameter θ; β_quadratic = .14, t = 2.30, p = .025)
- Adults most consistently followed advice over time (recommended deck preference stable across trials)
- Younger participants showed more exploratory behavior (linear age pattern in θ; β_linear = .05, t = 3.03, p = .003)
- Children had higher learning rates for negative outcomes (emerging age pattern in α_loss; β_emerging = .28, t = 2.08, p = .041)
- Adolescents chose bad decks below chance level while children and adults did not
- Mixed-effects logistic regression: adolescents increasingly selected other good deck over recommended deck (β = −0.16, OR = 0.86)
- R² = .143 (Tjur's D) for logistic regression model

**Effect sizes:**

- Prior parameter age effect: β_quadratic = .14, t = 2.30
- Exploration parameter age effect: β_linear = .05, t = 3.03
- Negative learning rate age effect: β_emerging = .28, t = 2.08
- Logistic regression R² = .143 (Tjur's D)
- Working memory age effect: η²_p = .36
- Fluid intelligence age effect: η²_p = .37
- Bayes factor for best vs. second-best model: BF = 6494

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (same-aged peer) — provides initial advice/recommendation [social] |
| Source content | action/policy (recommendation of a specific deck) [social] |
| Target type | world — reward structure of four card decks [non-social] |
| Target content | outcome (expected values of each deck) [non-social] |

## Algorithmic level

**Winning model:** Prior + Bonus Dual RL (α_pos, α_neg, θ, q [S], b [S]; 5 free parameters)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with social influence (prior + bonus)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_pos (learning rate for positive feedback; 0 < α < 1) — median values not reported separately per group in main text
- α_neg (learning rate for negative feedback; 0 < α < 1) — children showed higher values (emerging age pattern)
- θ (inverse temperature / choice sensitivity; softmax parameter) — linear age increase (less exploration in older groups)
- q [S] (prior expectation for recommended deck; social influence on initial expectations) — quadratic age pattern, highest in adolescents
- b [S] (constant bonus for recommended deck; social influence on ongoing choice) — significant > 0 for all age groups, no age differences  Note: Exact fitted median parameter values are shown in Fig. 3B but not reported numerically in the text. Supplement referenced but not accessible.

**Update rule (LLM generated):**

$$
\delta _t = r_t - w_t(i); w_{t+1}(i) = w_t(i) + \alpha \cdot \delta _t
$$

**Social term (LLM generated):**

```text
Bonus: r_t = r_t + (k(i)·b·l), k(i) = 1 if option i is recommended, 0 otherwise, 0 < b < 1, l = expected payoff from random choice (6.25) (Methods 'Bonus model'); Prior: w_0(recommended) = q·l (Methods 'Prior model'; q = social influence on prior expectations before sampling)
```

**Social parameter(s):** - q (prior): captures social influence on initial expectations before sampling; the recommended deck receives an initial value of q × l (where l = 6.25, the expected payoff from random choice). Adolescents showed the highest prior. - b (bonus): captures ongoing social influence; adds a constant outcome bonus to the recommended deck across all trials. No age differences.

**Social parameter, fitted value:** q = 6.25

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic RL (single LR) | Rescorla-Wagner | 2 | BIC |
| Basic RL (dual LR) | Rescorla-Wagner | 3 | BIC |
| Bonus RL (single LR) | Rescorla-Wagner | 3 | BIC |
| Bonus RL (dual LR) | Rescorla-Wagner | 4 | BIC |
| Bonus + Decay RL (single LR) | Rescorla-Wagner | 4 | BIC |
| Bonus + Decay RL (dual LR) | Rescorla-Wagner | 5 | BIC |
| Prior RL (single LR) | Rescorla-Wagner | 3 | BIC |
| Prior RL (dual LR) | Rescorla-Wagner | 4 | BIC |
| Prior + Bonus RL (single LR) | Rescorla-Wagner | 4 | BIC |
| Prior + Bonus RL (dual LR) | Rescorla-Wagner | 5 | BIC |

**Comparison metric:** BIC (summed across all participants; lower = better). Bayes factor between best and second-best model = 6494.

**Fitting method:** individual-level-fit (parameters individually estimated per participant, then BIC summed across participants)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (experimenter-controlled peer advice (good recommendation) in a four-armed bandit, compared across developmental groups (children/adolescents/adults))

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** mixed (18–22)

**Sample size:** N = 73 (25 adults aged 18–22, 24 adolescents aged 13–15, 24 children aged 8–10); effective N = 71 after exclusions (1 adult excluded for technical problems, 1 adolescent excluded for missing responses)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Winning prior+bonus dual-RL parameters were compared across age groups; the social-influence prior (q) showed a quadratic age pattern (highest in adolescents), while exploration (theta) increased and negative learning rate differed with age.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Social information was given once from an anonymous peer within each age group, and the recommendation was always good and controlled by the experimenter
- reliability of advice may have affected perception of advice quality
- no measure of participants' beliefs in others' advice was included
- did not examine whether adolescents' sensitivity to advice depends on the identity of the source (peer vs. adult vs. computer)
- did not examine effects of peer popularity status on advice following
- compared adolescents with prepubertal children and adults but did not account for pubertal hormone levels which may play a role in processing social information.

**Future directions (from the paper):**

- Future studies are needed to tease apart how much of children's learning deficit is driven by exploration and how much is driven by developmental differences in using negative feedback.
- Future studies that use different learning environments are needed to further explore the possible harms and benefits of adolescent versus adult learning strategies.
- Future studies should follow up on this potential variation by assessing more details about participants' beliefs in advice.
- It would be interesting to examine whether adolescents' early sensitivity to good advice is specific to the identity of the source and to examine developmental differences in how advice taking depends on the expertise and quality of the advice (peers versus adults or an anonymous other or even a computer).
- Future studies would benefit from exploring how effects of advice on adolescent learning depend on the status of peers.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence — exact median fitted values shown in Fig. 3B but not reported numerically in text; supplement not accessible
- wc_guidelines Rule 5 (parameter recovery): MEDIUM — recovery analyses referenced in supplementary material but supplement not accessible to verify
- wc_guidelines Rule 6 (model recovery): MEDIUM — model recovery referenced (Table S1) but supplement not accessible to verify
- wc_guidelines Rule 8 (validate winning model): MEDIUM — qualitative simulations performed but unclear if formal posterior predictive check was done

## Task figure

![Task figure](../task_figures/a0a3915bf66efa3e5.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0a3915bf66efa3e5_s1` · [Open this study on the review website](../index.html#paper/rodriguezburitica2019a)
