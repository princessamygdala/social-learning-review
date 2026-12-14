# Camerer & Ho (1999), Study 1 of 3

**Experience-weighted attraction learning in normal form games**

Camerer, C. F., & Ho, T.-H. (1999). Experience-weighted attraction learning in normal form games. *Econometrica*, *67*(4), 827-874.

1999 · peer-reviewed journal · [DOI: 10.1111/1468-0262.00054](https://doi.org/10.1111/1468-0262.00054)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](camerer1999b.md) · [Study 3](camerer1999c.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Reinforcement learning and belief learning are not rival accounts but restricted cases of a single rule, and the data reject both restrictions. People give real but discounted weight to what they would have earned from unchosen actions, so learning in strategic interaction draws on what the other player did and not only on one's own outcome.

**Research question (LLM generated):** Whether repeated play in constant-sum games is better described by a learning rule that combines reinforcement of chosen actions with belief-style updating from payoffs that were not received.

**Study focus (LLM generated):** Learning in repeated constant-sum games with a unique mixed-strategy equilibrium and a weakly dominated action

**Task description:** Fixed pairs of players repeatedly played one of four constant-sum normal-form games (two 4x4, two 6x6), each of which has a unique symmetric mixed-strategy equilibrium and one weakly dominated action, with the same partner for 40 periods. After each period each player was told their partner's choice and their own payoff.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own payoffs) and others (observed strategy choices, used to compute foregone payoffs). Source: self + other. |
| Target (learns about) | Strategy selection in repeated games. Target: world (optimal strategy given game structure and others' behavior). |
| f, model | experience-weighted attraction |
| θ, parameters | φ, δ, ρ, λ, N(0), initial attractions A^j(0) (Table I count: 8 for the 4x4 games G1/G3, 10 for the 6x6 games G2/G4) |
| θ, social parameter | delta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Multi-agent (groups of 2 to 9+ players), symmetric within roles.

**Agent constellation:** Dyadic-interactive [medium confidence] (Normal-form games with groups of 2 to 9+ players (constant-sum games are 2-player/dyadic, but median-action coordination and p-beauty contest games involve larger groups of simultaneous players); coded as Group as the closest overall fit given the paper's dominant framing as n-person simultaneous-move games, though the constant-sum condition alone would be closer to Dyadic-interactive. Note: the manifest citation 'Camerer & Ho (1999)' matches the actual paper content (Econometrica Vol. 67, No. 4, July 1999) even though the source PDF filename is labeled 'Econometrica - 2003' -- filename year is misleading but the in-text citation year (1999) and authorship match, so no re-mapping needed.)

**Topic (LLM generated):** Social exchange; Learning strategies, modalities and selection; Competition; Individual versus social learning trade-off

**Agent goal:**

- Prediction: Predicting which of the 4 or 6 strategies the opponent will choose next period, which is what belief-based (weighted fictitious play) learning supplies and what determines foregone payoffs.
- Evaluation: Updating an attraction (a numerical propensity) for each of one's own strategies from received payoffs and from delta-weighted foregone payoffs, discounted by phi and by the experience weight N(t).
- Action / policy: Choosing which row/column strategy to play each of the 40 periods, via a logit rule over attractions.

**Partner type:** human (Fixed pairs of human subjects played the same partner for 40 periods; after each period each player was told the partner's choice and their own payoff.)

**Setting:** lab

**Stimuli:** Payoff matrices (numerical), game outcomes (monetary payoffs in rupees or Singapore dollars).

**Keywords:** Learning, behavioral game theory, reinforcement learning, fictitious play

### Main results and effect sizes

- Four constant-sum games from Mookherjee and Sopher (1997), two 4x4 and two 6x6, each played by ten pairs for 40 periods with full feedback on the partner's choice and one's own payoff (M = 560 observations per game); models were calibrated by maximum likelihood on the first 70% of periods and validated by forecasting the remaining 30%, with jackknifed standard errors
- These games contain a weakly dominated action, which discriminates models because belief-based learning must predict dominated actions are chosen less often while EWA and choice reinforcement can allow frequent dominated choices through arbitrary initial attractions
- EWA fit best by AIC in calibration in three of the four games, and chi2 tests rejected the choice-reinforcement restriction strongly in every game (chi2 = 57.8, 63.3, 126.0 and 92.3) while rejecting the belief-learning restriction only weakly (chi2 = 54.3, 5.3, 14.2 and 21.3); out of sample reinforcement was worst, with belief learning better than EWA in the two four-strategy games and worse in the two six-strategy games
- Fitted parameters show the hybrid character: phi and rho were both close to one and close to each other (phi about 0.99 to 1.04, rho about 0.93 to 0.96), so attractions grow only slightly, N(0) was 10 to 20, and the imagination weight delta was between .4 and .7 and significantly different from both zero and one in every game except one, where it was zero
- EWA also placed much lower initial attraction on the dominated strategies than the corresponding belief-model expected payoffs (in game G1, 1.14 and .00 against 1.42 and .95), exploiting reinforcement's freedom in initial attractions to suppress weakly dominated play further than belief models can
- The authors' own conclusion is that constant-sum games do not discriminate learning models well: pseudo-R2 values are low (about .10 to .20) and differences between models are small, which is why they turn to coordination games

**Effect sizes:**

- M = 560 observations per game; chi2 = 57.8, 63.3, 126.0 and 92.3; chi2 = 54.3, 5.3, 14.2 and 21.3

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcomes (own payoffs received); (social): action/policy (others' strategy choices, used to compute foregone payoffs) [non-social] |
| Target type | world (game environment / strategy space) [non-social] |
| Target content | action/policy (which strategy to choose) [non-social] |

## Algorithmic level

**Winning model:** Experience-Weighted Attraction (EWA) with parameters phi (decay of experience/attraction), delta (weight on forgone payoffs), rho (decay of experience weight), lambda (response sensitivity), N(0) (initial experience weight) and estimated initial attractions; nests choice reinforcement (delta=0) and weighted fictitious play/belief learning (delta=1, rho=phi). EWA best on log-likelihood, AIC and BIC in both one-segment and two-segment specifications against random, choice-reinforcement and belief-based models.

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

**Sample size:** 20 subjects per game (10 pairs), four games, 80 subjects in total; Indian subject pool; winning payoff 5 rupees in games G1-G2 and 10 rupees in G3-G4 (a typical student's monthly room and board was 600 rupees). Data from Mookherjee and Sopher; parameters estimated on periods 1-28 and validated on periods 29-40.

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

Study ID `ab9129a02398500c2_s1` · [Open this study on the review website](../index.html#paper/camerer1999a)
