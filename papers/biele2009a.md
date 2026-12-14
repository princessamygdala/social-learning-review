# Biele et al. (2009), Study 1 of 2

**Computational models for the combination of advice and individual learning**

Biele, G., Rieskamp, J., & Gonzalez, R. (2009). Computational models for the combination of advice and individual learning. Cognitive Science, 33(2), 206-242. https://doi.org/10.1111/j.1551-6709.2009.01010.x

2009 · peer-reviewed journal · [DOI: 10.1111/j.1551-6709.2009.01010.x](https://doi.org/10.1111/j.1551-6709.2009.01010.x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Studies in this paper: Study 1 · [Study 2](biele2009b.md)

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does one-time advice from another person influence individual reinforcement learning in a repeated choice task, whether receivers adhere to advice so that good advice improves performance, and which social learning model best describes the combination of advice and individual learning?

**Study focus (LLM generated):** Learning from advice: how a single piece of advice from another participant is combined with individual reinforcement learning over repeated choices, and which computational mechanism (initial prior, outcome bonus, slower decay, uncertainty-triggered reliance, or Bayesian integration) best describes that combination

**Task description:** Participants performed a computerized 100-trial Iowa Gambling Task, repeatedly drawing cards from four decks (two with positive and two with negative expected payoff) and receiving monetary gain and loss feedback after each draw. Participants were assigned to one of three conditions: independent (no advice), advisor (performed the task, then chose one of four canned recommendations of the form "always choose from deck X" for another participant, then performed the task again), or receiver (given the advisor's written recommendation before performing the task).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (advisor's one-time written recommendation of a deck) jointly with self/world (own monetary payoffs from the chosen deck) |
| Target (learns about) | World; the expected payoff of each of the four card decks |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | φ (decay), λ (choice sensitivity), ρ (outcome bonus for the recommended option) |
| Y, fit to | choice behavior (trial-by-trial choice among the four decks over 100 trials, for the 30 receivers; the individual RL model was additionally fitted to the 30 independents for parameter comparison) |

## Computational level

**Players:** Single agent (participant) making choices alone in a cubicle; dyadic advice link (one human advisor paired with one receiver in the same session, no interaction beyond a single written recommendation). Three between-subjects conditions of 30 participants each (independents, advisors, receivers).

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Individual versus social learning trade-off; Copy strategies

**Agent goal:**

- Evaluation: Evaluating the four decks' choice propensities from experienced gains and losses, with the recommended deck evaluated more positively (initial bonus, outcome bonus, slower decay, or reliance under uncertainty depending on the model).
- Action / policy: Choosing which of four decks to draw from on each of 100 trials via a softmax over propensities, starting with the recommended deck.

**Partner type:** human (A real human advisor from the same experimental session who had performed the task before and marked one of four predefined recommendations ('always choose from deck X') on a form passed to the receiver; advisor and receiver sat in separate cubicles with no further communication. Advisors were paid 50% of the receiver's payoff.)

**Setting:** lab

**Stimuli:** Four on-screen card decks (labeled A-D), trial-wise monetary feedback showing gains in green and losses in red plus a running account balance, and a paper advice form on which the advisor marked one of four predefined recommendations

### Main results and effect sizes

- Receivers chose one of the two good decks on 73% (SD = 17%) of trials versus 62% (SD = 14%) for independent decision makers (t(29) = 2.54, d = .66)
- Advisors in their last 100 trials chose a good deck on 78% (SD = 2%) of trials, more than independents (t(29) = 4.13, d = 1.06), and improved from 59% (SD = 14%) in their first 100 trials (t(29) = 4.75, d = 1.23)
- Receivers outperformed advisors' first (inexperienced) 100 trials, 73% versus 59% (t(29) = 3.11, d = .8)
- Strong adherence to advice: the low-variance good deck was chosen on 62% (SD = 9%) of trials when recommended versus 10% (SD = 3%) when not; the high-variance good deck on 69% (SD = 9%) versus 7% (SD = 3%)
- Choices showed an adherence-exploration-adherence pattern: every receiver chose the recommended deck on trial 1, adherence dropped over the second block of 10 trials, then rebounded
- 28 of 30 advisors (93%) gave good advice, and advisors recommended the deck they themselves preferred (chosen on 42%, SD = 19%, of their first 100 trials)
- All four ARC social learning models beat a fitted 3-parameter statistical baseline: mean deltaBIC = 7.08 (ARC-Initial), 10.77 (ARC-Outcome-bonus), 8.13 (ARC-Decay), 10.40 (ARC-Certainty), versus 2.55 for the individual RL model
- The Bayesian advice integration model was worse than the statistical baseline (mean deltaBIC = -8.29, Mdn = -5.49, SD = 18.03) and worse than every decay-based model
- Social learning models beat the individual RL model: RL versus ARC-Initial (t(29) = 1.95, d = .2), versus ARC-Outcome-bonus (t(29) = 3.34, d = .39), versus ARC-Decay (t(29) = 2.68, d = .26), versus ARC-Certainty (t(29) = 2.71, d = .38)
- ARC-Outcome-bonus had the best mean fit but its advantage over the other ARC models was small: versus ARC-Initial (t(29) = 2.03, d = .19), versus ARC-Decay (t(29) = -2.21, d = -.15), versus ARC-Certainty (t(29) = -.39, d = -.02)
- Individual-level best model: ARC-Outcome-bonus for 10 participants, ARC-Certainty 7, RL 6, ARC-Decay 4, ARC-Initial 3
- The individual RL model failed specifically on adherence (RMSD = .102 for choices of the recommended deck versus .036-.048 for the ARC models), i.e. it cannot reproduce the preference for the recommended deck over the equally valuable corresponding deck
- The standard learning parameters of receivers did not differ from those of independents (Mann-Whitney U tests, all p > .08), except the ARC-Decay decay rate (U = 274, p = .009), indicating the ARC models' advantage comes from the social mechanism rather than from re-tuned individual learning parameters

**Effect sizes:**

- Cohen's d for behavioral contrasts: receivers vs independents d = .66; advisors' last 100 trials vs independents d = 1.06; receivers vs advisors' first 100 trials d = .8; advisors' first vs second block d = 1.23. Cohen's d for paired model-fit comparisons (deltaBIC, df = 29): RL vs ARC-Initial d = .2; RL vs ARC-Outcome-bonus d = .39; RL vs ARC-Decay d = .26; RL vs ARC-Certainty d = .38; ARC-Initial vs ARC-Outcome-bonus d = .19; ARC-Initial vs ARC-Decay d = .05; ARC-Initial vs ARC-Certainty d = .18; ARC-Outcome-bonus vs ARC-Decay d = -.15; ARC-Outcome-bonus vs ARC-Certainty d = -.02; ARC-Decay vs ARC-Certainty d = .13 (negative values mean the row model is worse). Model fit indices: mean (median, SD) deltaBIC relative to the statistical baseline = 2.55 (1.59, 23.96) RL, 7.08 (4.02, 21.69) ARC-Initial, 10.77 (3.99, 16.56) ARC-Outcome-bonus, 8.13 (4.87, 18.66) ARC-Decay, 10.40 (7.06, 15.26) ARC-Certainty, -8.29 (-5.49, 18.03) Bayesian. Group-level RMSD between predicted and observed choice proportions (good deck / adherence / all choices): RL .062/.102/.048; ARC-Initial .055/.048/.044; ARC-Outcome-bonus .059/.036/.045; ARC-Decay .056/.036/.043; ARC-Certainty .063/.040/.046. No standardized effect sizes are reported for the adherence percentages themselves.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (social; a human advisor who had already performed the task and whose pay depended on the receiver's earnings) combined with self/world (non-social; the payoffs delivered by the chosen deck) [**joint**] |
| Source content | action/policy (social; the advisor's recommendation of which deck to choose) combined with outcome (non-social; the monetary gain or loss received on each trial) [**joint**] |
| Target type | world (the four card decks and their payoff distributions) [non-social] |
| Target content | outcome (the expected monetary payoff of each deck) [non-social] |

## Algorithmic level

**Winning model:** ARC-Outcome-bonus: decay-based reinforcement learning in which payoffs from the recommended option receive a constant additive bonus. Three free parameters (phi decay, lambda choice sensitivity, rho outcome bonus [S]). Updating: q_{t+1}(i) = (1 - phi) * q_t(i) + r_t(i). Reinforcement: r_t(i | i in A) = pi_t(i) + |mu| * rho for the chosen recommended option, r_t(i | i not in A) = pi_t(i) for a chosen non-recommended option, and r_t(i) = 0 for options not chosen. Choice rule: p_t(i) = exp(lambda * q_t(i)) / sum_j exp(lambda * q_t(j)); on trial 1, p(i | i in A) = 1/m and p(i | i not in A) = 0. Initial propensities q_1(i) = 0 for all options. |mu| is the expected payoff from always choosing the best option, a fixed scaling constant (not a free parameter) that makes rho interpretable independently of the payoff distribution. Mean (median, SD) fitted values in the 30 receivers: rho = 3.89 (2.95, 3.88), phi = 0.36 (0.20, 0.32), lambda = 3.10 (4.00, 2.05). A median rho of 2.95 means every payoff from the recommended deck was inflated by about three times the average payoff of a good deck.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner style decayed-propensity reinforcement learning with softmax (exponential) choice rule; the model space also included a Bayesian updating model (Yechiam & Busemeyer, 2005) and a fitted constant-probability statistical baseline

**Class:** Prediction error learning with a socially modulated reinforcement signal (advice changes the subjective value of experienced outcomes rather than being integrated as a separate belief)

**MB / MF / Bayesian:** MF (the winning ARC-Outcome-bonus is a model-free decayed-propensity reinforcement learner; the losing Bayesian advice integration model is Bayesian)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- phi: decay parameter, weight given to past experience in propensity updating; mean 0.36 (Mdn 0.20, SD 0.32) under ARC-Outcome-bonus; constrained to [0,1]
- lambda: choice sensitivity (softmax inverse temperature); mean 3.10 (Mdn 4.00, SD 2.05) under ARC-Outcome-bonus; constrained to [-5,5]
- rho [S]: outcome bonus, the additional reinforcement (in units of |mu|, the expected payoff of always choosing the best option) added to every payoff from the recommended option; mean 3.89 (Mdn 2.95, SD 3.88); constrained to [0,10]
- iota [S] (ARC-Initial and the Bayesian model, not in the winning model): extra initial propensity of the recommended option, in units of |mu|; mean 21.18 (Mdn 12.05, SD 23.22); constrained to [0,100]
- phi_advice [S] (ARC-Decay, not in the winning model): separate, lower decay rate for the recommended option; mean 0.17 (Mdn 0.08, SD 0.29) against phi = 0.52 (Mdn 0.57, SD 0.35) for the other options
- tau [S] (ARC-Certainty, not in the winning model): threshold on the standard deviation of choice probabilities below which the recommended option is chosen; mean 0.16 (Mdn 0.13, SD 0.14); constrained to [0, .5]
- phi_B (Bayesian model, not in the winning model): weight given to initial expectations; constrained to [0,100]; mean 51.55 (Mdn 55.64, SD 5.52)
- Reference values for the individual RL model fitted to receivers: phi = 0.16 (Mdn 0.05, SD 0.26), lambda = 3.26 (Mdn 4.42, SD 2.09); fitted to independent decision makers: sensitivity = 2.69 (Mdn 2.32, SD 2.12), phi = 0.29 (Mdn 0.14, SD 0.33)
- |mu| (expected payoff from always choosing the best option) and pi_t(i) (the trial payoff) are quantities of the task, not free parameters

**Update rule (LLM generated):**

$$
q_{t+1}(i) = (1 - \phi )\cdot q_t(i) + r_t(i)
$$

**Social term (LLM generated):**

```text
r_t(i | i ∈ A) = π_t(i) + |μ|·ρ, where ρ is a free parameter specifying the additional reinforcement for choosing a recommended option; r_t(i | i ∉ A) = π_t(i) (Section 4.2.2 'ARC-Outcome-bonus', p. 216; Table 1)
```

**Social parameter(s):** rho [S], the outcome bonus: a constant, payoff-scaled increment added to every reinforcement received from the recommended option, so that identical outcomes are subjectively evaluated more positively when they come from a recommended deck. Because the bonus enters the propensity on every trial, its effect accumulates rather than decaying, which is what lets the model reproduce both the return to advice after exploration and the persistent damage done by bad advice. Competing social parameters in the non-winning models were iota (extra initial propensity for the recommended option), phi_advice (slower forgetting for the recommended option) and tau (uncertainty threshold below which advice is followed).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Statistical baseline (constant choice probabilities set to each participant's observed deck frequencies) | descriptive constant-probability model | 3 | reference model for deltaBIC (deltaBIC = 0 by construction) |
| RL (individual reinforcement learning; phi, lambda) | decayed-propensity reinforcement learning | 2 | mean deltaBIC = 2.55 (Mdn 1.59, SD 23.96) |
| ARC-Initial (higher initial propensity for the recommended option; phi, lambda, iota [S]) | decayed-propensity reinforcement learning | 3 | mean deltaBIC = 7.08 (Mdn 4.02, SD 21.69); iota = 21.18 (Mdn 12.05, SD 23.22) |
| ARC-Outcome-bonus (constant bonus added to payoffs from the recommended option; phi, lambda, rho [S]) | decayed-propensity reinforcement learning | 3 | mean deltaBIC = 10.77 (Mdn 3.99, SD 16.56) - WINNER |
| ARC-Decay (separate, lower decay rate for the recommended option; phi, phi_advice [S], lambda) | decayed-propensity reinforcement learning | 3 | mean deltaBIC = 8.13 (Mdn 4.87, SD 18.66); phi_advised = .17 (Mdn .08, SD .29) vs phi = .52 (Mdn .57, SD .35) |
| ARC-Certainty (choose the recommended option whenever the SD of choice probabilities falls below a threshold; phi, lambda, tau [S]) | decayed-propensity reinforcement learning with a threshold choice rule | 3 | mean deltaBIC = 10.40 (Mdn 7.06, SD 15.26); tau = .16 (Mdn .13, SD .14) |
| Bayesian advice integration (Yechiam & Busemeyer, 2005 updating rule with a higher prior for the recommended option; phi_B, lambda, iota [S]) | Bayesian belief updating | 3 | mean deltaBIC = -8.29 (Mdn -5.49, SD 18.03); worse than the statistical baseline and than every decay model |

**Comparison metric:** BIC, expressed as deltaBIC = 2 * [LL(model) - LL(baseline)] - d * log(N) against a fitted 3-parameter constant-probability statistical baseline, with positive values favoring the learning model; individual deltaBIC values then compared across models with paired t-tests (df = 29); supplemented by group-level RMSD between predicted and observed choice proportions

**Fitting method:** individual-level-fit; maximum likelihood estimation for each participant separately, using the simulation approach (propensities updated from the model's own simulated choices rather than from the participant's actual choices), with each parameter set simulated 50 times and the likelihood computed from the average choice probabilities across those 50 simulations; minimum choice probability floored at .001; grid search followed by Nelder-Mead simplex from the five best grid points

**Fitted data:** choice behavior (trial-by-trial choice among the four decks over 100 trials, for the 30 receivers; the individual RL model was additionally fitted to the 30 independents for parameter comparison)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- behavioral experiment only)

**Key regions:** N/A (no neuroimaging; behavioral experiment only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Cognitive science

**Method:** behavioural

**Population:** healthy adults (mostly university students, Free University of Berlin) (mean age 25 years; exact range and SD not reported)

**Sample size:** N = 90, randomly assigned to three conditions of 30 (independent decision makers, advisors, receivers); mostly students at the Free University of Berlin; 54% women; mean age 25 years. Computational modeling was performed on the 30 receivers; the individual RL model was additionally fitted to the 30 independents for a parameter comparison. Age range and SD of age are not reported. Sessions ran with two to six participants at a time.

**Publication type:** peer-reviewed journal

**Preregistered:** No (2009 article; no preregistration mentioned and none expected for this period)

**Code / repository:** not reported

**Limitations (from the paper):**

- "One unresolved issue is whether all decision makers can be described with the same model or whether people have qualitatively different learning processes"
- "our selection of ARC-Outcome-bonus is based on two specific payoff distributions... many other distributions exist and for some of them ARC-Outcome-bonus makes counterintuitive predictions"
- "A third limitation concerns ARC-Outcome-bonus's overestimation of adherence to advice after receiving bad advice... underestimation occurred because nearly all participants in Experiment 1 received good advice, and so individual and social learning usually pointed in the same direction, allowing for relatively high values for the social learning parameters"
- "A final limitation concerns all the learning models tested... the models predicted (to different degrees) the general trend of participants' choices but were less able to account for local fluctuations in choice probabilities that also characterized the learning process"
- "the higher variance in the observed data might indicate that learning includes more than simple reinforcement processes"
- "the receivers were aware that the advisors benefit from receivers' decisions... we cannot exclude the possibility that this manipulation led to a specific evaluation of outcomes consistent with ARC-Outcome-bonus"
- "participants were always only informed about the payoffs from chosen options
- they received social information only once
- and the social information was given as explicit advice instead of being provided as the opportunity to observe others' choices"
- "One might question whether advice that is less strict might lead to less adherence to advice"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params and winning_model Greek symbols (HIGH after verification): the .txt extraction mangles every Greek glyph (phi rendered as "/", lambda as "k", rho as "q", iota as "i", tau as "s", mu as "l", sigma as "r", eta as "g"). The identities reported here were confirmed by rendering the source PDF pages 215-217 and 220 as images and reading the typeset equations directly, so they are verified rather than guessed.
- wc_rule3 (MEDIUM): simulation is embedded in the fitting procedure itself (50 simulations per parameter set) and qualitative model predictions are derived analytically in section 4.3 before fitting, but no separate pre-fitting simulation check of model behavior is reported for Experiment 1; scored Partial rather than Yes.
- wc_rule8 (MEDIUM): scored Yes because Figures 4-6 and the RMSD values in Table 2 compare simulated with observed choice proportions, which functions as a posterior predictive check; the paper does not use that term.
- all_models_tested n_params (MEDIUM): the paper prints no n_params column; counts were derived from the model equations and the parameter-constraint list on p. 219.
- Independents' RL parameters (MEDIUM): the text gives "c = 2.69" for sensitivity where Table 2 uses lambda; the glyph is inconsistent in the extraction but the quantity is the same sensitivity parameter.
- learning_mode source coding (MEDIUM): coded as joint because the model literally sums a social term (rho) into the non-social reinforcement; the paper does not decompose the learning mode this way.
- Table 2 and Table 3 values (HIGH): the .txt renders these tables in reversed character order; all values were re-read from a rendered image of PDF page 222 and match.

---

Study ID `6ff9dc196e38f8c18_s1` · [Open this study on the review website](../index.html#paper/biele2009a)
