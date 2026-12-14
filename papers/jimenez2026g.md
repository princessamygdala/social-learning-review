# Jiménez et al. (2026), Study 7 of 8

**Limited evidence that reputation-based partner choice facilitates information sharing in humans (Study 4a, reputation removed, high benefit)**

Jiménez, Á. V., Chang, L., Jensen, K., Lu, H. J., & Mesoudi, A. (2026). Limited evidence that reputation-based partner choice facilitates information sharing in humans. Proceedings of the Royal Society B: Biological Sciences, 293(2050), 20260876. https://doi.org/10.1098/rspb.2026.0876

2026 · peer-reviewed journal · [DOI: 10.1098/rspb.2026.0876](https://doi.org/10.1098/rspb.2026.0876)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](jimenez2026a.md) · [Study 2](jimenez2026b.md) · [Study 3](jimenez2026c.md) · [Study 4](jimenez2026d.md) · [Study 5](jimenez2026e.md) · [Study 6](jimenez2026f.md) · Study 7 · [Study 8](jimenez2026h.md)

Tags: preregistered, online, Healthy adults, Anthropology / Cultural evolution

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Whether reputation-based partner choice sustains information sharing and costly innovation in a cumulative cultural evolution game in which information free-riding (copying without innovating) and information hoarding (innovating without sharing) are both available. The paper asks whether people preferentially give their knowledge to group members who have a high public reputation for sharing, which is the mechanism that in theory repays the cost of innovation. Study 4 removed reputation entirely: if a participant chose to share, the computer picked the recipient at random, there were no reputation scores, and sharing had no consequence beyond giving another member information. Study 4a is the high-benefit arm (b = 20), where the models predict Closed Innovation should dominate if payoff-biased copying occurs, and indifference between Open and Closed Innovation if it does not.

**Task description:** Groups of eight participants interacting online in real time played 30 rounds of the innovate-and-share game with b = 20, but with no reputation information displayed and with the recipient of any shared information selected at random by the computer, so that sharing could not be repaid through preferential treatment. Participants still saw a leaderboard of all members' payoffs and choices at the end of each round.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: own round payoffs (self, non-social) plus the decisions, relative payoffs and public sharing reputations of the other seven group members (group, social). |
| Target (learns about) | Joint: the payoff value of one's own four strategies (self) and which group member to select as the recipient of one's information, based on their reputation for sharing (other/group). |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | beta_rep, p_s |
| Y, fit to | Choice behavior: the participant's round-by-round strategy choice (the crossing of innovate/not with share/not, giving four discrete strategies) and, where reputations were shown, the identity of the group member chosen as recipient of sharing. No self-report, response time or physiological data were fitted. |

## Computational level

**Players:** Multi-agent (groups of 8 real participants interacting in real time), symmetric, with recipients of sharing assigned at random by the computer rather than chosen. 10 groups. No bots.

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Cultural transmission; Partner choice; Cooperation, collaboration and coordination; Reputation; Copy strategies

**Agent goal:**

- Evaluation: Learning the payoff value of each of the four strategies (Open Innovation, Closed Innovation, Open Non-innovation, Closed Non-innovation) from credits received, modeled as Q-values updated at rate alpha.
- Action / policy: Selecting, on each round, whether to pay the innovation cost and whether to let someone copy, and (where reputations were shown) which of the seven other group members to select as the recipient, modeled by the inverse temperature beta and the reputation-weighting parameter beta_rep.

**Partner type:** human (Seven other real UK Prolific participants in the same real-time group of eight; no bots.)

**Setting:** online

**Stimuli:** A fictional space-exploration scenario with AI-generated images: a Rock Analysis Unit for innovation, an element repository, and a leaderboard showing every group member's decisions and payoff at the end of each round, with payoff feedback in credits and real money. No reputation scores were displayed in this study and the recipient of any shared information was assigned at random by the computer. The words 'share' and 'sharing' were avoided throughout.

### Main results and effect sizes

- By design partner choice was essentially absent: beta_rep = 0.06, 95% CI [0.03, 0.12], with recipient choice at chance levels.
- Contrary to the preregistered hypothesis that Closed Innovation would dominate, Open Innovation was still the most frequent strategy over the final 50% of trials.
- As predicted, however, Open Innovation was less frequent than in the equivalent conditions of studies 2 and 3 where partner choice was possible, confirmed by cross-study comparisons.
- In 2 of the 10 groups Closed Innovation ended above Open Innovation, so some participants did learn that hoarding was at least as good once reputation was removed.
- The strong initial preference for Open Innovation seen in studies 1-3 disappeared: the credible interval for Q1_OI now overlapped those of the other strategies.
- Reinforcement learning and payoff-biased strategy copying parameters were largely identical to the previous studies.
- Elements still accumulated, though more slowly than in the other studies, so cumulative culture occurred without partner choice.

**Effect sizes:**

- Bayesian posterior means with 95% credible intervals (no frequentist effect sizes anywhere in this article): beta_rep = 0.06 [0.03, 0.12]. Credible intervals for Q1_OI now overlap those of the other three strategies (values not quoted numerically). 2 of 10 groups ended with Closed Innovation above Open Innovation. Comprehension check mean 1.93 of 2 (s.d. 0.27), using two questions after the three reputation-related questions were dropped. Values of alpha, beta, p_s and beta_PB are described as largely identical to previous studies and are not quoted numerically. No Cohen's d, r, eta-squared, R-squared, Bayes factor or odds ratio is reported. No p-values reproduced here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (non-social) - the participant's own payoff each round, which updates the Q values of the four strategies; and group (social) - the other seven group members, whose innovate/share decisions and payoffs are visible (via the Scanner in study 1, a full leaderboard in studies 2-4) and whose cumulative reputations for sharing are displayed at the moment of choosing a recipient. [**joint**] |
| Source content | outcome (non-social and social) - own credits per round and other members' round payoffs; action/policy (social) - which strategy each other member played; state (social) - each other member's reputation score, a public running tally of how much they have shared. [**joint**] |
| Target type | self (non-social) - the value of each of one's own four available strategies, carried by the Q values; and other (social) - which specific group member to select as the recipient of one's information, carried by the partner-choice parameter beta_rep operating over other members' reputations. [**joint**] |
| Target content | action/policy value (non-social) - the expected payoff of Open Innovation, Closed Innovation, Open Non-innovation and Closed Non-innovation; and state (social) - the standing of each other group member as a sharer, inferred from their public reputation score and used to choose a partner. [**joint**] |

## Algorithmic level

**Winning model:** A single nine-parameter generative model combining Q-learning over four strategies, softmax choice, reputation-based partner choice and payoff-biased strategy copying, fitted to all participants; there is no 'winning' model in the sense of a comparison between structurally distinct alternatives. Q values attached to Open Innovation, Closed Innovation, Open Non-innovation and Closed Non-innovation are updated from received payoffs at rate alpha and converted to choice probabilities by a softmax with inverse temperature beta; the recipient of sharing is drawn by a softmax over other members' reputation scores with inverse temperature beta_rep; strategy copying occurs with overall probability p_s and is directed at high-scoring players with strength beta_PB (the revised study 2-4 formulation replacing study 1's p_S1 and p_S0); and four initial Q values (Q1_OI, Q1_CI, Q1_ON, Q1_CN) set the priors at trial 1. The exact equations are in electronic supplementary material appendix S2, which was not accessible.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner-style delta-rule value updating over four discrete strategies) with a softmax choice rule, combined with a softmax-over-reputations partner-choice rule and a probabilistic payoff-biased strategy-copying rule; fitted as a multilevel Bayesian model in Stan (cmdstanr) with participant-level parameters nested within groups.

**Class:** Prediction error learning over own payoffs combined with social learning strategies (payoff-biased strategy copying) and reputation-based partner selection. The model is used both generatively, to simulate the experiment and derive preregistered predictions about where in parameter space information sharing can be sustained, and as a measurement model fitted to participants' round-by-round choices.

**MB / MF / Bayesian:** MF (model-free reinforcement learning: a delta-rule update of Q values attached to four discrete strategies, with no model of state transitions). The payoff-biased strategy-copying and reputation-based partner-choice components are social learning heuristics rather than model-based planning.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (0 <= alpha <= 1) - Q-value updating rate; fitted value not quoted numerically in the main text for this study (shown only in figure 3 and supplementary tables S5-S7, which were not accessible). beta (beta >= 0) - softmax inverse temperature over the four strategies; fitted value not quoted numerically in the main text for this study. beta_rep [S] (beta_rep >= 0) - strength of reputation-based partner choice; fitted 0.06 [0.03, 0.12] (near zero by design, since no reputation information was available and recipients were assigned at random). p_s [S] - overall probability of engaging in payoff-biased strategy copying; fitted value not quoted numerically in the main text for this study. beta_PB [S] (beta_PB >= 0) - strength with which the strategy of high-scoring rather than randomly chosen players is copied; fitted value not quoted numerically in the main text for this study. Q1_OI, Q1_CI, Q1_ON, Q1_CN - initial Q values setting the prior probability of each strategy on trial 1; not quoted numerically in the main text for this study.

**Social parameter(s):** beta_rep [S] is the key social parameter: the inverse temperature of a softmax over other group members' public reputations for sharing, governing how strongly the participant directs their information to high-reputation recipients rather than at random. The authors' revised simulations place the threshold for partner choice to sustain costly innovation plus sharing at about beta_rep > 1.25 when the benefit of innovation is high (b = 20) and beta_rep > 2 when it is low (b = 5), rising further as payoff-biased copying strengthens. Two further social parameters govern learning strategies from observed group members: p_s [S], the probability of copying another player's strategy at all, and beta_PB [S], the degree to which that copying is directed at high scorers.

**Social parameter, fitted value:** beta_rep, p_s

### Model comparison

- [{"name": "Nine-parameter Q-learning plus partner-choice plus payoff-biased-copying model (revised studies 2-4 version: alpha, beta, p_s, beta_PB, beta_rep, Q1_OI, Q1_CI, Q1_ON, Q1_CN)", "family": "Q-learning + softmax, with softmax-over-reputation partner choice and probabilistic payoff-biased strategy copying", "n_params": 9, "metric": "Fitted by multilevel Bayesian estimation in Stan
- inference by 95% posterior credible intervals. An 'explicit model comparison' in supplementary table S3 was used to judge which parameters unambiguously differ from zero, implying nested reduced models were also fitted, but the comparison statistic is not named in the main text and the supplement was not accessible."}]. No structurally different alternative account of sharing was formulated or tested.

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

**Population:** Healthy adults, general online community sample recruited in the UK via Prolific. Wide adult age range, not a student sample. No clinical or developmental group. (18-76 years (mean 37.57, s.d. 14.39))

**Sample size:** N = 80 (10 groups of 8), recruited online in the UK via Prolific; the gender breakdown as printed is 34 male and 45 female, which sums to 79 rather than 80; age mean 37.57 years, s.d. 14.39, range 18-76. Comprehension tested with two questions (the three reputation-related questions were dropped), mean 1.93 of 2 (s.d. 0.27).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (design and hypotheses preregistered at https://osf.io/79emr)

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

- wc_rule5, wc_rule6 and wc_rule8 (MEDIUM/LOW: scored No because the main text is silent on parameter recovery, model recovery and posterior predictive checks. The supplement was not accessible, so if such analyses exist they are there; these three verdicts should be revisited if the supplement is obtained).
- model_comparison_metric and all_models_tested (MEDIUM: the main text refers to an 'explicit model comparison' but never names the statistic, and the existence of nested reduced models is inferred from that phrase; supplement not accessible).
- model_params (MEDIUM to LOW for every parameter whose value is not quoted numerically in the main text for this study; those are marked individually in the field itself and listed in cannot_find).
- effect_size (HIGH confidence that the article reports no standardized effect sizes at all; inference throughout is by Bayesian credible interval).
- learning_mode_description (MEDIUM: coded as joint on both source and target because the model simultaneously learns own strategy values from own payoffs and selects partners from others' reputations).

---

Study ID `2a9d424297cfbc342_s7` · [Open this study on the review website](../index.html#paper/jimenez2026g)
