# Camerer et al. (1999), Study 2 of 3

**Experience-weighted attraction learning in normal form games**

Camerer, C. F., & Ho, T.-H. (1999). Experience-weighted attraction learning in normal form games. *Econometrica*, *67*(4), 827-874.

1999 · peer-reviewed journal · [DOI: 10.1111/1468-0262.00054](https://doi.org/10.1111/1468-0262.00054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](camerer1999a.md) · Study 2 · [Study 3](camerer1999c.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In group coordination the hybrid rule fits clearly better than either pure reinforcement or pure belief learning, both in fitting and in prediction. Much of its advantage comes from freely estimated starting attractions rather than from the update rule itself, so part of what explains coordination is where players begin rather than how they revise.

**Research question (LLM generated):** Whether the same hybrid learning rule accounts for how groups converge on one of several rankable equilibria in a coordination game based on the group median.

**Study focus (LLM generated):** Learning in median-action order-statistic coordination games with multiple Pareto-ranked equilibria

**Task description:** Groups of nine players each chose an integer from 1 to 7 in each of ten periods; payoffs increased in the group median and decreased in the squared deviation of a player's own choice from that median, so that conformity pressure and a shared preference for a high median were in tension. At the end of each round only the median was announced, not the full distribution of choices.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own payoffs) and others (observed strategy choices, used to compute foregone payoffs). Source: self + other. |
| Target (learns about) | Strategy selection in repeated games. Target: world (optimal strategy given game structure and others' behavior). |
| f, model | experience-weighted attraction |
| θ, parameters | φ, δ, ρ, λ, N(0), initial attractions A^j(0) for the 7 strategies (Table I count: 11) |
| θ, social parameter | delta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (groups of 2 to 9+ players), symmetric within roles.

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Norms, conformity and collective influence; Learning strategies, modalities and selection; Cooperation, collaboration and coordination; Conformity and majority influence; Collective decision-making; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting what the group median action will be in the next period; the authors assume players form beliefs over the median while ignoring their own influence on it, treating the group as a composite single player.
- Evaluation: Updating attractions for each of the seven integer actions from the payoff received and from delta-weighted foregone payoffs implied by the announced median.
- Action / policy: Choosing an integer from 1 to 7 each period so as to sit at the emerging group median.

**Partner type:** human (Nine-person groups of human subjects played together for ten periods; only the group median was announced after each round, not the full distribution of choices.)

**Setting:** lab

**Stimuli:** Payoff matrices (numerical), game outcomes (monetary payoffs in rupees or Singapore dollars).

**Keywords:** Learning, behavioral game theory, reinforcement learning, fictitious play

### Main results and effect sizes

- The median-action order-statistic coordination game from Van Huyck, Battalio and Beil (1990), sessions 1 to 6, in which nine-person groups chose integers from 1 to 7 for ten periods and payoffs rose with the group median and fell with the squared deviation from it (54 subjects, M = 378)
- The data pose three challenges: initial choices spike at 4 and 5 and roughly double in frequency as play converges, disequilibrium choices of 3 and 7 are extinguished after the first period, and there is a dip at 6, with fewer players choosing 6 than the neighboring 5 or 7; strikingly, the tenth-round median in every session equalled the first-round median
- EWA fit far better than both special cases (chi2 = 64.8 against choice reinforcement and chi2 = 258.9 against belief learning), with pseudo-R2 of 0.527 versus 0.484 and 0.339, and it also forecast the holdout periods much better (validation log likelihood -41.05 against -80.27 and -113.90)
- The mechanism is explicit in the parameters: a high imagination weight (delta = .85) gives the near-best-response character of belief learning, which explains why players near equilibrium move to it quickly, while phi = .80 well above rho = 0 lets attractions grow rapidly and a low N(0) = .65 allows fast learning from payoffs, which explains the sharpness of convergence
- The two special cases fail for different reasons: reinforcement cannot explain why positively reinforced choices of 3 and 7 are abandoned within one period, and belief learning cannot produce initial beliefs that favor 4-5 and 7 without also favoring 6
- Adding a second segment improved all three models but did not change the ordering; in EWA the larger segment (66%) had delta = .95, close to the belief restriction, and the smaller had delta = .50, and these segments do not correspond to a mixture of reinforcement learners and belief learners, so EWA is not simply capturing such a mixture
- Coordination games are where the authors argue the theories separate, since players converge quickly and out-of-sample forecasting therefore has power

**Effect sizes:**

- 54 subjects, M = 378; chi2 = 64.8 against choice reinforcement and chi2 = 258.9 against belief learning; delta = .85

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcomes (own payoffs received); (social): action/policy (others' strategy choices, used to compute foregone payoffs) [non-social] |
| Target type | world (game environment / strategy space) [non-social] |
| Target content | action/policy (which strategy to choose) [non-social] |

## Algorithmic level

**Winning model:** EWA (same parameterization as _s1), which fitted markedly better than choice reinforcement (chi-square = 64.8) and than belief learning (chi-square = 258.9). EWA's advantage came mainly from its freely estimated initial attractions, which reproduced the observed spikes of initial choices at 4-5 and smaller spikes at 3 and 7.

**Family:** experience-weighted attraction

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning / attraction-based strategy updating

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- delta: foregone payoff weight (0 = reinforcement, 1 = belief); estimated ~0.50 average across games
- phi: attraction decay rate; estimated ~0.80-1.33 across games
- kappa: experience weight decay; estimated 0-0.94 across games
- N(0): initial experience weight; estimated 0.65-16.82 across games
- A^j(0): initial attractions (multiple, one per strategy); estimated from data
- lambda: payoff sensitivity (logit temperature); estimated 0.18-6.83 across games

**Update rule (LLM generated):**

$$
N(t) = \rho  \cdot  N(t - 1) + 1, t \geq  1
$$

**Social term (LLM generated):**

```text
π_i(s_i^j, s_{−i}(t)): the payoff strategy s_i^j would have earned given the other players' actual strategies s_{−i}(t); 'The model weights hypothetical payoffs that unchosen strategies would have earned by a parameter δ, and weights payoffs actually received, from chosen strategy s_i(t), by an additional 1 − δ' (Eq. 2.2, p. 830-831); δ = 1 with ρ = φ recovers weighted fictitious play (belief learning about others' play), δ = 0 recovers choice reinforcement
```

**Social parameter(s):** delta -- the "imagination factor" controlling how much players weight foregone payoffs (what unchosen strategies would have earned given others' observed actions). This parameter implicitly captures sensitivity to social information (others' strategy choices).

**Social parameter, fitted value:** delta

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| EWA (1-segment) | Experience-Weighted Attraction | 8-15 (varies by game) | LL, AIC, BIC, pseudo-R-squared, out-of-sample LL, MSD |
| Choice Reinforcement (1-segment) | Reinforcement learning | 5-12 (varies by game) | LL, AIC, BIC, pseudo-R-squared, out-of-sample LL, MSD |
| Belief-based / Weighted Fictitious Play (1-segment) | Belief learning | 6-13 (varies by game) | LL, AIC, BIC, pseudo-R-squared, out-of-sample LL, MSD |
| EWA (2-segment) | Experience-Weighted Attraction | 17-31 | same |
| Choice Reinforcement (2-segment) | Reinforcement learning | 11-25 | same |
| Belief-based (2-segment) | Belief learning | 13-27 | same |
| Random choice | Null model | 0 | same |

**Comparison metric:** Log-likelihood, AIC, BIC, pseudo-R-squared, out-of-sample log-likelihood, out-of-sample MSD, chi-squared tests (nested model comparisons)

**Fitting method:** individual-level-fit (MLE at group level with latent-class segments; jackknife standard errors)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** undergraduates

**Sample size:** N=54 subjects (six nine-person groups, sessions 1-6 of Van Huyck, Battalio & Beil 1990, game A), 10 periods each.

**Publication type:** peer-reviewed journal

**Preregistered:** No (study predates preregistration norms; published 1999)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: EWA does not incorporate sophistication (players anticipating that others are learning)
- EWA requires imperfect payoff information to be handled by setting delta=0 rather than modeling it explicitly
- stage-game strategies may not be the most natural strategy space (players may learn about history-dependent strategies or extrapolate trends)
- parameter values vary across games and a theory of how parameters depend on game structure is needed
- beauty contest results show likely misspecification because adaptive models with stage-game strategies cannot capture trend extrapolation or sophisticated beliefs.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

---

Study ID `ab9129a02398500c2_s2` · [Open this study on the review website](../index.html#paper/camerer1999b)
