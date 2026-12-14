# Hill et al. (2016)

**Observational learning computations in neurons of the human anterior cingulate cortex**

Hill, M. R., Boorman, E. D., & Fried, I. (2016). Observational learning computations in neurons of the human anterior cingulate cortex. Nature Communications, 7, 12722. https://doi.org/10.1038/ncomms12722

2016 · peer-reviewed journal · [DOI: 10.1038/ncomms12722](https://doi.org/10.1038/ncomms12722)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI / intracranial · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether single neurons in human rostral anterior cingulate cortex, amygdala, and rostromedial prefrontal cortex encode the expected value of an observed choice and the prediction error after its outcome, i.e., the computations predicted by formal learning theory for learning by observing others.

**Study focus (LLM generated):** Observational learning: whether single neurons in human rostral anterior cingulate cortex, amygdala and rostromedial prefrontal cortex encode the expected value of an observed player's choice and the prediction error following the observed outcome, as postulated by temporal-difference learning theory, and whether that encoding is dissociable from encoding of self-experienced outcomes and of outcomes in a non-social slot machine task.

**Task description:** Patients played 12 games of a card game, each game consisting of five rounds; in every round the patient first played one trial themselves (self-experienced) and then watched two other purported players each play one trial (observed), with all three players drawing from the same two decks, one of which won with p = 0.7 and the other with p = 0.3, reversing with probability 0.5 at the start of each 15-trial game. On each trial a player chose the left or right deck, the chosen card was highlighted for 1 s, and the outcome (win or loss of \$10 or \$100) was revealed for 3 s; after the card game, participants also played a non-social one-armed slot machine with a 50% win probability for at least 5 min.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other; two observed players' deck choices and their win/loss outcomes and amounts (interleaved with the participant's own self-experienced outcomes on one third of trials) |
| Target (learns about) | World; which of two card decks currently has the higher probability of yielding a winning card (reversing reward contingency) |
| f, model | hidden Markov or change-point model |
| θ, parameters | τ (softmax sensitivity of deck choice to model-derived expected values; the Bayesian belief-updating component has no fitted parameters and the reversal probability v is marginalized) |
| Y, fit to | choice behavior (tau fitted to individual subjects' deck choices). Model-derived latent variables (expected value, choice entropy, prediction error) were then used as regressors against choice behaviour, choice times (response times) and single-neuron firing rates. |

## Computational level

**Players:** Single agent (participant), plus two observed players (computer-generated agents introduced via short written biographies and falsely described as pre-recorded real people); triadic observation structure with no interaction between players

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Uncertainty and change; Observational learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the win probability of each card deck (the expected value of the observed player's or one's own choice) from the history of self-experienced and observed outcomes, via a hierarchical Bayesian reversal-learning model whose expected value and prediction error were regressed on single-neuron firing.
- Action / policy: Choosing which of the two decks to draw from on one's own trial each round, modeled with a softmax over model-derived deck expected values.

**Partner type:** artificial (The two observed players were computer-generated virtual agents introduced through short written biographies; participants were told the choices were pre-recorded from real people, but the agents' behavior was designed by the experimenters to maximize amount and PE variance, and this was disclosed at debriefing.)

**Setting:** lab

**Stimuli:** Two card decks of different suits (screen-based card game), monetary win/loss outcomes of +/- \$10 or +/- \$100 (hypothetical, not paid out), short written biographies of the two observed players, a slot machine screen; auditory voiceover and animation between rounds

### Main results and effect sizes

- Behaviour: choices were faster for the objectively better deck than the worse deck, and faster after an immediately preceding observed win than an observed loss; choice time also decreased with the number of coherent previous outcomes (Spearman rho = -0.061, n = 1,860).
- Model-derived expected-value difference between decks and model-derived choice entropy both predicted which deck subjects chose (logistic regression, n = 10); choice entropy but not expected-value difference predicted how long they took to choose.
- Subjects' current choices were predicted by the previous two win/loss outcomes of their own self-experienced trials and, separately, by those of the observed players; the effect held when past outcomes were replaced by the most recent model-derived full prediction error for self-experienced and for observed trials.
- 358 single units isolated from 842 recorded units (125 amygdala, mean firing rate 2.51 +/- 0.22 Hz; 95 rmPFC, 1.72 +/- 0.18 Hz; 138 rACC, 2.28 +/- 0.19 Hz); firing rate did not differ across areas (ANOVA, n = 358).
- rACC neurons fired more during observed than self-experienced trials in the choice period, the reverse of the amygdala pattern; the rACC population response onset was earlier (249.986 +/- 30 ms, 95% c.i.) than amygdala (380.325 +/- 35 ms) and rmPFC (385.19 +/- 85 ms), and larger in amplitude than amygdala.
- Only in rACC were single-neuron win-minus-lose response differences correlated across all three trial-type pairings: r(self-experienced vs observed) = 0.425, r(self-experienced vs slot) = 0.812, r(observed vs slot) = 0.311 (n = 138). In amygdala only the self-experienced vs observed pairing was significant (r = 0.307, n = 125); in rmPFC likewise (r = 0.33, n = 95).
- Amount encoding: neurons selected for positive coding of observed amount also coded self-experienced amount positively in amygdala (n = 30) and rmPFC (n = 25), but NEGATIVELY in rACC (n = 40). Self-experienced amount encoding differed across areas, F(2, 92) = 5.484; the self-minus-observed distance measure also differed, F(2, 92) = 5.484, driven by amygdala vs rACC.
- Observational prediction error: among neurons selected for positive expected-value coding during the observed choice period (-900 to -300 ms; n = 14 amygdala, 9 rmPFC, 22 rACC), only rACC neurons additionally showed the full tripartite PE signature at outcome, coding observed amount positively and observed expected value negatively (cluster statistics over 10,000 label-shuffled datasets). The observational PE term (amount effect minus expected-value effect) differed across areas, F(2, 42) = 3.964, with amygdala vs rACC significant.
- Neither amygdala, rmPFC nor rACC showed a significant self-experienced PE with the equivalent selection; the rmPFC pattern was described as a non-significant trend.
- A model-free convergent analysis (matched early vs late wins within a game) showed a trend towards higher rACC firing for less-expected observed wins but not for self-experienced wins; a tercile analysis showed monotonic positive coding of the model-derived observational PE term.
- In a more conservative non-parametric check, 15 of the 22 selected rACC units still showed higher firing for the upper than the lower PE quartile, above chance (binomial test, n = 138).

**Effect sizes:**

- Pearson correlations of single-neuron win-minus-lose response differences: rACC r(self-experienced vs observed) = 0.425, r(self-experienced vs slot) = 0.812, r(observed vs slot) = 0.311 (n = 138); amygdala r = 0.307, 0.017, 0.061 (n = 125); rmPFC r = 0.33, 0.222, 0.605 (n = 95). Spearman rho = -0.061 for coherent previous outcomes vs choice time (n = 1,860). ANOVA F statistics: self-experienced amount encoding across areas F(2, 92) = 5.484; observed amount encoding F(2, 92) = 1.315; self-minus-observed distance F(2, 92) = 5.484; observed expected value F(2, 42) = 1.561; observed amount F(2, 42) = 2.919; observational PE distance F(2, 42) = 3.964; effect of round on choice time F(4, 1855) = 75.489, rounds 2-5 only F(3, 1484) = 0.518. Response onsets: rACC 249.986 +/- 30 ms, amygdala 380.325 +/- 35 ms, rmPFC 385.19 +/- 85 ms (95% c.i.). NOTE: the paper reports no Cohen's d, eta-squared, R-squared, BF or odds ratios; behavioural and most neuronal results are reported only as t/F statistics with p-values, and regression results as mean t-statistics of regression coefficients rather than standardized effect sizes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two observed players); also, on interleaved trials, source type (non-social): self [social] |
| Source content | action/policy (which deck the observed player chose) and outcome (the observed player's win/loss and amount, \$10 or \$100); on self trials, source content (non-social): outcome [social] |
| Target type | world (the reward contingency of the two card decks) [non-social] |
| Target content | outcome (probability that a given deck yields a winning card; 0.7/0.3, reversing across games) [non-social] |

## Algorithmic level

**Winning model:** Normative hierarchical Bayesian reversal-learning model over deck reward contingency q_t, with softmax choice rule (1 free parameter, tau). Full PE term delta = obtained amount - chosen expected value.

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Bayesian belief updating (normative hierarchical Bayesian reversal-learning model with a reversal-probability transition function; softmax choice rule)

**Class:** Belief updating over an uncertain, reversing world state, from which expected value, choice entropy and a prediction error term are derived and used as latent regressors on behaviour and neuronal firing; framed by the authors against temporal-difference prediction-error learning

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- tau [free, fitted per subject] - softmax sensitivity of deck choices to the model-derived expected deck values, fitted to each individual subject's choices using standard nonlinear minimization in MATLAB 14a. Mean fitted value NOT reported anywhere in main text or supplement. v = p(reversal) - modeled as fixed across trials but of unknown value and integrated over in the prior transition function, i.e. marginalized rather than fitted (this is the 'hierarchical' element). The belief-updating component itself is normative and was NOT fitted to behaviour: the authors state the expected value and choice entropy terms were derived 'without any fitting to behaviour'. There are NO learning-rate parameters and NO parameters distinguishing observed from self-experienced information.

**Update rule (LLM generated):**

$$
p(q_t | y_{1:t}) \propto  p(y_t | q_t) \cdot  p(q_t | y_{1:t-1}, v)
$$

**Social term (LLM generated):**

```text
No separate social term: observed players' outcomes and self-experienced outcomes enter the same history y_{1:t} in Eq. 5 with no differential weighting (Methods, p. 10)
```

**Social parameter(s):** None. The model contains no social parameter. Observed and self-experienced outcomes both enter the same Bayesian update over deck reward contingency with no differential weighting, no separate social learning rate, and no parameter representing the observed players. The social/non-social dissociation in this paper is tested at the neuronal level (separate regressors for self-experienced vs each observed player), not in the learning model itself.

### Model comparison

[{"name": "Normative hierarchical Bayesian reversal-learning model with softmax choice rule", "family": "Bayesian belief updating", "n_params": 1, "metric": "none - no model comparison was performed"}] NOTE: only ONE computational learning model is described in the paper and its supplement. No alternative or nested models (e.g. Rescorla-Wagner, separate learning rates for observed vs self-experienced outcomes) were fitted or compared. Additional descriptive logistic and multiple linear regression models of choices, choice times and firing rates were used as analysis tools, not as competing learning models.

**Comparison metric:** None - no formal model comparison was performed (no BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT reported). Model adequacy was assessed only by whether model-derived expected value and choice entropy predicted choices and choice times, and by a convergent model-free prediction-error analysis.

**Fitting method:** individual-level-fit for the single free parameter tau (fitted to each subject's choices by nonlinear minimization in MATLAB 14a; objective function not named); params-calculated-independently for the belief-updating component, which is normative and derived without fitting to behaviour

**Fitted data:** choice behavior (tau fitted to individual subjects' deck choices). Model-derived latent variables (expected value, choice entropy, prediction error) were then used as regressors against choice behaviour, choice times (response times) and single-neuron firing rates.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- No fMRI contrasts. Neuronal encoding was tested with a general linear model regressing each single unit's firing rate from -1,000 to 1,500 ms around outcome (300 ms moving window, 10 ms steps) on nine explanatory variables, with contrasts of parameter estimates:
- Observed expected value = beta5 + beta7 (Obs1 and Obs2 trials modulated by the expected value of the deck the observed player selected)
- Observed amount = beta6 + beta8 (Obs1 and Obs2 trials modulated by the amount won or lost by the observed player)
- Observed prediction error = (beta6 + beta8) - (beta5 + beta7), i.e. observed amount minus observed expected value
- Main effects of self-experienced trials (beta1), Obs1 (beta4) and Obs2 (beta7 main effect), each additionally modulated by expected value and amount
- Win vs lose response difference, computed separately for self-experienced, observed and slot machine trials
- Significance was assessed by cluster statistics on the mean t-statistics of the regression coefficients against 10,000 label-shuffled datasets (alpha = 0.01).

**Key regions:** Rostral anterior cingulate cortex (peri-genual, predominantly gyral subdivision; Brodmann areas 24 and dorsal 32) encodes both the expected value of an observed choice before outcome and the observational prediction error at outcome, and codes observed and self-experienced amounts with opposite signs. Amygdala and rostromedial prefrontal cortex (putative BA 10m, 10r) encode self-experienced outcome and amount, and observed amount in the same direction as self-experienced amount, but show no observational prediction error signal. rmPFC additionally shows a sharp cessation of firing shortly before the outcome is revealed.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Amygdala (L) | -19 | -5 | -16 |
| Amygdala (L) | -14 | -6 | -17 |
| Amygdala (L) | -16 | -7 | -21 |
| Amygdala (L) | -15 | -3 | -20 |
| Amygdala (L) | -21 | -4 | -19 |
| Amygdala (L) | -17 | -3 | -18 |
| Amygdala (R) | 20 | -4 | -17 |
| Amygdala (R) | 20 | -7 | -21 |
| Amygdala (R) | 20 | -1 | -23 |
| Amygdala (R) | 17 | 5 | -23 |
| Amygdala (R) | 17 | 0 | -22 |
| Amygdala (R) | 23 | 5 | -24 |
| Amygdala (R) | 20 | -10 | -15 |
| rmPFC (L) | -11 | 53 | -8 |
| rmPFC (L) | -5 | 51 | -6 |
| rmPFC (L) | -3 | 50 | 5 |
| rmPFC (L) | -6 | 51 | 11 |
| rmPFC (L) | -2 | 42 | -6 |
| rmPFC (L) | -2 | 43 | -10 |
| rmPFC (R) | 8 | 54 | 3 |
| rmPFC (R) | 6 | 40 | -8 |
| rmPFC (R) | 5 | 59 | -8 |
| rmPFC (R) | 5 | 53 | -10 |
| rmPFC (R) | 7 | 37 | -14 |
| rmPFC (R) | 2 | 49 | -11 |
| rACC (L) | -5 | 34 | 13 |
| rACC (L) | -4 | 25 | 28 |
| rACC (L) | -3 | 33 | -3 |
| rACC (L) | -6 | 43 | 11 |
| rACC (L) | -4 | 32 | 31 |
| rACC (L) | -3 | 33 | 31 |
| rACC (R) | 7 | 42 | 0 |
| rACC (R) | 5 | 34 | 1 |
| rACC (R) | 4 | 27 | -12 |
| rACC (R) | 1 | 38 | 20 |
| rACC (R) | 5 | 30 | 20 |
| rACC (R) | 11 | 24 | 38 |
| rACC (R) | 7 | 36 | 13 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** Single-neuron (single-unit) electrophysiological recording in human epilepsy patients via microwires threaded through clinical depth electrodes (Blackrock 128-channel system, 30 kHz; wave_clus spike sorting), combined with behavioural choice and choice-time data. NOT fMRI. Electrode localization used post-implantation CT co-registered to pre-implantation T1 MRI, then affine-registered to MNI space for anatomical localization only.

**Population:** Clinical: adult patients with pharmacologically intractable epilepsy undergoing invasive intracranial monitoring with chronic depth electrodes for 1-3 weeks (UCLA) (Mean age 36.9 +/- 3.6 years (6 women, 4 men); exact age range not reported)

**Sample size:** N=10 patients with pharmacologically intractable epilepsy (mean age 36.9 +/- 3.6 years; 6 women, 4 men; no significant age difference between genders); 31 recording sessions; 180 card-game trials per session (60 self-experienced, 120 observed) plus a slot machine task (mean 79.6 +/- 8.2 trials). One additional individual was excluded for not following the instructions. 358 single units (125 amygdala, 95 rmPFC, 138 rACC) isolated from 842 recorded units. Exact age range not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "since there were half as many self-experienced than observed trials, and their temporal order was fixed, the null finding on self-experienced trials may be underpowered and should be interpreted with caution"
- "we do not have the statistical power to make any claims about the nature of the monotonic function (for example, linear or nonlinear)"
- "by construction this analysis will be less sensitive than the model-based regression analysis described above because it includes some late trials where the prediction error is larger than in early trials due to the stochastic generation of outcomes and the relatively uncertain true reward generating probabilities (0.7/0.3) implemented in the task"
- "While the number of units selected in this less sensitive analysis is relatively small (15 out of 138 rACC units) it is still significantly higher than expected by chance"
- "We note that an increase in the regression coefficient for observed amounts after outcome is caused by the implicit selection bias"
- "there have been very few single unit recording studies targeting this area"
- "Due to clinical restrictions they were not real people present in the room, but instead their choices were played out by the computer"
- "The electrode locations were based exclusively on clinical criteria"
- supplement: statistical power was lower for self-experienced trials because "the subjects only played half the number of trials compared to the two observed players", because "the observed trials were more recent than the self-experienced trials and may therefore have been weighted differently", and because "the number of neurons returned by our selection criterion was consistently lower in the rmPFC than in the rACC"
- "The data are not publicly available due to privacy policies relating to these clinical recordings"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params - MEDIUM: tau is clearly the only free parameter, but no mean or per-subject fitted value is reported anywhere, and the fitting objective (likelihood vs least squares) is not named. | model_comparison_metric - HIGH that none was performed: no comparison language appears in main text or supplement. | model_mb_mf - MEDIUM: coded 'Bayesian' because the winning model is a normative Bayesian belief-updating model; the authors frame their neuronal predictions against temporal-difference learning, so a reader could argue for MF, but no TD model was actually fitted. | effect_size - MEDIUM: the paper reports almost no standardized effect sizes; what is listed is the complete set of r and F values I could find. | coordinates_peak - HIGH for the numbers (read directly from Supplementary Table 1 with layout preserved) but these are microelectrode localizations, NOT activation peaks; the table's bold/italic marking of which electrodes contributed to the amount and PE analyses is lost in text extraction, so I cannot say which specific coordinates belong to the observational PE subpopulation. | ecological_validity / eligibility_flag - HIGH: the Methods state explicitly that the observed players were computer-generated and that subjects were 'wrongfully' informed the choices were pre-recorded. | sample_size - MEDIUM on the '31 sessions' figure: the Methods say data were recorded in 31 sessions across 10 patients, but all behavioural statistics are reported with n = 10 subjects, and the relationship between sessions and the 12-game structure is not spelled out. | outcome_modality - MEDIUM: the passage stating that no real money was paid out and that motivation came from a 'hall of fame' leaderboard is partially garbled in the text extraction, though the sense is unambiguous across both the .txt and the surrounding context.

---

Study ID `3181670241c34e43f_s1` · [Open this study on the review website](../index.html#paper/hill2016a)
