# Guennouni (2022), Study 1 of 5

**Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 2**

Guennouni, I. (2022). Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 2.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](guennouni2022b.md) · [Study 3](guennouni2022c.md) · [Study 4](guennouni2022d.md) · [Study 5](guennouni2022e.md)

Tags: online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People brought a model of the opponent into a new game and used it before they had any experience there, then reverted to reinforcement learning as experience accumulated. Strategic social learning is not tied to specific stimulus-response contingencies, but the abstract representation is used mainly at the outset and is quickly displaced.

**Research question (LLM generated):** Whether what people learn about an opponent's reasoning in one game carries over to a structurally different game against the same opponent.

**Study focus (LLM generated):** Opponent-model learning and transfer of strategic knowledge across zero-sum games; level-k / iterative-reasoning inference

**Task description:** Participants played 50 rounds each of Rock-Paper-Scissors, Fire-Water-Grass and the Numbers game (pick 1-5, win by picking exactly one higher, cyclically) in that fixed order against a single computer opponent that used a fixed level-1 or level-2 strategy (assigned between subjects, 10% random play). Scores were paid as a bonus, and no history of previous rounds was displayed, so early-round performance in later games indexes transfer of what was learned about the opponent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (computer opponent); opponent's actions in zero-sum games conditional on previous round play |
| Target (learns about) | Other (computer opponent); opponent's strategy type / level of iterative reasoning |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), λ (inverse temperature) |
| θ, social parameter | θ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (computer opponent) in Exp 1; Single agent (participant), multi-target (2 computer opponents: level-1 and level-2) in Exp 2

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Learning strategies, modalities and selection; Strategic and recursive reasoning; Competition; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the opponent's next action (Rock/Paper/Scissors, Fire/Water/Grass, or a number 1-5) from the previous round's play.
- Inference: Inferring the depth of the opponent's iterative reasoning, i.e. whether the computer agent is a level-1 or a level-2 player, which is the abstract knowledge that can transfer across games.
- Evaluation: Learning the expected reward of each action given the previous round's play, as in the reinforcement learning and Experience Weighted Attraction models that dominate in later rounds.
- Action / policy: Choosing which of the three actions to play on each round so as to beat the opponent's predicted move.
- Simulation / planning: Recursively simulating what the opponent expects the participant to do ('I believe you believe I will repeat my last action') in order to compute the best response to that expectation.

**Partner type:** artificial (Computer opponents programmed with a fixed level-1 or level-2 best-response rule conditional on the previous round, with 10% random play; participants were told the opponent was a computer that could not cheat.)

**Setting:** online

**Stimuli:** Abstract game interfaces (Rock-Paper-Scissors icons, Fire-Water-Grass icons, number selections, penalty shootout interface), win/loss/tie feedback

### Main results and effect sizes

- Chapter 2 Experiment 1 (N = 52) had participants play 50 rounds each of Rock-Paper-Scissors, Fire-Water-Grass and the Numbers game, in that fixed order, against a single computer opponent using a fixed level-1 or level-2 strategy assigned between subjects, with 10% random play to disguise the rule
- Participants exploited their opponent rather than playing the Nash equilibrium, scoring above the zero expected under uniformly random play in all three games (RPS M = 0.29, 95% CI [0.21, 0.37], t(51) = 7.26; FWG M = 0.45, 95% CI [0.36, 0.54], t(51) = 10.05; Numbers M = 0.31, 95% CI [0.22, 0.40], t(51) = 7.18), and performed better against the level-1 than the level-2 opponent even though both were equally consistent and therefore equally exploitable in principle
- Knowledge transferred across games: scores in rounds 2-6, before there was time to learn within that game, were above zero in Fire-Water-Grass (M = 0.24, t(51) = 4.13) and the Numbers game (M = 0.15, t(51) = 3.48) but not in Rock-Paper-Scissors (M = 0.06, t(51) = 1.08, p = .285), which was played first and so had nothing to transfer from; there was no evidence that transfer differed between opponent types
- Fitting a single model across the whole experiment favored state-conditional reinforcement learning for most participants, ahead of the random (Nash) model, with few participants best described by Bayesian Cognitive Hierarchy or expected-weighted-attraction models
- That result sits awkwardly with the behavioral transfer, since the reinforcement-learning models carry nothing between games, and trial-wise likelihoods resolved the tension: the Bayesian Cognitive Hierarchy model with between-game transfer had the higher likelihood in the opening rounds of the later games, and reinforcement learning overtook it as the game progressed
- A hidden Markov model treating the three strategies as latent states confirmed switching statistically, fitting better than a constrained model in which players keep whichever strategy they start with (chi2(6) = 211.09; AIC 14636.87 vs 14835.96; BIC 14692.56 vs 14849.88)
- Posterior state probabilities showed the sequence directly in Fire-Water-Grass and the Numbers game: random play in the first round, when the opponent's action cannot yet be predicted, then a period dominated by the transferred opponent model, then reinforcement learning
- The author notes the likelihood-ratio p-value may not reflect the true Type-1 error rate because the no-switch model restricts parameters to the boundary of the parameter space, which is why the information criteria are reported alongside it

**Effect sizes:**

- RPS M = 0.29, 95% CI [0.21, 0.37], t(51) = 7.26; FWG M = 0.45, 95% CI [0.36, 0.54], t(51) = 10.05; Numbers M = 0.31, 95% CI [0.22, 0.40], t(51) = 7.18; M = 0.24, t(51) = 4.13; M = 0.15, t(51) = 3.48; M = 0.06, t(51) = 1.08, p = .285; chi2(6) = 211.09; AIC 14636.87 vs 14835.96; BIC 14692.56 vs 14849.88

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer opponent) [non-social] |
| Source content | action/policy (opponent's action choices conditional on previous round play) [non-social] |
| Target type | other (computer opponent) [non-social] |
| Target content | action/policy (opponent's level of iterative reasoning / strategy type) [non-social] |

## Algorithmic level

**Winning model:** Model-free state-conditional Q-learning (state = previous round's action pair; parameters: learning rate alpha, softmax inverse temperature lambda) fitted the most participants by BIC, ahead of the random/Nash baseline, self-tuning EWA and Bayesian Cognitive Hierarchy variants. A hidden Markov model over the three strategies (RL, Bayesian Cognitive Hierarchy with between-game transfer, Nash) showed BCH-with-transfer dominating the early rounds of later games and RL taking over later, i.e. within-participant strategy switching.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** Multi-strategy: Bayesian type inference + prediction error learning + strategy arbitration

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (reinforcement + belief learning (EWA))

**Parameters** ([S] marks a social parameter):

- RL: α (learning rate), λ (inverse temperature)
- EWA: λ (inverse temperature; δ and φ self-tuned)
- BCH: θ (probability opponent chooses randomly), λ (inverse temperature)
- HMM: initial state probabilities, transition probabilities (estimated via depmixS4)

**Update rule (LLM generated):**

```text
Q_{t+1}(s_t, a_t) = Q_t(s_t, a_t) + α (r_t − Q_t(s_t, a_t)) [thesis Chapter 2, Section 2.4.1 'Reinforcement learning (RL) model', p. 86; softmax P_t(a|s_t) = exp{λ Q_t(a, s_t)} / Σ_{a'∈A_g} exp{λ Q_t(a', s_t)} (Eq. 2.1)]
```

**Social term (LLM generated):**

```text
State is defined by the previous-round action pair including the opponent's action: 's_t = {a_{t−1}, o_{t−1}} to denote the actions taken in the previous round t − 1 by the participant (a_{t−1}) and opponent (o_{t−1})' [Chapter 2, Section 2.4, p. 85]; the Q-value Q(s_t, a_t) is conditioned on this state
```

**Social parameter(s):** θ (estimated probability that opponent takes a random action — captures uncertainty about opponent's strategic consistency); level-k posterior probabilities (belief about opponent's depth of reasoning)

**Social parameter, fitted value:** θ

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Nash (random) | baseline | 0 | BIC |
| RL | Q-learning | 2 | BIC |
| EWA (self-tuning) | Experience-Weighted Attraction | 1 | BIC |
| BCH_NBT | Bayesian Cognitive Hierarchy | 2 | BIC |
| BCH_BT | Bayesian Cognitive Hierarchy | 2 | BIC |

**Comparison metric:** BIC (for individual model fit); AIC and BIC for HMM switching vs non-switching; likelihood-ratio test for HMM comparison

**Fitting method:** individual-level-fit (MLE via DEoptim for RL/EWA/BCH; depmixS4 for HMM)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults (M=31.2)

**Sample size:** N=52 Prolific participants (28 female, 24 male; mean age 31.2); between-subject assignment to a level-1 or level-2 opponent; 3 games x 50 rounds.

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "A limitation of the design of both experiments is that the order of the games was not counterbalanced"
- "we can't rule out that part of the transfer effects found for early round scores is due to general practice effects, or differences in the difficulty of the games"
- participants faced computer agents rather than humans limiting ecological validity.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param (MEDIUM — θ is not explicitly described as a "social" parameter; it captures strategic uncertainty about opponent); eligibility_flag (MEDIUM — borderline social context)

---

Study ID `a0cbdcc9dfd3eb389_s1` · [Open this study on the review website](../index.html#paper/guennouni2022a)
