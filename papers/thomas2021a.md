# Thomas (2021), Study 1 of 2

**Knowing you, changing me: Individual differences in social learning and influence in discounting tasks — Chapter 4, probability discounting task**

Thomas, L. (2021). Knowing you, changing me: Individual differences in social learning and influence in discounting tasks [Doctoral dissertation, Royal Holloway, University of London]. No DOI, handle or repository identifier appears anywhere in the document.

2021 · thesis chapter (PhD, Royal Holloway, University of London, 2021); marked 'In preparation for publication'

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](thomas2021b.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether contagion of value preferences after learning another agent's preferences occurs in probability discounting as it does in temporal discounting, whether its magnitude is comparable across the two tasks, and whether it is associated with autistic traits.

**Study focus (LLM generated):** Whether contagion of value preferences generalizes to risk: the probability discounting half of a within-subject comparison of temporal and probability discounting contagion in the same participants.

**Task description:** Participants chose between a small guaranteed monetary amount and a larger gamble with a stated win probability (5-90%) across five 30-trial blocks (Self1, Other1, Self2, Other2, Self3), choosing on behalf of two named simulated agents in the Other-blocks with correct/incorrect feedback on each Other-trial. The agents' risk preferences were set to the participant's own log alpha plus or minus one, and every participant also completed a structurally matched temporal discounting version (row 4).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (simulated agent); trial-by-trial correct/incorrect feedback on choices made on the agent's behalf |
| Target (learns about) | other's probability discount rate (risk preference); own risk preference then shifts towards it (contagion) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | log α (probability discount rate), log β (softmax noise) |
| Y, fit to | choice behavior (binary guaranteed vs gamble choices) |

## Computational level

**Players:** Single agent (participant), multi-target (two simulated other agents, one more risk-averse and one more risk-seeking)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction

**Agent goal:**

- Prediction: Predicting on each Other trial whether the named agent would take the guaranteed amount or the gamble, with immediate correct/incorrect feedback (accuracy about 23-24 of 30).
- Inference: Inferring each agent's risk-discounting parameter (log alpha) via trial-by-trial Bayesian updating of the posterior over log alpha and log beta from correct/incorrect feedback.
- Evaluation: Computing the subjective value of the guaranteed versus probabilistic amount, V = M / (1 + alpha(1 - P)/P), for oneself in the Self blocks and, using the inferred log alpha, for the agent in the Other blocks.

**Partner type:** artificial (Two agents with gender-matched popular UK names, presented as previous participants; their PD choices were simulated within the script from the participant's own end-of-Self1 log alpha plus or minus 1 with log beta fixed at 1. Only 39 percent of respondents believed the agents were real.)

**Setting:** lab

**Stimuli:** Text choice pairs of monetary amounts (GBP 1-20) with win probabilities (5, 10, 25, 50, 75, 80, 90%); agent identity cued by a gender-matched first name in a randomized RGB text color; written correct/incorrect feedback on Other-trials

### Main results and effect sizes

- Contagion (normalized D_KL) was significantly greater than zero for the more risk-seeking agent (W(88) = 2850.00, d = .35, BF10 = 18.82) but not for the more risk-averse agent (W(85) = 2275.00, d = .14, BF01 = 3.61)
- The Garvert-style normalized shift measure gave the same pattern with weaker support: risk-seeking agent W(88) = 2893.00, d = .25, BF10 = 1.55; risk-averse agent W(85) = 2168.50, d = .11, BF01 = 5.08
- The D_KL measure detected contagion 12.12 times more strongly than the shift measure for the risk-seeking agent and 1.41 times more strongly for the risk-averse agent
- Contagion for the negative (patient / risk-seeking) agent correlated across the two tasks (r = .35, p = .001, BF10 = 25.43); no other cross-task contagion correlation was significant (all |r| <= .12)
- Accuracy: main effect of direction, with better prediction of agents with more negative discounting parameters (F(1,72) = 19.42, eta squared = .07, BF10 = 7277.63); main effect of task, better accuracy in probability discounting (F(1,72) = 5.39, eta squared = .01, BF10 = .88); no interaction (F(1,72) = .02, eta squared = .00, BF01 = 1.326e-4)
- Accuracy did not correlate with contagion in the probability task for either the risk-averse (r = .16, BF01 = 2.75) or risk-seeking (r = .04, BF01 = 7.16) agent
- AQ regression on mean normalized D_KL was not significant overall (F(5,88) = 1.68, BF01 = 7.45)
- Neither belief in the manipulation (t(35.07) = 1.05, xi = .19, BF01 = 3.19) nor awareness of behavioral change (t(30.34) = 1.01, xi = .18, BF01 = 2.58) affected contagion
- Males were more risk-averse than females (log alpha: t(94) = 2.18, d = .46, BF10 = 1.74)
- Descriptives: log alpha = .16 (SD 1.04, N = 96), log beta = -.86 (SD .24), D_KL risk-averse = .17 (SD 1.22, N = 86), D_KL risk-seeking = .35 (SD 1.00, N = 89), accuracy 22.83/30 risk-averse and 24.28/30 risk-seeking
- Pilot (N = 20, probability discounting only): AIC and BIC favored the log-hyperbolic model over hyperbolic, exponential and linear forms; log alpha estimates stabilized after about seven trials

**Effect sizes:**

- d = .35 and .14 (contagion, D_KL, risk-seeking and risk-averse); d = .25 and .11 (contagion, shift); r = .35 (cross-task contagion correlation); eta squared = .07 (direction effect on accuracy), .01 (task effect), .00 (interaction); r = .16 and .04 (accuracy-contagion); xi = .19 and .18 (belief/awareness, n.s.); d = .46 (gender difference in log alpha); BF10 = 18.82, 1.55, 25.43, 7277.63, .88, 1.74; BF01 = 3.61, 5.08, 2.75, 7.16, 7.45, 3.19, 2.58

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a simulated agent presented as a previous human participant) [social] |
| Source content | outcome (correct/incorrect feedback on the participant's prediction of the other's choice), conveying the other's action/policy [social] |
| Target type | other (the agent's probability discount rate / risk preference) [social] |
| Target content | state (the other's latent value preference, log alpha) [social] |

## Algorithmic level

**Winning model:** Log-hyperbolic probability discounting V = M / (1 + alpha(1 - P)/P) with softmax choice rule P_LL = 1 / (1 + exp(-beta(V_LL - V_SS))); participant log alpha and log beta updated trial-by-trial by Bayesian posterior updating from a uniform prior; contagion indexed as normalized Kullback-Leibler divergence between Self-block posteriors, and cross-checked against the distance-controlled shift measure

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Log-hyperbolic probability discounting value function with softmax action selection, embedded in trial-by-trial Bayesian posterior updating over the parameter space

**Class:** Subjective value estimation and belief updating; social influence quantified as the divergence between the participant's belief distribution before and after making choices for another agent

**MB / MF / Bayesian:** Bayesian (not a reinforcement-learning model)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- log alpha — probability discount rate, free, bounded -2 to 2, sample mean .16 (SD 1.04); log beta — softmax noise, free, bounded -1 to 1, initialized at 0.3 for Self-blocks, sample mean -.86 (SD .24); other agent's log alpha [S] — fixed at the participant's own log alpha plus or minus 1; other agent's log beta [S] — fixed at 1; normalized D_KL [S] and normalized distance-controlled shift [S] — derived contagion indices

**Update rule (LLM generated):**

```text
No explicit update equation: 'Parameters (i.e., log k, log α, and log β) are then updated on a trial-by-trial basis using a Bayesian update rule. A uniform prior is updated on each trial to form the posterior, which is calculated as the likelihood of an individual's choice given the discounting parameter (log k or log α), and log β, weighted by the prior' (Chapter 2, section 2.3.1, pp. 43-44). Value and choice: V = M / (1 + α(1 − P)/P) (Eq. 2, p. 42, probability discounting); P_LL = 1 / (1 + e^{−β(V_LL − V_SS)}) (Eq. 3, p. 43)
```

**Social term (LLM generated):**

```text
No social term inside the model: the other agent's choices are generated from the same equations with log α set at ±1 of the participant's own log α and log β set at 1 (Chapter 2, p. 43); contagion measured as Shift1 = (DR_Self2 − DR_Self1) / (DR_Other1 − DR_Self1) (Eq. 4, Chapter 4, p. 13) and as normalised D_KL between Self-block posteriors
```

**Social parameter(s):** No explicitly social free parameter. Sociality enters as the fixed self-other distance in the agent's risk preference (log alpha plus or minus 1) and as the derived normalized Kullback-Leibler divergence (D_KL) and distance-controlled shift, the two indices of social influence.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Log-hyperbolic probability discounting with softmax | hyperbolic discounting value function | 2 | AIC and BIC in a separate 20-participant pilot; winning model; no fit values reported |
| Hyperbolic discounting | hyperbolic | not reported | AIC and BIC in the pilot; no values reported |
| Exponential discounting | exponential | not reported | AIC and BIC in the pilot; no values reported |
| Linear discounting | linear | not reported | AIC and BIC in the pilot; no values reported |

**Comparison metric:** AIC and BIC, in a separate 20-participant probability discounting pilot comparing hyperbolic, log-hyperbolic, exponential and linear forms. The chapter states that log-hyperbolic won but reports no AIC or BIC values, and the comparison was not repeated in the main sample.

**Fitting method:** individual-level-fit; trial-by-trial Bayesian update of a uniform prior over log alpha and log beta to a posterior, per block, with the prior reset to uniform at the start of each Self-block. Self-block choice pairs were half generative and half adaptive-staircased under a Bayesian scheme (normal prior, mean 0, SD 1, for the PD task).

**Fitted data:** choice behavior (binary guaranteed vs gamble choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging in this study)

**Key regions:** N/A (no neuroimaging in this study)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (lab, MATLAB/Cogent 2000)

**Population:** neurotypical adults (university sample, Royal Holloway, University of London) (mean 21.35 years, SD 2.11 (full recruited sample); exact range not reported)

**Sample size:** N = 100 recruited at Royal Holloway (60 female; mean age 21.35, SD 2.11). Four outliers excluded from the probability discounting data; analysis Ns are 96 for task parameters, 86 for the risk-averse agent and 89 for the risk-seeking agent; 73 participants had usable data for both directions on both tasks. Separate pilot: N = 20.

**Publication type:** thesis chapter (PhD, Royal Holloway, University of London, 2021); marked 'In preparation for publication'

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- For PD, the majority of adults tend to be a little risk-aversive rather than risk neutral, and thus behaviour which is more risk-seeking is more noticeably different from participant's own behaviour
- it is possible that in both cases, contagion was greater in one direction because there was greater room for change
- it is possible that the effect being examined here is not truly social, and is a general informational effect of learning about another agent, regardless of the identity of the agent
- in the current task, the majority of participants also did not believe that the other was a real participant, and we were unable to associate individual differences in belief that the agent was real with the size of the contagion effect
- whilst this does control for differences in discounting preferences between participants and the other agents, if a participant makes extreme choices on either task it is hard to model the discount rate of another agent whose behaviour is sufficiently distinct from the behaviour of the participant, and this is particularly apparent in the PD task in chapter 4

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule2 — MEDIUM: Partial because four competing discounting forms were compared, but only in a 20-participant pilot and with no fit values reported. wc_rule7 — MEDIUM: Partial for the same reason; the comparison was on real pilot data, not on the main sample, and is unverifiable. main_result AQ finding — LOW: the chapter's text and its Table 6 name different AQ subscales as the significant predictor, so the specific subscale cannot be established. n_params for the three losing pilot models — not stated. model_mb_mf — MEDIUM: 'Bayesian' inferred from the posterior-updating scheme. sample_size — MEDIUM: analysis Ns vary (96, 89, 86, 73).

---

Study ID `f5d1652fe9615a6c2_s5` · [Open this study on the review website](../index.html#paper/thomas2021a)
