# FeldmanHall et al. (2018), Study 2 of 4

**Learning moral values: Another's desire to punish enhances one's own punitive behavior (Experiment 2)**

FeldmanHall, O., Otto, A. R., & Phelps, E. A. (2018). Learning moral values: Another's desire to punish enhances one's own punitive behavior. Journal of Experimental Psychology: General, 147(8), 1211-1224. https://doi.org/10.1037/xge0000405

2018 · peer-reviewed journal · [DOI: 10.1037/xge0000405](https://doi.org/10.1037/xge0000405)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](feldmanhall2018a.md) · Study 2 · [Study 3](feldmanhall2018c.md) · [Study 4](feldmanhall2018d.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the increase in one's own punitive responses after learning a punitive receiver's preferences replicates in a laboratory setting with larger-magnitude (\$10) fairness violations.

**Study focus (LLM generated):** Moral/norm learning: laboratory replication of whether learning a punitive receiver's justice preferences increases one's own endorsement of punishment, at higher monetary stakes and with reduced anonymity

**Task description:** The same three-phase Justice Game as Experiment 1 was run in the laboratory with only the punishment condition, using a cover story that the other players were past NYU-community volunteers whose recorded responses were being replayed and whose payments the participant's choices would affect. Splits were made out of \$10 rather than \$1, producing larger-magnitude fairness violations.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; a punitive receiver's trial-by-trial feedback about her preferred justice-restoration response |
| Target (learns about) | other; the receiver's punitive fairness preferences (with transfer measured onto the participant's own preferences) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature / sensitivity) |
| Y, fit to | choice behavior (learning-phase choices only) |

## Computational level

**Players:** Single agent (participant), multi-target (many different Player A proposers; one punitive receiver); other players are replayed/pre-programmed responses presented as past lab volunteers

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Social exchange; Mentalizing and social inference; Norms, conformity and collective influence; Moral learning; Punishment and sanctioning; Fairness and inequity; Preference learning; Norm learning

**Agent goal:**

- Inference: Inferring the receiver's justice-restoration preference (punitive reverse vs nonpunitive compensate vs accept) from trial-by-trial feedback about what she would have preferred.
- Evaluation: Re-valuing punishment as a response to unfair offers for oneself: the transfer-phase endorsement of the punitive option relative to baseline indexes how much the participant's own fairness preference shifted.
- Action / policy: Selecting, as third party, which of the three redistribution actions (accept, compensate, reverse) to implement for the receiver at each offer level, with action values updated by a softmax RL rule conditioned on the fairness level of the offer.
- Rule acquisition: Acquiring an alternative social norm of how to respond to fairness violations (that reversing payouts is an appropriate response) that transfers from decisions for another to decisions for the self.

**Partner type:** artificial (Other players were presented via a cover story as real past NYU-community volunteers whose recorded responses were replayed and whose payments would be affected, but the receiver's feedback followed the same preprogrammed 90% reverse schedule; two participants expressed high disbelief.)

**Setting:** lab

**Stimuli:** Monetary split offers from Player A out of \$10 (from [\$6, \$4] to [\$9, \$1]), three response options (accept, compensate, reverse), binary trial-by-trial feedback about the receiver's preferred response

### Main results and effect sizes

- Baseline behavior replicated Experiment 1: compensate endorsed 70% of the time, accept 9%, reverse 21%
- After learning about a receiver who strongly preferred to punish, endorsement of the punitive reverse option increased by 15% from baseline to transfer (rmANOVA F(1,36) = 7.35, eta-squared = 0.17)
- The Fairness Model again had the lowest BIC (136.61, SE 8.1) versus the Basic Model (161.01, SE 9.3) and Extended Fairness Model (146.85, SE 8.3)
- Individual model fit predicted the size of the transfer effect (Spearman r = 0.485)
- Participants with no behavioral change had numerically worse model fits than those who changed (mean LL -69.52, SD 22.93 vs -58.63, SD 18.25; t(35) = -1.60, a nonsignificant difference)
- The learning-transfer coupling was strongest for the morally ambiguous [\$7, \$3] offer (Spearman r = 0.39)

**Effect sizes:**

- Transfer eta-squared = 0.17; Spearman r = 0.485 for log likelihood x response delta, r = 0.39 for the [\$7, \$3] offer; mean BIC Basic 161.01 (SE 9.3), Fairness 136.61 (SE 8.1), Extended Fairness 146.85 (SE 8.3); mean fitted alpha 0.36 (SE 0.033, range 0.01-0.89); mean LL -63.93 (SE 3.47, range -91.33 to -15.14). The LL comparison between changers and non-changers is reported only as t(35) = -1.60 with no effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the receiver, described as a past lab volunteer) [social] |
| Source content | action/policy (which of accept/compensate/reverse the receiver would have chosen), delivered as binary match/mismatch feedback [social] |
| Target type | other (the receiver) [social] |
| Target content | action/policy (the receiver's preferred justice-restoration response), interpreted as her moral preference (mental state) [social] |

## Algorithmic level

**Winning model:** Fairness Model (same as Experiment 1): offer-level-conditioned delta-rule RL, Q(a|offer) updated toward binary feedback about the receiver's preferred action, unchosen options decayed by (1 - alpha), softmax over three actions; 12 Q values, 2 free parameters (alpha mean 0.36, SE 0.033; beta mean not reported).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax action selection (state-conditioned on offer level)

**Class:** prediction error learning; trial-and-error action-value learning toward another agent's expressed preference

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate; mean 0.36, SE 0.033, range 0.01-0.89); beta (inverse temperature / choice sensitivity; mean fitted value NOT reported). Mean log likelihood -63.93 (SE 3.47).

**Update rule (LLM generated):**

```text
Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t]; Q(compensate|offer)_{t+1} = (1 − α) * Q(compensate|offer)_t; Q(accept|offer)_{t+1} = (1 − α) * Q(accept|offer)_t (Supplement, 'Reinforcement Learning Model', Fairness Model, Word equation objects); choice: P(reverse|offer)_t = exp(β*Q[reverse|offer]) / (exp[β*Q(reverse|offer)] + exp(β*Q(compensate|offer)) + exp(β*Q(accept|offer))) (Supplement)
```

**Social term (LLM generated):**

```text
No separate social term: feedback_t in Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t] is 1 if the participant's choice matched the Receiver's preferred outcome and 0 otherwise (Supplement, 'Reinforcement Learning Model')
```

**Social parameter(s):** None explicitly labeled social. alpha [S] functionally indexes updating toward another person's expressed justice preference; per-participant log likelihood, not a parameter, is the index related to social transmission.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic Model | delta-rule RL with softmax, Q values not conditioned on offer level | 2 | mean BIC 161.01 (SE 9.3) |
| Fairness Model (winner) | delta-rule RL with softmax, Q values conditioned on offer level | 2 | mean BIC 136.61 (SE 8.1) |
| Extended Fairness Model | delta-rule RL with softmax, offer-conditioned Q values plus separate learning rate per offer type | 5 | mean BIC 146.85 (SE 8.3) |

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
| 7. Fit real data and compare models | Yes |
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

**Method:** behavioural (in-laboratory)

**Population:** Healthy adults, university and surrounding-community sample (New York University / New York City) (Mean age 23.4 (SD 4.56); exact range not reported)

**Sample size:** N=37 (23 female, mean age 23.4, SD 4.56) recruited from New York University and the surrounding New York City community; target was 35, based on Murty et al. (2016). Two participants reported high disbelief (5 or 6) during funnel debriefing but were retained because results hold either way, so all 37 are analyzed.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "it is unclear whether the observed behavioral alterations are a result of shifting perceptions of how to appropriately respond when restoring justice, or, simply a product of how fairness violations are being perceived"
- "Additional experiments can help tease apart if people become more punitive because they learn that responding punitively is the morally correct response or because they come to recognize that Player A's behavior is unfair"
- "it is possible that if an individual were able to more clearly establish a norm of justice restoration before being exposed to the preferences of another - for example, by having the opportunity to respond to more of Player A's unfair splits during the baseline phase - the influence of another's punitive preferences on one's own desire to punish might be attenuated"
- "Future research will be able to more precisely characterize the boundary conditions in which moral norms operate." The authors also note in the supplement that funnel debriefing is "the typical way to discover whether the participants did not believe the manipulation" and that two participants reported high disbelief.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (beta mean absent from paper and supplement, HIGH confidence that it is simply not reported); winning_model equation (MEDIUM: recovered from supplement .docx equation objects; printed sign of the prediction error is reversed); social_param (MEDIUM: our interpretation, not the authors' designation); model_mb_mf (MEDIUM: not labeled by the authors, classified MF); sample_size (HIGH); ecological_validity (MEDIUM: judgment).

---

Study ID `465fb2e9526b9218c_s2` · [Open this study on the review website](../index.html#paper/feldmanhall2018b)
