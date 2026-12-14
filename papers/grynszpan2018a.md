# Grynszpan et al. (2018)

**Computational Model of the User's Learning Process When Cued by a Social Versus Non-Social Agent**

Grynszpan, O., Mouquet, E., Rushworth, M., Sallet, J., & Khamassi, M. (2018). Computational model of the user's learning process when cued by a social versus non-social agent. In Proceedings of the 6th International Conference on Human-Agent Interaction (HAI '18) (pp. 347-349). Association for Computing Machinery. https://doi.org/10.1145/3284432.3287182

2018 · peer-reviewed conference proceedings (HAI '18 late-breaking paper / poster session, 3 pages) · [DOI: 10.1145/3284432.3287182](https://doi.org/10.1145/3284432.3287182)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: eye tracking, Clinical or lesion, Computer science / AI

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the learning mechanism by which a person exploits an agent's cue in a probabilistic reversal-learning task differs when the cue is delivered by a social agent (a schematic face with moving eyes) versus a non-social agent (an arrow).

**Study focus (LLM generated):** Whether the learning mechanism a person uses to exploit an informative cue differs when the cue is delivered by a social agent (a schematic human face with moving eyes, described in the instructions as having a personality) versus a non-social agent (an arrow in a dial, described as a mechanical device). Participants performed a four-item probabilistic reversal-learning task in which they could choose to solicit a cue from the agent by looking at it, and the authors compared a model assuming one common learning mechanism across the two agents against a model assuming separate mechanisms.

**Task description:** Thirty-six adults performed a reinforcement-learning task in which they chose one of four on-screen items, one of which was reinforced with higher probability (p = 0.8) than the other three, with a reversal of the reinforcement probabilities introduced once the participant reached an 80% learning threshold. A cueing agent, either social (a schematic human face with moving eyes, introduced as having a personality) or non-social (an arrow in a dial, introduced as a mechanical device), was displayed alongside the items and delivered a directional cue whenever eye tracking detected that the participant looked at it; its cueing behavior was congruent, incongruent, random, or uninformative, and every participant saw both agents in all four cueing conditions in counterbalanced order.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | own reinforcement outcomes on chosen items; the cueing agent's directional cue (social face gaze versus non-social arrow) |
| Target (learns about) | which item is currently most reinforced (world); whether the agent's cueing behavior is informative enough to be worth soliciting (agent/other) |
| f, model | Rescorla-Wagner or delta rule |
| Y, fit to | choice behavior — specifically the participants' requests for a cue (their gaze-triggered solicitations of the agent); the paper states the model was fitted on cue requests, and also refers to the models fitting 'participant's choices better than chance', so it is ambiguous whether item choices were also fitted |

## Computational level

**Players:** Single agent (participant), dyadic with one computer-controlled cueing agent per block (social schematic face or non-social arrow); no human partner and no inter-participant interaction

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Advice, instruction and communicated information; Advice taking; Source credibility and expertise; Social information seeking [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the four items is currently the most reinforced (p=0.8) via model-free Q-learning, including relearning after the reversal.
- Evaluation: Evaluating whether it is worth requesting a cue from the agent, given a second Q-learning process over the agent's cueing behavior and an entropy-based coordination function.
- Action / policy: Choosing which item to select and whether to look at the agent to solicit a cue on each trial.

**Partner type:** artificial (A schematic human face with moving eyes described in the instructions as having a personality (social condition) and an arrow in a dial described as a mechanical device (non-social condition); both were computer-controlled and cued only when eye tracking detected the participant's gaze on them. No cover story of a real person.)

**Setting:** lab

**Stimuli:** Four choice items displayed on screen with probabilistic reinforcement; a schematic human face with moving eyes (social agent) or an arrow in a dial (non-social agent); gaze-contingent cueing triggered by a Tobii Pro X3-120 eye tracker. The paper does not state what the four items depicted, nor what the reinforcement consisted of (points, money, or symbolic feedback).

### Main results and effect sizes

- Learning in the random cueing condition was harder than in the other cueing conditions (no test statistic or effect size reported for this comparison)
- Fixation duration on the agent increased significantly after the reversal in the congruent condition (F[1,120] = 64.5) and in the incongruent condition (F[1,96] = 63.5), indicating that participants relied on the agent's cueing behavior when it was informative; no effect sizes reported, only F statistics
- The social and non-social agents did not differ in learning performance or in time spent looking at the agent (no test statistics or effect sizes reported for these null results)
- Both fitted model versions accounted for participants' choices better than chance (log-likelihood ratio tests against chance level; test statistics not reported)
- The single-mechanism model (one learning mechanism common to both agents) fit better than the two-mechanism model by BIC (BIC = 43815 versus BIC = 44322; deltaBIC = 507), which the authors read as suggesting the learning mechanisms were the same for the social and the robotic agent

**Effect sizes:**

- No standardized effect sizes reported anywhere in the paper. Only F statistics for the fixation-duration effects (F[1,120] = 64.5 congruent; F[1,96] = 63.5 incongruent) and model-comparison BIC values (43815 for the single-mechanism model, 44322 for the two-mechanism model; deltaBIC = 507). The null social-versus-non-social comparisons are reported verbally with no statistics at all.

### Source and target

| Role | Coded value |
|---|---|
| Source type | **joint** — (i) non-social: self/world (the participant's own choice outcomes: probabilistic reinforcement on the chosen item, p = 0.8 for the best item); (ii) social in the face condition / non-social in the arrow condition: other (the cueing agent). The 'social' agent is a computer-controlled schematic face with moving eyes, contingent on the participant's gaze via a Tobii Pro X3-120 eye tracker; there is no human partner. The authors themselves describe this face as 'minimally social'. |
| Source content | **joint** — outcome (non-social: reinforcement of the chosen item) and action/policy (the agent's cueing direction: congruent, incongruent, random, or uninformative). The agent's cue is a directional signal about which side holds the best item; it is not a mental-state or trait cue. |
| Target type | **joint** — (i) non-social: world (which of the four items is currently the most reinforced, and the post-reversal reassignment of those probabilities); (ii) other (the cueing agent: whether soliciting a cue from it is worthwhile). The agent target is social only in the face condition and is automated in both conditions. |
| Target content | **joint** — outcome/stimulus value (the reward probability attached to each item) and action/policy value (the value of the request-a-cue action, i.e. how informative the agent's cueing behavior is). The model was fitted specifically to the participants' requests for the cue, so the fitted learning target is the value of soliciting the agent. |

## Algorithmic level

**Winning model:** Dual Q-learning model with a single, agent-general learning mechanism: one Q-learning process for the choice of item and a second Q-learning process for the agent's cueing behavior, coordinated by an entropy-based function (BIC = 43815). Parameters, learning-rate specification and equations are not reported anywhere in the paper; the model is shown only as a schematic in Figure 2.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (model-free temporal-difference reinforcement learning), two coupled Q-learning processes combined by an entropy-based coordination function

**Class:** prediction error learning with arbitration/meta-control between two value-learning processes (learning the value of the choice options and the value of soliciting a cue)

**MB / MF / Bayesian:** MF (the authors state explicitly that the model is 'based on model-free reinforcement learning mechanisms')

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Not reported. The paper names no parameters, gives no equations, and reports no fitted values. A Q-learning implementation would minimally require a learning rate (alpha) and an inverse temperature (beta) per Q process plus at least one parameter for the entropy-based coordination function, but none of this is stated and none of it should be assumed. Flagged in cannot_find.

**Update rule (LLM generated):**

```text
Q_{t+1}(o) = Q_t(o) + α[r_t − Q_t(o)] (object value learning) and Q_{t+1}(c) = Q_t(c) + α[r_t − Q_t(c)] (cue value learning) (Figure 2, p. 348; the only place the model equations appear)
```

**Social term (LLM generated):**

```text
P_t(o) = exp(β[Q(o) + η δ_{I, o} Q(c)]) / Σ_{o'} exp(β[Q(o') + η δ_{I, o'} Q(c)]), δ_{I, o'} = 1 if o' ∈ I, = 0 otherwise (cue info I from the social or non-social agent); P_t(check|H_t) = 1 − 1/(1 + λ_1 exp(−λ_2[H_max − H_t])) (Figure 2, p. 348)
```

**Social parameter(s):** None identified. No parameter is described as social, and the winning model is precisely the one that does NOT distinguish the social from the non-social agent, so the model contains no social-specific term. The only agent-related component is the second Q-learning process over the cueing agent's behavior, which is applied identically to the face and the arrow.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Common-mechanism model (one learning mechanism shared across the social and the non-social agent) | dual Q-learning with entropy-based coordination | not reported | BIC = 43815 (winning model); also fit better than chance by log-likelihood ratio test |
| Separate-mechanisms model (different learning mechanisms for the social and the non-social agent) | dual Q-learning with entropy-based coordination | not reported | BIC = 44322; also fit better than chance by log-likelihood ratio test |

**Comparison metric:** BIC (43815 versus 44322); plus log-likelihood ratio tests of each fitted model against chance level

**Fitting method:** Not reported in sufficient detail. The paper states only that 'the model was fitted on the participants' requests for the cue' and reports log-likelihood ratio tests and BIC, which implies likelihood-based (maximum-likelihood) estimation, but the optimization procedure and whether fitting was at the individual or group level are not stated. The very large absolute BIC values (>43000) are consistent with a single fit pooled across all trials and participants, but this is not stated and is not assumed here.

**Fitted data:** choice behavior — specifically the participants' requests for a cue (their gaze-triggered solicitations of the agent); the paper states the model was fitted on cue requests, and also refers to the models fitting 'participant's choices better than chance', so it is ambiguous whether item choices were also fitted

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | No |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). Behavioral within-subjects factors were agent (social, non-social) and cueing behavior (congruent, incongruent, random, uninformative), analyzed by repeated-measures ANOVA on number of most-reinforced-item selections, response time, and gaze fixation time on the agent.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Computer science / AI

**Method:** behavioural + eye-tracking (Tobii Pro X3-120); no neuroimaging

**Population:** healthy adults (general adult sample; no clinical group). Autistic participants are named only as a planned future extension, not tested here. (mean 23.5 years (SD = 3.58); range not reported)

**Sample size:** N=36 adults (50% women); mean age 23.5 years (SD = 3.58). No age range, no recruitment source, no exclusions and no subgroup breakdown reported.

**Publication type:** peer-reviewed conference proceedings (HAI '18 late-breaking paper / poster session, 3 pages)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "the face that represented the social agent in our experiment was minimally social"
- the authors state they plan "to enhance its social nature by adding a cover story that would lead participants to believe a real person controls the face"
- "The present study is a pilot investigation, which is part of a larger research project"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- how_model_fit (MEDIUM-LOW): only 'fitted on the participants' requests for the cue' plus log-likelihood ratio tests and BIC are stated; maximum-likelihood estimation is inferred, and the individual-versus-group fitting level is genuinely unknown. data_type_fit_to (MEDIUM): text states the fit was on cue requests but also refers to fitting 'participant's choices', so item choices may also have been fitted. model_family / winning_model (MEDIUM): 'two Q learning mechanisms ... with an entropy-based function to coordinate them' is the paper's complete description; no equations exist to confirm the exact form of either Q process or of the entropy coordination. model_class (MEDIUM): the arbitration/meta-control characterization is inferred from the entropy-based coordination function, which the paper does not explain. all_models_tested n_params (LOW): not reported for either model. model_mb_mf (HIGH): the authors state the model is model-free. effect_size (HIGH): confirmed that no standardized effect sizes appear anywhere. main_result first and third bullets (MEDIUM): reported verbally with no accompanying statistics. wc_rule1 (MEDIUM): scored Partial because the authors themselves judge the social manipulation inadequate for the targeted contrast. wc_rule4 (MEDIUM): fitting clearly occurred but the procedure is not described. wc_rule8 (MEDIUM): only a fit-versus-chance test, not a posterior predictive check. stimuli (LOW): the four choice items are never described, and the nature of the reinforcement is never stated. outcome_modality (LOW): unstated in the paper. population_age_range (MEDIUM): only mean and SD given, no range.

---

Study ID `e6c4c93e81ccf6d95_s1` · [Open this study on the review website](../index.html#paper/grynszpan2018a)
