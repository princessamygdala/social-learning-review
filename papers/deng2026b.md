# Deng et al. (2026), Study 2 of 2

**Linking compromise and responsibility attribution to risky decision-making in dyadic foraging (Confirmatory study)**

Deng, W., Garg, K., & Mobbs, D. (2026). Linking compromise and responsibility attribution to risky decision-making in dyadic foraging. Proceedings of the National Academy of Sciences, 123(27), e2602570123. https://doi.org/10.1073/pnas.2602570123

2026 · peer-reviewed journal · [DOI: 10.1073/pnas.2602570123](https://doi.org/10.1073/pnas.2602570123)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Studies in this paper: [Study 1](deng2026a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Compromise and responsibility attribution during jointly controlled risky decision-making. Two people with independently measured risk preferences jointly choose how close to approach a predator, with the joint outcome determined by the midpoint of their two choices, and after every outcome divide credit or blame between themselves and their partner. The computational question is whether convergence of risk preferences in the dyad arises from better environmental learning, from a global shift in risk attitude, or from trial-by-trial integration of the partner's predicted choice into one's own value function; the metacognitive question is how credit and blame are assigned for an outcome that neither party produced alone, and how those attributions relate to the willingness to compromise. This row is the confirmatory study, which tested the predictions preregistered on the basis of the exploratory sample, in an independent and roughly twice as large sample.

**Task description:** Participants foraged alone for 120 trials on a nine-square grid where squares nearer a predator carried exponentially larger rewards and a higher, unknown chance of capture, establishing each person's baseline risk preference, and were then randomly paired with another online participant for 60 dyadic trials. On each dyadic trial both partners first predicted where the other would move, then independently chose a location; both avatars moved to the midpoint of the two choices, the predator attacked or not based on the risk at that midpoint, and each partner then privately divided credit (after a harvest) or blame (after a capture) between self and partner.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: the world (predator attack or non-attack at the jointly determined midpoint location) and the other (the partner's revealed choice each trial and their trial-to-trial movement toward or away from the participant). |
| Target (learns about) | Joint: the world (the latent safety of each of the nine locations, generalized across locations), the other (the partner's next choice and underlying risk preference) and the self (one's own share of responsibility for the joint outcome, and one's own risk policy). |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | w |
| Y, fit to | Choice behavior: the participant's foraging location (1 of 9) on each of the 120 individual-phase and 60 dyadic-phase trials. The participant's reported prediction of the partner's next location was used as an input to the winning model and was separately modeled as a dependent variable in the partner-prediction model comparison. Response times and responsibility attributions were analyzed by regression but were not fitted by the choice model. |

## Computational level

**Players:** Multi-agent (dyad), symmetric: two real, anonymous online participants with equal and simultaneous control over a joint outcome defined as the midpoint of their two choices. Each participant is both an actor and a target of the other's responsibility attributions. No communication of any kind was possible.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Uncertainty and change; Collective foraging and resource sharing; Cooperation, collaboration and coordination; Reciprocity; Credit assignment in social settings; Preference learning; Uncertainty and change

**Agent goal:**

- Prediction: Explicitly predicting, before each dyadic trial, which of the nine locations the partner would move to; prediction error against the partner's actual step was measured (median absolute error about 1.3 steps).
- Inference: Inferring the partner's underlying risk preference from their revealed choices, and inferring who caused the shared outcome when dividing credit or blame between self and partner.
- Evaluation: Valuing the nine foraging locations under risk (reward magnitude against capture probability), and evaluating self versus partner contribution on the five-point credit/blame scale after every outcome.
- Action / policy: Choosing how far forward to move on each trial given that the joint outcome is the midpoint of the two choices; the winning model selects that step from a weighted mixture of own and partner location values, Q = w*Q_partner + (1-w)*Q_self, with w > 0 compromise and w < 0 counteraction.

**Partner type:** human (Each participant was randomly paired with another real, anonymous Prolific participant for the dyadic phase; the two played live, their chosen locations were revealed to each other after every trial, and trial onsets were synchronized between them.)

**Setting:** online

**Stimuli:** A one-dimensional nine-square virtual foraging grid with an avatar and a predator; two predators distinguished by color with counterbalanced color-predator mappings and differing overall attack probabilities; numeric rewards increasing exponentially with proximity to the predator and a fixed 10-point capture loss; the partner's avatar and revealed choice; a five-point credit/blame allocation scale from 'completely self' to 'completely partner'; and post-task questionnaires (IUS, STAI-T, SVO, partner preference rating).

### Main results and effect sizes

- Risk preferences converged in the dyadic phase: risk-averse members moved to riskier locations (t_rel = 6.33) and risk-prone members to less risky locations (t_rel = -9.09) relative to their own individual phase.
- Participants earned more in the dyadic than the individual phase (t_rel = 5.94), with no systematic reward improvement over the last 60 individual trials (beta = -0.04).
- Reward gain: main effect of compromise beta = 0.51 +/- 0.15, main effect of self-partner risk difference beta = -0.63 +/- 0.10, interaction beta = -0.33 +/- 0.06, replicating that compromise paid off only for the more risk-averse member.
- Trial-by-trial step changes were negatively related to self-partner distance (beta = -0.36 +/- 0.03) and to the partner's previous step change (beta = -0.14 +/- 0.03); participants moved forward after wins (beta = 0.16 +/- 0.01) and backward after losses (beta = -0.35 +/- 0.02), with no distance-by-outcome interaction (beta = -0.03 +/- 0.02).
- Partner predictions were accurate (median absolute prediction error 1.3 steps, IQR [0.8, 1.9]) and response times increased with self-prediction discrepancy (beta = 0.022 +/- 0.004).
- Model comparison replicated: the other-regarding preference model fitted better than the as-if-individual and social-influence models on BIC and mean squared error.
- Responsibility attribution: more forward participants took more responsibility (beta = 0.04 +/- 0.00); more credit was taken for wins than blame for losses (beta_captured = -0.05 +/- 0.01); the bias was stronger at safer locations (interaction beta = 0.03 +/- 0.00); and disagreement between partners was greater after captures than harvests (t_ind = 8.27).
- Lower social value orientation (more prosocial) was associated with less self-attributed blame (r = 0.14) and more self-attributed credit (r = -0.3).
- Egocentric bias correlated negatively with the fitted compromise weight w after controlling for average self-partner distance (partial r = -0.12) and was unrelated to the partner's w (r = -0.01).
- The compromise weight w did not differ between the risk-averse and risk-prone member of a dyad (t_ind = -0.75); unlike the exploratory sample, w was associated with social value orientation here.
- Dyadic coordination clusters: risk-increase N = 106, risk-decrease N = 149, risk-converge N = 210, risk-diverge N = 40. Dyads with higher average baseline risk reduced their risk-taking (t_ind = 7.54); converging dyads had lower baseline risk than diverging dyads (t_ind = -2.18); dyads with larger baseline risk differences converged or diverged rather than moving together (t_ind = -6.27); and diverging dyads showed the highest egocentric bias.
- Social value of compromise: partner preference ratings correlated negatively with self-partner foraging distance (r = -0.19), and participants who compromised more received more credit and less blame from their partners (r = 0.21).
- Supplement: intolerance of uncertainty was uncorrelated with individual-phase riskiness (r = -0.03) but correlated with relative position within the dyad (r = -0.11); absolute partner-prediction error correlated with egocentric bias (partial r = 0.17) and negatively with w (partial r = -0.25), both of which were not significant in the exploratory sample.
- Supplement, model variants: among nine variants crossing three sources of partner information with three learning-rate schedules, the variant using participants' own reported partner predictions with a power-law decaying learning rate had the lowest mean BIC; it did not differ from the linear-decay variant but beat all rolling-average and model-derived-prediction variants and the flat-learning-rate variant. Estimates of w correlated at r > 0.50 across all variants.
- Supplement, partner prediction: a standard Rescorla-Wagner model of the partner's step fitted better than difference-based, outcome-based and feature-based alternatives; substituting its simulated predictions into the other-regarding model did not improve the fit over participants' actual reported predictions.

**Effect sizes:**

- Unstandardized hierarchical regression coefficients with standard errors: compromise on reward gain 0.51 +/- 0.15; self-partner risk difference -0.63 +/- 0.10; their interaction -0.33 +/- 0.06; self-partner distance on step change -0.36 +/- 0.03; partner's previous step change -0.14 +/- 0.03; harvest 0.16 +/- 0.01; captured -0.35 +/- 0.02; distance-by-outcome interaction -0.03 +/- 0.02; choice discrepancy on log response time 0.022 +/- 0.004; self-partner distance on self-responsibility 0.04 +/- 0.00; captured on self-responsibility -0.05 +/- 0.01; their interaction 0.03 +/- 0.00; trial effect on individual-phase reward -0.04. Correlations: SVO with self-blame r = 0.14 and with self-credit r = -0.3; egocentric bias with own w (partial) r = -0.12; with partner's w r = -0.01; partner preference rating with self-partner distance r = -0.19; w with credit received from partner r = 0.21; IUS with individual-phase riskiness r = -0.03 and with dyadic relative position r = -0.11; prediction error with egocentric bias (partial) r = 0.17 and with w (partial) r = -0.25; w across the nine model variants all r > 0.50. Descriptive foraging steps: low-threat 4.15 +/- 0.06, high-threat 5.59 +/- 0.08 individually; dyad means 5.46 +/- 0.07 and 4.12 +/- 0.06 (predator labels appear transposed between the two sentences of the figure 1C caption). Median absolute partner prediction error 1.3, IQR [0.8, 1.9]. Test statistics reported without standardized effect sizes: t_rel = 6.33, -9.09, 5.94; t_ind = 8.27, -0.75, 7.54, -2.18, -6.27; F = 0.91. Dyad cluster counts: 106, 149, 210, 40. No Cohen's d, eta-squared, R-squared or Bayes factor is reported anywhere in the article. No p-values reproduced here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (non-social) - the predator's attack or non-attack at the jointly determined location, which is the reinforcement signal for location safety; and other (social) - the partner's revealed foraging choice on each trial, and whether the partner moved toward or away from the participant on the previous trial. [**joint**] |
| Source content | outcome (non-social and jointly produced) - harvest (reward, scaled exponentially with proximity to the predator) or captured (a fixed 10-point loss), determined by the midpoint of both partners' choices so that neither partner's outcome is attributable to them alone; and action/policy (social) - the partner's chosen location and its trial-to-trial change. [**joint**] |
| Target type | world (non-social) - the latent attack probability, and hence safety value, of each of the nine locations, learned by prediction error with distance-weighted generalization to unvisited locations; other (social) - the partner's next choice, tracked by a separate Rescorla-Wagner expectation and elicited as an explicit prediction before each choice; and self (social, metacognitive) - the participant's own share of responsibility for the joint outcome. [**joint**] |
| Target content | state (world state, non-social) - location safety; action/policy (social) - the partner's next foraging step, which enters the participant's own value function through a Gaussian kernel centered on the predicted partner location; and state (mental state, social) - the credit or blame each party deserves, reported on a five-point self-to-partner scale after every trial. [**joint**] |

## Algorithmic level

**Winning model:** Other-regarding preference model: a risk-sensitive reinforcement learning model of individual foraging, extended in the dyadic phase by a weighted mixture of the participant's own value function with a value function centered on their predicted partner location. Individual-phase core: safety values are updated by prediction error at the chosen location and generalized to all other locations with strength decaying in distance, delta_t = O_t - Pi_safety(s, t); Pi_safety(s, t+1) = Pi_safety(s, t) + alpha_t * delta_t; Pi_safety(s', t+1) = Pi_safety(s', t) + alpha_t * delta_t * gamma^|s'-s| for all s' not equal to s. Initial safety values are a linear gradient from 0.1 at the square nearest the predator to 1 at the farthest. The learning rate decays with the number of encounters with a given predator, alpha_t = alpha / sqrt(k). Risk sensitivity: Q_self(s, t) = Pi_safety(s, t) * rewards^theta - (1 - Pi_safety(s, t)) * |loss|^theta, where theta curves the subjective utility function over rewards and losses. Dyadic extension: Q(s, t) = (1 - w) * Q_self(s, t) + w * Q_partner(s_hat_partner, t, s) when w >= 0, and Q(s, t) = (1 - w) * Q_self(s, t) + w * Q_partner(2 * argmax_s Q_self(s, t) - s_hat_partner, t, s) when w < 0. Q_partner is a Gaussian kernel centered on the participant's own reported prediction of the partner's location, exp(-(s - s_hat_partner)^2 / (2 sigma^2)), equal to 1 at the predicted location and falling off with squared distance. w = 0 means the partner is ignored, w = 1 means full alignment with the predicted partner location, and w = -1 means complete counteralignment (attraction to the mirror image of the partner's position reflected around one's own preferred location). The model predicts the participant's choice as the location with the highest Q value. Fitted parameters are w, alpha, gamma and theta; no mean fitted values are reported numerically in the main text or in the readable portion of the SI Appendix.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Risk-sensitive reinforcement learning: prediction-error updating of location safety values with distance-weighted generalization and an encounter-count-decaying learning rate, a power-law subjective utility over rewards and losses, and an argmax choice rule; extended in the dyadic phase by a convex combination of the own-value function with a Gaussian value kernel centered on the predicted partner location. A separate Rescorla-Wagner model tracks the partner's step, and a rule-based (win-stay lose-shift) agent-based model is used for the dyadic coordination simulations.

**Class:** Prediction error learning about environmental risk, combined with other-regarding value integration: the social component is a preference-mixing term rather than a separate learning process, so the model treats compromise as a weighting of one's own against the partner's anticipated preference at the point of valuation. Responsibility attribution is measured but not modeled computationally.

**MB / MF / Bayesian:** MF with a model-based element. Safety learning is a model-free delta rule with function approximation (distance-weighted generalization), but the dyadic term requires an explicit forward prediction of the partner's next action, which the participant reports and the model consumes, so the social component is model-based in the sense of relying on a represented prediction about another agent. The paper does not use the MB/MF vocabulary.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- w [S] - the other-regarding or compromise weight, mixing the participant's own value function with one centered on the predicted partner location; w > 0 is compromise (w = 1 full alignment), w = 0 is indifference to the partner, w < 0 is counteraction (w = -1 complete counteralignment). Searched over [0,1] in the reported grid, with the negative branch defined in the model equations. alpha - initial learning rate for safety-value updating, with an encounter-count decay schedule alpha_t = alpha / sqrt(k); searched over [0,1]. gamma - generalization decay, the strength with which a prediction error at the chosen location propagates to other locations as gamma^|s'-s|; searched over [0,1]. theta - reward/risk sensitivity, the curvature of the subjective utility function over rewards and losses; searched over [0, 1.5]. sigma - the width of the Gaussian kernel defining Q_partner; it appears in the model equations but is not among the four parameters listed in the grid search, and no value is given, so it is presumably fixed. In the alternative social-influence model the extra parameter is Delta, an additive shift in theta capturing a global change in risk preference in the group phase.
- MEAN FITTED VALUES ARE NOT REPORTED: neither the main text nor the readable portion of the SI Appendix gives group means, medians or distributions of w, alpha, gamma or theta. The parameters are shown only in supplementary scatter plots (SI Appendix figures S1D, S2 and S11B), whose axis values are not recoverable from the text, and the paper's quantitative statements about w are all correlations or group comparisons rather than levels.

**Social parameter(s):** w [S], the other-regarding or compromise weight. It is the single parameter carrying the social content of the model: it determines how far the participant's chosen location is pulled toward (w > 0) or pushed away from (w < 0) the location they predict their partner will choose. The paper's main analyses treat w as an individual-difference measure and relate it to egocentric bias in responsibility attribution (negative partial correlation, controlling for average self-partner distance), to the credit the partner assigns them (positive correlation), to social value orientation (in the confirmatory sample only) and to the partner's own w (no correlation). Notably, w did not differ between the risk-averse and the risk-prone member of a dyad, even though compromising benefited only the risk-averse member, which the authors take as evidence that compromise is not purely strategic.

**Social parameter, fitted value:** w

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| As-if-individual model (dyadic choices made as if alone, maximizing one's own utility; convergence would have to come from improved learning or forced exploration) | Risk-sensitive RL with prediction-error generalization | 3 | BIC (values shown in figure 2D; not reported numerically) and mean squared error between simulated and observed choices (figure 2E). Fitted worse than the other-regarding model. |
| Social-influence model (the partner shifts the participant's global risk preference via an additive term Delta on theta) | Risk-sensitive RL with prediction-error generalization | 4 | BIC and MSE; fitted worse than the other-regarding model, and cannot account for the response-time sensitivity to trial-by-trial self-partner choice discrepancy. |
| Other-regarding preference model (trial-by-trial mixture of own and predicted-partner value functions with weight w) [WINNING MODEL] | Risk-sensitive RL with prediction-error generalization plus a Gaussian other-regarding value kernel | 4 | Lowest BIC of the three (figure 2D) and lowest mean squared error between simulated and observed choices (figure 2E); validated by posterior predictive simulation (figure 2C) and parameter recovery (SI Appendix figure S2D). |
| Nine variants of the other-regarding model crossing three sources of partner information (participants' reported predictions, a recency-weighted rolling average of the partner's previous choices, or predictions from the fitted partner-prediction model) with three learning-rate schedules (flat alpha_t = alpha, linear alpha_t = alpha(1 - t/90), power-law decay alpha_t = alpha / sqrt(t)) | Risk-sensitive RL variants | 4 | Participant-level BIC. The reported-prediction plus power-law-decay variant had the lowest mean BIC and was selected; it did not differ significantly from the reported-prediction plus linear-decay variant but beat all rolling-average and model-derived-prediction variants and the flat-learning-rate variant (Bonferroni-corrected paired tests). Estimates of w correlated at r > 0.50 across all variants. |
| Agent-based model of dyadic risk adjustment: win-stay lose-shift updating modulated by relative position, trial outcome and an egocentric bias parameter b in [0,1] | Rule-based agent simulation | 1 | Not fitted to data; simulated across all combinations of two agents' risk preferences and compared qualitatively with the observed dyadic clusters, which it reproduced. |

**Comparison metric:** BIC (participant-level, used for the three main models, the nine model variants and the four partner-prediction models), supplemented by the mean squared error between simulated and observed choices. Variant comparisons used Bonferroni-corrected paired tests. Numerical BIC values are not reported; the comparisons are shown as bar and box plots (figures 2D, 2E, S10A, S11A).

**Fitting method:** individual-level-fit by maximum likelihood: each model was fitted separately to each participant's complete behavioral data, comprising all 120 individual-phase trials and all 60 dyadic-phase trials, by minimizing the negative log-likelihood between model-predicted and observed choices. Optimization used a three-generation grid search: a coarse grid over the full space (w, alpha, gamma in [0,1]; theta in [0,1.5]), with the grid resolution reduced by a factor of five at each generation and the search recentered on the region of lowest negative log-likelihood. Parameter recovery was performed by simulating each participant's choices from their best-fitting parameters, refitting the model to the simulated data and comparing recovered with generating parameters. Posterior predictive checks simulated each participant's choices and outcomes from their best-fitting parameters, repeated ten times per participant.

**Fitted data:** Choice behavior: the participant's foraging location (1 of 9) on each of the 120 individual-phase and 60 dyadic-phase trials. The participant's reported prediction of the partner's next location was used as an input to the winning model and was separately modeled as a dependent variable in the partner-prediction model comparison. Response times and responsibility attributions were analyzed by regression but were not fitted by the choice model.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging; online behavioral study)

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging).

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, real-time paired participants recruited via Prolific; 45-minute task plus a 5-minute questionnaire) combined with trial-level hierarchical regression (statsmodels, random coefficients for all parameters, estimated at the group level), individual-level computational modeling by maximum likelihood, and agent-based simulation.

**Population:** Healthy adults, general online community sample recruited via Prolific. No clinical or developmental group. No demographic breakdown is reported. (Not reported. The article gives no age range, mean or SD for either sample, and no gender breakdown.)

**Sample size:** N = 514 participants (257 dyads) after exclusions, collected in two batches (304 participants in 152 dyads and 210 participants in 105 dyads) and combined for the main analyses because the individual and dyadic phases were identical across batches. Thirteen pairs were excluded because one member failed to respond on more than one third of dyadic trials. The second batch additionally completed 30 rounds of individual foraging after the dyadic phase, without being told in advance; those data are reported in the SI Appendix. Recruited via Prolific; each participant completed a 45-minute task plus a 5-minute questionnaire and was paid \$10 plus a performance bonus. 44 of the 514 did not complete the post-task questionnaires. Age, gender and location are not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (preregistered at https://osf.io/mjcx5; the confirmatory study tested predictions formed on the basis of the exploratory sample). The response-time analyses are explicitly described by the authors as not preregistered, as is the partner-preference analysis, which is labeled 'exploratory but replicated'.

**Code / repository:** not reported

**Limitations (from the paper):**

- "Our study has a few limitations. While we establish a link between attributional bias and the tendency to compromise, our design does not experimentally isolate causality. It is possible that people assign responsibility post hoc to justify their decisions to compromise or not rather than to motivate them, and future studies can test this directionality by manipulating partner behavior, inducing perspective-taking, or probing how metacognitive evaluations shape coordination"
- "Further, we defined the joint outcome as the mean of the two participants' choices, providing a simple, transparent mechanism for shared control that allowed graded degrees of compromise, while leaving open the possibility that the observed behavior partly reflects adaptation to the averaging rule itself. In many real-world settings, collective outcomes may depend on other aggregation rules"
- "We also asked participants to predict their partner's choice before deciding. This design choice let us directly measure expectations about the partner, though it may have encouraged perspective-taking and strategic reasoning about their actions"
- "Further, while our work highlights several social benefits of compromise, we do not directly test to distinguish between them or their relative salience in different contexts"
- "Finally, for experimental tractability we focused on dyadic interactions in an abstract task without communication, which can restrict generalizability to larger groups and real-world scenarios. In the real world, discussions guide joint decisions and can inform attributions of blame and credit... In larger groups, certain effects can shift. Self-serving biases tend to amplify as the sense of agency weakens and responsibility diffuses across members, and compromise itself may depend upon group size, composition, or organization (e.g., leader-follower)". The authors also note of the prediction-error analyses that "the direction and outcome context of the effect differed, thus we do not interpret this result as conclusive", and that the response-time analyses "were not preregistered".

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

- model_params, fitted values (HIGH confidence that no numerical estimates are reported; I read the full main text and the full readable SI Appendix).
- preregistered (HIGH for the confirmatory study, which is the preregistered test; note that two reported analyses, the response-time regressions and the partner-preference correlation, are explicitly flagged by the authors as not preregistered).
- all_models_tested, n_params (MEDIUM/LOW: inferred from the equations and the stated grid search over four parameters; the paper never states parameter counts).
- model_mb_mf (MEDIUM: the paper uses no MB/MF vocabulary; the classification here is an interpretation of a model whose environmental component is a delta rule and whose social component consumes an explicit forward prediction).
- effect_size, the descriptive foraging steps quoted from the figure 1C caption (HIGH confidence in the numbers as printed; LOW confidence in the predator labels, because the caption states that participants chose more backward steps for the high-threat predator and then lists S_high-threat = 5.77 as larger than S_low-threat = 4.38, and the dyad-level means reverse the pattern; the labels appear to be transposed in one of the two sentences).
- concerns, the SI Appendix figure S8 caption (HIGH confidence that the caption is internally inconsistent as printed).
- population_age_range and population_category (HIGH confidence that no demographics are reported).

---

Study ID `758d364286373275f_s2` · [Open this study on the review website](../index.html#paper/deng2026b)
