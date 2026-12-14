# Siegel et al. (2019)

**Exposure to violence affects the development of moral impressions and trust behavior in incarcerated males**

Siegel, J. Z., Estrada, S., Crockett, M. J., & Baskin-Sommers, A. (2019). Exposure to violence affects the development of moral impressions and trust behavior in incarcerated males. *Nature Communications*, *10*, 1942. https://doi.org/10.1038/s41467-019-09962-9

2019 · peer-reviewed journal · [DOI: 10.1038/s41467-019-09962-9](https://doi.org/10.1038/s41467-019-09962-9)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Exposure to violence left the ability to predict others' harmful choices intact but flattened the moral impressions formed from that same evidence, and the blunted differentiation carried through to less discriminating trust and to institutional behavior. The distortion sits at the level of evaluative impression rather than statistical learning, which matters for how such difficulties should be characterized.

**Research question (LLM generated):** Whether exposure to violence changes how people learn about others' willingness to harm and how they act on what they learn.

**Study focus (LLM generated):** Moral impression learning / harm learning / trust learning -- How exposure to violence affects the ability to learn about others' harmfulness from observed choices, form moral impressions, and adapt trust behavior.

**Task description:** Participants predicted sequences of 50 choices made by each of two agents who decided between inflicting more shocks on another person for more money vs. fewer shocks for less money, receiving accuracy feedback after each prediction and rating agents' moral character every three trials. After the learning phase, participants played a one-shot trust game with each agent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's choices (two agents' decisions about inflicting shocks for money); feedback on prediction accuracy |
| Target (learns about) | Other's harm preferences (moral character / trustworthiness of good vs. bad agent) |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω (tonic volatility), β (prediction noise) |
| θ, social parameter | ω |
| Y, fit to | choice behavior (participants' binary predictions of agents' choices) |

## Computational level

**Players:** Single agent (participant), multi-target (2 agents: good agent and bad agent)

**Agent constellation:** Dyadic-observation [medium confidence] (Participants passively observe and predict the choice sequences of two agents (a 'good' and a 'bad' agent) in parallel across the learning phase with periodic moral-impression ratings; the spec's Dyadic-observation category is defined for exactly one observed agent, so with two agents tracked in parallel this is coded as the closest multi-target category (Group) rather than as two separate dyads.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Trait and impression learning; Trust and trustworthiness

**Agent goal:**

- Prediction: Predicting which of two money-for-shocks options each agent will choose on each trial, with accuracy feedback.
- Inference: Inferring each agent's harm preference (exchange rate between money and pain) under uncertainty via a hierarchical Bayesian belief-updating model.
- Evaluation: Forming and rating subjective global impressions of each agent's moral character (nasty-nice) plus certainty in that impression, every three trials.
- Action / policy: Deciding how many points to entrust to each agent in the post-learning one-shot trust game.

**Partner type:** artificial (Two 'Deciders' whose 50-trial choice sequences were generated from fixed harm-preference exchange rates (one relatively harm-averse, one relatively harm-seeking); the shock recipient was also not a live person.)

**Setting:** lab

**Stimuli:** Text-based choice options (shocks vs. money trade-offs), accuracy feedback, moral character rating scales (nasty-to-nice), trust game endowment

### Main results and effect sizes

- Main Results:
- ETV score did not predict prediction accuracy for either agent (good: ρ = -0.065; bad: ρ = 0.043)- ETV score was not related to belief volatility ω for either agent (good: ρ = 0.025; bad: ρ = -0.014) or Δω (ρ = 0.008)- Higher ETV scores predicted less differentiation in moral impressions between good and bad agents (ETV x Agent interaction: β = 0.037 ± 0.009, t = 4.222)- Higher ETV scores predicted more favorable impressions of bad agent (β = 0.019 ± 0.007) and less favorable impressions of good agent (β = -0.019 ± 0.006)- Higher ETV scores predicted less differentiation in uncertainty ratings (ETV x Agent: β = -0.045 ± 0.009, t = -4.973)- Trust game: Agent effect moderated by ETV score (F(13,119) = 2.142, η² = 0.210)- Higher ETV scores predicted less trust with good agent (ρ = -0.220)- Indirect mediation effect of Δjudgment on Δentrust: effect = -0.812, 95% CI [-1.705, -0.054]- Serial mediation (ETV → Δjudgment → Δentrust → prison violations): indirect effect = 0.099, 95% CI [0.002, 0.274]- Less discrepant trust behavior associated with more prison violations (ρ = -0.208) and aggressive violations (ρ = -0.217)

**Effect sizes:**

- Main Results:
- ETV score did not predict prediction accuracy for either agent (good: ρ = -0.065; bad: ρ = 0.043)- ETV score was not related to belief volatility ω for either agent (good: ρ = 0.025; bad: ρ = -0.014) or Δω (ρ = 0.008)- Higher ETV scores predicted less differentiation in moral impressions between good and bad agents (ETV x Agent interaction: β = 0.037 ± 0.009, t = 4.222)- Higher ETV scores predicted more favorable impressions of bad agent (β = 0.019 ± 0.007) and less favorable impressions of good agent (β = -0.019 ± 0.006)- Higher ETV scores predicted less differentiation in uncertainty ratings (ETV x Agent: β = -0.045 ± 0.009, t = -4.973)- Trust game: Agent effect moderated by ETV score (F(13,119) = 2.142, η² = 0.210)- Higher ETV scores predicted less trust with good agent (ρ = -0.220)- Indirect mediation effect of Δjudgment on Δentrust: effect = -0.812, 95% CI [-1.705, -0.054]- Serial mediation (ETV → Δjudgment → Δentrust → prison violations): indirect effect = 0.099, 95% CI [0.002, 0.274]- Less discrepant trust behavior associated with more prison violations (ρ = -0.208) and aggressive violations (ρ = -0.217)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two agents -- "good" and "bad" deciders) [social] |
| Source content | action/policy (agents' choices between money and shocks to another person) [social] |
| Target type | other (the two agents) [social] |
| Target content | state (mental state; moral character / harm preference / trustworthiness) [social] |

## Algorithmic level

**Winning model:** Hierarchical Gaussian Filter (HGF; 2 params: ω tonic volatility, β prediction noise)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ω (tonic volatility): Governs rate at which beliefs evolve over time; controls volatility of beliefs at second level. Prior mean = -4, prior variance = 1. Estimated in native space. [S] -- captures individual differences in learning rate about social agents' harm preferences.- β (prediction noise): Sensitivity of prior beliefs to the relative utility of different outcomes. Prior mean = 1, prior variance = 1. Estimated in log-space.- μ (latent variable): Trial-wise belief estimate about agent's harm preference (exchange rate between money and pain). Not estimated as a free parameter.- σ (latent variable): Trial-wise uncertainty on beliefs. Not a free parameter.- Prior on x₂ (agent's harm aversion κ): μ₂ = 0.5 (fixed, neutral); σ₂ = 0.35 (fixed).

**Social parameter(s):** ω (tonic volatility) [S] -- captures individual differences in the rate of belief updating about another person's moral character (harm preference). Although ω is a general learning parameter, in this task it is applied specifically to learning about a social agent's preferences.

**Social parameter, fitted value:** ω = -4

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 1-learning-rate Rescorla-Wagner | Rescorla-Wagner | 2 | LME (sum = -6376) |
| 2-learning-rate Rescorla-Wagner (asymmetric) | Rescorla-Wagner | 3 | LME (sum = -6055) |
| Hierarchical Gaussian Filter (HGF) | Bayesian belief updating | 2 | LME (sum = -5920) |

**Comparison metric:** Log-model evidence (LME); Bayesian Model Selection (BMS) with protected exceedance probability

**Fitting method:** individual-level-fit (hierarchical Bayesian; participant-specific parameters estimated)

**Fitted data:** choice behavior (participants' binary predictions of agents' choices)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (agent harm preference (good vs bad agent, differing money-for-shock exchange rates) within the harmfulness-learning task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (20–58)

**Sample size:** N = 119 incarcerated males from a high-security correctional institution in Connecticut; ages 20-58 (M = 34.98, SD = 9.94)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The model-derived ω was higher (more volatile updating) for the bad agent than the good agent, but ω was not related to participants' exposure-to-violence score, indicating harm-learning parameters did not covary with the measured exposure variable.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Sample limited to incarcerated offenders, unknown whether incarceration status impacts the relationship between exposure to violence and harm learning
- community and university samples often suffer from restricted range in ETV scores
- implementing shocks in the task is not as extreme as real-world violence experiences
- need to replicate in non-incarcerated samples with representative ETV range
- future research should vary stimuli used to assess learning considering cultural and situational contexts

**Future directions (from the paper):**

- To test for generalizability, future research should replicate the present findings in a sample of non-incarcerated individuals whose ETV scores are reflective of a healthy range of experiences.
- Future research should continue to investigate components of learning in those exposed to violence and vary the stimuli used to assess learning that consider cultural and situational contexts.
- It is possible that the objective learning of other's harm preferences could be different with more extreme behaviors, which should be investigated.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

---

Study ID `ae7c3b95a8b8f7d2a_s1` · [Open this study on the review website](../index.html#paper/siegel2019a)
