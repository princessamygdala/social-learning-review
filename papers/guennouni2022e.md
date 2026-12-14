# Guennouni (2022), Study 5 of 5

**Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 2**

Guennouni, I. (2022). Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 2.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](guennouni2022a.md) · [Study 2](guennouni2022b.md) · [Study 3](guennouni2022c.md) · [Study 4](guennouni2022d.md) · Study 5

Tags: online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Transfer of opponent knowledge across games held when two opponents of different sophistication had to be tracked at once, and the same shift from abstract reasoning toward reinforcement learning reappeared. People can hold more than one opponent model, though reliance on those models still decays as direct experience accumulates.

**Research question (LLM generated):** Whether people can maintain separate models of two opponents who reason to different depths and are encountered within the same session.

**Study focus (LLM generated):** Opponent-model learning and transfer when two opponents of different reasoning depth must be tracked simultaneously

**Task description:** Participants played Rock-Paper-Scissors, Fire-Water-Grass and a penalty Shootout game (aim left/center/right against a goalkeeper; no ties, no cyclical dominance) in that fixed order, 60 rounds per game divided into four stages, facing BOTH a level-1 and a level-2 computer opponent twice within each game in a counterbalanced order. The full history of play against each opponent was available on screen, and scores were paid as a bonus.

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

- Prediction: Predicting the next action of whichever of the two opponents is currently being faced (Rock/Paper/Scissors, Fire/Water/Grass, or the goalkeeper's dive left/center/right) from the previous round's play.
- Inference: Inferring, and keeping separate, the depth of iterative reasoning of two concurrently encountered opponents (one level-1, one level-2).
- Evaluation: Learning the expected reward of each action given the previous round's play, as in the reinforcement learning model that dominates in the later rounds of each stage.
- Action / policy: Choosing the action (or shot direction) on each round that beats the current opponent's predicted move.
- Simulation / planning: Recursively simulating what each opponent expects the participant to play in order to compute the best response, which in the Shootout game may admit two winning actions rather than one.

**Partner type:** artificial (Two computer opponents, one fixed level-1 and one fixed level-2, each faced twice per game in counterbalanced order; participants were told the opponent was a computer choosing simultaneously and unable to cheat, and a random 0.5-3 s delay simulated a human opponent's decision time.)

**Setting:** online

**Stimuli:** Abstract game interfaces (Rock-Paper-Scissors icons, Fire-Water-Grass icons, number selections, penalty shootout interface), win/loss/tie feedback

### Main results and effect sizes

- Chapter 2 Experiment 2 (N = 50, none of whom took part in Experiment 1) raised the difficulty by having participants face both a level-1 and a level-2 opponent simultaneously across 60 rounds per game divided into four stages, and replaced the Numbers game with a penalty Shootout game that has no ties and no cyclical dominance
- Participants again deviated successfully from Nash-optimal play in all three games (RPS M = 0.20, 95% CI [0.14, 0.27], t(49) = 6.26; FWG M = 0.28, t(49) = 7.25; Shootout M = 0.35, t(49) = 13.62, scores adjusted for the Shootout game's two winning actions out of three)
- Unlike Experiment 1 there was no overall difference in performance between opponent types, though participants did better against the level-2 opponent in Rock-Paper-Scissors and against the level-1 opponent in the Shootout game
- Transfer replicated, with early-round scores above zero in Fire-Water-Grass (stage 1 M = 0.36, t(49) = 5.77; stage 2 M = 0.19, t(49) = 3.15, p = .003) and Shootout (stage 1 M = 0.30, t(49) = 5.90; stage 2 M = 0.28, t(49) = 4.98), and not in stage 1 of Rock-Paper-Scissors (M = 0.07, t(49) = 1.16, p = .252), the first game played
- Early scores in stage 2 of Rock-Paper-Scissors did exceed zero (M = 0.14, t(49) = 2.28, p = .027), suggesting experience with one opponent helped against a different one; no reliable effect of stage was found, which matters because a general practice effect rather than transfer of an opponent model would have predicted early-round scores to rise from stage 1 to stage 2
- Model comparison again favored state-conditional reinforcement learning overall, with the Bayesian Cognitive Hierarchy model with between-game transfer holding the higher trial-wise likelihood in the early rounds of the later games, except stage 1 of the Shootout game
- The switching hidden Markov model again beat the non-switching one (chi2(6) = 70.44; AIC 16879.97 vs 16938.41; BIC 16936.81 vs 16952.62), with posterior probabilities showing very clear switching from the Bayesian Cognitive Hierarchy strategy in the opening rounds to reinforcement learning later, across all games and stages
- Facing two opponents of different reasoning depth at once therefore did not prevent participants from building and transferring separate opponent models

**Effect sizes:**

- RPS M = 0.20, 95% CI [0.14, 0.27], t(49) = 6.26; FWG M = 0.28, t(49) = 7.25; Shootout M = 0.35, t(49) = 13.62, scores adjusted for the Shootout game's two winning actions out of three; stage 1 M = 0.36, t(49) = 5.77; stage 2 M = 0.19, t(49) = 3.15, p = .003; stage 1 M = 0.30, t(49) = 5.90; stage 2 M = 0.28, t(49) = 4.98; M = 0.07, t(49) = 1.16, p = .252; M = 0.14, t(49) = 2.28, p = .027; chi2(6) = 70.44; AIC 16879.97 vs 16938.41; BIC 16936.81 vs 16952.62

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computer opponent) [non-social] |
| Source content | action/policy (opponent's action choices conditional on previous round play) [non-social] |
| Target type | other (computer opponent) [non-social] |
| Target content | action/policy (opponent's level of iterative reasoning / strategy type) [non-social] |

## Algorithmic level

**Winning model:** Same model set fitted separately to this sample: state-conditional Q-learning RL (alpha, lambda) best by BIC for the most participants, ahead of Nash, self-tuning EWA and Bayesian Cognitive Hierarchy variants (with no-transfer, within-game-transfer and between-game-transfer versions). The HMM strategy-switching analysis again showed BCH-with-between-game-transfer highest in the early rounds of later games and stages (except stage 1 of Shootout) before RL took over.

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

**Sample size:** N=50 Prolific participants (21 female, 28 male, 1 unknown; mean age 30.2), none of whom took part in Experiment 1; 3 games x 60 rounds (stages of 20, 20, 10, 10).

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

Study ID `a0cbdcc9dfd3eb389_s6` · [Open this study on the review website](../index.html#paper/guennouni2022e)
