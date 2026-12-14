# Guilbeault et al. (2025), Study 2 of 2

**A simple threshold captures the social learning of conventions**

Guilbeault, D., Caplan, S., & Yang, C. (2025). A simple threshold captures the social learning of conventions. *Proceedings of the National Academy of Sciences* (preprint).

2025 · preprint (explicitly stated: "this is a preprint" on line 91) · [code/repository](https://github.com/scaplan/name-game)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](guilbeault2025a.md) · Study 2

Tags: preregistered, preprint, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In a preregistered dyadic test with no linguistic content, participants' judgments about which signal the partner was really sending matched the threshold model's predictions and were not matched by the probability-matching or majority alternatives. The rule generalizes beyond word learning to inference about a partner's stable intention under noisy evidence, supporting it as a general mechanism for settling on a coordinated interpretation.

**Research question (LLM generated):** Whether the same threshold rule describes how a person infers a partner's intended signal when the signal is sometimes corrupted by noise.

**Study focus (LLM generated):** Threshold-based learning of a partner's stable coordination preference under observation noise (non-linguistic convention learning)

**Task description:** In a preregistered dyadic 'mind-reading game', participants tried to coordinate binary color signals (red or blue) with a partner across a sequence of rounds, having been told that a random scrambler occasionally corrupts the partner's signal; in reality the partner was a simulated sender whose signal sequence was fixed. At the end participants reported which color they believed the sender had been trying to send all along, giving a per-condition rate of correctly identifying the target.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (network partners' or dyadic partner's coordination choices); social; observed actions/names/colors across rounds. |
| Target (learns about) | Group convention (which name or color to adopt for successful coordination); social; shared behavioral rule/convention. |
| f, model | threshold or heuristic rule |
| θ, parameters | none (memory size drawn from a normal distribution with mean 12 and variance 2, set a priori) |
| θ, social parameter | The TP threshold is inherently social |
| Y, fit to | Choice behavior (round-by-round coordination choices) |

## Computational level

**Players:** *Study 1*: Multi-agent (fully-connected network of 24, 48, or 96 participants), symmetric; plus confederate-injection conditions with committed minorities.
*Study 2*: Single agent (participant), dyadic (simulated partner).

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Uncertainty and change; Intention and goal inference; Preference learning; Cooperation, collaboration and coordination; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which color (red or blue) the sender will signal on the next round so as to coordinate.
- Inference: Inferring the sender's stable underlying coordination preference (the 'target' color, always red) from a sequence of 16-24 signals containing apparent scrambling noise.
- Rule acquisition: Deciding whether the observed signal sequence supports the categorical generalization 'the sender means red', given how many counter-signals the Tolerance Principle threshold tolerates for that sequence length.

**Partner type:** artificial (Participants believed they were coordinating with another player, but the sender was a simulated agent emitting a fixed, deterministic signal sequence; participants were told a random scrambler sometimes corrupted the signal, though no scrambler existed.)

**Setting:** online

**Stimuli:** *Study 1*: Human face image, text-entry names, binary coordination feedback (match/mismatch + monetary payoff).
*Study 2*: Binary color choices (red/blue), round-by-round feedback on match/mismatch with monetary rewards.

**Keywords:** Conventions, Social Learning, Optimization, Coordination, Social Networks, Satisficing

### Main results and effect sizes

- The preregistered mind-reading game (800 recruited on Prolific, 782 completing and passing the attention check, 2.25% attrition) was designed specifically to test the tolerance principle prospectively rather than in reanalysis, and to generalize it beyond linguistic conventions
- Participants coordinated binary color signals (red or blue) with a simulated partner over a series of rounds and were told a scrambler sometimes corrupted the signal, so that any single mismatch was ambiguous and they had to infer the partner's stable underlying preference across rounds; in reality no scrambler existed and the partner's signal sequence was fully controlled
- Four conditions varied the number of rounds and the target-to-non-target ratio (16 rounds at 5/8, 18 at 6/9, 20 at 6/10, 24 at 7/12), each with three distinct round-by-round color sequences, chosen so the four models make different preregistered point predictions about how many participants would identify the target
- The tolerance principle was the only model whose predicted fraction was statistically indistinguishable from the human data (p = 0.51, CI [-0.02, 0.05], chi2 = 0.42); every other model differed significantly (all p < .01)
- Ranked by absolute error against the human convergence rate, TP was closest at 0.04, followed by the 2/3rds threshold at 0.07, Luce at 0.12 and optimization at 0.19
- The result held for each stimulus set and across a range of assumed memory window sizes and memory models
- Because the task uses non-linguistic signals and removes normative valuation and sanctions by design, the authors read it as isolating the cognitive process of rule-based pattern detection that underlies conventionalization, and as evidence that a satisficing threshold rather than statistical optimization drives it

**Effect sizes:**

- p = 0.51, CI [-0.02, 0.05], chi2 = 0.42

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (network partners / dyadic partner) [social] |
| Source content | action/policy (observed name or color choices of partners across rounds) [social] |
| Target type | group (shared convention among network members) [social] |
| Target content | action/policy (which name/color convention to adopt for coordination) [social] |

## Algorithmic level

**Winning model:** Tolerance Principle (TP) threshold model, with agent memory size drawn from a normal distribution (mean 12, variance 2); model predictions for each condition were preregistered before data collection. TP was the only model whose predicted fraction of agents identifying the target was statistically indistinguishable from the human data (p = 0.51, CI [-0.02, 0.05], chi-square = 0.42); absolute error rates were TP 0.04, 2/3rds 0.07, Luce 0.12, Optimize 0.19 (all non-TP comparisons significant at p < .01). The imitation model was disqualified a priori because it assumes no memory.

**Family:** threshold or heuristic rule

**Family, as the paper names it (from the paper):** Threshold/satisficing rule (deterministic threshold derived from Tolerance Principle, with sub-threshold probability matching via Luce's Choice Axiom)

**Class:** Threshold-based rule learning / satisficing

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** other sequential update

**Parameters** ([S] marks a social parameter):

- M (memory size): assumed = 12 (from prior work); robustness tested across 8-26. Not a free parameter of TP itself; held constant across models.
- TP threshold = M - M/ln(M): parameter-free, deterministic function of M. For M=12, threshold = 8.
- No free parameters in the TP model itself.
- Bayesian model has 2 free parameters: P(Y) (prior for alternatives) and lambda (learning rate/smoothing). [Not the winning model.]

**Update rule (LLM generated):**

```text
Results 'The Models' (PNAS 2025, p. 3-4): 'the behaviors that an agent encounters via previous interactions are stored in a first-in-first-out queue that can hold a finite number (M) of entries'; 'If the paired agents produce the same name, then that name enters the queue, squeezing out the least recent entry if the memory size M has been reached. If the paired agents produce different names, then they each push the other's name into the queue and eject the least recent entry that contains the name they themselves produced'; TP choice rule: 'for M=12 (i.e., 12 slots in the memory queue), if one choice occupies at least M-M/lnM (where M/lnM represents the maximum number of exceptions a rule can tolerate) or 8 entries in the queue, then the choice becomes "good enough" ... and the agent always provides that choice (i.e., it becomes "productive") ... If none of the choices is productive in this sense, then under the TP model the agent samples a choice randomly from the queue following Luce's Choice Axiom' (no algebraic equation beyond the threshold N − N/ln N)
```

**Social term (LLM generated):**

```text
Same passage: the memory queue holds only names produced by interaction partners ('they each push the other's name into the queue'), so the social input is the entire content of the threshold rule; no separate social term
```

**Social parameter(s):** The TP threshold is inherently social — it determines how much social information (observed partner behavior stored in memory) is "good enough" to adopt a convention. However, it is not a separable social parameter; the entire model concerns social learning.

**Social parameter, fitted value:** The TP threshold is inherently social

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Tolerance Principle (TP) | Threshold/satisficing | 0 | Prediction accuracy (% correct next-round choices) |
| Optimization (OP) | Maximum likelihood / frequency maximization | 0 | Prediction accuracy |
| Imitation (IM) | Imitation / memory-deletion | 0 | Prediction accuracy |
| Luce (probability matching) | Luce Choice Axiom | 0 | Prediction accuracy |
| 2/3rds rule | Fixed threshold | 0 | Prediction accuracy |
| Bayesian rule-learning | Bayesian belief updating | 2 | Tipping point dynamics + convergence rates |

**Comparison metric:** Prediction accuracy (% correct next-round choices); convergence rate comparison to empirical data; absolute error from empirical convergence rates; regression discontinuity magnitude; Proportion Tests (two-sample); chi-squared tests.

**Fitting method:** Simulate-and-compare (agent-based model simulations using participants' actual interaction histories to predict next-round choices; also pure ABM simulations for convergence dynamics)

**Fitted data:** Choice behavior (round-by-round coordination choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | not scored |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N=800 Prolific participants recruited (200 randomized to each of four conditions); 782 completed the task and passed the preregistered attention check (2.25% attrition). Conditions varied the target/non-target ratio and length: 5/8 over 16 rounds, 6/9 over 18, 6/10 over 20, 7/12 over 24, with three distinct color sequences per condition and each participant seeing only one.

**Publication type:** preprint (explicitly stated: "this is a preprint" on line 91)

**Preregistered:** Yes — Study 2 (mind-reading game) was preregistered at OSF (https://osf.io/kqfy5/overview). Study 1 is a reanalysis of previously published data.

**Code / repository:** [https://github.com/scaplan/name-game](https://github.com/scaplan/name-game)

**Limitations (from the paper):**

- The TP is a mechanism for implicit learning with child language acquisition as a paradigmatic case
- its application to social learning is appropriate for similar tasks such as the name game or the mind-reading game, which, by design, remove extrinsic information such as normative valuation or sanctions so as to isolate the cognitive process of rule-based pattern detection underlying conventionalization"
- "both of the experiments we examine assume there are no intrinsic quality differences in the set of possible coordination behaviors, nor features of the social environment (such as public signals of perceived behavior quality)"
- "a further limitation of our modeling approach to the name game is that we compare ABMs using a relatively small sample of experimental networks"
- "the optimization view [...] the accelerating embrace of current AI methodologies (and LLMs specifically) as a framework for simulating human learning is likely to maintain this blind spot

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `doi`: Not available in the text (preprint). MEDIUM confidence.
- `eligibility_flag`: Borderline — ABM comparison without individual-level parameter fitting may not meet strict "computational modeling" criteria. MEDIUM confidence.
- `winning_model`: The TP model is parameter-free (M is shared across all models and assumed, not fitted). HIGH confidence.

## Task figure

![Task figure](../task_figures/a5894b4a391e9517f.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a5894b4a391e9517f_s2` · [Open this study on the review website](../index.html#paper/guilbeault2025b)
