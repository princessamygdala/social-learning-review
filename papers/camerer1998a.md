# Camerer et al. (1998)

**Experience-weighted attraction learning in coordination games: Probability rules, heterogeneity, and time-variation**

Camerer, C., & Ho, T.-H. (1998). Experience-weighted attraction learning in coordination games: Probability rules, heterogeneity, and time-variation. Journal of Mathematical Psychology, 42(2-3), 305-326. https://doi.org/10.1006/jmps.1998.1217

1998 · peer-reviewed journal · [DOI: 10.1006/jmps.1998.1217](https://doi.org/10.1006/jmps.1998.1217)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether allowing for player heterogeneity (two latent segments), time-varying learning parameters, and a logit rather than a power probability response function improves the fit of the experience-weighted attraction (EWA) learning model to choices in repeated weak-link coordination games.

**Study focus (LLM generated):** Learning to coordinate in repeated weak-link (minimum-effort) order-statistic games: how players adapt their own numeric choice from round to round given the group's minimum, and whether the population contains distinct latent segments that weight forgone payoffs (i.e. what the other players' choices would have earned them) differently

**Task description:** Anonymous three-person groups repeatedly played a weak-link (minimum-effort) coordination game in which each player simultaneously chose an integer from 1 to 7 and earned 0.60 + 0.10*min(x_1, ..., x_n) - 0.10*(x_i - min(x_1, ..., x_n)) dollars, so that payoff rose with the group's lowest choice but was penalised for exceeding it. After each round players were told either the group minimum (Chicago sessions) or both other players' actual choices (UCLA and Caltech sessions), and played again with the same group.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group; the other two players' chosen numbers (or the group minimum they generate), together with own dollar payoff and the forgone payoffs each unchosen number would have earned against those choices |
| Target (learns about) | joint self and group; the attraction of one's own seven possible choices, and thereby what the group's minimum will be next round |
| f, model | experience-weighted attraction |
| θ, parameters | two segments x (delta_0, phi_0, rho_0, lambda_0, growth rates g_delta, g_phi, g_rho, g_lambda, N(0), six free initial attractions A_j(0) with A_5 fixed) plus one segment-mixture proportion |
| Y, fit to | choice behavior (each player's integer choice, 1-7, in each period; N = 645 choice observations) |

## Computational level

**Players:** Multi-agent (three-person groups), symmetric; all group members are real human co-players choosing simultaneously. For modelling purposes the two other players are treated as a single composite opponent whose strategy is the minimum of their choices.

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Learning strategies, modalities and selection; Cooperation, collaboration and coordination; Strategy arbitration and selection [medium confidence]

**Agent goal:**

- Prediction: In the belief-based limit of EWA, forming (depreciated) beliefs about what the other players' minimum choice will be next round from the history of their observed choices.
- Evaluation: Updating the attraction of each of the seven strategies from actual and forgone payoffs, depreciated by phi and normalized by experience weight N(t).
- Action / policy: Choosing an integer from 1 to 7 each round via a logit or power response function over strategy attractions.
- Simulation / planning: Computing the forgone payoffs that each unchosen number 1-7 would have earned against the others' observed choices (the 'imagination' weight delta on simulated payoffs).

**Partner type:** human (Real undergraduate co-players (UCLA, Chicago, Caltech) in fixed anonymous three-person groups; for modeling the two others are treated as a composite whose strategy is their minimum. Chicago subjects saw only the group minimum, Caltech and UCLA subjects saw both others' choices.)

**Setting:** lab

**Stimuli:** Abstract integers 1-7 presented as a payoff matrix (Fig. 1), monetary payoffs in dollars, and round-by-round feedback consisting of the group minimum (Chicago) or of both other players' individual choices (UCLA, Caltech)

### Main results and effect sizes

- Best-fitting specification was the two-segment logit EWA model with time-varying parameters (model [8]): -LL = 775.2 with 31 free parameters, versus -LL = 814.0 for the one-segment logit model without time variation (11 parameters) and -LL = 821.2 for the one-segment power model without time variation (10 parameters)
- Heterogeneity improved fit: two-segment versus one-segment nested chi-square = 38.6 (df 12) for logit without time variation, 62.8 (df 16) for logit with time variation and 60.0 (df 14) for power with time variation; the power form without time variation did not improve significantly (chi-square = 4.0, df 11)
- Forgone-payoff weight delta (logit with time variation): one-segment estimate 0.679; two-segment estimates 0.812 (g_delta = -0.067) and 0.650 (g_delta = -0.003), with 52.2% of players in segment 1. Under the power form with time variation the two segments separated cleanly into a pure reinforcement segment (delta = 0.000) and a belief-like segment (delta = 0.884), with 64.7% in segment 1
- EWA was not equivalent to a population mixture of reinforcement and belief learners: -LL = 775.2 for two-segment EWA versus 796.7 for a reinforcement-plus-belief mixture, chi-square = 43.0 (df 8). Two segments of reinforcement learners fitted worse still (-LL = 821.0) and two segments of belief learners much worse (-LL = 894.8)
- Logit beat power probability response: the Akaike criterion favoured logit in all four weak-link comparisons (differences 6.2, 7.5, 22.5, 6.9); the Bayesian criterion was mixed (0.7, -3.4, 11.6, 12.8)
- Mean squared deviation between 1000 simulated choice paths and observed choice proportions (logit form): 0.0042 one-segment without time variation, 0.0043 one-segment with, 0.0085 two-segment without, 0.0026 two-segment with. The reinforcement-plus-belief mixture had MSD = 0.0205 against EWA's 0.0026
- Time-variation improved likelihood (chi-square = 14.8, df 4, one-segment logit; chi-square = 39.0, df 8, two-segment logit) but the effect was much smaller than that of heterogeneity, and in the one-segment case adding time variation slightly raised MSD (0.0043 versus 0.0042)
- Time-varying parameter estimates (one-segment logit): phi_0 = 2.000 (g_phi = -0.772), rho_0 = 1.000 (g_rho = -0.593), lambda_0 = 7.798 (g_lambda = 0.016), i.e. payoff sensitivity rose over periods while the experience-decay rate fell
- A reinforcement-generalization (spillover) alternative with the same number of free parameters fitted worse than delta-weighted forgone payoffs: -LL 775.2 versus 785.8 (two segments) and 806.6 versus 819.2 (one segment); estimated spillover epsilon = 0.99 and 0.97 (two segments) and 0.88 (one segment), far above the 0.05 used by Roth and Erev (1995)

**Effect sizes:**

- No standardized effect sizes (no Cohen's d, r, eta-squared, R-squared, Bayes factor or odds ratio) are reported anywhere in the paper. Model evidence is given as negative log likelihoods (best model -LL = 775.2 on 31 parameters, N = 645), nested likelihood-ratio chi-square statistics with degrees of freedom (heterogeneity chi-square = 62.8, df 16; time-variation chi-square = 39.0, df 8; EWA versus reinforcement-plus-belief mixture chi-square = 43.0, df 8), Akaike and Bayesian information-criterion differences between logit and power forms (6.2, 7.5, 22.5, 6.9 and 0.7, -3.4, 11.6, 12.8 respectively), and mean squared deviations between simulated and observed choice proportions (best 0.0026; mixture model 0.0205).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other / group (the two other players in the three-person group; at Chicago only the group minimum was fed back, at UCLA and Caltech both other players' individual choices were shown) [social] |
| Source content | **joint** -- social action/policy (the other players' chosen numbers, or the minimum statistic they generate) inseparably combined with a non-social outcome (the participant's own dollar payoff, and, weighted by delta, the forgone payoffs each unchosen strategy would have earned against those same choices) |
| Target type | **joint** -- self (non-social): the attraction/value of each of one's own seven strategies; and other/group (social): implicitly what the other players will do next, because for delta approaching 1 the EWA updating rule is algebraically identical to weighted fictitious play over the group's minimum |
| Target content | **joint** -- action/policy (which number to choose next, and what the group's minimum will be) |

## Algorithmic level

**Winning model:** Two-segment EWA with logit choice and exponentially time-varying parameters (model [8]; 31 free parameters; -LL = 775.2). Attraction updating A_i^j(t) = [phi*N(t-1)*A_i^j(t-1) + (delta + (1-delta)*I(s_i^j, s_i(t)))*pi_i(s_i^j, s_-i(t))] / N(t), with N(t) = rho*N(t-1) + 1, and choice probability P_i^j(t+1) = exp(lambda*A_i^j(t)) / sum_k exp(lambda*A_i^k(t)). Each parameter X in {delta, phi, rho, lambda} follows X_t = X_0 * exp(g_X * t), and every parameter is estimated separately in each of two latent segments plus one mixture proportion.

**Family:** experience-weighted attraction

**Family, as the paper names it (from the paper):** Experience-weighted attraction (EWA) learning: a normalized attraction-updating rule that nests cumulative choice reinforcement (delta = 0, rho = 0, N(0) = 1) and weighted fictitious play / belief learning (delta = 1, rho = phi) as special cases, combined with a logit (exponential) choice rule and estimated as a two-component finite-mixture (latent-class) model with exponentially time-varying parameters. The power choice rule P = A^lambda / sum A^lambda was fitted as an alternative and rejected.

**Class:** Payoff-driven value updating over own strategies, with the weight delta on forgone payoffs making the same update act as belief updating about what the other players will do; feeding stochastic (quantal-response) action selection, with population heterogeneity captured by latent-class mixture estimation

**MB / MF / Bayesian:** MB/MF hybrid. EWA nests model-free choice reinforcement (delta = 0, learning only from the payoff actually received) and belief-based weighted fictitious play (delta = 1, which requires representing what the other players did and computing forgone payoffs, i.e. a model of the opponents), with delta continuously indexing the blend. The fitted delta values here (0.650 and 0.812 in the winning model) place both segments in the hybrid interior, closer to the belief-based pole.

**Learning algorithm class (LLM generated):** hybrid RL (reinforcement + belief learning (EWA))

**Parameters** ([S] marks a social parameter):

- delta [S] -- weight on forgone (hypothetical) payoffs, computable only from the other players' observed choices; the parameter that makes the update social. Winning model (two-segment logit with time variation): segment 1 delta_0 = 0.812 with growth rate g_delta1 = -0.067, segment 2 delta_0 = 0.650 with g_delta2 = -0.003; one-segment comparison estimate 0.679 (g = 0.011). Under the power form with time variation the two segments were delta = 0.884 and delta = 0.000. phi -- decay factor on previous attractions; one-segment logit time-varying estimate phi_0 = 2.000 (g_phi = -0.772), two-segment logit time-varying estimates phi_0 = 1.622 and 2.000 (g_phi = -0.479 and -1.480); note these are values at t = 0 in X_t = X_0*exp(g_X*t), so they fall into the conventional 0-1 range within the first period or two. rho [S] -- decay factor on the experience weight N(t), interpretable as an index of perceived non-stationarity of the other players' behaviour; one-segment logit time-varying rho_0 = 1.000 (g_rho = -0.593), two-segment 1.000 and 0.407 (g_rho = -0.298 and 0.118). lambda -- payoff (attraction) sensitivity of the logit choice rule; one-segment logit time-varying lambda_0 = 7.798 (g_lambda = 0.016), two-segment 3.343 and 19.980 (g_lambda = 0.543 and -0.115). N(0) -- initial experience weight, the unit-for-unit weight on pregame experience or introspection relative to actual payoff experience; estimated but its fitted value is not reported. A_i^j(0) -- seven initial attractions per segment with A^5 fixed at 1 for identifiability, so six free; estimated but fitted values are not reported. Segment proportion -- 52.2% of players in segment 1 for the winning model. Fitted values for phi, rho, lambda are reported only for the time-variation comparisons in Table 5, not for the winning model in isolation; no standard errors are reported for any parameter.

**Update rule (LLM generated):**

$$
N(t) = \rho \cdot N(t-1) + 1, t \geq  1
$$

**Social term (LLM generated):**

```text
[δ + (1−δ)·I(s_i^j, s_i(t))]·π_i(s_i^j, s_{−i}(t)) in Eq. 2.2: the weight δ on the hypothetical payoff π_i(s_i^j, s_{−i}(t)) that unchosen strategy j would have earned given the other players' actual choices s_{−i}(t) (Section 2.1, p. 310)
```

**Social parameter(s):** delta -- the weight placed on payoffs that unchosen strategies would have earned given what the other players actually did. It can only be computed by observing (or being told about) the other group members' choices, so it is the parameter that carries the social content of the learning: delta = 0 is asocial choice reinforcement on one's own received payoff, delta = 1 is full belief learning about the other players, and intermediate values are a hybrid. The paper's central heterogeneity result is that the population splits into segments with reliably different delta (0.812 versus 0.650 in the winning weak-link model; 0.884 versus 0.000 under the power form). rho is a secondary social parameter: the authors interpret rho and phi as indices of how far players perceive the other players to be adapting, so that old observations of others become less informative.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| [1] 1 segment, power probability, no time variation | EWA + power choice rule | 10 | -LL = 821.2 |
| [2] 1 segment, power probability, time varying | EWA + power choice rule | 13 | -LL = 816.1 |
| [3] 1 segment, logit probability, no time variation | EWA + logit choice rule | 11 | -LL = 814.0 |
| [4] 1 segment, logit probability, time varying | EWA + logit choice rule | 15 | -LL = 806.6 |
| [5] 2 segments, power probability, no time variation | EWA mixture + power choice rule | 21 | -LL = 819.2 |
| [6] 2 segments, power probability, time varying | EWA mixture + power choice rule | 27 | -LL = 786.1 |
| [7] 2 segments, logit probability, no time variation | EWA mixture + logit choice rule | 23 | -LL = 794.7 |
| [8] 2 segments, logit probability, time varying (WINNER) | EWA mixture + logit choice rule | 31 | -LL = 775.2 |
| [9] CR+BB: one choice-reinforcement segment and one belief-based segment, logit, time varying | mixture of choice reinforcement and weighted fictitious play | 23 | -LL = 796.7; chi-square = 43.0 (df 8) against model [8] |
| [10] CR+CR: two choice-reinforcement segments, logit, time varying | choice reinforcement mixture | 23 | -LL = 821.0 |
| [11] BB+BB: two belief-based segments, logit, time varying | weighted fictitious play mixture | 23 | -LL = 894.8 |
| Reinforcement generalization/spillover variant (epsilon spills a fraction of the chosen strategy's payoff onto neighbouring strategies) replacing delta-weighted forgone payoffs, reported in footnote 3 | choice reinforcement with similarity generalization | same as the corresponding EWA specification | -LL = 785.8 (two segments) and 819.2 (one segment), versus 775.2 and 806.6 for the delta specification |

**Comparison metric:** Maximum-likelihood log likelihood; nested likelihood-ratio chi-square tests (heterogeneity, Table 4; time variation, Table 5; EWA versus reinforcement-plus-belief mixture); Akaike information criterion and Bayesian information criterion differences for the non-nested logit-versus-power comparison (Table 3); and mean squared deviation between averaged simulated choice paths (1000 simulations per model, 20 redraws of segment membership for two-segment models, giving 20,000 simulations) and observed choice proportions.

**Fitting method:** group-level-fit with latent-class heterogeneity. Parameters were estimated by maximum likelihood on the pooled panel of all subjects' choices (equation 4.1 sums the log choice probability over subjects and periods); heterogeneity was modelled not by individual-level fits but by allowing two latent segments with separate parameter vectors plus one mixture proportion. The authors state explicitly that they lacked enough data per person for individual-level estimation. A separate simulate-and-compare step was run after fitting to validate the estimates.

**Fitted data:** choice behavior (each player's integer choice, 1-7, in each period; N = 645 choice observations)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioural and econometric analysis only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioural (secondary/archival analysis of previously collected laboratory economic-game data from Knez & Camerer, 1996 and Camerer, Knez & Weber, 1996; econometric model estimation only, no new data collection)

**Population:** Healthy adult university undergraduates (UCLA, University of Chicago and Caltech subject pools, pooled); no clinical or special population (Not reported (undergraduate samples; no ages given))

**Sample size:** N = 645 (reported in the Table 1 header). The paper does not state whether 645 is the number of subjects or the number of choice observations, nor does it report the number of subjects, the number of periods played, or the session breakdown for the weak-link data. By analogy with the median-action game, where the reported N = 540 equals 54 subjects times 10 periods, 645 is almost certainly the number of subject-period choice observations. Composition as stated: undergraduates pooled from three subject pools (UCLA, University of Chicago, Caltech), playing in groups of three; data taken from Knez and Camerer (1996) and Camerer, Knez and Weber (1996). Age, sex and exact per-pool Ns are not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "For the games we study we simply do not have enough data per person to do this" (individual-level parameter estimation), so heterogeneity had to be modelled as two latent segments
- "It may be that including time variation is 'overfitting' in the MLE procedure, which is revealed by then averaging simulated paths and comparing to the data"
- "Our approach is simply a first look at whether allowing parameters to vary is empirically useful", and the rule-learning approach "has the advantage of endogeneizing the way in which parameters change in response to experience, which we do not do"
- "There is not much interesting regularity in the nature of time-variation"
- the authors note that "reliably estimating individual differences is not easy" and cite Cheung and Friedman's finding that half of their subjects had implausibly high or low estimated values
- on the strategies modelled, "In all our work we assume that the strategies which are reinforced are stage-game strategies. For many reasons it is sensible, in further work, to consider other kinds of strategies (including repeated-game strategies or decision rules)"
- and in footnote 2, "two-strategy games will generally provide the weakest way to distinguish theories which make different predictions about how players switch strategies", which is offered as a reason for choosing these seven-strategy games rather than as a limitation of them.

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

- sample_size (LOW): the paper reports only 'N = 645' in a table header, without saying whether this counts subjects or choice observations, and gives no number of periods, no per-subject-pool Ns and no demographics. The reading of 645 as subject-period observations is my inference from the parallel median-action figure (540 = 54 subjects x 10 periods), not a statement in the text. model_params (MEDIUM): fitted values for phi, rho and lambda are reported only in Table 5, which tabulates the time-variation comparisons, and it is not fully explicit that these are the same estimates as in the winning model [8]; values of N(0) and of the six initial attractions are never reported at all, and no standard errors are given anywhere. The phi_0 = 2.000 and rho_0 = 1.000 values are taken as t = 0 values of X_t = X_0*exp(g_X*t), which is the only reading consistent with their interpretation as decay rates, but the paper does not say so explicitly. model_mb_mf (MEDIUM): EWA predates the model-based/model-free vocabulary; the mapping of delta = 0 onto model-free and delta = 1 onto model-based (opponent-model) learning is my characterization, not the authors'. method (MEDIUM): the paper does not describe its own data collection at all, so the classification as archival reanalysis rests on the cited sources (Knez & Camerer, 1996; Camerer, Knez & Weber, 1996). wc_rule3 (MEDIUM): simulation is central to the paper but was run after estimation, using the fitted MLE parameters, to validate rather than to design; under Wilson and Collins rule 3 (simulate before fitting real data) this scores No, while the same simulations satisfy rule 8. wc_rule8 (MEDIUM): the 1000-run simulated-path MSD comparison is a posterior-predictive-style check in substance, though it is not framed that way by the authors. publication_type (HIGH): Journal of Mathematical Psychology, peer reviewed. doi (HIGH): 10.1006/jmps.1998.1217, confirmed against the article number MP981217 printed on the first page and against the publisher record. citation year (HIGH): the paper is dated 1998 on its own first page; note that its own reference list mis-types the companion Econometrica working paper as 'Camerer, C. F., & Ho, T.-H. (1977)', among several other obvious typographical year errors in that list (Camerer, Knez & Weber '1966'; Cheung & Friedman '1977'; Van Huyck, Battalio & Beil '1900'). eligibility_flag / social-learning judgment (MEDIUM): see other_notes for the reasoning.

---

Study ID `01ad29c248a0b085c_s1` · [Open this study on the review website](../index.html#paper/camerer1998a)
