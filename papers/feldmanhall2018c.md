# FeldmanHall et al. (2018), Study 3 of 4

**Learning moral values: Another's desire to punish enhances one's own punitive behavior (Experiment 3, ultimatum game)**

FeldmanHall, O., Otto, A. R., & Phelps, E. A. (2018). Learning moral values: Another's desire to punish enhances one's own punitive behavior. Journal of Experimental Psychology: General, 147(8), 1211-1224. https://doi.org/10.1037/xge0000405

2018 · peer-reviewed journal · [DOI: 10.1037/xge0000405](https://doi.org/10.1037/xge0000405)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](feldmanhall2018a.md) · [Study 2](feldmanhall2018b.md) · Study 3 · [Study 4](feldmanhall2018d.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the acquired punitive preference generalizes to an ultimatum game in which punishment is costly, i.e., whether learning a receiver's preference to reject unfair offers increases one's own costly rejection of unfair offers.

**Study focus (LLM generated):** Moral/norm learning generalization: whether learning a receiver's preference to reject unfair offers increases one's own costly punishment in an ultimatum game, where punishment sacrifices the participant's own payoff

**Task description:** Participants played a three-phase ultimatum game in which Player A proposed a split and the participant, as responder, could only accept the offer or reject it so that neither player received a payout, making punishment costly. As in the earlier experiments, a learning phase interposed third-party decisions on behalf of a receiver who strongly preferred to reject and punish, with trial-by-trial feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; a receiver's trial-by-trial feedback about whether she would reject an unfair ultimatum offer |
| Target (learns about) | other; the receiver's preference for costly punishment (with transfer measured onto the participant's own rejection behavior) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature / sensitivity) |
| Y, fit to | choice behavior (learning-phase choices only) |

## Computational level

**Players:** Single agent (participant), multi-target (many different Player A proposers; one punitive receiver, another Player B); other players are pre-programmed

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Social exchange; Mentalizing and social inference; Norms, conformity and collective influence; Moral learning; Punishment and sanctioning; Fairness and inequity; Preference learning; Norm learning

**Agent goal:**

- Inference: Inferring the receiver's justice-restoration preference (punitive reverse vs nonpunitive compensate vs accept) from trial-by-trial feedback about what she would have preferred.
- Evaluation: Re-valuing punishment as a response to unfair offers for oneself: the transfer-phase endorsement of the punitive option relative to baseline indexes how much the participant's own fairness preference shifted.
- Action / policy: Selecting, as third party, which of the three redistribution actions (accept, compensate, reverse) to implement for the receiver at each offer level, with action values updated by a softmax RL rule conditioned on the fairness level of the offer.
- Rule acquisition: Acquiring an alternative social norm of how to respond to fairness violations (that reversing payouts is an appropriate response) that transfers from decisions for another to decisions for the self.

**Partner type:** artificial (Player A proposers and the receiver (another Player B whose preference feedback was 90% reject) were preprogrammed; online, no live counterpart.)

**Setting:** online

**Stimuli:** Monetary split offers from Player A out of \$1 (including [\$.90, \$.10]), two response options (accept, reject), binary trial-by-trial feedback about the receiver's preferred response

### Main results and effect sizes

- After learning about a receiver who strongly preferred to reject the offer and punish the proposer, participants increased endorsement of the punitive option by 12% from baseline to transfer (mean response delta = 0.12, SD 0.40; rmANOVA F(1,50) = 9.01, eta-squared = 0.15)
- The Fairness Model again outperformed the alternatives (mean BIC 80.64, SE 3.84, versus Extended Fairness Model 92.02, SE 1.97), indicating sensitivity to the magnitude of the fairness violation without offer-specific learning rates
- Participants who did not change their preferences had worse model fits than those who did (mean LL -45.93, SD 10.79 vs -34.08, SD 13.5; t(49) = 2.4)
- Per-participant model fit predicted the size of the transfer effect (Spearman r = 0.36), and here the relationship held across all levels of fairness violation (all p < .01), unlike Experiments 1, 2 and 4 where it was carried by the ambiguous offer
- The authors emphasize that the effect persists even when punishment is costly, so that acquiring another's punitive preference outweighs the participant's own monetary self-interest

**Effect sizes:**

- Transfer eta-squared = 0.15; mean response delta 0.12 (SD 0.40); Spearman r = 0.36 for log likelihood x response delta; mean BIC Fairness 80.64 (SE 3.84), Extended Fairness 92.02 (SE 1.97); mean fitted alpha 0.32 (SE 0.027, range 0-0.79); mean LL -35.94 (SE 1.92, range -59.39 to -5.97). The changer/non-changer LL comparison is reported only as t(49) = 2.4 with no effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the receiver, another Player B) [social] |
| Source content | action/policy (accept or reject), delivered as binary match/mismatch feedback on the participant's own action [social] |
| Target type | other (the receiver) [social] |
| Target content | action/policy (the receiver's preferred response to a fairness violation), interpreted as her moral preference (mental state) [social] |

## Algorithmic level

**Winning model:** Fairness Model: offer-level-conditioned delta-rule RL, Q(a|offer) updated toward binary feedback about the receiver's preferred action, unchosen option decayed by (1 - alpha), softmax choice; 2 free parameters (alpha mean 0.32, SE 0.027; beta mean not reported). Because the ultimatum game has only two actions, the number of Q values should be 8 (2 actions x 4 offer levels) rather than the 12 stated for the three-option Justice Game, but the supplement does not restate the model for Experiment 3.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax action selection (state-conditioned on offer level)

**Class:** prediction error learning; trial-and-error action-value learning toward another agent's expressed preference

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate; mean 0.32, SE 0.027, range 0-0.79); beta (inverse temperature / choice sensitivity; mean fitted value NOT reported). Mean log likelihood -35.94 (SE 1.92).

**Update rule (LLM generated):**

```text
Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t]; Q(compensate|offer)_{t+1} = (1 − α) * Q(compensate|offer)_t; Q(accept|offer)_{t+1} = (1 − α) * Q(accept|offer)_t (Supplement, 'Reinforcement Learning Model', Fairness Model, Word equation objects); choice: P(reverse|offer)_t = exp(β*Q[reverse|offer]) / (exp[β*Q(reverse|offer)] + exp(β*Q(compensate|offer)) + exp(β*Q(accept|offer))) (Supplement)
```

**Social term (LLM generated):**

```text
No separate social term: feedback_t in Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t] is 1 if the participant's choice matched the Receiver's preferred outcome and 0 otherwise (Supplement, 'Reinforcement Learning Model')
```

**Social parameter(s):** None explicitly labeled social. alpha [S] functionally indexes updating toward another person's expressed preference for costly punishment; per-participant log likelihood is the index related to social transmission.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic Model | delta-rule RL with softmax, Q values not conditioned on offer level | 2 | BIC not reported for Experiment 3 in either the main text or the supplement; the main text says only that the Fairness Model 'outperformed the other models' |
| Fairness Model (winner) | delta-rule RL with softmax, Q values conditioned on offer level | 2 | mean BIC 80.64 (SE 3.84) |
| Extended Fairness Model | delta-rule RL with softmax, offer-conditioned Q values plus separate learning rate per offer type | 5 | mean BIC 92.02 (SE 1.97) |

**Comparison metric:** BIC (group means and SEs; no random-effects comparison or exceedance probabilities)

**Fitting method:** individual-level-fit (maximum log likelihood per participant)

**Fitted data:** choice behavior (learning-phase choices only)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, Amazon Mechanical Turk)

**Population:** Healthy adults, online community sample (Amazon Mechanical Turk) (Mean age 34.06 (SD 9.73); exact range not reported)

**Sample size:** N=51 recruited from Amazon Mechanical Turk (21 female, mean age 34.06, SD 9.73). No exclusions are reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "it is unclear whether the observed behavioral alterations are a result of shifting perceptions of how to appropriately respond when restoring justice, or, simply a product of how fairness violations are being perceived"
- "Additional experiments can help tease apart if people become more punitive because they learn that responding punitively is the morally correct response or because they come to recognize that Player A's behavior is unfair"
- "it is possible that if an individual were able to more clearly establish a norm of justice restoration before being exposed to the preferences of another - for example, by having the opportunity to respond to more of Player A's unfair splits during the baseline phase - the influence of another's punitive preferences on one's own desire to punish might be attenuated"
- "Future research will be able to more precisely characterize the boundary conditions in which moral norms operate."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule7 (MEDIUM: scored Partial rather than Yes because model comparison on real data was performed but only two of the three models' BICs are reported for this experiment); all_models_tested (MEDIUM: Basic Model metric missing); winning_model (MEDIUM: number of Q values for the two-option game is our inference, and the printed update rule has a reversed prediction-error sign); model_params (beta mean not reported); main_result / effect_size (MEDIUM for the 'endorsement of reverse' DV label, which does not match the ultimatum game's option set); model_mb_mf (MEDIUM: not labeled by the authors, classified MF).

---

Study ID `465fb2e9526b9218c_s3` · [Open this study on the review website](../index.html#paper/feldmanhall2018c)
