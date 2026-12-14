# Guilbeault et al. (2025), Study 1 of 2

**A simple threshold captures the social learning of conventions**

Guilbeault, D., Caplan, S., & Yang, C. (2025). A simple threshold captures the social learning of conventions. *Proceedings of the National Academy of Sciences* (preprint).

2025 · preprint (explicitly stated: "this is a preprint" on line 91) · [code/repository](https://github.com/scaplan/name-game)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](guilbeault2025b.md)

Tags: preregistered, preprint, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Convention adoption was better described by a threshold rule, in which a person keeps sampling variably until one option's share of remembered experience passes a critical level and then commits to it, than by continuous probability matching or by imitating the majority. The threshold account also reproduced how long networks took to converge and how a committed minority could overturn an established convention, which locates the sharpness of these collective transitions in an individual-level learning rule rather than in network structure.

**Research question (LLM generated):** What rule people use to decide when to adopt a shared name that others in their network are using.

**Study focus (LLM generated):** Social convention learning: emergence, convergence and tipping-point disruption of a shared naming convention in social networks

**Task description:** On each round every player in a fully-connected network is randomly paired with another player, and both independently type a name for the same target face, earning a monetary reward if the names match and a small penalty if they do not. In a follow-up set of networks, a committed minority of confederates who always promote an alternative name is seeded after the network has converged, testing whether the established convention flips.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (network partners' or dyadic partner's coordination choices); social; observed actions/names/colors across rounds. |
| Target (learns about) | Group convention (which name or color to adopt for successful coordination); social; shared behavioral rule/convention. |
| f, model | threshold or heuristic rule |
| θ, parameters | none (memory size M = 12 fixed from prior work; threshold M - M/ln M is a deterministic function of M) |
| θ, social parameter | The TP threshold is inherently social |
| Y, fit to | Choice behavior (round-by-round coordination choices) |

## Computational level

**Players:** *Study 1*: Multi-agent (fully-connected network of 24, 48, or 96 participants), symmetric; plus confederate-injection conditions with committed minorities.
*Study 2*: Single agent (participant), dyadic (simulated partner).

**Agent constellation:** Network [medium confidence] (The manifest bundles two distinct experiments under one study_id: (1) the 'name game' -- participants coordinate on a shared name within fully-connected social networks of 24/48/96 people, with network size and confederate critical-mass/tipping-point dynamics explicitly modeled, which is a clear Network paradigm; and (2) a separate preregistered dyadic 'mind-reading game' with a single simulated partner, which alone would be closer to Dyadic-observation. Coded as Network based on the paper's dominant and more extensively reported paradigm (the multi-network name game); this is a judgment call since the study_id conflates two different topologies.)

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Groups, identity and social structure; Advice, instruction and communicated information; Norm learning; Conformity and majority influence; Social transmission and cascades; Collective decision-making; Cooperation, collaboration and coordination; Cultural transmission; Language and communication

**Agent goal:**

- Prediction: Predicting which name the randomly assigned round partner will type, in order to match it.
- Action / policy: Selecting which name to produce on the next round by sampling from the memory queue of past encountered names (probabilistically before threshold, deterministically after).
- Rule acquisition: Acquiring the shared naming convention as a categorical rule: a name becomes 'productive' (always produced) once it occupies at least M - M/lnM of the memory queue, i.e. once exceptions fall below the Tolerance Principle threshold.

**Partner type:** human (Other human players in 24/48/96-person fully connected networks; in the tipping-point trials, a seeded committed minority of confederates who were instructed always to promote an alternative name and whom naive players took to be ordinary players.)

**Setting:** online

**Stimuli:** *Study 1*: Human face image, text-entry names, binary coordination feedback (match/mismatch + monetary payoff).
*Study 2*: Binary color choices (red/blue), round-by-round feedback on match/mismatch with monetary rewards.

**Keywords:** Conventions, Social Learning, Optimization, Coordination, Social Networks, Satisficing

### Main results and effect sizes

- The first study reanalysed 16 network trials of the name game from Centola and Baronchelli (2015) and Centola et al. (2018), simulating each participant's memory of their own past interactions and comparing four agent-based models: the tolerance principle threshold (TP), optimization, imitation and Luce probability matching
- Learning was two-stage: coordination success rose steeply as a name approached the 8-of-12 memory threshold and then flattened once it was reached, a discontinuity confirmed by regression discontinuity analysis, and sweeping all possible thresholds placed the effect's peak exactly at the value TP predicts
- Before the threshold, choice matched Luce sampling rather than optimization: the frequency of a name in memory correlated with the probability of choosing it (r = 0.84, p < 2.2e-16) and the plurality name, occupying 48% of memory slots on average, was chosen only 61% of the time rather than the 100% optimization requires
- After memory saturated, TP predicted participants' next-round choice 87.9% of the time, against 81.1% for imitation, 75.2% for optimization and 53.4% for Luce (all p < .00001, n = 8893 trial-level observations); on the tipping-point dataset the figures were 89%, 79%, 77% and 53.9%
- A direct test of divergent predictions used the 949 observations where a participant held exactly 7 instances of the original convention and 5 of the alternative: optimization predicts the alternative is never produced while TP predicts 5/12 = 42%, and the empirical rate of 29% was significantly closer to TP (p < .00001)
- Only TP reproduced both stages: it matched the empirical 20-30 round convergence across network sizes of 24, 48 and 96 where imitation and optimization converged far too quickly and Luce too slowly, and it reproduced tipping points at the empirical critical mass of about 25% where imitation and Luce flipped conventions at implausibly small critical masses of 10% or less
- Imitation's memory rule was independently implausible: it predicts a switched-away name is never returned to, yet when participants switched names between adjacent rounds (5029 trials) they produced a name from their own past history about 51% of the time
- Results were robust to varying memory size from 8 to 26, to heterogeneous memory across agents, to alternative memory-update schemes, and to adding noise, which systematically worsened rather than improved every model; TP also outperformed a 2/3rds threshold rule by 22.5 percentage points on average in the memory conditions where the two diverge, and a standard Bayesian rule-learning model performed poorly despite exhaustive parameter tuning

**Effect sizes:**

- r = 0.84, p < 2.2e-16

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (network partners / dyadic partner) [social] |
| Source content | action/policy (observed name or color choices of partners across rounds) [social] |
| Target type | group (shared convention among network members) [social] |
| Target content | action/policy (which name/color convention to adopt for coordination) [social] |

## Algorithmic level

**Winning model:** Tolerance Principle (TP) threshold agent-based model: agents store the last M = 12 partner names in a first-in-first-out memory queue and switch to deterministic production of a name once its count exceeds M - M/ln M (8 of 12), sampling probabilistically per Luce's axiom before that threshold. TP beat the Optimize (OP) model of Centola et al. (2018), the Luce model, an imitation/pure-recency model, a 2/3rds threshold rule and a standard Bayesian rule-learning model, both on round-by-round next-choice prediction and on reproducing the empirical 20-25% critical-mass tipping point.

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

**Study design:** experiment (controlled levels of noise in observed behavioral signals (preregistered dyadic experiment) and social-network coordination 'name game' paradigms (network size, dissenter/tipping-point conditions))

**Field of study:** Psychology

**Method:** Behavioral / online (Prolific for Study 2; lab-based for Study 1 from prior experiments)

**Population:** healthy adults

**Sample size:** Archival human data, not collected by these authors: 16 unique network trials from Centola & Baronchelli (2015) and Centola et al. (2018). 264 participants across the six original fully-connected networks (3 x 24, 2 x 48, 1 x 96), plus ten committed-minority networks ranging from 20 to 30 people (confederate data excluded from all behavioral analyses).

**Publication type:** preprint (explicitly stated: "this is a preprint" on line 91)

**Preregistered:** Yes — Study 2 (mind-reading game) was preregistered at OSF (https://osf.io/kqfy5/overview). Study 1 is a reanalysis of previously published data.

**Role of modeling:** characterization (The threshold model was fit and compared against human round-by-round choices across noise levels and network conditions and reproduced human learning/convergence rates better than imitation or optimization, but parameters were not experimentally set (model characterizes behavior).)

**Code / repository:** [https://github.com/scaplan/name-game](https://github.com/scaplan/name-game)

**Limitations (from the paper):**

- The TP is a mechanism for implicit learning with child language acquisition as a paradigmatic case
- its application to social learning is appropriate for similar tasks such as the name game or the mind-reading game, which, by design, remove extrinsic information such as normative valuation or sanctions so as to isolate the cognitive process of rule-based pattern detection underlying conventionalization"
- "both of the experiments we examine assume there are no intrinsic quality differences in the set of possible coordination behaviors, nor features of the social environment (such as public signals of perceived behavior quality)"
- "a further limitation of our modeling approach to the name game is that we compare ABMs using a relatively small sample of experimental networks"
- "the optimization view [...] the accelerating embrace of current AI methodologies (and LLMs specifically) as a framework for simulating human learning is likely to maintain this blind spot

**Future directions (from the paper):**

- A productive direction for future research is to explore the possibility of recovering threshold learning through extensions of Bayesian or related optimization frameworks.
- Studying how such factors influence threshold dynamics in convention learning is a valuable direction for future research [i.e. intrinsic quality differences and public signals of perceived behavior quality].
- Verifying the functional form of the threshold at play will require future research with greater access to measurements of micro-level psychological processing, possibly through the inclusion of neuro-imaging data.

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

Study ID `a5894b4a391e9517f_s1` · [Open this study on the review website](../index.html#paper/guilbeault2025a)
