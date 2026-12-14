# Gesiarz (2020)

**Computational and behavioural principles underlying reactions to social rewards**

Gesiarz, F. (2020). *Computational and behavioural principles underlying reactions to social rewards* [Doctoral thesis, University College London]. University College London.

2020 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Choices about which social feedback to view were best explained by comparison against a stable self-evaluation reference point rather than by trial-by-trial learning, although a sizeable group of participants did appear to update their beliefs. Confirmation seeking was linked to how aversive surprise was cognitively rather than to how it felt, suggesting that self-relevant information seeking serves belief maintenance rather than mood.

**Research question (LLM generated):** What governs whether people choose to see confirming or disconfirming feedback about their own personality traits.

**Study focus (LLM generated):** Self-verifying information-seeking; computational mechanisms underlying preferences for confirmatory vs. disconfirmatory social feedback about personality traits.

**Task description:** Participants in groups of three got to know each other, rated themselves and others on 50 personality adjectives, then over 50 trials chose to reveal either the higher or lower rating others gave them on each trait, followed by happiness ratings. Ratings were actually computer-generated (M=6, SD=2).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| f, model | utility or value function only (no learning rule) |
| θ, parameters | β1 (inverse temperature), β0 (intercept) |
| Y, fit to | Choice behavior (information-seeking choices) |

## Computational level

**Players:** Single agent (participant), multi-target (2 other group members as raters)

**Agent constellation:** Group [medium confidence] (Participants were in groups of three and, over trials, revealed and received ratings framed as coming from the other two group members simultaneously; ratings were actually computer-generated rather than truly live, but the task frames feedback as coming from a small peer group rather than a single partner or a network/hierarchy structure.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Learning strategies, modalities and selection; Social approval and self-esteem; Social information seeking; Active versus passive learning; Self-efficacy and ability beliefs

**Agent goal:**

- Prediction: Predicting what rating one will receive on a given trait, since surprise is defined as the absolute difference between the revealed rating and the participant's own prior self-rating.
- Evaluation: Updating self-ratings and confidence in self-ratings, and reporting momentary happiness, after each revealed peer rating.
- Action / policy: Choosing on each of 50 trials whether to reveal the higher or the lower peer rating, compared across reference-point heuristics and model-based/model-free surprise-minimizing learners.
- Simulation / planning: The model-based candidate strategy simulates the expected surprise of revealing the positive versus the negative rating, given learned beliefs about average feedback and one's self-evaluation on that trait.

**Partner type:** mixed (Participants met and conversed with two real co-participants who ostensibly provided the ratings, but unbeknownst to them every revealed rating was drawn by a computer from a normal distribution (M = 6, SD = 2, bounded 3-10). 29 of 94 who did not believe the manipulation were excluded.)

**Setting:** lab

**Stimuli:** Personality trait adjectives (50 positively valenced), numerical ratings (0-10 scale), happiness scale

### Main results and effect sizes

- Main Results:
- Surprise negatively predicts momentary happiness (beta = -0.02, p < 0.001) and confidence in self-evaluations (beta = -0.24, p < 0.001)
- Positive prediction error predicts higher happiness (beta = 0.02, p < 0.01)
- Positive information value predicts higher happiness (beta = 0.05, p < 0.001)
- Reference-point heuristic (based on average self-evaluation) outperforms all alternatives (summed BIC comparison across models)
- BIC values for GLME heuristic comparison: self-rating heuristic = 3725.2; other-reference heuristic = 3721.6; self-reference heuristic = 3716.7
- 44.6% of participants best characterized by learning mechanisms; 29.2% by other-reference heuristic; 26.2% by self-reference heuristic
- Cognitive response to surprise correlates with confirmatory choices (partial R = -0.32, p = 0.01)
- Hedonic response to surprise not related to confirmatory choices (partial R = 0.04, p = 0.77)
- Positivity bias in belief updating: positive PE learning rate > negative PE learning rate (t(63) = 5.14, p < 0.001)
- Positive belief update increases confidence; negative decreases it (t(63) = 5.50, p < 0.001)
- Reliance on reference-point heuristic inversely related to mean RT (R = -0.25, p = 0.04)
- Participants using learning strategies had greater absolute deviation of self-esteem from mean expected rating (t(63) = 2.19, p = 0.03)

**Effect sizes:**

- Main Results:
- Surprise negatively predicts momentary happiness (beta = -0.02, p < 0.001) and confidence in self-evaluations (beta = -0.24, p < 0.001)
- Positive prediction error predicts higher happiness (beta = 0.02, p < 0.01)
- Positive information value predicts higher happiness (beta = 0.05, p < 0.001)
- Reference-point heuristic (based on average self-evaluation) outperforms all alternatives (summed BIC comparison across models)
- BIC values for GLME heuristic comparison: self-rating heuristic = 3725.2; other-reference heuristic = 3721.6; self-reference heuristic = 3716.7
- 44.6% of participants best characterized by learning mechanisms; 29.2% by other-reference heuristic; 26.2% by self-reference heuristic
- Cognitive response to surprise correlates with confirmatory choices (partial R = -0.32, p = 0.01)
- Hedonic response to surprise not related to confirmatory choices (partial R = 0.04, p = 0.77)
- Positivity bias in belief updating: positive PE learning rate > negative PE learning rate (t(63) = 5.14, p < 0.001)
- Positive belief update increases confidence; negative decreases it (t(63) = 5.50, p < 0.001)
- Reliance on reference-point heuristic inversely related to mean RT (R = -0.25, p = 0.04)
- Participants using learning strategies had greater absolute deviation of self-esteem from mean expected rating (t(63) = 2.19, p = 0.03)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two group members who provided ratings) [social] |
| Source content | outcome (personality trait ratings / social feedback) [social] |
| Target type | self (own personality traits / self-evaluation) [non-social] |
| Target content | state (beliefs about oneself; self-evaluation confidence) [non-social] |

## Algorithmic level

**Winning model:** Reference-point heuristic based on average self-evaluation (softmax): P(positive) = 1 / (1 + exp(-(beta_1 * (self_rating_t - general_self_esteem) + beta_0)))  Note: The winning model is a heuristic, not a learning algorithm. However, 44.6% of participants were best fit by learning models (RW-based model-free or model-based).

**Family:** utility or value function only (no learning rule)

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Surprise minimization; prediction error learning (for learning subgroup)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, for RW-based models) [not marked S -- applies to learning from social feedback but is a general learning parameter]
- beta_1 (inverse temperature / sensitivity to choice value)
- beta_0 (intercept / bias toward positive information)
- For hybrid: beta_2 (weight on MF component)

**Update rule (LLM generated):**

```text
choice value_t = (self rating_t − general self esteem); probability of revealing positive information = 1 / (1 + e^−(β1 choice value_t + β0)) (Chapter 5, Methods, 'Choice mechanisms analysis', thesis pp. 173; no trial-by-trial update in the winning heuristic)
```

**Social parameter(s):** MEDIUM -- no explicitly social parameter; social content enters through the task structure (feedback from others) rather than model parameters

**Comparison metric:** BIC (summed over all participants)

**Fitting method:** Individual-level fit (fmincon in MATLAB, 100 random starts per participant)

**Fitted data:** Choice behavior (information-seeking choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Study methodology, limitations and future directions

**Study design:** mixed (reward-distribution unfairness (Gini), offer rank, payment deviation, reward-value uncertainty, and social feedback valence across experiments)

**Field of study:** Neuroscience

**Method:** Behavioral (lab-based)

**Population:** healthy adults (M=23.5)

**Sample size:** N = 94 recruited; N = 65 after exclusions (29 excluded for not believing manipulation in debriefing); 48 female; mean age 23.5; from 22 countries (48% western)

**Publication type:** thesis

**Preregistered:** Not reported

**Role of modeling:** characterization (Parameters were fit to individual behavior to characterize sensitivity to statistical dispersion vs rank ordering of rewards; they described individual responses rather than being driven by condition, and did not differ significantly between compared participant subgroups.)

**Code / repository:** not reported

**Limitations (from the paper):**

None recorded.

**Future directions (from the paper):**

- Future studies will need to determine if the negative effect of unfairness and relative position are also present in situations where the role of merit and luck is more ambiguous.
- No other studies have compared fairness and judgments directly, and with respect to other principles - a gap that will need to be addressed in future research.
- According to the Subjective Equality Index the inequality should not change with horizontal translation of the distribution - a prediction that could be tested in future iterations of the current research.
- Future studies will need to address these questions about between-country inequality effects on well-being by using richer datasets.
- Future studies will need to address this question either by developing computational models that allow for dynamic transitions between heuristics and learning, or by a study design that allows for different average feedback value at different times during the experiment.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `ae6935dd1f3314d0b_s1` · [Open this study on the review website](../index.html#paper/gesiarz2020a)
