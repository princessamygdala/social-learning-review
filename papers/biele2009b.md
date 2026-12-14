# Biele et al. (2009), Study 2 of 2

**Computational models for the combination of advice and individual learning**

Biele, G., Rieskamp, J., & Gonzalez, R. (2009). Computational models for the combination of advice and individual learning. Cognitive Science, 33(2), 206-242. https://doi.org/10.1111/j.1551-6709.2009.01010.x

2009 · peer-reviewed journal · [DOI: 10.1111/j.1551-6709.2009.01010.x](https://doi.org/10.1111/j.1551-6709.2009.01010.x)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Studies in this paper: [Study 1](biele2009a.md) · Study 2

Tags: behavioral, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the outcome-bonus, decay, and certainty social learning models, using parameters estimated in Experiment 1, can predict how receivers combine good or bad advice with individual learning when all decks have negative expected payoffs (a strong generalization test).

**Study focus (LLM generated):** Learning from advice under an all-loss payoff structure: a strong generalization test discriminating three social learning mechanisms (outcome bonus, slower decay for the recommended option, uncertainty-triggered reliance on advice) and testing whether bad advice harms learning

**Task description:** Participants made 105 repeated choices among four card decks in which every deck had a negative expected payoff (-7 eurocents for the two good decks, -10 for the two bad decks, SD 20 eurocents), receiving monetary feedback after each draw. As in Experiment 1 participants were independents, advisors or receivers; 20 of the 30 advisors were covertly given a harder payoff schedule so that roughly half the receivers would be given bad advice.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (advisor's one-time written recommendation of a deck) jointly with self/world (own monetary payoffs, predominantly losses, from the chosen deck) |
| Target (learns about) | World; the expected payoff of each of the four card decks |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | φ (decay), λ (choice sensitivity), ρ (outcome bonus); all carried over from Experiment 1, none re-fitted |
| Y, fit to | choice behavior (observed group-level choice proportions for the recommended deck, the corresponding equal-payoff deck and the good decks, compared against simulated predictions; no trial-level likelihood fitting in Experiment 2) |

## Computational level

**Players:** Single agent (participant) making choices alone in a cubicle; dyadic advice link (one human advisor paired with one receiver in the same session). Three between-subjects conditions: 30 advisors (10 standard schedule, 20 covertly manipulated), 30 receivers (13 given good advice, 17 given bad advice), 20 independents.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Individual versus social learning trade-off; Copy strategies

**Agent goal:**

- Evaluation: Evaluating the four decks' propensities from predominantly negative payoffs, with the recommended deck receiving an outcome bonus, slower decay or uncertainty-triggered reliance according to the competing models.
- Action / policy: Choosing which of four decks to draw from on each of 105 trials, following or departing from the (good or bad) recommendation.

**Partner type:** human (A real human advisor from the same experimental session who had performed the task before and marked one of four predefined recommendations ('always choose from deck X') on a form passed to the receiver; advisor and receiver sat in separate cubicles with no further communication. Advisors were paid 50% of the receiver's payoff.)

**Setting:** lab

**Stimuli:** Four on-screen card decks, trial-wise monetary feedback showing gains in green and losses in red plus a running account balance, and a paper advice form on which the advisor marked one of four predefined recommendations

### Main results and effect sizes

- Receivers of good advice chose a good deck on 69% (SD = 15%) of trials, receivers of bad advice on 48% (SD = 20%), and independents on 63% (SD = 12%)
- Good advice beat bad advice (t(28) = 3.08, d = 1.1) but did not beat no advice (vs independents t(31) = 1.25, d = .45) or the advisors' second 100 trials (t(21) = .03, d = .01)
- Bad advice actively harmed performance relative to no advice (t(35) = 2.73, d = .9), showing that social influence can pull people away from what individual learning would deliver
- Independents learned the task, choosing a good deck on 67% (SD = 13%) of trials, above chance (t(19) = 4.71, d = 1.05), and on 70% (SD = 9%) of the last 50 trials
- Repeated-measures ANOVA on choice frequency: strong main effect of advice, the recommended deck being chosen more than the equally valuable corresponding deck (F(1,28) = 47.51, eta-squared = .63); smaller main effect of advice quality (F(1,28) = 6.38, eta-squared = .19); nonsignificant interaction (F(1,28) = 3.78, eta-squared = .12)
- With good advice the recommended deck was chosen on 55% (SD = 19%) of trials versus 15% (SD = 13%) for the corresponding deck; with bad advice, 37% (SD = 19%) versus 15% (SD = 8%). The larger effect of advice than of advice quality indicates choices were driven more by the recommendation than by the payoffs received
- 17 of 30 receivers were given bad advice (3 of 10 standard advisors and 14 of 20 covertly handicapped advisors recommended a bad deck), achieving the intended split
- Generalization test (parameters carried over from Experiment 1, no refitting): ARC-Outcome-bonus predicted adherence to advice best, RMSD = .048, against ARC-Certainty .133 and ARC-Decay .22 (RL .155, ARC-Initial .111)
- The qualitative prediction of ARC-Decay was rejected: it predicts avoidance of the recommended option under negative payoffs, whereas receivers of bad advice chose bad decks more often than independents did
- ARC-Certainty was rejected quantitatively for overestimating adherence (predicting 63% choice of the recommended deck against an observed 45%) and for predicting an increase in adherence from Experiment 1 to Experiment 2 that did not occur
- ARC-Outcome-bonus correctly predicted greater adherence to good than to bad advice, although its predicted difference of 4 percentage points understated the observed 18, and it also reproduced the observed between-participant standard deviations of choice proportions
- No participant in Experiment 2 followed the advice on all trials, against 5 of 30 in Experiment 1, consistent with pervasive losses stimulating exploration

**Effect sizes:**

- Cohen's d: receivers of good vs bad advice d = 1.1; receivers of good advice vs independents d = .45 (nonsignificant); receivers of good advice vs advisors' second 100 trials d = .01; receivers of bad advice vs independents d = .9; independents vs chance d = 1.05. Partial eta-squared from the 2 x 2 repeated-measures ANOVA: advice (recommended vs corresponding deck) eta-squared = .63; quality of advice (good vs bad) eta-squared = .19; interaction eta-squared = .12. Model comparison is by RMSD between predicted and observed choice proportions, pooling good and bad advice (good deck / adherence / all choices): RL .046/.155/.085; ARC-Initial .031/.111/.068; ARC-Outcome-bonus .068/.048/.067; ARC-Decay .057/.22/.089; ARC-Certainty .074/.133/.068. Split by advice quality, adherence RMSD was .073 (good advice) and .067 (bad advice) for ARC-Outcome-bonus, against .279 and .177 for ARC-Decay and .082 and .177 for ARC-Certainty. No fit index sensitive to model complexity is reported for Experiment 2 because no parameters were estimated from these data.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (social; a human advisor who had already performed the task and whose pay depended on the receiver's earnings) combined with self/world (non-social; the payoffs delivered by the chosen deck) [**joint**] |
| Source content | action/policy (social; the advisor's recommendation of which deck to choose) combined with outcome (non-social; the monetary payoff, predominantly a loss, received on each trial) [**joint**] |
| Target type | world (the four card decks and their payoff distributions) [non-social] |
| Target content | outcome (the expected monetary payoff of each deck) [non-social] |

## Algorithmic level

**Winning model:** ARC-Outcome-bonus, the same three-parameter model as in Experiment 1, with parameters carried over unchanged from the Experiment 1 fits rather than re-estimated. Updating: q_{t+1}(i) = (1 - phi) * q_t(i) + r_t(i). Reinforcement: r_t(i | i in A) = pi_t(i) + |mu| * rho for the chosen recommended option, r_t(i | i not in A) = pi_t(i), and r_t(i) = 0 for options not chosen. Choice rule: p_t(i) = exp(lambda * q_t(i)) / sum_j exp(lambda * q_t(j)); on trial 1, p(i | i in A) = 1/m. Free parameters phi (decay), lambda (sensitivity) and rho (outcome bonus [S]). Because the influence of rho is expressed as a multiple of |mu|, the expected payoff of the best option, the Experiment 1 estimates transfer to Experiment 2's payoff schedule without rescaling. No fitted parameter values are reported for Experiment 2 itself; the Experiment 1 values are rho = 3.89 (Mdn 2.95, SD 3.88), phi = 0.36 (Mdn 0.20, SD 0.32), lambda = 3.10 (Mdn 4.00, SD 2.05).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner style decayed-propensity reinforcement learning with softmax (exponential) choice rule

**Class:** Prediction error learning with a socially modulated reinforcement signal; evaluated by out-of-sample generalization rather than by fit

**MB / MF / Bayesian:** MF (model-free decayed-propensity reinforcement learning; the Bayesian competitor was dropped after Experiment 1 and not carried into this generalization test)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- phi: decay parameter, weight given to past experience in propensity updating; carried over from Experiment 1 (ARC-Outcome-bonus mean 0.36, Mdn 0.20, SD 0.32)
- lambda: choice sensitivity (softmax inverse temperature); carried over from Experiment 1 (mean 3.10, Mdn 4.00, SD 2.05)
- rho [S]: outcome bonus, the additional reinforcement in units of |mu| added to every payoff from the recommended option; carried over from Experiment 1 (mean 3.89, Mdn 2.95, SD 3.88)
- iota [S] (ARC-Initial only), phi_advice [S] (ARC-Decay only) and tau [S] (ARC-Certainty only) were likewise carried over from Experiment 1
- No parameters were estimated from Experiment 2 data; the paper reports no Experiment 2 fitted values, and the authors note this is why the individual learning component may have been underweighted in the predictions for receivers of bad advice

**Update rule (LLM generated):**

$$
q_{t+1}(i) = (1 - \phi )\cdot q_t(i) + r_t(i)
$$

**Social term (LLM generated):**

$$
r_t(i | i \in  A) = \pi _t(i) + |\mu |\cdot \rho ; r_t(i | i  A) = \pi _t(i)
$$

**Social parameter(s):** rho [S], the outcome bonus: a constant, payoff-scaled increment added to every reinforcement from the recommended option. Experiment 2 is the test that isolates it, because under an all-negative payoff schedule the outcome bonus predicts continued adherence to the recommended deck while the competing social parameter phi_advice (slower decay) predicts avoidance of it, and the competing tau (uncertainty threshold) predicts near-total adherence. Only the outcome bonus produced the observed pattern: sustained but incomplete adherence, stronger for good than for bad advice.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL (individual reinforcement learning; phi, lambda) | decayed-propensity reinforcement learning | 2 | RMSD (good deck / adherence / all choices, good and bad advice pooled) = .046 / .155 / .085 |
| ARC-Initial (higher initial propensity for the recommended option; phi, lambda, iota [S]) | decayed-propensity reinforcement learning | 3 | RMSD = .031 / .111 / .068 |
| ARC-Outcome-bonus (constant bonus added to payoffs from the recommended option; phi, lambda, rho [S]) | decayed-propensity reinforcement learning | 3 | RMSD = .068 / .048 / .067 - WINNER (best on adherence, the diagnostic measure, and the only model whose qualitative predictions all survived) |
| ARC-Decay (separate, lower decay rate for the recommended option; phi, phi_advice [S], lambda) | decayed-propensity reinforcement learning | 3 | RMSD = .057 / .22 / .089; qualitative prediction of avoidance of the recommended option under negative payoffs was rejected |
| ARC-Certainty (choose the recommended option whenever the SD of choice probabilities falls below a threshold; phi, lambda, tau [S]) | decayed-propensity reinforcement learning with a threshold choice rule | 3 | RMSD = .074 / .133 / .068; overestimated adherence (predicted 63% vs observed 45% choice of the recommended deck) |

**Comparison metric:** Root mean square deviation (RMSD) between model-predicted and observed choice proportions in a strong generalization test in the sense of Busemeyer and Wang (2000), combined with tests of the models' diverging qualitative predictions. Predictions came from a nonparametric bootstrap: each virtual participant was simulated 100 times using the parameters of one randomly drawn Experiment 1 participant, 30 such participants (drawn with replacement) formed one virtual experiment, and 5,000 virtual experiments were averaged. No BIC, AIC or likelihood-based index is computed for Experiment 2 because no parameters were estimated from these data.

**Fitting method:** params-calculated-independently; parameters were not estimated from Experiment 2 data but carried over from the individual-level maximum likelihood fits of Experiment 1, then propagated through a nonparametric bootstrap (5,000 virtual experiments of 30 bootstrap-resampled participants, each simulated 100 times) to generate a priori predictions. For the pre-registration-style predictions in Figure 7, Experiment 1 parameters were matched to randomly generated advice with 50% good advice; for the model comparison in Table 5 and Figure 10 they were matched to the real recommendations actually given in Experiment 2.

**Fitted data:** choice behavior (observed group-level choice proportions for the recommended deck, the corresponding equal-payoff deck and the good decks, compared against simulated predictions; no trial-level likelihood fitting in Experiment 2)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Partial |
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

**Sample size:** N = 80: 30 advisors (10 on the standard payoff schedule, 20 on a covertly harder schedule), 30 receivers (13 given good advice, 17 given bad advice), 20 independents; mostly students at the Free University of Berlin; 55% women; mean age 25 years. Age range and SD of age are not reported. This is a different sample from Experiment 1.

**Publication type:** peer-reviewed journal

**Preregistered:** No (2009 article; no preregistration mentioned, although the models' quantitative predictions were generated and published before the data were collected, which is functionally a pre-specified prediction)

**Code / repository:** not reported

**Limitations (from the paper):**

- "One unresolved issue is whether all decision makers can be described with the same model or whether people have qualitatively different learning processes"
- "As the models were not fitted to participants in Experiment 2, it is not possible to classify participants by model"
- "our selection of ARC-Outcome-bonus is based on two specific payoff distributions... many other distributions exist and for some of them ARC-Outcome-bonus makes counterintuitive predictions"
- "A third limitation concerns ARC-Outcome-bonus's overestimation of adherence to advice after receiving bad advice. While this suggests that the individual learning component of participants' behavior in Experiment 2 was underestimated, this is probably not due to the general inability of ARC-Outcome-bonus to explain their behavior. Rather, underestimation occurred because nearly all participants in Experiment 1 received good advice"
- "A final limitation concerns all the learning models tested... the models predicted (to different degrees) the general trend of participants' choices but were less able to account for local fluctuations in choice probabilities"
- "the higher variance in the observed data might indicate that learning includes more than simple reinforcement processes"
- "the receivers were aware that the advisors benefit from receivers' decisions... we cannot exclude the possibility that this manipulation led to a specific evaluation of outcomes consistent with ARC-Outcome-bonus"
- "participants were always only informed about the payoffs from chosen options
- they received social information only once
- and the social information was given as explicit advice instead of being provided as the opportunity to observe others' choices"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule4 (MEDIUM): scored Partial rather than Yes. No parameters were estimated from Experiment 2 data; the parameters used were maximum likelihood estimates carried over from Experiment 1, so fitting is reported for the parameters but not performed on this experiment's data.
- wc_rule9 (MEDIUM): scored Partial. The winning model's qualitative predictions are analyzed against the data, but with no Experiment 2 parameter estimates there are no latent variables or individual parameters from this experiment to analyze.
- wc_rule7 (MEDIUM): scored Yes because five models are compared against the real Experiment 2 data by RMSD; note that the comparison is not likelihood-based and does not penalize complexity, though the models are equally complex and none was fitted here.
- Independents' good-deck proportion (LOW): the paper reports both 63% (SD = 12%) and 67% (SD = 13%) for the same group with no stated reason; both are recorded in main_result.
- model_params and winning_model Greek symbols (HIGH after verification): the .txt extraction mangles every Greek glyph; identities were confirmed by rendering the source PDF equations as images.
- Table 5 values (HIGH): the .txt renders this table in reversed character order; all values were re-read from a rendered image of PDF page 231 and match.
- learning_mode source coding (MEDIUM): coded as joint because the model sums a social term (rho) into the non-social reinforcement; the paper does not decompose the learning mode this way.

---

Study ID `6ff9dc196e38f8c18_s2` · [Open this study on the review website](../index.html#paper/biele2009b)
