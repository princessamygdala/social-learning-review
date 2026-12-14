# Mauter et al. (2026), Study 1 of 2

**Reward and Imitation in Social Conformity**

Mauter, G., & Liljeholm, M. (2026). Reward and imitation in social conformity. Brain and Behavior, 16(7), e71607. https://doi.org/10.1002/brb3.71607

2026 · peer-reviewed journal article (Brain and Behavior, Wiley; open access, PMC version read) · [DOI: 10.1002/brb3.71607](https://doi.org/10.1002/brb3.71607)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](mauter2026b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether normative social conformity in a real-time three-person gambling task is mediated by a hedonic social reward signal that, like monetary reward, should transfer to incidental contextual stimuli, or instead by a non-hedonic action-copying (imitation) algorithm.

**Study focus (LLM generated):** social conformity / social influence learning: whether normative conformity in a real-time three-person gambling task is driven by a hedonic social-reward signal (consensus as surrogate reward that should transfer to incidental contextual stimuli) or by a non-hedonic action-copying (imitation) algorithm operating alongside monetary reward learning

**Task description:** Three real participants, recruited online and matched in real time, each repeatedly chose between two abstract shapes drawn from the same monetary reward distribution; after all three had chosen, everyone saw the two others' selections and the monetary payoff of both options (the lower payoff then set to \$0), with a condition-specific background color applied to both options that depended on the combination of consensus (0/1/2 others aligned) and win/loss. Interspersed feedback-free transfer trials tested preferences between background colors paired with consensus versus dissent and between shapes from high versus low payoff distributions, and color pleasantness was rated before and after the gambling phase; participants were paid a base fee plus the earnings of three randomly drawn trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group (two real co-participants; their trial-wise selections, giving consensus with 0, 1 or 2 others) and world (monetary payoffs of both options after each choice) |
| Target (learns about) | world; value of the gambling options (abstract shapes) and of incidental background colors: monetary value plus a separate copying value that tracks how often others chose each option |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (monetary learning rate), β (action-copying learning rate), τ (softmax noise) |
| Y, fit to | choice behavior (gambling and transfer trial selections; the value representations cover gambling options and background colors) |

## Computational level

**Players:** Multi-agent (triad of real participants choosing independently in parallel; symmetric roles; no deception); each participant learns from the two others' choices and from monetary feedback

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Conformity and majority influence; Imitation

**Agent goal:**

- Prediction: Predicting the monetary payoff of each gambling option (two shapes per trial drawn from high or low reward distributions), tracked by the value estimate V(s).
- Evaluation: Evaluating the acquired value/pleasantness of incidental background colors paired with consensus versus dissent and with win versus loss (pre/post pleasantness ratings and feedback-free transfer choices).
- Action / policy: Acquiring a copying value that tracks how often the other two players selected each option (imitation term with learning rate beta), i.e., a tendency to repeat observed decisions in parallel with monetary reward maximization.

**Partner type:** human (Two real co-participants recruited on Prolific and matched in real time into groups of three; choices revealed simultaneously; no deception (the paper stresses this).)

**Setting:** online

**Stimuli:** abstract black-and-white shapes (6; two reward distributions, high M = \$4.5 +/- 1.5, low M = \$2.0 +/- 1.5), participant avatars with self-chosen player names, monetary payoffs, six background colors as contextual stimuli, novel shapes on transfer trials

### Main results and effect sizes

- Model comparison: mean AIC lower (better) for the imitation model than the social reward model (d = -0.34, 95% CI [-10.07, -3.10] AIC units) and the baseline model (d = -0.37, 95% CI [-9.90, -3.43]); the hybrid model did not outperform imitation (d = -0.07, 95% CI [-1.44, 0.66]); imitation had lower AIC than hybrid in 89/119 participants
- Parameter recovery excellent across parameters and models (r > 0.93)
- Mean best-fitting parameters (imitation model): alpha = 0.05, beta = 0.13, tau = 1.14; the imitation parameter was weighted more than the social reward parameter across models (hybrid: alpha = 0.06, beta = 0.09, gamma = 0.07, tau = 1.17)
- Normative conformity: probability of staying with an option that had lost (\$0) on the previous trial was greater after consensus than after dissent decisions (d = 0.22, 95% CI [0.01, 0.15]); repeated-measures ANOVA main effects of consensus (partial eta-squared = 0.03) and payoff (partial eta-squared = 0.08), no interaction
- Transfer trials: no preference for consensus-paired over dissent-paired background colors in either win or loss conditions (contrary to the social reward account); clear preference for shapes from the high over the low reward distribution (d = 0.28, 95% CI [0.03, 0.12])
- Pleasantness ratings: change in color ratings (post minus pre) showed a main effect of monetary payoff (partial eta-squared = 0.04) but no effect of consensus and no interaction

**Effect sizes:**

- Cohen's d: AIC imitation vs social reward -0.34; imitation vs baseline -0.37; imitation vs hybrid -0.07; stay-after-loss consensus vs dissent 0.22; high vs low distribution transfer preference 0.28. Partial eta-squared: consensus on stay probability 0.03; payoff on stay probability 0.08; payoff on color rating change 0.04. Consensus preference on color transfer trials and consensus effect on ratings: non-significant, effect sizes not reported

### Source and target

| Role | Coded value |
|---|---|
| Source type | other/group (the two other real participants in the three-person group; their trial-wise selections) and world (monetary payoffs of both options, revealed after choice) [social and non-social] |
| Source content | action/policy (which option each of the two others selected, giving alignment with 2, 1 or 0 others); (non-social): outcome (monetary payoff of both options) [social] |
| Target type | world (the gambling options / abstract shapes, and the contextual background colors) [non-social] |
| Target content | stimulus value / action value (monetary value V^\$ of each option, plus a separate copying value V^C tracking how often others chose it; in the social-reward alternative, consensus enters the same value as a surrogate reward) [non-social] |

## Algorithmic level

**Winning model:** Imitation model: V(s) <- V(s) + alpha[\$(s') - V^\$(s)] + beta[c(s') - V^C(s)]; UCB1 exploration term added to values; softmax with noise tau. Three free parameters (alpha, beta, tau).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule error-driven learning with a UCB1 exploration bonus and softmax choice

**Class:** prediction error learning with parallel action copying (imitation); alternatives: social-reward surrogate (consensus as reward) and monetary-only learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Imitation model (winner), mean best-fitting values Study 1: alpha = 0.05 (monetary learning rate), beta [S] = 0.13 (action-copying learning rate), tau = 1.14 (softmax noise). Social reward model: alpha = 0.06, gamma [S] = 0.08 (subjective utility of conformity), tau = 1.11. Hybrid: alpha = 0.06, beta [S] = 0.09, gamma [S] = 0.07, tau = 1.17. Baseline: alpha = 0.06, tau = 1.10. A UCB1 term is added to value estimates; whether it carries a free parameter is not stated.

**Update rule (LLM generated):**

```text
Section 2.1.3 'Computational Modeling and Statistical Analyses', Equations (1)-(3). The text layer flattens sub/superscripts; as printed: (1) 'V s ← V s α $ s ′ − V s $' [baseline, monetary only]; (2) 'V s ← V s + α $ s ′ + γ c s ′ − V s' [social reward learner]; (3) 'V s ← V s + α $ s ′ − V s $ + β c s ′ − V s C' [imitation model, the winner]. Reconstructed with the lost brackets: V(s) ← V(s) + α[$(s′) − V^$(s)] + β[c(s′) − V^C(s)], 'where V(s) is the value estimate for stimulus, s (i.e., a gambling option or background color), α is a learning rate parameter and $(s′) is the monetary payoff paired with option s' and 'β is a learning rate parameter for action copying'. 'We added a UCB1 term to value estimates to account for different event frequencies... and the resulting value was passed to a softmax rule with a free noise parameter, τ.'
```

**Social term (LLM generated):**

```text
'+ β [c(s′) − V^C(s)]' in Equation (3): 'β is a learning rate parameter for action copying'; c(s′) 'is the conformity outcome, reflecting alignment with 2, 1, or 0 other players' (defined at Equation (2)). In the losing social-reward model the social variable instead enters the reward term as '+ γ c(s′)', 'where γ is a free parameter estimating the subjective utility of conformity'.
```

**Social parameter(s):** beta [S]: learning rate for action copying, i.e. the rate at which a separate copying value V^C(s) is updated toward the observed consensus outcome c(s') (alignment of the option with 0, 1 or 2 other players); this term drives conformity without treating consensus as reward. gamma [S] (social reward model / hybrid): subjective utility of conformity, scaling consensus as a surrogate reward added to the monetary payoff.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Baseline (monetary only) | Rescorla-Wagner delta rule + UCB1 + softmax | 2 | AIC |
| Social reward learner | Rescorla-Wagner delta rule + UCB1 + softmax | 3 | AIC |
| Imitation model (winner) | Rescorla-Wagner delta rule + UCB1 + softmax | 3 | AIC |
| Hybrid (social reward + imitation) | Rescorla-Wagner delta rule + UCB1 + softmax | 4 | AIC |

**Comparison metric:** AIC (per participant; mean AIC compared across models with paired t-tests in Study 1 and a mixed group x model ANOVA plus paired t-tests in Study 2; also count of participants with lower AIC for imitation than hybrid)

**Fitting method:** individual-level-fit (maximum likelihood; negative log likelihood minimized per participant)

**Fitted data:** choice behavior (gambling and transfer trial selections; the value representations cover gambling options and background colors)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (online behavioral study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, Prolific; real-time multi-participant groups; computational modeling)

**Population:** healthy adults (general population, Prolific, United States) (adults 19-68 years (M = 33.2, SD = 10.9))

**Sample size:** N = 120 recruited (58 female; M age = 33.2, SD = 10.9, range 19-68; 63.4% White, 15.1% Black, 10% Asian, 6.7% mixed, 4.2% other), 1 excluded for 97% same-key responses, N = 119 analyzed (stay-probability analyses use df = 110/107, i.e. fewer participants, reason not stated)

**Publication type:** peer-reviewed journal article (Brain and Behavior, Wiley; open access, PMC version read)

**Preregistered:** No (Disclosure statement: 'No aspects of the study were preregistered')

**Code / repository:** not reported

**Limitations (from the paper):**

- One limitation of these results is that monetary reinforcement of contextual features was assessed using evaluative judgments only, whereas social reinforcement, pivotal for ruling out a social reward surrogate, was assessed using both evaluative judgments and transfer trials during gambling
- another potential weakness of Study 1 is that it may be lacking conditions that are necessary for conformity to become rewarding
- our study restricted social interactions to the computer screen
- it may be argued that our approach removes the social pressure necessary for group alignment to elicit a hedonic reward signal
- further work is needed to address limitations of the current paradigm, including the lack of in-person contact, small group size, and absence of punishing decision outcomes (e.g., large monetary losses)
- the intrinsic utility of 'being right' was not explicitly addressed here
- these findings do not categorically rule out a role of social reward in normative conformity

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested n_params (MEDIUM: counts inferred from the equations and Table 1; whether the UCB1 term adds a free parameter is not stated); winning_model formula (MEDIUM: equations 1-3 are garbled in the text conversion, e.g. the '+' and brackets are missing in Eq. 1, reconstructed from the surrounding prose and Eq. 2/3; the hybrid equation is described in words only); learning_mode_description target content (MEDIUM: the model represents option values, which combine a monetary value and a copying value, so the target is coded as non-social stimulus/action value); wc_rule3 (MEDIUM: simulated learners generated model predictions in Fig. 2C-H and parameter recovery used random parameters, but the text does not say the predictions were generated before fitting); wc_rule8 (MEDIUM: simulated choice proportions are plotted against behavior, but it is not stated whether these used the fitted parameters); sample_size (MEDIUM: df = 110 for stay analyses vs N = 119 analyzed, unexplained); effect_size for the transfer ANOVA in Study 2 labeled 'd = 0.10' for an F test, probably partial eta-squared (LOW)

---

Study ID `7ca91b5ba17a493d7_s1` · [Open this study on the review website](../index.html#paper/mauter2026a)
