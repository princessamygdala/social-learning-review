# Maier et al. (2025), Study 2 of 5

**Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning**

Maier, M., Cheung, V., & Lieder, F. (2025). Learning from outcomes shapes reliance on moral rules versus cost-benefit reasoning. Nature Human Behaviour, 10(2), 268-287. https://doi.org/10.1038/s41562-025-02271-w

2025 · peer-reviewed journal (text read was the accepted-manuscript preprint version; header states 'Accepted for publication in Nature Human Behaviour. This manuscript is a preprint and not the version of record') · [DOI: 10.1038/s41562-025-02271-w](https://doi.org/10.1038/s41562-025-02271-w) · [code/repository](https://osf.io/4up5z)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](maier2025a.md) · Study 2 · [Study 3](maier2025c.md) · [Study 4](maier2025d.md) · [Study 5](maier2025e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, code available, online, Healthy adults, Philosophy

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Moral principles behave less like fixed dispositions and more like decision strategies that people evaluate and update in light of consequences. The updating appears to operate at the level of beliefs about which strategy works rather than reinforcement of individual choices alone, and it carries over into stated moral convictions and into money actually given away.

**Research question (LLM generated):** Whether people revise how much they rely on moral rules versus cost-benefit reasoning after seeing how their moral choices turn out, and whether that revision works through explicit beliefs about which way of deciding tends to succeed.

**Study focus (LLM generated):** Mechanisms of metacognitive moral learning, and transfer to incentive-compatible donation decisions and deontological convictions

**Task description:** Participants faced realistic sacrificial moral dilemmas in which one option was prescribed by a moral rule and the other by cost-benefit reasoning (CBR), chose one, and then observed the consequences of that choice. Feedback was arranged so that either CBR-consistent or rule-consistent choices reliably succeeded (CBR Success vs Rule Success condition). Added an incentive-compatible donation decision, a scale measuring deontological convictions, and self-report measures of the learning mechanism.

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

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Moral learning; Harm and harm avoidance; Prosocial and altruistic learning; Strategy arbitration and selection

**Agent goal:**

- Prediction: Estimating, for a new CBR-action and a new rule-action dilemma, the probability that acting versus omitting would lead to an overall good rather than bad outcome; the winning model-based metacognitive model learns P(good outcome | CBR) and P(good outcome | rule).
- Evaluation: Rating the moral rightness of each candidate action and then the goodness/badness of the observed consequence, which supplies the moral prediction error; also rating deontological and utilitarian convictions afterwards.
- Action / policy: Choosing to act or not in each dilemma, choosing which decision strategy (rules versus CBR) to rely on, and allocating GBP 200 between the CBR charity and the rule charity.

**Partner type:** none (No social counterpart; written dilemmas, no partner or agent. The donation recipients are charities, not interaction partners.)

**Setting:** online

**Stimuli:** Text-based realistic moral dilemma vignettes (adapted from historical events), text-based outcome descriptions (good/bad displayed in green/red), moral rightness ratings (0-100 scale), moral evaluation of outcomes (-100 to +100 scale).

### Main results and effect sizes

- Experiment 2 replicated the learning effect (CBR Success b_log(trial) = 0.15, s.e. = 0.06, z = 2.61, p = 0.005; Rule Success b_log(trial) = -0.12, s.e. = 0.06, z = -2.16, p = 0.015, both one-sided), while the judgment interactions were not significant in either condition
- Cognitive modeling favored model-based metacognitive learning: 78.9% of CBR Success participants were best explained by it, against 61.7% of Rule Success participants best explained by model-based behavioral learning; at the family level 89.4% of CBR Success versus 27.9% of Rule Success were best explained by metacognitive learning
- Participants learned the conditional probabilities of good outcomes given the strategy used: Rule Success rated rule actions as more likely to lead to good outcomes than omissions (delta M = 6.03, 95% CI [0.41, 11.65]) while CBR Success did not (delta M = -3.41), and the reverse held for CBR actions (8.21 vs -5.47), interaction F(1,756) = 17.28
- No evidence for model-free metacognitive learning: the manipulation did not affect emotional reactions to violating a moral rule (t(377.08) = 0.62, p = 0.269, d = 0.06)
- Transfer extended to convictions and money: OUS Sacrificial Harm (t(369.12) = 4.02, d = 0.42), DCS Deontology (t(376.31) = 1.67, p = 0.048, d = 0.17), and donations of GBP 97.70 versus GBP 86.73 (t(377.54) = 1.67, p = 0.047, d = 0.17)
- Transfer was moderated by evidence for metacognitive learning on convictions (OUS b = 0.74, t(376) = 5.01; DCS b = -0.74, t(376) = 3.52) but not on donations (b = 14.36, t(376) = 1.86, p = 0.064)

**Effect sizes:**

- CBR Success b_log(trial) = 0.15, s.e. = 0.06, z = 2.61, p = 0.005; Rule Success b_log(trial) = -0.12, s.e. = 0.06, z = -2.16, p = 0.015, both one-sided; delta M = 6.03, 95% CI [0.41, 11.65]; delta M = -3.41; t(377.08) = 0.62, p = 0.269, d = 0.06; t(369.12) = 4.02, d = 0.42; t(376.31) = 1.67, p = 0.048, d = 0.17; t(377.54) = 1.67, p = 0.047, d = 0.17; OUS b = 0.74, t(376) = 5.01; DCS b = -0.74, t(376) = 3.52; b = 14.36, t(376) = 1.86, p = 0.064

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

**Sample size:** N = 380 analyzed (mean age 42.9, SD 13.2; 192 female, 188 male); 40 excluded for failing the attention check. Preregistered.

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
| Algorithmic | general; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `learning_mode` (MEDIUM): classified as non-social learning; the moral dilemmas involve social content (harm to others), but the learning mechanism itself is individual (no social agent as information source)
- `winning_model` (MEDIUM): no single winning model; MB-M dominates CBR Success, MB-B dominates Rule Success; authors use Bayesian model averaging
- `model_params` (LOW): no mean fitted parameter values reported for any model
- `doi` (MEDIUM): not reported; manuscript is a preprint accepted at Nature Human Behavior
- `eligibility_flag` (MEDIUM): borderline social learning — the learning is about moral decision strategies involving others, but the learning mechanism is non-social | model_family corrected 2026-09-06: previously recorded as Q-learning, which contradicted this row's own winning_model field. The source states 'Unlike the model-based beta-Bernoulli model, the model-free Q-learning model does not learn about the probabilities of the four different outcomes', and the model-based variant wins in both conditions.

---

Study ID `ab7787bb0688efa95_s2` · [Open this study on the review website](../index.html#paper/maier2025b)
