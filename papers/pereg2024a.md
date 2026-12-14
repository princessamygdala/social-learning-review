# Pereg et al. (2024)

**Disentangling the contribution of individual and social learning processes in human advice-taking behavior**

Pereg, M., Hertz, U., Ben-Artzi, I., & Shahar, N. (2024). Disentangling the contribution of individual and social learning processes in human advice-taking behavior. npj Science of Learning, 9, 4. https://doi.org/10.1038/s41539-024-00214-0

2024 · peer-reviewed journal · [DOI: 10.1038/s41539-024-00214-0](https://doi.org/10.1038/s41539-024-00214-0)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether social learning from advice makes a distinct contribution to choice behavior, separable into informed advice-taking (learning the value of following advice) and non-informed advice-taking (a constant bias to follow advice), independent of simultaneous individual trial-and-error learning.

**Study focus (LLM generated):** Learning from advice: disentangling individual (trial-and-error) learning from two dissociable advice-taking processes, informed advice-taking (learning the value of following a particular virtual teacher from outcome history) and non-informed advice-taking (a fixed bias to comply with advice irrespective of outcome history), within a single reinforcement learning task

**Task description:** Participants completed a four-card multi-armed bandit ('student-teacher task') in which two of four cards were offered per trial and each card paid \$0 or \$1 according to a drifting reward probability. On 60% of trials the choice of a virtual teacher avatar (a computer agent with noisy access to the cards' true expected values) was revealed next to one card, while on the remaining trials the teacher's choice was generated but concealed, so that advice-following could be measured against a same-trial individual-learning baseline.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: own reward outcomes on the chosen card (non-social, self/world) and a virtual teacher's recommended card (social, other) |
| Target (learns about) | Joint: the cards' drifting reward values (non-social, world) and the value of following this teacher's advice, which tracks teacher accuracy (social, other) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate for card values and advice value), β (softmax inverse temperature), ω (weight of individually learned card value vs informed advice value), φ (fixed additive advice bias) |
| Y, fit to | choice behavior (trial-by-trial card choices; 140 participants, mean 749 usable trials each, 104,918 observations total) |

## Computational level

**Players:** Single agent (participant), dyadic with a non-human advisor (one virtual teacher avatar per block; 3 blocks per session, 2 sessions, so 6 teachers per participant). Participants were explicitly told the teachers were virtual and designed by the experimenter; no deception was used.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Source credibility and expertise; Individual versus social learning trade-off; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the reward value of each card (Q-values updated by prediction error under drifting reward probabilities) and the value of following the current teacher's advice (Q_follow_advice updated from outcomes after following advice).
- Evaluation: Evaluating the teacher: the informed advice-taking component assigns value to following this teacher as a function of their accuracy over the block's reward history.
- Action / policy: Choosing which of the two offered cards to take on each trial, arbitrating between individually learned card values, the learned value of following advice, and a fixed bias to comply with revealed advice (Qnet softmax).

**Partner type:** artificial (Virtual teacher avatars (one per block, six per participant across two sessions) that chose a card each trial by a noisy softmax over the cards' true expected values (mean accuracy 63%, range 53-77%); participants were told the teachers were virtual and designed by the experimenter, no deception.)

**Setting:** online

**Stimuli:** Four abstract playing-card stimuli (replaced each block), teacher avatars illustrated as small faces, a red X next to the unadvised card for perceptual balance, and binary monetary reward feedback (\$0/\$1)

### Main results and effect sizes

- Reveal effect: coherence with the teacher's choice was 66% on revealed-advice trials vs 48% on concealed-advice trials; posterior median population difference 0.29 (HDI89 = 0.25 to 0.33, pd ~100%, log-odds scale)
- Test-retest reliability of the reveal effect across two adjacent-day sessions: posterior median r = 0.73 (HDI89 = 0.64 to 0.81)
- Model comparison (leave-one-block-out elpd, differences from winning Model 5): null/individual-learning-only model -4147.2 (SE 88.4); Model 2 fixed non-informed bias -514.1 (SE 33.4); Model 2b dynamic non-informed bias -512.3 (SE 33.3); Model 3 informed advice-taking -701.3 (SE 48.8); Model 4 moderated informed advice-taking -490.7 (SE 47.0). Model 5, combining individual learning, informed and non-informed advice-taking, won.
- Winning-model parameters: omega ~0.70 (weight on individually learned card value vs value of following advice) and phi ~0.2 (fixed advice-following bias); posterior medians for alpha and beta are shown only as distributions in Fig. 3a/b and are not given numerically
- Model-generated vs empirical reveal effect across participants: Pearson r = 0.83 (CI89 = 0.77 to 0.86, pd ~100%)
- Non-informed signature (reveal effect computed from only the first revealed and first concealed trial of each block, before any teacher experience): empirical median 0.64 (CI89 = 0.555 to 0.73, pd ~100%); reproduced by the non-informed-only simulation (median 0.20, CI89 = 0.12 to 0.28, pd ~100%) but not by the informed-only simulation (median -0.03, CI89 = -0.0555 to 0.11, pd = 74.40%)
- Informed signature (previous outcome x advice presentation interaction on coherence-repeat rate): empirical median 0.05 (CI89 = 0.03 to 0.07, pd ~100%); reproduced by the informed-only simulation (median 0.03, CI89 = 0.01 to 0.0 [upper bound appears mistyped in the article], pd = 99.85%) but not by the non-informed-only simulation (median 0.01, CI89 = 0 to 0.03, pd = 91.55%)
- Supplement sanity check: teacher accuracy (drifting teacher beta) predicted the model's latent delta-Q for following advice (median 0.02, CI95 = 0.02 to 0.02, pd ~100%)
- Supplement, social vs non-social framing (aggregating this study with the lottery-wheel control study, see row 2): Study x Reveal interaction posterior median +0.11 (HDI89 = 0.02 to 0.20, pd = 96.96%, log scale)

**Effect sizes:**

- Reveal effect (revealed - concealed), posterior median 0.29 on log-odds scale, HDI89 0.25 to 0.33, pd ~100%; raw coherence 66% vs 48%. Test-retest r = 0.73 (HDI89 0.64 to 0.81). Empirical-vs-simulated reveal effect Pearson r = 0.83 (CI89 0.77 to 0.86). Model comparison elpd differences vs winning model: -4147.2 (88.4), -514.1 (33.4), -512.3 (33.3), -701.3 (48.8), -490.7 (47.0). Non-informed signature: empirical 0.64 (CI89 0.555-0.73), non-informed simulation 0.20 (CI89 0.12-0.28), informed simulation -0.03 (CI89 -0.0555 to 0.11). Informed signature interaction: empirical 0.05 (CI89 0.03-0.07), informed simulation 0.03, non-informed simulation 0.01 (CI89 0 to 0.03). Winning-model fitted values omega ~0.70, phi ~0.2. No standardized d or eta-squared are reported; the paper reports Bayesian posterior medians with 89% HDIs and probability of direction throughout. No p-values are reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | non-social = self (own chosen-card outcomes); social = other (virtual teacher who recommends a card on 60% of trials) [**joint**] |
| Source content | non-social = outcome (binary monetary reward, \$0/\$1, on the chosen card); social = action/policy (the teacher's recommended card, revealed by the avatar appearing next to it) [**joint**] |
| Target type | non-social = world (the four cards' drifting reward probabilities); social = other (the teacher, whose current accuracy is tracked as the value of following advice; the supplement shows Q_follow_advice rises with teacher accuracy) [**joint**] |
| Target content | non-social = outcome/stimulus value (expected reward of each card, Q_chosen_card); social = action/policy value (Q_follow_advice, the value of the policy 'comply with this teacher', plus a fixed non-informed compliance bias phi) [**joint**] |

## Algorithmic level

**Winning model:** Model 5: Q-learning with individual card values plus an informed advice value and a fixed advice bias. delta_chosen_card = reward - Q_chosen_card; Q_chosen_card = Q_chosen_card + alpha * delta_chosen_card; delta_follow_advice = reward - Q_follow_advice; Q_follow_advice = Q_follow_advice + alpha * delta_follow_advice; Qnet_advised_card = omega * Q_advised_card + (1 - omega) * Q_follow_advice + phi; choice via softmax p(choice) = exp(beta * Qnet_chosen) / sum_i exp(beta * Qnet_i). Four population-level free parameters (alpha, beta, omega, phi); fitted omega ~0.70, phi ~0.2.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax choice, estimated hierarchically in a Bayesian framework (Stan/brms)

**Class:** Prediction error learning with weighted integration of two value streams plus an additive fixed choice bias

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha: single learning rate applied to BOTH the chosen card's value and the value of following advice (posterior distribution shown in Fig. 3a; numeric median not reported in text); beta: softmax inverse temperature / inverse noise parameter (Fig. 3b; numeric median not reported in text); omega [S]: weight on individually learned card value versus the informed advice value, fitted ~0.70 (omega = 1 means pure individual learning, omega = 0 means pure informed advice-taking, so the social weight is 1 - omega ~ 0.30); phi [S]: fixed additive value bonus for the advised card capturing non-informed advice compliance, fitted ~0.2. In the parameter recovery simulation, alpha and omega were constrained to 0-1 by a logit link, beta constrained positive by an exponential link, and phi constrained to -1 to 1 by a scaled logit link.

**Update rule (LLM generated):**

```text
δ_chosen card = (reward − Q_chosen card) (1); Q_chosen card = Q_chosen card + α · δ_chosen card (2); δ_follow advice = (reward − Q_follow advice) (7); Q_follow advice = Q_follow advice + α · δ_follow advice (8); Model 5: Qnet_advised card = ω · Q_advised card + (1 − ω) · Q_follow advice + φ (11); softmax p(choice) = exp(β · Qnet_chosen) / Σ exp(β · Qnet) (6) (Results, 'Computational modeling', Models 1-5, pp. 4-6)
```

**Social term (LLM generated):**

```text
Qnet_advised card = ω · Q_advised card + (1 − ω) · Q_follow advice + φ (Eq. 11): (1 − ω) weights the value of following this teacher's advice, itself updated by δ_follow advice = reward − Q_follow advice (Eqs. 7-8), and φ is the fixed bias toward the advised card (Results, Model 5)
```

**Social parameter(s):** omega [S] (informed advice-taking weight): arbitrates between the individually learned card value and Q_follow_advice, the value of complying with this particular teacher, which is itself updated by a reward prediction error and which the supplement shows tracks the teacher's drifting accuracy; fitted ~0.70, so roughly 30% of the decision value on advised trials comes from the socially informed stream. phi [S] (non-informed advice-taking bias): a fixed value bonus added to whichever card the teacher recommends, independent of choice and outcome history, fitted ~0.2 and interpreted by the authors as normative compliance or epistemic trust. Note that the learning rate alpha is NOT social-specific: the same alpha updates card values and advice value, so the model cannot speak to differential social vs non-social learning rates.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (null model, individual learning only) | Q-learning (Rescorla-Wagner delta rule) + softmax | 2 | elpd difference from winning model = -4147.2 (SE 88.4) |
| Model 2 (fixed non-informed advice-taking) | Q-learning + fixed additive advice bias phi + softmax | 3 | elpd difference = -514.1 (SE 33.4) |
| Model 2b (dynamic non-informed advice-taking; bias scales with \|delta Q_cards\|) | Q-learning + difficulty-modulated advice bias (phi_intercept, phi_slope) + softmax | 4 | elpd difference = -512.3 (SE 33.3); reported in Supplementary Information only |
| Model 3 (informed advice-taking) | Q-learning over cards and over following advice, combined by omega + softmax | 3 | elpd difference = -701.3 (SE 48.8) |
| Model 4 (moderated informed advice-taking; advice update scaled by \|delta_chosen_card\|) | Q-learning with prediction-error-moderated advice value update + softmax | 3 | elpd difference = -490.7 (SE 47.0) |
| Model 5 (informed and non-informed advice-taking; WINNING MODEL) | Q-learning over cards and over following advice combined by omega, plus fixed bias phi + softmax | 4 | winning model by leave-one-block-out elpd |

**Comparison metric:** Expected log predictive density (elpd) differences with standard errors, computed by leave-one-block-out cross-validation using the R 'loo' package; an elpd difference larger than 4 and at least twice its standard error was treated as substantial evidence

**Fitting method:** group-level-fit and individual-level-fit (hierarchical Bayesian estimation with population-level fixed effects and individual-level random effects, sampled in Stan via brms/rstan with weakly informative priors; convergence checked by trace plots, pairs plots and R-hat)

**Fitted data:** choice behavior (trial-by-trial card choices; 140 participants, mean 749 usable trials each, 104,918 observations total)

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The key behavioral contrast is revealed-advice vs concealed-advice trials (the 'reveal effect'), plus previous outcome (rewarded vs unrewarded) x advice presentation on coherence-repeat rate.

**Key regions:** N/A (no neuroimaging; online behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, Prolific; two sessions on adjacent days)

**Population:** healthy adults, general population, recruited online via Prolific (18 to 46 years (mean 26.63))

**Sample size:** N=153 final sample reported in Participants (166 completed Session 1, 153 completed Session 2; mean age 26.63, range 18-46; 90 men, 59 women, 4 other gender identification). After preprocessing, 13 participants with more than 25% trials excluded for fast/slow reaction times were removed, leaving N=140 with an average of 749 trials each (104,918 observations) for the Bayesian modeling. Trials with RT <200 ms or >4000 ms were dropped (3.75% of trials); 0 participants met the key-repetition exclusion criterion.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The first involves a broad question regarding the 'social' nature of the task, given that participants were not deceived to think that an online human agent was behind the virtual teachers
- more studies should be designed to directly examine this question, perhaps as a matter of different social framings, ranging from overtly non-social to the presence of another peer that provides advice
- the results gained in the current study do not necessarily expand to other forms of social learning that were not explicitly examined here (e.g., observational learning)
- it is possible that a different (perhaps weaker) bias towards following advice would have been found with a different design in which the learning demands were lower
- two methodological limitations concern the experimental design and the computational modeling approach: the blocks needed to include a rather large number of trials that will enable a reliable measure, and the current study was mostly designed to allow a reliable measure of the interaction with the teachers, rather than testing whether there were major alterations in the participants' responses to the teacher's advice, an issue that should be further tested in future studies with a more deliberate experimental design
- regarding the computational modeling approach, we exclusively examined a prediction-error-based reinforcement learning model to elucidate the learning processes, and it is important to acknowledge the existence of alternative decision-making frameworks that were not explored in this study (active inference, forward models)
- it is of course possible that a more complex mixture process takes place during this type of learning, for example the moderated informed advice-taking mechanism described in Model 4 might even further improve the predictive accuracy of the empirical data if combined within a mixture model.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM. Numeric posterior medians for alpha and beta are not reported anywhere in the main text or supplement (only the posterior distributions in Fig. 3a/b); omega ~0.70 and phi ~0.2 are the only numeric fitted values given, and only approximately. | winning_model: MEDIUM. Eq. 11 gives Qnet only for the advised card; the unadvised-card equation for Model 5 is not written out in the paper, so the transcription of the full winning model relies on combining Eqs. 5, 6, 9 and 11. | all_models_tested n_params: HIGH for Models 1, 2, 3, 4 and 2b (explicitly stated); HIGH for Model 5 (alpha, beta, omega, phi are each explicitly named as its components). | wc_rule3: MEDIUM. Simulation is clearly reported (200 agents for parameter recovery, plus lesioned simulations for behavioral signatures) but the paper does not state that simulation preceded fitting the real data. | wc_rule8: MEDIUM. Methods state 'We further conducted posterior predictive checks to establish the conclusions arising from our model comparison results (Supplementary Information)', and Fig. 2a plots mean posterior predictions against empirical coherence while Fig. 3e correlates simulated with empirical reveal effects (r = 0.83); however, the Supplementary Information text I read contains no separate posterior predictive check section. | ecological_validity: MEDIUM, an assessment rather than a stated claim. | outcome_modality: HIGH for monetary (\$0/\$1 per trial converted to a bonus of up to GBP 1.5). | population_age_range: HIGH for the main study (18-46 stated).

---

Study ID `36b36cce985333aa7_s1` · [Open this study on the review website](../index.html#paper/pereg2024a)
