# Maier et al. (2025), Study 5 of 5

**Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning**

Maier, M., Cheung, V., & Lieder, F. (2025). Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning. Nature Human Behaviour, 10(2), 268-287. https://doi.org/10.1038/s41562-025-02271-w

2025 · peer-reviewed journal (text read was the accepted-manuscript preprint version; header states 'Accepted for publication in Nature Human Behaviour. This manuscript is a preprint and not the version of record') · [DOI: 10.1038/s41562-025-02271-w](https://doi.org/10.1038/s41562-025-02271-w) · [code/repository](https://osf.io/4up5z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](maier2025a.md) · [Study 2](maier2025b.md) · [Study 3](maier2025c.md) · [Study 4](maier2025d.md) · Study 5

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, code available, online, Healthy adults, Philosophy

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning from moral consequences changes something the person carries with them: convictions and consequential giving shift in a later study with a different cover story, and the shift again tracks those who learned about strategies rather than about particular choices. Moral learning in the laboratory can thus have effects outside the task that produced it.

**Research question (LLM generated):** Whether a moral strategy learned in one session transfers to moral convictions and real donations in what participants took to be a separate, unrelated study.

**Study focus (LLM generated):** Ruling out demand characteristics: transfer measured in a separately framed donation study whose participants had completed Experiment 4a

**Task description:** Participants completed only transfer measures - the utilitarian and deontological moral-conviction measures from Experiments 2 and 3 and incentive-compatible donation decisions using the Human Challenge Trials and Animal Research vignettes from Experiment 3, with one randomly chosen participant's decision actually executed.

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

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Moral learning; Harm and harm avoidance

**Agent goal:**

- Evaluation: Rating agreement with the OUS Sacrificial Harm items and the DCS Deontology items, i.e. evaluating the acceptability of harming some people for a greater aggregate benefit.
- Action / policy: Allocating GBP 200 between the CBR-consistent charity and the rule-consistent charity in each of two vignettes.

**Partner type:** none (No social counterpart; questionnaire and allocation decisions only. Charities are beneficiaries, not interaction partners.)

**Setting:** online

**Stimuli:** Text-based realistic moral dilemma vignettes (adapted from historical events), text-based outcome descriptions (good/bad displayed in green/red), moral rightness ratings (0-100 scale), moral evaluation of outcomes (-100 to +100 scale).

### Main results and effect sizes

- The second, seemingly unrelated study measured moral convictions and donation behavior, so that any transfer could not be attributed to participants inferring the experimenter's hypothesis
- All transfer effects from Experiments 1-3 replicated across the two separate experiments: evidence for metacognitive learning moderated the effect of condition on the OUS Sacrificial Harm subscale (b = 0.81, t(723) = 7.79), the DCS Deontology subscale (b = -0.62, t(723) = 4.82) and donations (b = 8.69, t(723) = 4.06)
- Including evidence for metacognitive learning as a covariate, condition had a main effect on all three: OUS (b = 2.16, t(723) = 8.77), DCS Deontology (b = -1.64, t(723) = 5.33) and donations (b = 20.54, t(723) = 4.04)
- Experiment 4 also ruled out changes in risk aversion as an alternative account of the learning and transfer effects

**Effect sizes:**

- b = 0.81, t(723) = 7.79; b = -0.62, t(723) = 4.82; b = 8.69, t(723) = 4.06; b = 2.16, t(723) = 8.77; b = -1.64, t(723) = 5.33; b = 20.54, t(723) = 4.04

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

**Field of study:** Philosophy

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 727. Run on Prolific from a different researcher's account as a study called "Donation decisions" (UCL IRB), opening about half an hour after Experiment 4a and visible only to workers who had completed it.

**Publication type:** peer-reviewed journal (text read was the accepted-manuscript preprint version; header states 'Accepted for publication in Nature Human Behaviour. This manuscript is a preprint and not the version of record')

**Preregistered:** Yes (all four experiments preregistered: Exp 1: https://osf.io/jtwvs; Exp 2: https://osf.io/7ds8a; Exp 3: https://osf.io/7guj6; Exp 4: https://osf.io/dgsfb). Computational modeling in Experiment 2 was exploratory; replicated with preregistration in Experiments 3 and 4.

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

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `learning_mode` (MEDIUM): classified as non-social learning; the moral dilemmas involve social content (harm to others), but the learning mechanism itself is individual (no social agent as information source)
- `winning_model` (MEDIUM): no single winning model; MB-M dominates CBR Success, MB-B dominates Rule Success; authors use Bayesian model averaging
- `model_params` (LOW): no mean fitted parameter values reported for any model
- `doi` (MEDIUM): not reported; manuscript is a preprint accepted at Nature Human Behavior
- `eligibility_flag` (MEDIUM): borderline social learning — the learning is about moral decision strategies involving others, but the learning mechanism is non-social | model_family corrected 2026-09-06: previously recorded as Q-learning, which contradicted this row's own winning_model field. The source states 'Unlike the model-based beta-Bernoulli model, the model-free Q-learning model does not learn about the probabilities of the four different outcomes', and the model-based variant wins in both conditions.

---

Study ID `ab7787bb0688efa95_s5` · [Open this study on the review website](../index.html#paper/maier2025e)
