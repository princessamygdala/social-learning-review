# Mauter et al. (2026), Study 2 of 2

**Reward and Imitation in Social Conformity**

Mauter, G., & Liljeholm, M. (2026). Reward and imitation in social conformity. Brain and Behavior, 16(7), e71607. https://doi.org/10.1002/brb3.71607

2026 · peer-reviewed journal article (Brain and Behavior, Wiley; open access, PMC version read) · [DOI: 10.1002/brb3.71607](https://doi.org/10.1002/brb3.71607)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](mauter2026a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether a prosocial framing of the same three-person gambling task, in which all earnings go to a charity and peer pressure should be stronger, makes majority alignment rewarding and so shifts the evidence from the imitation account toward the conformity-as-reward account.

**Study focus (LLM generated):** social conformity / social influence learning: whether normative conformity in a real-time three-person gambling task is driven by a hedonic social-reward signal (consensus as surrogate reward that should transfer to incidental contextual stimuli) or by a non-hedonic action-copying (imitation) algorithm operating alongside monetary reward learning

**Task description:** Same real-time three-person gambling task as Study 1 (repeated choices between abstract shapes from the same monetary distribution, followed by display of the two others' choices, both payoffs and a condition-specific background color, with feedback-free transfer trials and pre/post color ratings), with participants randomly assigned to a replication group whose bonus they kept or a prosocial group told that all earnings would be donated to a charity they chose from a 40-item list after the task. Background colors for partial-consensus conditions were now fully counterbalanced across conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group (two real co-participants; their trial-wise selections, giving consensus with 0, 1 or 2 others) and world (monetary payoffs of both options after each choice) |
| Target (learns about) | world; value of the gambling options (abstract shapes) and of incidental background colors: monetary value plus a separate copying value that tracks how often others chose each option |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (monetary learning rate), β (action-copying learning rate), τ (softmax noise) |
| Y, fit to | choice behavior (gambling and transfer trial selections; the value representations cover gambling options and background colors) |

## Computational level

**Players:** Multi-agent (triad of real participants choosing independently in parallel; symmetric roles; no deception); two between-subjects groups (replication vs prosocial/charity framing)

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Affective, moral and prosocial learning; Conformity and majority influence; Imitation; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Predicting the monetary payoff of each gambling option, tracked by the value estimate V(s) for shapes from high versus low reward distributions.
- Evaluation: Evaluating the acquired value/pleasantness of background colors paired with consensus versus dissent and with win versus loss outcomes (pleasantness change and feedback-free transfer preferences), in the replication and charity groups.
- Action / policy: Acquiring a copying value that tracks how often the other two players selected each option (imitation model with learning rate beta), producing a tendency to repeat the majority's choice even after a loss.

**Partner type:** human (Two real co-participants matched in real time on Prolific into groups of three; no deception.)

**Setting:** online

**Stimuli:** abstract black-and-white shapes (6; two reward distributions, high M = \$4.5 +/- 1.5, low M = \$2.0 +/- 1.5), participant avatars with self-chosen player names, monetary payoffs, six background colors as contextual stimuli, novel shapes on transfer trials

### Main results and effect sizes

- Model comparison (mixed ANOVA on AIC): main effect of model (F(3,714) = 42.64), no effect of group (replication vs prosocial) and no interaction; imitation model had lower AIC than social reward (d = -0.51, 95% CI [-12.35, -7.38]) and baseline (d = -0.52, 95% CI [-12.87, -7.78]) models; the hybrid model had significantly higher AIC than imitation (d = -0.13, 95% CI [-2.73, -0.07]); imitation lower AIC than hybrid in 190/240 participants
- Parameter recovery excellent (r > 0.93); mean best-fitting imitation parameters: replication alpha = 0.04, beta = 0.17, tau = 1.06; prosocial alpha = 0.04, beta = 0.14, tau = 1.10; imitation weighted more than social reward in the hybrid (replication beta = 0.15 vs gamma = 0.10; prosocial beta = 0.11 vs gamma = 0.06)
- Transfer trials: no preference for consensus-paired over dissent-paired colors in win or loss conditions; preference for win-paired over loss-paired colors emerged only for dissent trials (d = 0.17, 95% CI [0.01, 0.09]), not for consensus trials; strongest transfer for high vs low reward distribution shapes (F(2,238) = 26.37, reported 'd = 0.10', likely partial eta-squared), no group effect or interaction
- Pleasantness ratings: in the replication group acquired color affect again depended on monetary outcome only; in the charity group ratings varied consistently with neither monetary nor social outcome, giving a just-significant payoff x group interaction (partial eta-squared = 0.02); no other effects
- Stay probabilities as a function of consensus and payoff are shown in Figure 4 for both groups ('apparent conformity in gambling decisions'), but inferential statistics for the Study 2 stay-probability planned comparison are not reported in the text

**Effect sizes:**

- Cohen's d: AIC imitation vs social reward -0.51; imitation vs baseline -0.52; imitation vs hybrid -0.13; win vs loss color preference on dissent trials 0.17. Partial eta-squared: payoff x group interaction on color rating change 0.02; reward-distribution transfer effect reported as 'd = 0.10' for an F test (probably partial eta-squared). Only F/t statistics for the model main effect; non-significant consensus effects without effect sizes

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

- Imitation model (winner), mean best-fitting values: replication group alpha = 0.04, beta [S] = 0.17, tau = 1.06; prosocial group alpha = 0.04, beta [S] = 0.14, tau = 1.10. Social reward model: replication alpha = 0.06, gamma [S] = 0.15, tau = 1.06; prosocial alpha = 0.05, gamma [S] = 0.08, tau = 1.07. Hybrid: replication alpha = 0.06, beta = 0.15, gamma = 0.10, tau = 1.07; prosocial alpha = 0.05, beta = 0.11, gamma = 0.06, tau = 1.09. Baseline: replication alpha = 0.05, tau = 1.05; prosocial alpha = 0.04, tau = 1.06. UCB1 term added to values; free-parameter status not stated.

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

**Population:** healthy adults (general population, Prolific, United States) (adults 19-74 years (replication M = 41.7, SD = 11.2, range 20-74; prosocial M = 41, SD = 10.1, range 19-65))

**Sample size:** N = 240, randomly assigned to a replication group (n = 120; 63 female; M age = 41.7, SD = 11.2, range 20-74; 71% White, 6.7% Black, 9.2% Asian, 5.8% mixed, 7.5% other) and a prosocial/charity group (n = 120; 51 female; M age = 41, SD = 10.1, range 19-65; 69.1% White, 7.5% Black, 9.2% Asian, 6.7% mixed, 7.5% other); no exclusions; group sizes of 120 inferred from 'set to match Study 1' and df = 238

**Publication type:** peer-reviewed journal article (Brain and Behavior, Wiley; open access, PMC version read)

**Preregistered:** No (Disclosure statement: 'No aspects of the study were preregistered')

**Code / repository:** not reported

**Limitations (from the paper):**

- our study restricted social interactions to the computer screen, with participants making initial judgments that could be revised following a subsequently revealed social norm
- it may be argued that our approach removes the social pressure necessary for group alignment to elicit a hedonic reward signal
- these findings do not categorically rule out a role of social reward in normative conformity
- the intrinsic utility of 'being right' was not explicitly addressed here
- further work is needed to address limitations of the current paradigm, including the lack of in-person contact, small group size, and absence of punishing decision outcomes (e.g., large monetary losses)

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

- all_models_tested n_params (MEDIUM: inferred from equations; UCB1 free-parameter status not stated); winning_model formula (MEDIUM: equations garbled in text conversion and reconstructed; hybrid equation given in words only); sample_size group n (MEDIUM: 120 per group inferred from df and 'set to match Study 1', not stated directly); main_result stay probability (MEDIUM: Study 2 conformity effect shown only in Figure 4, no statistics); effect_size 'd = 0.10' for the F test (LOW: probably partial eta-squared mislabeled); wc_rule3 and wc_rule8 (MEDIUM: as in Study 1, simulation timing and use of fitted parameters not stated; Study 2 reports no new simulations beyond parameter recovery); learning_mode_description target content (MEDIUM: option value combines monetary and copying components, coded as non-social stimulus/action value)

---

Study ID `7ca91b5ba17a493d7_s2` · [Open this study on the review website](../index.html#paper/mauter2026b)
