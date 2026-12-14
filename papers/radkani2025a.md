# Radkani et al. (2025)

**What people learn from punishment: A cognitive model**

Radkani, S., Tenenbaum, J. B., & Saxe, R. (2025). What people learn from punishment: A cognitive model. Proceedings of the National Academy of Sciences, 122(32), e2500730122. https://doi.org/10.1073/pnas.2500730122

2025 · peer-reviewed journal · [DOI: 10.1073/pnas.2500730122](https://doi.org/10.1073/pnas.2500730122)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preregistered, online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether repeated shared observations of an authority's harsh punishment curtail, sustain, or spread belief polarization between two groups holding different prior beliefs about the act's wrongness or the authority's justice motive, as predicted by the inverse planning model.

**Study focus (LLM generated):** Belief polarization from repeatedly observed punishment. Study 4 asks what happens when two groups holding different priors watch the same authority punish the same act harshly on four consecutive occasions: whether shared evidence brings their beliefs about the norm and about the authority together, or leaves them divided and spreads the division to beliefs about the authority. This is the only study in the paper in which beliefs are updated sequentially across observations.

**Task description:** Participants read a scenario introducing an authority (Paji), a novel act ('daxing') and a means of punishment (taking away 'jats'), with prior information stating that the act is very harmful, that it is not harmful, or that the authority has a strong sense of justice; they then rated their prior beliefs about the act's wrongness and the authority's justice motive. Over four trials presented as four consecutive days, they read that the authority harshly punished a different person for daxing and re-rated both beliefs after each observation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (a single authority); four repeated observations of that authority harshly punishing different targets for the same act |
| Target (learns about) | joint: the authority (justice motive) and the social norm (wrongness of the act). Bias and selfishness were not measured in this study. |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none fitted to study 4; all constants fixed from study 1 (α_0, β, γ, h_0, C1-C5 from a grid search; η_w, η_t from a regression; α_1 fixed a priori) |
| Y, fit to | self-report ratings. The modeled quantity is the belief update (posterior minus prior) on 7-point Likert slider judgments of four beliefs: the wrongness of the target act, and the authority's justice motive, bias toward the target, and selfishness. Participants could also answer 'I don't know. All values are equally likely', which was treated as a uniform distribution when constructing belief distributions and scored at the scale midpoint in the regressions. Updates were averaged within each scenario x prior condition x punitive response cell before being compared to the model. No choices, response times, physiological or neural data were collected or modeled. |

## Computational level

**Players:** Single agent (participant) as a non-interacting third-party observer; the observed scene involves one authority and four successive targets. Participants were grouped post hoc by prior condition into two two-group 'societies' (Society 1 = 'Wrong' + 'Just', n = 57 and 52; Society 2 = 'Wrong' + 'Not-wrong', n = 57 and 56) for the polarization analysis; the 'society' is an analytic construct, not an interacting group. All characters fictional; no live or automated co-players.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Norms, conformity and collective influence; Affective, moral and prosocial learning; Mentalizing and social inference; Social exchange; Norm learning; Moral learning; Intention and goal inference; Punishment and sanctioning

**Agent goal:**

- Inference: Jointly inferring, after each of four observed harsh punishments, how wrong the novel act 'daxing' is (the social norm) and how much the authority Paji is motivated by justice, by inverting an intuitive theory of the authority's punitive decision-making given the observer's prior (act wrong / act not wrong / authority just).

**Partner type:** artificial (No real counterpart: the authority (Paji) and the punished targets (Tudo, Kiva, Buba, Sudo) are fictional characters in a written vignette whose actions were fully scripted by the experimenters; 'artificial' is the closest available value for a scripted vignette agent.)

**Setting:** online

**Stimuli:** A written vignette with invented names (Paji as the authority; 'daxing' as the act; 'jats' as the goods taken away; Tudo, Kiva, Buba and Sudo as the four punished targets), presented as four dated observations. Two comprehension checks preceded the belief measures. Responses on 7-point Likert sliders with an 'I don't know. All values are equally likely' option.

### Main results and effect sizes

- Society 1 ('Wrong' + 'Just' groups, one group certain the act is wrong and the other certain the authority is just): the groups converged. After four observed harsh punishments there was no significant group difference on wrongness (beta = 0.220, SE = 0.282) or on justice attributions (beta = 0.276, SE = 0.190), and polarization was low (group-dependent wrongness mean = 0.046, 95% CI [0.014, 0.637]; justice mean = 0.307, 95% CI [0.011, 0.686]; group-independent wrongness mean = 1.143, 95% CI [0.927, 1.408]; justice mean = 0.805, 95% CI [0.636, 0.945]).
- Society 2 ('Wrong' + 'Not-wrong' groups, divided on the act's moral status): the same shared evidence left the groups divided on wrongness (main effect of condition after four observations: beta = -2.040, SE = 0.359) and additionally polarized them on the authority's motives (beta = -1.717, SE = 0.322). Polarization stayed high (wrongness group-dependent mean = 2.00, 95% CI [1.318, 2.707]; group-independent mean = 1.832, 95% CI [1.565, 2.073]; justice group-dependent mean = 1.657, 95% CI [1.042, 2.314]; group-independent mean = 1.578, 95% CI [1.264, 1.836]).
- Belief trajectories (preregistered): wrongness beliefs rose with the number of observed punishments in both societies (Society 1: beta = 0.179, SE = 0.060; Society 2: beta = 0.179, SE = 0.071) with positive condition x observation interactions (beta = 0.267, SE = 0.087; beta = 0.289, SE = 0.101); justice attributions also rose with observations (beta = 0.293, SE = 0.047 and 0.293, SE = 0.066) with negative condition x observation interactions (beta = -0.251, SE = 0.068; beta = -0.363, SE = 0.094).
- Polarization dynamics: for wrongness, group-dependent polarization was higher in Society 2 than Society 1 (beta = 2.270, SE = 0.339) and decreased with observations (beta = -0.248, SE = 0.098) with no society x observation interaction (beta = -0.041, SE = 0.138). For justice, there was no main effect of society (beta = -0.636, SE = 0.448) or observations (beta = -0.251, SE = 0.129) but a positive society x observation interaction (beta = 0.613, SE = 0.183), i.e. polarization about the authority grew with evidence in Society 2 specifically.
- The inverse planning model, with parameters fixed from study 1 and seeded with the priors measured in study 4, predicted convergence in Society 1 and sustained plus spreading polarization in Society 2 (SI Fig. S6.1). No quantitative fit statistic is reported for study 4; the comparison between simulated and observed trajectories is visual.
- Model-based individual-difference simulation (using study 1 priors and the study 1 model): seeding two simulated observers with the measured priors of high- versus low-RWA participants in the 'Somewhat-wrong' condition, belief polarization either persisted or was amplified over five simulated punishments (SI Fig. S7.1D).

**Effect sizes:**

- No standardized effect sizes. Effects are unstandardized coefficients from simple linear regressions on 7-point Likert scales, reported as beta with a standard error and a t statistic (reproduced in main_result). Polarization is reported as means with bootstrapped 95% confidence intervals in the units of the belief scale. No Pearson r, Cohen's d, eta-squared, R-squared, odds ratio or Bayes factor is reported for this study, and no model fit index of any kind is reported for study 4.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a single authority in an imaginary society), acting repeatedly on a series of different targets (Tudo, Kiva, Buba, Sudo). The evidence stream is shared: every observer in a 'society' sees the identical sequence. [social] |
| Source content | action/policy - the authority's repeated choice to punish harshly rather than mildly or not at all, together with the harm it imposes. Unlike studies 1-3, no self-directed consequences or relationship information were stated. [social] |
| Target type | **joint** - other (the authority's justice motive) and social structure (the society's norm about 'daxing'). Bias and selfishness were not measured in this study. [social] |
| Target content | **joint** - state (mental state / trait: the authority's justice motive) and state (social normative world state: the wrongness of the act). [social] |

## Algorithmic level

**Winning model:** Bayesian inverse planning over a utility-based generative model of the authority's punitive choice. Authority's expected utility for punitive response p: U_total(p) = alpha_target * U_target(p) + alpha_0 * alpha_justice * U_justice(p) + alpha_1 * alpha_self * U_self(p). U_target(p) is the harm to the target (negative, zero for doing nothing); U_self(p) is the direct cost/benefit of p to the authority; U_justice(p) encodes proportionality: harshness(p) = eta_w * wrongness - eta_t * U_target + h_0, and U_justice(p) = harshness(p) if harshness(p) <= 0, else -gamma * harshness(p). Choice policy is a softmax: P(p | wrongness, alpha_target, alpha_justice, alpha_self, U_target, U_self) proportional to exp(beta * U_total(p)). The observer inverts this by Bayes' rule: P(wrongness, alpha_target, alpha_justice, alpha_self | p, U_target, U_self) proportional to P(p | wrongness, alpha_target, alpha_justice, alpha_self, U_target, U_self) * P(wrongness, alpha_target, alpha_justice, alpha_self), with priors represented as beta distributions (shifted by -0.5 for bias) parameterized by mean (belief) and SD (uncertainty). Constants fit in study 1 and then fixed for all later use: alpha_0 = 0.75, alpha_1 = 1 (fixed a priori, not fit), beta = 12 (best fits were 11 in three training folds and 13 in three; 12 taken as the mean), gamma = 1.4, h_0 = -0.15; eta_w = -0.665 and eta_t = 1.016 estimated separately from a mixed-effects regression of harshness judgments; prior-variance multiplicative constants C1 = 1, C2 = 2, C3 = 5, C4 = 1, C5 = 2. Implemented in WebPPL v8.9.1, with Python 3.7.6 and R 4.1.1 for processing.

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian inverse planning / Bayesian belief updating over a generative model in which a softmax-rational planner maximizes a weighted sum of utility terms (a naive-utility-calculus style intuitive theory). Latent quantities are represented as beta distributions parameterized by mean and SD; inference is exact Bayesian inversion of the softmax choice likelihood, implemented in WebPPL. Not a Rescorla-Wagner, Q-learning, HGF or drift-diffusion form.

**Class:** Joint posterior inference about an agent's latent motives AND about a latent normative state of the world from an observed action, i.e. inverse decision-making / theory-of-mind inference (action understanding as inverse planning). This is explicitly NOT prediction-error learning: there is no reward prediction error, no learning rate, no value update rule; belief revision is Bayes' rule applied to an explicit likelihood over the authority's choice. The distinctive functional claim is interdependence: a single inference simultaneously revises beliefs about the punisher and about the norm, so each update depends on the value and the confidence of the prior over the other.

**MB / MF / Bayesian:** Bayesian. Model-based only in the sense that the observer holds an explicit generative model of the authority's planning; this is not a reinforcement-learning model, so the MB/MF distinction does not apply.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Constant parameters fit or fixed by the modelers (study 1 only; then fixed everywhere): alpha_0 = 0.75 (scaling of the justice utility term; grid search over [0.5, 0.75, 1]); alpha_1 = 1 (scaling of the self utility term; fixed a priori, explicitly 'Not fit in study 1' per SI Table S2.1); beta = 12 (softmax inverse temperature / degree of rationality of the authority; grid over [11, 13]); gamma = 1.4 (asymmetry of the justice utility for too-harsh vs too-lenient responses; grid over [0.6, 1, 1.4]); h_0 = -0.15 (intercept of the harshness function; grid over [-0.175, -0.15]); eta_w = -0.665 and eta_t = 1.016 (weights of wrongness and of harm-to-target in the harshness judgment; estimated from a separate mixed-effects regression on study 1 harshness ratings, then fixed); C1 = 1, C2 = 2, C3 = 5, C4 = 1, C5 = 2 (multiplicative constants on the 'a' and 'b' of the beta prior distributions, which hold the prior mean at its empirical value while letting the prior variance/uncertainty be fitted; grids [0.5, 1, 2], [0.5, 1, 2, 3], [1, 3, 5], [0.5, 1, 2], [0.5, 1, 2]). Nine constants (alpha_0, beta, gamma, h_0, C1-C5) were the free parameters of the grid search. Latent variables inferred by the observer (not free parameters, but the quantities the model is about): wrongness [S] of the target act; alpha_justice [S] in [0, 1]; alpha_self [S] in [0, 1]; alpha_target [S] in [-0.5, 0.5]. Model inputs estimated from participants' own pooled judgments rather than fitted: U_target per scenario and means of punishment, U_self per cost/benefit condition. No individual-level parameter values are reported anywhere; the model describes an 'average participant'. Mean fitted values per participant do not exist for this model.

**Update rule (LLM generated):**

```text
P(wrongness, α_target, α_justice, α_self | p, U_target, U_self) ∝ P(p | wrongness, α_target, α_justice, α_self, U_target, U_self) P(wrongness, α_target, α_justice, α_self) (Eq. 7, Methods 'Computational model'); authority's policy: P(p | wrongness, α_target, α_justice, α_self, U_target, U_self) ∝ exp(βU_total(p)) (Eq. 6)
```

**Social term (LLM generated):**

$$
U_{total}(p) = \alpha _{target} U_{target}(p) + \alpha _0 \alpha _{justice} U_{justice}(p) + \alpha _1 \alpha _{self} U_{self}(p)
$$

**Social parameter(s):** All four inferred latents are social. alpha_justice [S]: the authority's justice motive, i.e. how much they value a punitive response proportional to the wrongness of the act (this term is what makes punishment informative about norms). alpha_target [S]: the authority's bias toward the target, negative for an independent motive to harm, positive for a motive to protect. alpha_self [S]: the authority's selfishness, the weight placed on the direct costs or benefits of the punitive choice to themselves. wrongness [S]: the observer's belief about the severity of the norm violation, i.e. the shared social norm being communicated. The paper frames alpha_justice, alpha_target and alpha_self jointly as an operationalization of the psychology of legitimacy (an authority seen as unselfish, impartial and benevolent).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Inverse planning joint inference model, parameters fixed from study 1, seeded with study 4 measured priors | Bayesian inverse planning over a softmax utility planner | 0 fitted to study 4 data | no quantitative fit index reported for study 4; simulated belief trajectories (SI Fig. S6.1) are compared qualitatively/visually with the observed trajectories (Fig. 7A). No control models were run in study 4. |

**Comparison metric:** None. No model comparison was performed in study 4 and no fit index (r, CCC, AIC, BIC, LOOIC, exceedance probability) is reported for it; the model's simulated belief trajectories (SI Fig. S6.1) are compared qualitatively with the data.

**Fitting method:** params-calculated-independently / simulate-and-compare. The study-1 constants were fixed and the model was seeded with the average prior beliefs measured in study 4 (for bias and selfishness, which were not measured in study 4, the average priors from the corresponding conditions of study 1 were substituted). Beliefs were then simulated forward across four consecutive observations of harsh punishment, each posterior becoming the next prior. Nothing was fitted to study 4 data and no fit statistic is reported.

**Fitted data:** self-report ratings. The modeled quantity is the belief update (posterior minus prior) on 7-point Likert slider judgments of four beliefs: the wrongness of the target act, and the authority's justice motive, bias toward the target, and selfishness. Participants could also answer 'I don't know. All values are equally likely', which was treated as a uniform distribution when constructing belief distributions and scored at the scale midpoint in the regressions. Updates were averaged within each scenario x prior condition x punitive response cell before being compared to the model. No choices, response times, physiological or neural data were collected or modeled.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- the study is a behavioral online experiment)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Cognitive science

**Method:** behavioural; online (Qualtrics survey, participants recruited on Prolific)

**Population:** Healthy adult general/community sample: English-speaking adults in the United States recruited via Prolific. Non-clinical, no developmental or patient group. Participants who took part in an earlier study were barred from later ones. Right-wing authoritarianism (6 items adapted from Duckitt et al., 2010) and self-reported political ideology were measured; samples were on average slightly liberal (ideology means 3.19-4.12 on a 1-7 scale; RWA means -0.70 to 0.09 on a -4 to 4 scale). (18 to 65 and above; collected in bins (18-24, 25-34, 35-44, 45-54, 55-64, 65+). Exact mean and SD of age are not reported for any study.)

**Sample size:** N = 165 analyzed in version 2, the version reported in the main text (80 male, 85 female; age in bins spanning 18 to 65+; RWA 1st quartile = -0.50, median = 0.33, 3rd quartile = 0.83), from 181 recruited after excluding 16 who failed a comprehension check. A preregistered version 1, differing by one sentence, had N = 156 analyzed from 180 recruited (24 excluded). Group sizes within version 2: 'Wrong' n = 57, 'Just' n = 52, 'Not-wrong' n = 56. Societies were formed post hoc from these condition groups: Society 1 = 'Wrong' + 'Just', Society 2 = 'Wrong' + 'Not-wrong', so the 'Wrong' group contributes to both societies.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes. Both versions were preregistered prior to data collection: version 1 at https://osf.io/6pg8e and version 2 (reported in the main text) at https://osf.io/kngu9.

**Code / repository:** not reported

**Limitations (from the paper):**

- In order to exert experimental control over observers' priors, we presented hypothetical vignettes set in imaginary societies, a methodology that has been used extensively to establish cognitive mechanisms in related domains
- in order to test the quantitative predictions of the model, we directly measured people's beliefs rather than the indirect influence of their beliefs on their behavior. However, reported beliefs may not always align with behavior in social contexts. Future studies could test the robustness of the empirical results in more realistic scenarios, and measure changes in behavior
- we conducted these experiments in a limited population of native English-speaking adults in the United States. Thus it remains an open question whether the inferences characterized here would be shared by adults in other societies
- and whether children rely on these inference processes when learning the social norms of their society
- there remained a mismatch between the model and human judgments which could be addressed in future models by considering a more direct interdependence between people's concepts of 'selfishness' and 'justice'
- the model did not capture the main effect of 'unjust' [on selfishness attributions]
- the model did not capture the main effect of 'against-self-interest' [on justice attributions]
- here, observed punishment never fully backfired by increasing beliefs that the punished act was morally right. To predict backfiring, the model and experiment would need to include observers who have a prior belief that an authority could gain utility specifically by repressing morally right actions
- to experimentally test this framework, we focused on a minimal set of authority's punitive motives and features of punishment (e.g., severity) that we hypothesized would capture key tradeoffs in observers' inferences [future models could add the authority's power or efficacy, second-party versus third-party punishers, peers versus authorities, and justice restoration versus specific versus general deterrence]

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule2 (HIGH) and wc_rule7 (HIGH): No, because no alternative model was run for study 4; only the inverse planning model was simulated. The hard rule applies. wc_rule3 (LOW): Partial because the study-1 model was simulated to generate the polarization predictions before study 4 data existed, which is genuinely a prediction-then-test sequence; it is still not the design-diagnosticity simulation Wilson & Collins rule 3 describes. wc_rule4 (MEDIUM): no parameters fitted to these data; imported from study 1's grid search on MSE. wc_rule8 (MEDIUM): Partial, because the model's predictions are compared to the data only visually, with no fit index. wc_rule9 (MEDIUM): Partial; simulated latent belief trajectories are examined, but no parameter analysis is possible. sample_size (HIGH for N = 165 and the group ns; note two versions exist). eligibility_flag (MEDIUM): this study does involve sequential updating, so unlike studies 1-3 it meets the learning-over-time criterion; the flag is retained for the vignette/fictional-agent issue and the absence of any model fitting to these data. effect_size (HIGH): no standardized effect sizes exist.

---

Study ID `bf01c1ab005ae1a9b_s4` · [Open this study on the review website](../index.html#paper/radkani2025a)
