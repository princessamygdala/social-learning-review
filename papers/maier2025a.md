# Maier et al., Study 1 of 5

**Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning**

Maier, M., Cheung, V., & Lieder, F. (2025). Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning. Nature Human Behaviour, 10(2), 268-287. https://doi.org/10.1038/s41562-025-02271-w

2025 · peer-reviewed journal (text read was the accepted-manuscript preprint version; header states 'Accepted for publication in Nature Human Behaviour. This manuscript is a preprint and not the version of record') · [DOI: 10.1038/s41562-025-02271-w](https://doi.org/10.1038/s41562-025-02271-w) · [code/repository](https://osf.io/4up5z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](maier2025b.md) · [Study 3](maier2025c.md) · [Study 4](maier2025d.md) · [Study 5](maier2025e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, code available, online, Healthy adults, Philosophy

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Feedback shifted people toward whichever way of deciding had been working, and the shift generalized to their stated moral outlook and to a real donation, persisting across sessions. What is learned here is at the level of which decision strategy to use rather than which action to take, which means broad moral positions can be acquired from experience of consequences.

**Research question (LLM generated):** Whether seeing how past moral decisions turned out changes how much people rely on moral rules rather than on weighing costs and benefits.

**Study focus (LLM generated):** Metacognitive moral learning: whether observing the consequences of past moral decisions shifts reliance on moral rules versus cost-benefit reasoning

**Task description:** Participants faced realistic sacrificial moral dilemmas in which one option was prescribed by a moral rule and the other by cost-benefit reasoning (CBR), chose one, and then observed the consequences of that choice. Feedback was arranged so that either CBR-consistent or rule-consistent choices reliably succeeded (CBR Success vs Rule Success condition). 13 trials of the moral learning paradigm.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; outcomes (moral consequences) of one's own moral decisions. |
| Target (learns about) | Self; own decision strategy (reliance on moral rules vs. cost-benefit reasoning). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | α (prior precision), τ (inverse temperature) |
| Y, fit to | Choice behavior (binary: CBR option vs. rule option on each trial) |

## Computational level

**Players:** Single agent (participant), no interactive partner. Two between-subject conditions (CBR Success, Rule Success).

**Agent constellation:** Individual (Participants face a series of hypothetical moral dilemmas alone and receive deterministic outcome feedback by condition; no live social partner or interactive target is present, even though the dilemma content is socially framed (harm to hypothetical others).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Moral learning; Harm and harm avoidance

**Agent goal:**

- Evaluation: Rating on each trial how morally right the action under consideration is (0-100), and then rating how good or bad the observed consequence was (-100 to 100); this moral evaluation is the reward signal the authors' theory assumes.
- Action / policy: Choosing yes/no in each dilemma, and, at the meta level, selecting whether to let a moral rule or cost-benefit reasoning determine that choice on subsequent dilemmas.

**Partner type:** none (No social counterpart. Participants read written vignettes alone; the people in the dilemmas are hypothetical characters and there is no partner, confederate or agent.)

**Setting:** online

**Stimuli:** Text-based realistic moral dilemma vignettes (adapted from historical events), text-based outcome descriptions (good/bad displayed in green/red), moral rightness ratings (0-100 scale), moral evaluation of outcomes (-100 to +100 scale).

### Main results and effect sizes

- Experiment 1: in the CBR Success condition the proportion choosing the cost-benefit option rose from 51.8% (95% CI [44.5, 59.0]) on the first trial to 68.2% (95% CI [61.2, 74.7]) on the last; in the Rule Success condition it fell from 55.7% (95% CI [48.4, 62.9]) to 44.3% (95% CI [37.1, 51.6])
- Logistic mixed-effects: CBR Success became more inclined to choose the CBR option with each decision (b_log(trial) = 0.208, z = 3.66, one-sided) and Rule Success more inclined to choose the rule option (b_log(trial) = -0.203, z = -3.63)
- Moral judgments moved in the same direction but more weakly: in CBR Success, rated rightness rose for CBR-endorsed actions (b = 2.40, 95% CI [0.56, 4.24]) and fell for actions CBR opposed (b = -0.96), with a trial x action-type interaction (b = -1.68, t(2340.73) = -2.20, p = 0.028); the equivalent interaction in Rule Success was not significant (b = -1.45, t(2239.64) = -1.91, p = 0.057)
- Transfer: utilitarianism on the Oxford Utilitarianism Scale Sacrificial Harm subscale was higher in CBR Success than Rule Success (t(383.31) = 5.51, d = 0.56, one-sided)

**Effect sizes:**

- b_log(trial) = 0.208, z = 3.66, one-sided; b_log(trial) = -0.203, z = -3.63; b = 2.40, 95% CI [0.56, 4.24]; b = -0.96; b = -1.68, t(2340.73) = -2.20, p = 0.028; b = -1.45, t(2239.64) = -1.91, p = 0.057; t(383.31) = 5.51, d = 0.56, one-sided

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome [non-social] |
| Target type | self [non-social] |
| Target content | action/policy [non-social] |

## Algorithmic level

**Winning model:** Model-based metacognitive learning (Beta-Bernoulli Bayesian updating over strategy-outcome probabilities; 2 params: α [prior precision], τ [inverse temperature])  Note: There is no single "winning model" across all participants. In the CBR Success condition, the model-based metacognitive learning model (MB-M) best explains the majority (74-87% across experiments). In the Rule Success condition, the model-based behavioral learning model (MB-B) best explains the majority (50-62%). The authors use Bayesian model averaging rather than selecting a single winning model.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian beta-Bernoulli belief updating (conjugate); Q-learning is the losing model-free comparator

**Class:** Strategy selection learning / meta-control learning (prediction error learning at the level of decision strategies rather than specific actions)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α (prior precision for Beta distribution): Controls strength of prior belief; higher α = slower learning. Prior: Gamma(shape = 2.57, rate = 0.54). No mean fitted values reported.
- τ (inverse decision temperature): Controls determinism of strategy selection via softmax. Prior: Lognormal(0, 1.4). No mean fitted values reported.

**Update rule (LLM generated):**

```text
Posterior on the probability that CBR yields good outcomes after t trials: P(θ_t^CBR | MJ_1, …, MJ_t, M_1, …, M_t) = Beta(α + Σ_{i=1}^{t} 𝟙(C_i = CBR and R_i > 0), α + Σ_{i=1}^{t} 𝟙(C_i = CBR and R_i < 0)) (Eq. 4); for rules: Beta(α + Σ_{i=1}^{t} 𝟙(C_i = rules and R_i > 0), α + Σ_{i=1}^{t} 𝟙(C_i = rules and R_i < 0)) (Eq. 5); choice p_t(s, CBR) = e^{τ × θ_t^CBR} / (e^{τ × θ_t^CBR} + e^{τ × θ_t^rules}) (Eq. 6) (Methods, 'Model-based metacognitive learning (beta-Bernoulli updating)', Nat Hum Behav, doi 10.1038/s41562-025-02271-w)
```

**Social parameter(s):** None. No parameters are specifically social; learning occurs over moral decision strategies (rules vs. CBR), not over social agents or social information.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| MB-M (Model-Based Metacognitive) | Bayesian belief updating (Beta-Bernoulli) | 2 | Marginal likelihood (bridge sampling) + BMS |
| MF-M (Model-Free Metacognitive) | Q-learning | 2 | Marginal likelihood (bridge sampling) + BMS |
| C-M (Constant Metacognitive / No Learning) | Constant probability | 1 | Marginal likelihood (bridge sampling) + BMS |
| MB-B (Model-Based Behavioral) | Bayesian belief updating (Beta-Bernoulli) | 2 | Marginal likelihood (bridge sampling) + BMS |
| MF-B (Model-Free Behavioral) | Q-learning | 2 | Marginal likelihood (bridge sampling) + BMS |
| C-B (Constant Behavioral / No Learning) | Constant probability | 1 | Marginal likelihood (bridge sampling) + BMS |

**Comparison metric:** Marginal likelihood estimated via bridge sampling; Bayesian model selection (BMS) with exceedance probabilities; family-level inference using spm_compare_families; inclusion Bayes factors for metacognitive vs. behavioral learning families.

**Fitting method:** Individual-level fit (models fitted separately for each participant using Stan/RStan with bridge sampling for marginal likelihoods)

**Fitted data:** Choice behavior (binary: CBR option vs. rule option on each trial)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (condition assignment (CBR Success vs Rule Success) determining whether cost-benefit reasoning or moral-rule following consistently leads to good outcomes across a series of moral dilemmas)

**Field of study:** Philosophy

**Method:** Behavioral / online

**Population:** healthy adults

**Sample size:** N = 387 analyzed (mean age 42.2, SD 13.3; 194 female, 191 male, 2 unreported). CBR Success n = 195, Rule Success n = 192. Excluded: 0 too fast, 34 failed attention check. Preregistered.

**Publication type:** peer-reviewed journal (text read was the accepted-manuscript preprint version; header states 'Accepted for publication in Nature Human Behaviour. This manuscript is a preprint and not the version of record')

**Preregistered:** Yes (all four experiments preregistered: Exp 1: https://osf.io/jtwvs; Exp 2: https://osf.io/7ds8a; Exp 3: https://osf.io/7guj6; Exp 4: https://osf.io/dgsfb). Computational modeling in Experiment 2 was exploratory; replicated with preregistration in Experiments 3 and 4.

**Role of modeling:** mediator / correlate (The condition determined which strategy (CBR vs rules) accrued positive value / higher good-outcome probability, and model-derived evidence for metacognitive learning moderated transfer of the condition effect to moral convictions and donation decisions.)

**Code / repository:** [https://osf.io/4up5z](https://osf.io/4up5z)

**Limitations (from the paper):**

- Our experiments were not optimized for this comparison [model-based vs. model-free], and our models also differed along another dimension"
- "the model-free model learns from continuous moral evaluations, whereas the model-based model learns only about the probabilities of binary events"
- "there is a possibility of rationalization" in the model-based behavioral measure
- "we did not find any relationships with stable individual differences" predicting metacognitive learning
- "it remains unclear which types of people are more likely to engage in metacognitive moral learning"
- "follow-up research could test how stable the moral learning induced by our paradigm is over time"
- "the two experiments were still conducted relatively close together in time"
- "our experiments focused on learning from consequences" and other learning signals (e.g., social) remain unexplored.

**Future directions (from the paper):**

- Future research could test this interpretation by conducting experiments in which a salient moral rule is held constant.
- Future work could explore this by developing a scale that includes different questions, some of which are focused more on the action and others that are focused more on the outcomes, and validating those questions against behavioral measures.
- A definitive answer will require an experimental paradigm where model-based and model-free mechanisms produce qualitatively different behaviors
- to address this limitation, we are developing an extension of the two-step task to moral decisions.
- It remains unclear which types of people are more likely to engage in metacognitive moral learning.
- Follow-up research could test how stable the moral learning induced by our paradigm is over time ... it would be necessary to implement these studies with a larger time delay to draw stronger conclusions about how long these effects last.
- Future research could explore the effects of variations in the reinforcement schedule, for example introducing probabilistic rewards rather than the rule and CBR options always or never leading to success.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `learning_mode` (MEDIUM): classified as non-social learning; the moral dilemmas involve social content (harm to others), but the learning mechanism itself is individual (no social agent as information source)
- `winning_model` (MEDIUM): no single winning model; MB-M dominates CBR Success, MB-B dominates Rule Success; authors use Bayesian model averaging
- `model_params` (LOW): no mean fitted parameter values reported for any model
- `doi` (MEDIUM): not reported; manuscript is a preprint accepted at Nature Human Behavior
- `eligibility_flag` (MEDIUM): borderline social learning — the learning is about moral decision strategies involving others, but the learning mechanism is non-social | model_family corrected 2026-09-06: previously recorded as Q-learning, which contradicted this row's own winning_model field. The source states 'Unlike the model-based beta-Bernoulli model, the model-free Q-learning model does not learn about the probabilities of the four different outcomes', and the model-based variant wins in both conditions.

---

Study ID `ab7787bb0688efa95_s1` · [Open this study on the review website](../index.html#paper/maier2025a)
