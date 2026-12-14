# Jiménez et al. (2026), Study 1 of 8

**Limited evidence that reputation-based partner choice facilitates information sharing in humans (Study 1, UK sample)**

Jiménez, Á. V., Chang, L., Jensen, K., Lu, H. J., & Mesoudi, A. (2026). Limited evidence that reputation-based partner choice facilitates information sharing in humans. Proceedings of the Royal Society B: Biological Sciences, 293(2050), 20260876. https://doi.org/10.1098/rspb.2026.0876

2026 · peer-reviewed journal · [DOI: 10.1098/rspb.2026.0876](https://doi.org/10.1098/rspb.2026.0876)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: Study 1 · [Study 2](jimenez2026b.md) · [Study 3](jimenez2026c.md) · [Study 4](jimenez2026d.md) · [Study 5](jimenez2026e.md) · [Study 6](jimenez2026f.md) · [Study 7](jimenez2026g.md) · [Study 8](jimenez2026h.md)

Tags: preregistered, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Whether reputation-based partner choice sustains information sharing and costly innovation in a cumulative cultural evolution game in which information free-riding (copying without innovating) and information hoarding (innovating without sharing) are both available. The paper asks whether people preferentially give their knowledge to group members who have a high public reputation for sharing, which is the mechanism that in theory repays the cost of innovation. Study 1 is the initial test, run in parallel in a UK and a Chinese sample, with a hoarding cost of d = 5 credits, a high benefit of innovation (b = 20), reputations equal to the cumulative number of elements shared, 20 trials, and payoff-biased strategy copying possible from one randomly shown group member per round. This row is the UK sample.

**Task description:** Groups of eight participants interacting online in real time played 20 rounds in which each chose whether to pay 10 credits for a 75% chance of discovering a new element, and then whether to let one other group member copy all the elements that member did not yet know, choosing the recipient from a display of every other member's ID and cumulative reputation for sharing. Each participant earned 20 credits per round for every element they knew, paid a 5-credit hoarding cost if they chose not to share, and at the end of each round saw the decisions and relative payoff of one randomly chosen group member.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: own round payoffs (self, non-social) plus the decisions, relative payoffs and public sharing reputations of the other seven group members (group, social). |
| Target (learns about) | Joint: the payoff value of one's own four strategies (self) and which group member to select as the recipient of one's information, based on their reputation for sharing (other/group). |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | beta_rep, p_s |
| Y, fit to | Choice behavior: the participant's round-by-round strategy choice (the crossing of innovate/not with share/not, giving four discrete strategies) and, where reputations were shown, the identity of the group member chosen as recipient of sharing. No self-report, response time or physiological data were fitted. |

## Computational level

**Players:** Multi-agent (groups of 8 real participants interacting in real time), symmetric: every member faces the same two decisions each round and can be chosen as a recipient by any other. 16 groups. No bots in this study.

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Cultural transmission; Partner choice; Cooperation, collaboration and coordination; Reputation; Copy strategies

**Agent goal:**

- Evaluation: Learning the payoff value of each of the four strategies (Open Innovation, Closed Innovation, Open Non-innovation, Closed Non-innovation) from credits received, modeled as Q-values updated at rate alpha.
- Action / policy: Selecting, on each round, whether to pay the innovation cost and whether to let someone copy, and (where reputations were shown) which of the seven other group members to select as the recipient, modeled by the inverse temperature beta and the reputation-weighting parameter beta_rep.

**Partner type:** human (Seven other real Prolific participants in the same real-time group of eight; no bots in this study.)

**Setting:** online

**Stimuli:** A fictional space-exploration scenario with AI-generated images: a Rock Analysis Unit for innovation, an element repository, a Scanner for eavesdropping on another player, randomly generated ID numbers and numeric reputation scores for the other seven group members, and payoff feedback in credits and in real money. The words 'share' and 'sharing' were avoided throughout.

### Main results and effect sizes

- Open Innovation (costly innovation plus information sharing) was the most frequent strategy over the final 50% of trials, with non-overlapping 95% credible intervals against every other strategy, and was already at that level on the first trial, indicating a strong prior rather than something learned.
- Partner choice was better than chance but weak: beta_rep = 0.14, 95% CI [0.06, 0.23], against a simulation-derived threshold of about 0.4 needed to sustain Open Innovation. 79.7% of UK participants had beta_rep well below that threshold.
- Reinforcement learning parameters: alpha = 0.33, 95% CI [0.17, 0.52]; beta = 1.04, 95% CI [0.86, 1.28]. Only beta was unambiguously different from zero by the authors' explicit model comparison, indicating little payoff-driven updating alongside a strong preference for the highest-weighted strategy.
- Payoff-biased strategy copying was effectively absent: p_S1 = 0.04, 95% CI [0.01, 0.08], overlapping almost exactly with p_S0 = 0.03, 95% CI [0.01, 0.06].
- Initial Q values were higher for Open Innovation than for any other strategy: Q1_OI = 3.48, 95% CI [2.68, 4.44].
- The frequency of Open Innovation did not predict the number of accumulated elements across participants, attributed by the authors to the lack of variation in strategy choice.
- Contrary to the preregistered prediction, the UK and Chinese samples did not differ in initial preference for Open Innovation (UK Q1_OI = 3.48 [2.68, 4.44] vs. China 2.72 [2.26, 3.27], overlapping intervals), nor in any other behavioral parameter or strategy frequency.

**Effect sizes:**

- Bayesian posterior means with 95% credible intervals (no frequentist effect sizes are reported anywhere in this article): beta_rep = 0.14 [0.06, 0.23]; alpha = 0.33 [0.17, 0.52]; beta = 1.04 [0.86, 1.28]; p_S1 = 0.04 [0.01, 0.08]; p_S0 = 0.03 [0.01, 0.06]; Q1_OI = 3.48 [2.68, 4.44]. Proportion of participants below the beta_rep = 0.4 threshold: 79.7%. Comprehension check mean 4.30 of 5 (s.d. 0.97). No Cohen's d, r, eta-squared, R-squared, Bayes factor or odds ratio is reported; inference throughout is by credible interval overlap. No p-values reproduced here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (non-social) - the participant's own payoff each round, which updates the Q values of the four strategies; and group (social) - the other seven group members, whose innovate/share decisions and payoffs are visible (via the Scanner in study 1, a full leaderboard in studies 2-4) and whose cumulative reputations for sharing are displayed at the moment of choosing a recipient. [**joint**] |
| Source content | outcome (non-social and social) - own credits per round and other members' round payoffs; action/policy (social) - which strategy each other member played; state (social) - each other member's reputation score, a public running tally of how much they have shared. [**joint**] |
| Target type | self (non-social) - the value of each of one's own four available strategies, carried by the Q values; and other (social) - which specific group member to select as the recipient of one's information, carried by the partner-choice parameter beta_rep operating over other members' reputations. [**joint**] |
| Target content | action/policy value (non-social) - the expected payoff of Open Innovation, Closed Innovation, Open Non-innovation and Closed Non-innovation; and state (social) - the standing of each other group member as a sharer, inferred from their public reputation score and used to choose a partner. [**joint**] |

## Algorithmic level

**Winning model:** A single nine-parameter generative model combining Q-learning over four strategies, softmax choice, reputation-based partner choice and payoff-biased strategy copying, fitted to all participants; there is no 'winning' model in the sense of a comparison between structurally distinct alternatives. Q values attached to Open Innovation, Closed Innovation, Open Non-innovation and Closed Non-innovation are updated from received payoffs at rate alpha and converted to choice probabilities by a softmax with inverse temperature beta; the recipient of sharing is drawn by a softmax over other members' reputation scores with inverse temperature beta_rep; with probability p_S1 (if the observed player scored higher) or p_S0 (if lower or equal) the participant switches to the observed player's strategy; and four initial Q values (Q1_OI, Q1_CI, Q1_ON, Q1_CN) set the priors at trial 1. The exact equations are in electronic supplementary material appendix S2, which was not accessible.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner-style delta-rule value updating over four discrete strategies) with a softmax choice rule, combined with a softmax-over-reputations partner-choice rule and a probabilistic payoff-biased strategy-copying rule; fitted as a multilevel Bayesian model in Stan (cmdstanr) with participant-level parameters nested within groups.

**Class:** Prediction error learning over own payoffs combined with social learning strategies (payoff-biased strategy copying) and reputation-based partner selection. The model is used both generatively, to simulate the experiment and derive preregistered predictions about where in parameter space information sharing can be sustained, and as a measurement model fitted to participants' round-by-round choices.

**MB / MF / Bayesian:** MF (model-free reinforcement learning: a delta-rule update of Q values attached to four discrete strategies, with no model of state transitions). The payoff-biased strategy-copying and reputation-based partner-choice components are social learning heuristics rather than model-based planning.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (0 <= alpha <= 1) - Q-value updating rate; fitted 0.33 [0.17, 0.52]. beta (beta >= 0) - softmax inverse temperature over strategies; fitted 1.04 [0.86, 1.28]. beta_rep [S] (beta_rep >= 0) - strength of reputation-based partner choice, with 0 giving random choice of recipient; fitted 0.14 [0.06, 0.23]. p_S1 [S] - probability of switching to an observed group member's strategy when that member scored higher; fitted 0.04 [0.01, 0.08]. p_S0 [S] - probability of switching when the observed member scored lower or equal; fitted 0.03 [0.01, 0.06]. Q1_OI, Q1_CI, Q1_ON, Q1_CN - initial Q values for the four strategies, giving the prior probability of each on trial 1; only Q1_OI is quoted in the main text, at 3.48 [2.68, 4.44]. In the simulations all parameters were identical across agents and the four initial Q values were equal; in the fits they vary across participants.

**Social parameter(s):** beta_rep [S] is the key social parameter: the inverse temperature of a softmax over other group members' public reputations for sharing, governing how strongly the participant directs their information to high-reputation recipients rather than choosing at random. It is the quantity on which the paper's whole argument rests, because the authors' simulations identify a threshold (about 0.4 in study 1) above which reputation-based partner choice can sustain costly innovation plus sharing. Two further social parameters govern payoff-biased strategy copying from observed group members: p_S1 [S] (copy an observed member who outscored you) and p_S0 [S] (copy one who did not).

**Social parameter, fitted value:** beta_rep, p_s

### Model comparison

- [{"name": "Nine-parameter Q-learning plus partner-choice plus payoff-biased-copying model (study 1 version: alpha, beta, p_S1, p_S0, beta_rep, Q1_OI, Q1_CI, Q1_ON, Q1_CN)", "family": "Q-learning + softmax, with softmax-over-reputation partner choice and probabilistic strategy copying", "n_params": 9, "metric": "Fitted by multilevel Bayesian estimation in Stan
- inference by 95% posterior credible intervals. An 'explicit model comparison' in supplementary table S3 was used to judge which parameters unambiguously differ from zero, implying nested reduced models were also fitted, but the comparison statistic is not named in the main text and the supplement was not accessible."}]. No structurally different alternative account of sharing (for example a norm-based, inequity-averse or reputation-seeking utility model) was formulated or tested.

**Comparison metric:** Bayesian posterior credible intervals (95%) on each parameter are the primary inferential device: a parameter is treated as operating if its 95% credible interval excludes zero, and conditions or samples are compared by whether their credible intervals overlap. In addition the authors refer to an 'explicit model comparison' reported in electronic supplementary material table S3, used to judge which parameters unambiguously differ from zero (for example, in study 1 only beta was unambiguously non-zero by that criterion, and p_s did not differ from zero in studies 2 and 3). The statistic underlying that comparison is not named in the main text and the supplement was not accessible, so whether it is LOO/WAIC, Bayes factors or something else is not known here.

**Fitting method:** individual-level-fit within a multilevel Bayesian framework: the same generative models that had been simulated and preregistered before data collection were fitted to participants' real choice sequences using Bayesian parameter optimization in Stan via cmdstanr in R, producing posterior distributions for each participant's parameters and for the sample as a whole, with parameters allowed to vary across participants and the non-independence of participants within groups modeled explicitly. Number of chains, iterations, priors and convergence diagnostics are not given in the main text; they would be in electronic supplementary material appendix S2, which was not accessible.

**Fitted data:** Choice behavior: the participant's round-by-round strategy choice (the crossing of innovate/not with share/not, giving four discrete strategies) and, where reputations were shown, the identity of the group member chosen as recipient of sharing. No self-report, response time or physiological data were fitted.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging)

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging).

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Anthropology / Cultural evolution

**Method:** behavioural (online, real-time multiplayer, implemented in oTree and recruited via Prolific) combined with agent-based simulation and multilevel Bayesian computational modeling in Stan via cmdstanr in R.

**Population:** Healthy adults, general online community samples (Prolific UK; a university-linked sample in Macau for the China arm of study 1). No clinical or developmental group. (19-78 years (mean 38.72, s.d. 11.91))

**Sample size:** N = 128 (16 groups of 8), recruited online in the UK via Prolific; 73 male, 52 female, 3 other; age mean 38.72 years, s.d. 11.91, range 19-78. Paid GBP 6 per hour for an estimated hour plus a bonus based on final payoff. Comprehension of instructions assessed with five multiple-choice questions, mean 4.30 (s.d. 0.97). Total across all eight experiments in the paper: N = 716.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (preregistered at https://osf.io/fk8wy, with the computational models built and simulated before data collection and used to generate the preregistered predictions)

**Code / repository:** not reported

**Limitations (from the paper):**

- "Despite the improvements of study 2, several methodological limitations remain. First, our implementation of CCE as the linear accumulation of independent elements only captures one simple kind of CCE, sometimes described as 'core CCE'. More elaborate tasks might implement trait interdependencies, branching lineages or recombination ('extended CCE'), or qualitative shifts to new design spaces. These complexities may increase the difficulty of innovation and reduce people's willingness to indiscriminately share information that is more costly to acquire"
- "Second, the timeframe of our experiment, while increased in studies 2-4, was still relatively short. Increasing the number of timesteps further may give more opportunity for hoarding and free-riding to emerge and the partner choice system to be established"
- "Third, innovation and information sharing were the only route to higher payoffs. In reality, costly innovation and information sharing may be compensated by receiving other kinds of benefits, such as food, mating opportunities or money. Future experiments might integrate CCE games such as ours with more traditional PGGs to explore interactions between different kinds of cooperative activities and goods"
- the authors also note that "The lack of payoff-biased copying may be because we rewarded participants based on absolute score. If instead we had rewarded participants based on relative group rank, we may have seen more payoff-biased copying"
- that "we cannot test this in our data given that our groups were independent with no inter-group competition"
- and they characterize their own conclusion as tentative: "our studies provide tentative evidence that people are over-sharers when it comes to information... However, further research is needed to explore the limits of this indiscriminate information sharing".

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule5, wc_rule6 and wc_rule8 (MEDIUM/LOW: scored No because the main text is silent on parameter recovery, model recovery and posterior predictive checks. The supplement was not accessible, so if such analyses exist they are there. These three verdicts should be revisited if the supplement is obtained).
- model_comparison_metric (MEDIUM: the main text refers to an 'explicit model comparison' but never names the statistic; supplement not accessible).
- all_models_tested (MEDIUM: the existence of nested reduced models is inferred from the phrase 'explicit model comparison' and from the fact that individual parameters are judged to differ or not differ from zero by it; the supplement that would confirm this was not accessible).
- model_params, the initial Q values other than Q1_OI (HIGH confidence that they are not quoted numerically in the main text).
- sample_size, gender counts (HIGH confidence in what is printed; the UK study 1 counts do sum correctly to 128, unlike several later studies).
- learning_mode_description (MEDIUM: coded as joint on both source and target because the model simultaneously learns own strategy values from own payoffs and selects partners from others' reputations; an alternative coding would separate these into two learning modes).

---

Study ID `2a9d424297cfbc342_s1` · [Open this study on the review website](../index.html#paper/jimenez2026a)
