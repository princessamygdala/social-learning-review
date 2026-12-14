# FeldmanHall et al. (2018), Study 4 of 4

**Learning moral values: Another's desire to punish enhances one's own punitive behavior (Experiment 4, active vs passive learning and trait empathy)**

FeldmanHall, O., Otto, A. R., & Phelps, E. A. (2018). Learning moral values: Another's desire to punish enhances one's own punitive behavior. Journal of Experimental Psychology: General, 147(8), 1211-1224. https://doi.org/10.1037/xge0000405

2018 · peer-reviewed journal · [DOI: 10.1037/xge0000405](https://doi.org/10.1037/xge0000405)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](feldmanhall2018a.md) · [Study 2](feldmanhall2018b.md) · [Study 3](feldmanhall2018c.md) · Study 4

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether acquiring another's punitive preferences requires active implementation of the receiver's preferences or whether passive observation suffices (a contagion effect), and whether trait empathic concern and perspective taking predict the degree of acquisition.

**Study focus (LLM generated):** Moral/norm learning: whether acquiring another's punitive preferences requires actively implementing them or whether passive observation suffices (contagion), and whether trait empathy predicts the degree of acquisition

**Task description:** Participants completed the three-phase Justice Game either in an active learning condition identical to Experiment 1's punishment condition, or in a passive learning condition in which they watched a punitive receiver make her own redistribution choices and then keyed in what she had just chosen. The Interpersonal Reactivity Index was administered at the end of both conditions to relate perspective taking and empathic concern to the size of the transfer effect.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; a punitive receiver's feedback about her preferred response (active) or direct observation of her choices (passive) |
| Target (learns about) | other; the receiver's punitive fairness preferences (with transfer measured onto the participant's own preferences) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature / sensitivity) |
| Y, fit to | choice behavior (active condition: learning-phase choices); in the passive condition the fitted responses are the participant's reports of what the receiver had just chosen (accuracy), not the participant's own redistribution choices. Self-report trait empathy (Interpersonal Reactivity Index) was collected but not fitted. |

## Computational level

**Players:** Single agent (participant), multi-target (many different Player A proposers; one punitive receiver); between-subjects assignment to active or passive learning; other players are pre-programmed

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Social exchange; Mentalizing and social inference; Norms, conformity and collective influence; Learning strategies, modalities and selection; Moral learning; Punishment and sanctioning; Fairness and inequity; Preference learning; Norm learning; Active versus passive learning; Observational learning

**Agent goal:**

- Inference: Inferring the receiver's justice-restoration preference (punitive reverse vs nonpunitive compensate vs accept) from trial-by-trial feedback about what she would have preferred.
- Evaluation: Re-valuing punishment as a response to unfair offers for oneself: the transfer-phase endorsement of the punitive option relative to baseline indexes how much the participant's own fairness preference shifted.
- Action / policy: Selecting, as third party in the active condition, which redistribution action to implement for the receiver at each offer level (RL over actions); in the passive condition participants only keyed in what the receiver had chosen.
- Rule acquisition: Acquiring an alternative social norm of how to respond to fairness violations (that reversing payouts is an appropriate response) that transfers from decisions for another to decisions for the self.

**Partner type:** artificial (Player As and the punitive receiver (90% reverse) were preprogrammed in both the active (feedback) and passive (observe the receiver's own choices, then report them) conditions.)

**Setting:** online

**Stimuli:** Monetary split offers from Player A out of \$1, three response options (accept, compensate, reverse), trial-by-trial feedback about the receiver's preference (active) or observation of the receiver's choices followed by a recall probe (passive), plus the Interpersonal Reactivity Index questionnaire

### Main results and effect sizes

- Baseline behavior did not differ between conditions (active: 72% compensate, 17% reverse, 11% accept; passive: 70% compensate, 21% reverse, 9% accept); mixed-effects logistic regression predicting reverse gave intercept 0.168 (SE 0.02) and a nonsignificant passive-learning coefficient of 0.04 (SE 0.02, z = 1.76)
- Active learning: 12% increase in endorsement of the punitive option from baseline to transfer (rmANOVA F(1,94) = 14.2, eta-squared = 0.13)
- Passive learning: also a 12% increase (rmANOVA F(1,99) = 14.3, eta-squared = 0.13)
- No difference in acquisition between active and passive learning (independent t test on response deltas, t(193) = -0.07), and no difference at any level of fairness violation (all p > .25), so mere exposure without implementation was sufficient
- The two groups did not differ in trait empathy (perspective taking: active 18.4, SD 6.15, vs passive 19.1, SD 5.27, t(193) = -0.82; empathic concern: active 19.3, SD 6.12, vs passive 19.1, SD 6.97, t(193) = -0.27)
- Neither perspective taking nor empathic concern correlated with acquisition in either condition (all p > .30), and low- versus high-empathic-concern participants did not differ reliably in baseline compensate rates (67% vs 76%, p = .11)
- Active condition: the Fairness Model had the lowest BIC (145.38, SE 4.6) versus the Basic Model (174.01, SE 5.2) and Extended Fairness Model (156.85, SE 4.7); model fit predicted the transfer effect (r = 0.31), carried by the ambiguous [\$.70, \$.30] offer (r = 0.32), and non-changers had worse fits than changers (mean LL -72.4, SD 18.6 vs -62.7, SD 26.8; t(93) = -2.10)
- Passive condition: participants reported the receiver's choice accurately (about 80% at each offer level), but model fit was unrelated to the transfer effect (r = -0.05) and non-changers and changers did not differ in fit (mean LL -50.2, SD 18.5 vs -55.2, SD 20.3; t(98) = -1.3)

**Effect sizes:**

- Active transfer eta-squared = 0.13; passive transfer eta-squared = 0.13; between-condition t(193) = -0.07 (no effect size reported); mixed logistic passive-learning coefficient 0.04 (SE 0.02), intercept 0.168 (SE 0.02); IRI perspective taking 18.4 (SD 6.15) active vs 19.1 (SD 5.27) passive, empathic concern 19.3 (SD 6.12) vs 19.1 (SD 6.97); active-condition Spearman r = 0.31 (LL x response delta) and r = 0.32 for the [\$.70, \$.30] offer; passive-condition r = -0.05; mean BIC active: Basic 174.01 (5.2), Fairness 145.38 (4.6), Extended Fairness 156.85 (4.7); mean BIC passive: Basic 106.01 (4.7), Fairness 113.58 (3.8), Extended Fairness 125.36 (3.9); active-condition mean fitted alpha 0.27 (SE 0.02, range 0.01-0.70), mean LL -68.31 (SE 2.33).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the receiver) [social] |
| Source content | action/policy - in the active arm, feedback about which response the receiver would have preferred; in the passive arm, direct observation of the receiver's own choices [social] |
| Target type | other (the receiver) [social] |
| Target content | action/policy (the receiver's preferred justice-restoration response), interpreted as her moral preference (mental state) [social] |

## Algorithmic level

**Winning model:** Active learning condition: Fairness Model (offer-level-conditioned delta-rule RL, softmax over three actions, 2 free parameters; alpha mean 0.27, SE 0.02; beta mean not reported), lowest BIC 145.38. Passive learning condition: the paper asterisks the Fairness Model in Table S6, but the reported mean BIC for the Basic Model (106.01, SE 4.7) is LOWER than that of the Fairness Model (113.58, SE 3.8), so by BIC the Basic Model is favored in the passive arm; the supplement text restricts the 'Fairness Model best characterizes overall learning' claim to the active condition and never states a passive-condition winner.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax action selection (state-conditioned on offer level)

**Class:** prediction error learning; trial-and-error action-value learning toward another agent's expressed preference (active arm) or toward accurate report of the observed choice (passive arm)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate; active condition mean 0.27, SE 0.02, range 0.01-0.70; passive condition alpha NOT reported - Table S7 lists the active condition only); beta (inverse temperature / choice sensitivity; mean fitted value NOT reported for either condition). Active-condition mean log likelihood -68.31 (SE 2.33).

**Update rule (LLM generated):**

```text
Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t]; Q(compensate|offer)_{t+1} = (1 − α) * Q(compensate|offer)_t; Q(accept|offer)_{t+1} = (1 − α) * Q(accept|offer)_t (Supplement, 'Reinforcement Learning Model', Fairness Model, Word equation objects); choice: P(reverse|offer)_t = exp(β*Q[reverse|offer]) / (exp[β*Q(reverse|offer)] + exp(β*Q(compensate|offer)) + exp(β*Q(accept|offer))) (Supplement)
```

**Social term (LLM generated):**

```text
No separate social term: feedback_t in Q(reverse|offer)_{t+1} = Q(reverse|offer)_t + α[Q(reverse|offer)_t − feedback_t] is 1 if the participant's choice matched the Receiver's preferred outcome and 0 otherwise (Supplement, 'Reinforcement Learning Model')
```

**Social parameter(s):** None explicitly labeled social. alpha [S] functionally indexes updating toward another person's expressed or observed justice preference. In the passive arm the fitted quantity indexes attentional accuracy in reporting the receiver's choice rather than preference implementation, which the authors acknowledge.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic Model | delta-rule RL with softmax, Q values not conditioned on offer level | 2 | mean BIC 174.01 (SE 5.2) active; 106.01 (SE 4.7) passive - the lowest BIC in the passive arm |
| Fairness Model (winner in the active arm) | delta-rule RL with softmax, Q values conditioned on offer level | 2 | mean BIC 145.38 (SE 4.6) active; 113.58 (SE 3.8) passive |
| Extended Fairness Model | delta-rule RL with softmax, offer-conditioned Q values plus separate learning rate per offer type | 5 | mean BIC 156.85 (SE 4.7) active; 125.36 (SE 3.9) passive |

**Comparison metric:** BIC (group means and SEs; no random-effects comparison or exceedance probabilities)

**Fitting method:** individual-level-fit (maximum log likelihood per participant)

**Fitted data:** choice behavior (active condition: learning-phase choices); in the passive condition the fitted responses are the participant's reports of what the receiver had just chosen (accuracy), not the participant's own redistribution choices. Self-report trait empathy (Interpersonal Reactivity Index) was collected but not fitted.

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
| 9. Analyze the winning model | Partial |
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

**Method:** behavioural (online, Amazon Mechanical Turk); self-report trait questionnaire (Interpersonal Reactivity Index)

**Population:** Healthy adults, online community sample (Amazon Mechanical Turk) (Mean age 35.4 (SD 10.5); exact range not reported)

**Sample size:** N=200 recruited from Amazon Mechanical Turk (96 female, mean age 35.4, SD 10.5), randomly assigned between subjects with 100 per condition; 5 participants in the active learning condition failed to complete, giving N=95 active and N=100 passive (195 analyzed, consistent with the t(193) degrees of freedom).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "it is unclear whether the observed behavioral alterations are a result of shifting perceptions of how to appropriately respond when restoring justice, or, simply a product of how fairness violations are being perceived"
- "Additional experiments can help tease apart if people become more punitive because they learn that responding punitively is the morally correct response or because they come to recognize that Player A's behavior is unfair"
- "it is possible that if an individual were able to more clearly establish a norm of justice restoration before being exposed to the preferences of another - for example, by having the opportunity to respond to more of Player A's unfair splits during the baseline phase - the influence of another's punitive preferences on one's own desire to punish might be attenuated"
- "Future research will be able to more precisely characterize the boundary conditions in which moral norms operate"
- "we surprisingly did not find evidence that either perspective taking or empathic concern abilities resulted in greater acquisition of another's preferences ... suggesting that empathic abilities may not act as a proximal mechanism for conformist behavior under these circumstances"
- "in the passive learning task model fits reflect how well a participant correctly (i.e., accurately) responded with what the Receiver actually decided to do on that trial".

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

- winning_model (LOW/MEDIUM for the passive condition: Table S6 asterisks the Fairness Model but the Basic Model has the lower reported BIC, and the text never states a passive winner - this is recorded as a discrepancy rather than resolved); wc_rule9 (MEDIUM: scored Partial because latent-variable and parameter analyses are reported for the active condition but the passive condition has no parameter table and only a null fit-transfer correlation); model_params (passive-condition alpha absent; beta absent for both conditions); data_type_fit_to (MEDIUM: the passive-arm fitted responses are recall accuracy, which the authors state but which changes what the model means); model_mb_mf (MEDIUM: not labeled by the authors, classified MF); row granularity (MEDIUM - see other_notes).

---

Study ID `465fb2e9526b9218c_s4` · [Open this study on the review website](../index.html#paper/feldmanhall2018d)
