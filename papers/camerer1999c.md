# Camerer et al. (1999), Study 3 of 3

**Experience-weighted attraction learning in normal form games**

Camerer, C. F., & Ho, T.-H. (1999). Experience-weighted attraction learning in normal form games. *Econometrica*, *67*(4), 827-874.

1999 · peer-reviewed journal · [DOI: 10.1111/1468-0262.00054](https://doi.org/10.1111/1468-0262.00054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](camerer1999a.md) · [Study 2](camerer1999b.md) · Study 3

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Here the hybrid's advantage over simpler rules is slight and does not hold up out of sample, and all models account for only a small share of choices. Where behavior is driven mainly by reasoning about how far others will iterate rather than by feedback, adaptive learning rules explain relatively little, which marks a boundary on their scope in strategic settings.

**Research question (LLM generated):** Whether the hybrid learning rule also captures the gradual downward drift of guesses in a dominance-solvable beauty-contest game.

**Study focus (LLM generated):** Learning and iterated strategic reasoning in dominance-solvable p-beauty contest games

**Task description:** Seven-person groups simultaneously chose a number in the interval [0,100]; the target was p times the group mean and the player closest to the target won a fixed prize, with p set to .7 or .9. Groups played ten periods together, after which the target number was publicly announced while each player's own payoff (whether they had won) was revealed privately.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own payoffs) and others (observed strategy choices, used to compute foregone payoffs). Source: self + other. |
| Target (learns about) | Strategy selection in repeated games. Target: world (optimal strategy given game structure and others' behavior). |
| f, model | experience-weighted attraction |
| θ, parameters | φ, δ, ρ, λ, N(0), initial attractions constrained equal within ten-number intervals (Table I count: 15) |
| θ, social parameter | delta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (groups of 2 to 9+ players), symmetric within roles.

**Agent constellation:** Group

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Learning strategies, modalities and selection; Strategic and recursive reasoning; Competition; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting the target number, that is p times the group mean of everyone's chosen numbers, which was announced publicly after each period.
- Inference: Inferring how many steps of iterated dominance the other six players are applying, since the best choice depends on others' depth of reasoning rather than on the Nash equilibrium of 0.
- Evaluation: Updating attractions over the interval of possible numbers from the delta-weighted payoff each number would have earned given the announced target.
- Action / policy: Choosing a number in [0,100] each of ten periods.

**Partner type:** human (Seven-person groups of human undergraduates played together for ten periods (data from Ho, Camerer and Weigelt 1998).)

**Setting:** lab

**Stimuli:** Payoff matrices (numerical), game outcomes (monetary payoffs in rupees or Singapore dollars).

**Keywords:** Learning, behavioral game theory, reinforcement learning, fictitious play

### Main results and effect sizes

- P-beauty contest data from Ho, Camerer and Weigelt (1998): 196 undergraduates in Singapore played in seven-person groups, choosing integers in [0, 100] with the target set at p times the group average, for ten periods twice, at p = .7 and p = .9 and pooling high- and low-experience conditions (M = 1372)
- These games are dominance-solvable and are used to estimate how many steps of iterated dominance players use; initial choices are widely dispersed and centered between the interval midpoint and the equilibrium of 0, and numbers converge gradually toward equilibrium with repetition
- Fit was poor for every model here, with pseudo-R2 only around 7%: in calibration EWA was slightly better than reinforcement, which beat belief learning (log likelihoods -5878.2, -5911.0 and -6083.0; chi2 = 65.6 and 409.7 against the two restrictions), while out of sample belief learning and EWA were about equally good and reinforcement clearly worst, with belief learning slightly better on mean squared deviation and much worse on log likelihood
- EWA fit in an unsatisfying way, assuming a general tendency to pick lower numbers that grows over time: initial attractions were largest for the lowest number intervals even though first-period choices cluster at 40-49, and these were inflated over time (phi = 1.33) rather than learned from experience, with a small imagination weight (delta = .23) and heavily weighted lagged attractions (N(0) = 16.8)
- Two-segment EWA split into a larger segment (66%) resembling the one-segment EWA estimate and a smaller segment (34%) closely resembling the one-segment belief model (initial attractions highest in [50, 59], phi = .50, rho = .43, delta = 1.0, N(0) = 1.76)
- The authors conclude none of these models captures learning in beauty contests well, because the adaptive framework pretends the first period is like later ones, and they propose two extensions: extrapolative rules that detect trends, and sophistication, in which players anticipate that others are also learning rather than best-responding to observed history

**Effect sizes:**

- M = 1372; log likelihoods -5878.2, -5911.0 and -6083.0; chi2 = 65.6 and 409.7 against the two restrictions; phi = 1.33; delta = .23; initial attractions highest in [50, 59], phi = .50, rho = .43, delta = 1.0, N(0) = 1.76

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcomes (own payoffs received); (social): action/policy (others' strategy choices, used to compute foregone payoffs) [non-social] |
| Target type | world (game environment / strategy space) [non-social] |
| Target content | action/policy (which strategy to choose) [non-social] |

## Algorithmic level

**Winning model:** EWA, but with the weakest advantage of the three data sets: pseudo-R-squared values are only around 7%; in the calibration sample EWA is slightly better than choice reinforcement, which beats the belief model, while out of sample the belief model and EWA are roughly equally good (the belief model slightly better on MSD, much worse on log likelihood) and reinforcement is clearly worst. Initial attractions were constrained to be equal within ten-number intervals to limit the number of free parameters over the 101-strategy space.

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

**Sample size:** Subsample of Ho, Camerer & Weigelt (1998): 196 undergraduate computer science and engineering students in Singapore played each 10-period game twice with different values of p; the analyzed subsample pools the p = .7 and p = .9 seven-person groups across 'high experience' and 'low experience' conditions (the p = 1 sequence is excluded). Prize 0.5 Singapore dollars per player per period (about \$2.33 per seven-person group). The exact number of subjects in the analyzed subsample is not stated - flag in cannot_find.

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

Study ID `ab9129a02398500c2_s3` · [Open this study on the review website](../index.html#paper/camerer1999c)
