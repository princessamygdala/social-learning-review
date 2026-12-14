# FeldmanHall et al. (2018), Study 1 of 4

**Learning moral values: Another's desire to punish enhances one's own punitive behavior (Experiment 1)**

FeldmanHall, O., Otto, A. R., & Phelps, E. A. (2018). Learning moral values: Another's desire to punish enhances one's own punitive behavior. Journal of Experimental Psychology: General, 147(8), 1211-1224. https://doi.org/10.1037/xge0000405

2018 · peer-reviewed journal · [DOI: 10.1037/xge0000405](https://doi.org/10.1037/xge0000405)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](feldmanhall2018b.md) · [Study 3](feldmanhall2018c.md) · [Study 4](feldmanhall2018d.md)

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learning about and implementing another person's (a receiver's) fairness preferences (punitive, compensatory, or indifferent) shifts one's own subsequent endorsement of punishment when responding to fairness violations, and whether a reinforcement learning mechanism describes the acquisition of these preferences.

**Study focus (LLM generated):** Moral/norm learning: whether vicariously learning another person's preferences for restoring justice (punitive vs compensatory) shifts one's own fairness preferences and endorsement of punishment

**Task description:** In a three-phase modified Justice Game, participants first responded as Player B to unfair splits of \$1 from various Player As by accepting, compensating themselves without punishing, or reversing the payouts (free punishment); they then acted as an uninvested third party (Player C) choosing on behalf of a receiver and received trial-by-trial feedback about what that receiver would have preferred; finally they again responded as Player B for themselves. Receivers were randomly assigned to be highly punitive (90% reverse feedback), nonpunitive (90% compensate), or indifferent (33% each).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; a receiver's trial-by-trial feedback about her preferred justice-restoration response |
| Target (learns about) | other; the receiver's punitive vs compensatory fairness preferences (with transfer measured onto the participant's own preferences) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature / sensitivity) |
| Y, fit to | choice behavior (learning-phase choices only; the baseline and transfer phases were not modeled) |

## Computational level

**Players:** Single agent (participant), multi-target (many different Player A proposers; one receiver whose preferences are learned); Player A and the receiver are pre-programmed, not live

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Social exchange; Mentalizing and social inference; Norms, conformity and collective influence; Moral learning; Punishment and sanctioning; Fairness and inequity; Preference learning; Norm learning

**Agent goal:**

- Inference: Inferring the receiver's justice-restoration preference (punitive reverse vs nonpunitive compensate vs accept) from trial-by-trial feedback about what she would have preferred.
- Evaluation: Re-valuing punishment as a response to unfair offers for oneself: the transfer-phase endorsement of the punitive option relative to baseline indexes how much the participant's own fairness preference shifted.
- Action / policy: Selecting, as third party, which of the three redistribution actions (accept, compensate, reverse) to implement for the receiver at each offer level, with action values updated by a softmax RL rule conditioned on the fairness level of the offer.
- Rule acquisition: Acquiring an alternative social norm of how to respond to fairness violations (that reversing payouts is an appropriate response) that transfers from decisions for another to decisions for the self.

**Partner type:** artificial (Player As making unfair splits and the receiver giving preference feedback were preprogrammed (receiver feedback fixed at 90% reverse, 90% compensate, or 33% each by condition); no live counterpart.)

**Setting:** online

**Stimuli:** Text/graphic monetary split offers from Player A out of \$1 (from [\$.60, \$.40] to [\$.90, \$.10]), three response options (accept, compensate, reverse) presented in varying screen order, binary trial-by-trial feedback about the receiver's preferred response

### Main results and effect sizes

- Baseline behavior did not differ across the three conditions: compensate endorsed on average 70%, reverse 21%; mixed-effects logistic regression predicting reverse gave no condition effects (indifferent beta = 0.18, SE 0.46; punishment beta = -0.07, SE 0.46; intercept = -2.58, SE 0.39)
- Punishment condition: 16% increase in endorsement of the punitive reverse option from baseline to transfer (rmANOVA F(1,98) = 31.29, eta-squared = 0.24)
- Indifferent condition: reverse rose from 23% to 27% (4%), no significant transfer effect (F(1,97) = 1.64); no effect size reported
- Compensate condition: compensate endorsement rose by 1%, no transfer effect (F(1,94) = 0.01); no effect size reported
- Transfer (response delta) was larger in the punishment condition (mean 0.16, SD 0.27) than in the compensate (mean 0.003, SD 0.30) or indifferent (mean 0.04, SD 0.35) conditions (ANOVA F(2,289) = 6.14; post hoc LSD tests against punishment all p < .01); no effect size reported for the ANOVA
- The Fairness Model had the lowest average BIC (113.1, SE 3.31) versus the Basic Model (157.92, SE 2.89) and Extended Fairness Model (124.18, SE 3.32), indicating sensitivity to the magnitude of the fairness violation but not offer-specific learning rates
- Model fit was best in the compensate condition (mean BIC 87.68) and worst in the punishment condition (mean BIC 132.20), which the authors attribute to how much there was to learn (prediction error magnitude) in each condition
- Individual model fit (log likelihood) predicted the size of the transfer effect in every condition (Spearman r = .234 compensate, r = -.282 indifferent, r = .244 punishment)
- Within the punishment condition, participants with no behavioral change had worse fits than those who changed (mean LL -67.53, SD 26.11 vs -55.79, SD 25.91; t(97) = -2.35)
- The learning-transfer coupling was carried by the morally ambiguous [\$.70, \$.30] offer (Spearman r = .30)

**Effect sizes:**

- Punishment-condition transfer eta-squared = 0.24; mixed logistic betas: intercept -2.58 (SE 0.39), indifferent 0.18 (SE 0.46), punishment -0.07 (SE 0.46); response delta means: punishment 0.16 (SD 0.27), compensate 0.003 (SD 0.30), indifferent 0.04 (SD 0.35); Spearman correlations LL x response delta: 0.234 (compensate), -0.282 (indifferent), 0.244 (punishment), 0.30 for the [\$.70, \$.30] offer; mean BIC Basic 157.92 (SE 2.89), Fairness 113.1 (SE 3.31), Extended Fairness 124.18 (SE 3.32). No effect sizes reported for the indifferent and compensate rmANOVAs or for the between-condition ANOVA (F values only).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the receiver, a third party on whose behalf the participant decides) [social] |
| Source content | action/policy (which of accept/compensate/reverse the receiver would have chosen), delivered as binary match/mismatch feedback on the participant's own action [social] |
| Target type | other (the receiver) [social] |
| Target content | action/policy (the receiver's preferred justice-restoration response), interpreted by the authors as the receiver's moral preference (mental state) [social] |

## Algorithmic level

**Winning model:** Fairness Model: offer-level-conditioned delta-rule RL, Q(a|offer) updated toward binary feedback about the receiver's preferred action, unchosen options decayed by (1 - alpha), softmax choice over three actions; 12 Q values (3 actions x 4 offer levels), 2 free parameters (alpha, beta). Supplement equations: P(reverse|offer)_t = exp(beta*Q[reverse|offer]) / (exp(beta*Q[reverse|offer]) + exp(beta*Q[compensate|offer]) + exp(beta*Q[accept|offer])); Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + alpha[Q(reverse|offer)_t - feedback_t]; Q(unchosen|offer)_{t+1} = (1 - alpha) * Q(unchosen|offer)_t. Note the printed update rule has the prediction-error sign reversed relative to standard Rescorla-Wagner (see concerns).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax action selection (state-conditioned on offer level)

**Class:** prediction error learning; trial-and-error action-value learning toward another agent's expressed preference

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate; mean fitted values by condition: compensate 0.37 [SE 0.01, range 0.01-0.74], indifferent 0.19 [SE 0.007, range 0.03-0.42], punishment 0.32 [SE 0.02, range 0.01-0.84]); beta (inverse temperature / choice sensitivity; mean fitted value NOT reported anywhere in the main text or supplement). Neither parameter is formally designated a social parameter by the authors.

**Update rule (LLM generated):**

```text
Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t]; Q(compensate|offer)_{t+1} = (1 − α) * Q(compensate|offer)_t; Q(accept|offer)_{t+1} = (1 − α) * Q(accept|offer)_t (Supplement, 'Reinforcement Learning Model', Fairness Model, Word equation objects); choice: P(reverse|offer)_t = exp(β*Q[reverse|offer]) / (exp[β*Q(reverse|offer)] + exp(β*Q(compensate|offer)) + exp(β*Q(accept|offer))) (Supplement)
```

**Social term (LLM generated):**

```text
No separate social term: feedback_t in Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t] is 1 if the participant's choice matched the Receiver's preferred outcome and 0 otherwise (Supplement, 'Reinforcement Learning Model')
```

**Social parameter(s):** None explicitly labeled social. Functionally, alpha [S] indexes the rate at which the participant updates action values toward another person's expressed justice preference, and per-participant model fit (log likelihood) rather than a parameter is the index the authors relate to social transmission. No parameter separates social from non-social learning.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic Model | Rescorla-Wagner / Q-learning delta rule with softmax, action values not conditioned on offer level | 2 | mean BIC 157.92 (SE 2.89); by condition: compensate 137.61 (3.94), indifferent 180.81 (3.01), punishment 154.75 (6.38) |
| Fairness Model (winner) | Rescorla-Wagner / Q-learning delta rule with softmax, action values conditioned on offer level (12 Q values) | 2 | mean BIC 113.1 (SE 3.31); by condition: compensate 87.68 (6.04), indifferent 118.56 (4.90), punishment 132.20 (5.36) |
| Extended Fairness Model | Rescorla-Wagner / Q-learning delta rule with softmax, offer-conditioned Q values plus a separate learning rate per offer type | 5 | mean BIC 124.18 (SE 3.32); by condition: compensate 98.71 (6.07), indifferent 129.57 (4.87), punishment 143.29 (5.44) |

**Comparison metric:** BIC (BIC = -2*LL + k*log(n)); group means and SEs compared descriptively, no random-effects model comparison or exceedance probabilities

**Fitting method:** individual-level-fit (parameter values maximizing the log likelihood of each participant's choices given previous choices and feedback)

**Fitted data:** choice behavior (learning-phase choices only; the baseline and transfer phases were not modeled)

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

**Method:** behavioural (online, Amazon Mechanical Turk)

**Population:** Healthy adults, online community sample (Amazon Mechanical Turk, United States) (Mean age 34.37 (SD 10.07); exact range not reported)

**Sample size:** N=300 recruited from Amazon Mechanical Turk (147 female, mean age 34.37, SD 10.07); 8 failed to complete (1 punishment condition, 2 indifferent, 5 compensate), leaving approximately N=292 analyzed. Per-condition Ns are not stated explicitly; rmANOVA degrees of freedom imply punishment n=99, indifferent n=98, compensate n=95. An additional unreported AMT pilot (N=150, 71 female, mean age 33.68, SD 10.01) is mentioned as fully replicating but is not reported.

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
| Computational | source: social; target: social; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- sample_size (MEDIUM: per-condition Ns inferred from rmANOVA degrees of freedom, not stated); model_params (HIGH for alpha means, but beta means are absent from the paper and supplement); winning_model equation (MEDIUM: equations recovered from the supplement .docx OMML, and the printed update rule has the prediction-error sign reversed relative to standard Rescorla-Wagner); social_param (MEDIUM: no parameter is designated social by the authors, so this is our interpretation); effect_size (HIGH for reported values, but no effect sizes exist for the indifferent, compensate, or between-condition analyses); model_mb_mf (MEDIUM: the authors never label the models MB or MF; classified MF because value updating is purely from experienced feedback with no model of task structure).

---

Study ID `465fb2e9526b9218c_s1` · [Open this study on the review website](../index.html#paper/feldmanhall2018a)
