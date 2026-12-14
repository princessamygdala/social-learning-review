# Thomas (2021), Study 2 of 2

**Knowing you, changing me: Individual differences in social learning and influence in discounting tasks — Chapter 5, fMRI study of social distance (The Power of Friendship)**

Thomas, L. (2021). Knowing you, changing me: Individual differences in social learning and influence in discounting tasks [Doctoral dissertation, Royal Holloway, University of London]. No DOI, handle or repository identifier appears anywhere in the document.

2021 · thesis chapter (PhD, Royal Holloway, University of London, 2021); marked 'In preparation for publication'

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](thomas2021a.md) · Study 2

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether social distance (a real close friend or partner versus a stranger) modulates behavioural and neural measures of contagion of temporal discounting preferences and of learning and feedback processing about the other person.

**Study focus (LLM generated):** Whether social distance modulates behavioral and neural contagion of temporal discounting preferences and the learning that drives it, using real-world pairs of close friends or partners alongside a stranger confederate.

**Task description:** Pairs of close friends or partners attended a training session together with a stranger confederate, completed a 50-trial temporal discounting task for themselves, and were told these choices would be used in the scanner. In the scanner each participant then completed a five-block, 40-trial-per-block temporal discounting contagion task (Self1, Other1, Self2, Other2, Self3), choosing on behalf of their close other in one Other-block and the stranger in the other, with correct/incorrect feedback on every Other-trial; in fact both agents' choices were simulated with a discount rate set to the participant's own log k plus or minus one.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (close friend/partner and stranger confederate, though both agents' choices were simulated); trial-by-trial correct/incorrect feedback on choices made on their behalf |
| Target (learns about) | each other's temporal discount rate (value preference); own discount rate then shifts towards it (contagion) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | log k (temporal discount rate), log β (softmax noise) |
| Y, fit to | choice behavior (binary immediate vs delayed choices); model-derived quantities (trial-by-trial log k, surprise, binary subjective value) then entered as parametric modulators of the BOLD signal |

## Computational level

**Players:** Single agent (participant, scanned individually), multi-target (one close other — real friend or romantic partner — and one distant other — stranger confederate); recruited as 16 real-world dyads

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Preference learning; Self-other distinction; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting on each Other trial which of the smaller-immediate or larger-delayed amounts the close other or the stranger would choose, with correct/incorrect feedback (accuracy out of 40, higher for the close other); the surprise regressor is 1 minus the modelled probability of the observed choice.
- Inference: Inferring each counterpart's discount rate (log k) via trial-by-trial Bayesian updating of the posterior over log k and log beta, starting from the participant's own Self-block posterior.
- Evaluation: Computing the subjective value of immediate versus delayed amounts, V = M / (1 + kD), for oneself at the Offer stage (log k as parametric modulator) and for the other when choosing on their behalf.

**Partner type:** artificial (The two counterparts were real people met in person (the participant's own close friend or partner, and a stranger confederate who completed the training session in the same room), and 90 percent of participants believed the observed choices were real, but the Other-block choices were simulated within the script from the participant's own log k plus or minus 1 with log beta fixed at 1; the counterparts' training-session choices were not used.)

**Setting:** lab

**Stimuli:** Text choice pairs of monetary amounts (GBP 1-19 immediate vs GBP 2-20 delayed) with delays; agent identity cued by name in a randomized RGB text color; written colored feedback on Other-trials ('Correct! Your decision for [name] was correct.' in green vs 'Wrong.' in red); Offer, Choice and Feedback screens with 2-5 s jitter

### Main results and effect sizes

- Contagion (normalized D_KL) was significantly greater than zero for both the close other (t(29) = 5.77, d = 1.05, BF10 = 6327.57) and the distant other (t(29) = 6.47, d = 1.18, BF10 = 37857.09)
- Contagion did not differ by social distance (t(29) = 1.32, d = .24, BF01 = 2.34), and a TOST equivalence test supported equivalence at both the lower (t(29) = -2.51) and upper (t(29) = 5.16) bounds
- Participants were more accurate predicting the close other's choices than the stranger's (t(29) = 4.49, d = .82, BF10 = 252.06)
- Inclusion of Other in the Self ratings were much higher for the close other (mean 4.80, SD 1.56) than the stranger (mean 1.03, SD 0.18); t(29) = 13.34, d = 2.44, BF10 = 1.058e+11
- 90% of participants believed the choices were real (vs 40.23% in the earlier lab sample), but belief did not affect contagion for close (t(28) = 1.34, d = .81, BF01 = 1.22) or distant (t(28) = .02, d = .01, BF01 = 2.08) others
- NO neural correlate of contagion was found: one-sample tests on beta values from the three contagion ROIs (bilateral mPFC, left STS) were all null, and the whole-brain analysis showed no contagion effect for either agent and no close-vs-distant difference
- Left pMFC showed greater surprise-related activation for the close than the distant other (d = .41, BF10 = 1.67; anecdotal support); the parallel feedback and binary subjective-value contrasts were not significant
- Whole-brain permutation testing (10,000 permutations, TFCE-corrected, p < .05) found one cluster of 370 voxels in the left postcentral gyrus with greater activation for close than distant others at the feedback stage (peak t = 2.75); this was unrelated to reaction-time differences (r = .33, BF01 = .95)
- One-sample ROI contrasts at feedback showed significant pMFC activation for close-other feedback (d = .57, BF10 = 10.18) and close-other surprise (d = .56, BF10 = 8.60), left insula surprise for close (d = 1.00, BF10 = 2895.24) and distant (d = .67, BF10 = 32.78) others, right insula feedback (d = .66, BF10 = 27.97) and surprise (d = .89, BF10 = 691.81) for close others, and striatum feedback (d = .68, BF10 = 37.01) and surprise (d = .59, BF10 = 12.17) for close others
- Accuracy did not correlate with contagion for close (r = -.13, BF01 = 3.53) or distant (r = .31, BF01 = 1.22) others
- Reaction times differed by agent (F(2,58) = 6.26, eta squared = .03, BF10 = 10.39), driven by slower responses for self than for the close other

**Effect sizes:**

- d = 1.05 and 1.18 (contagion, close and distant); d = .24 (close vs distant contagion, n.s.); d = .82 (accuracy, close vs distant); d = 2.44 (IOS closeness manipulation check); d = .41 (pMFC surprise, close vs distant); eta squared = .03 (RT ANOVA); r = -.13 and .31 (accuracy-contagion); one-sample ROI d values .57, .56, 1.00, .67, .66, .89, .68, .59; BF10 = 6327.57, 37857.09, 252.06, 1.058e+11, 1.67, 10.39, 10.18, 8.60, 2895.24, 32.78, 27.97, 691.81, 37.01, 12.17; BF01 = 2.34, 1.22, 2.08, 3.53

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a real-world close friend or romantic partner, and a real stranger confederate — although the choices attributed to both were in fact model-simulated) [social] |
| Source content | outcome (correct/incorrect feedback on the participant's prediction of that person's choice), conveying the other's action/policy [social] |
| Target type | other (each agent's temporal discount rate) [social] |
| Target content | state (the other's latent value preference, log k) [social] |

## Algorithmic level

**Winning model:** Log-hyperbolic discounting V = M / (1 + kD) with softmax choice rule; participant log k and log beta updated trial-by-trial by Bayesian posterior updating from a uniform prior; contagion indexed as normalized Kullback-Leibler divergence between Self-block posteriors over log k. Model-derived trial-by-trial log k, a surprise term (1 minus the softmax probability that the participant would have made that choice for themselves) and a binary subjective-value term served as fMRI parametric modulators.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Log-hyperbolic discounting value function with softmax action selection, embedded in trial-by-trial Bayesian posterior updating over the parameter space

**Class:** Subjective value estimation and belief updating; social influence quantified as the divergence between the participant's belief distribution before and after making choices for another agent, with a derived surprise (prediction-error-like) regressor linking learning to BOLD signal

**MB / MF / Bayesian:** Bayesian (not a reinforcement-learning model, though a model-derived surprise term is used as a prediction-error-like fMRI regressor)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- log k — temporal discount rate, free, bounded -4 to 0; log beta — softmax noise, free, bounded -1 to 1, initialized at 0.3 for Self-blocks; other agent's log k [S] — fixed at the participant's own log k plus or minus 1; other agent's log beta [S] — fixed at 1; normalized D_KL [S] — derived contagion index; surprise [S] — derived, 1 minus the softmax probability that the participant would have chosen that option for themselves; binary subjective value [S] — derived, whether the participant chose the option with highest subjective value under the other's model. NO fitted mean values for log k or log beta are reported anywhere in this chapter.

**Update rule (LLM generated):**

```text
No explicit update equation: 'Parameters (i.e., log k, log α, and log β) are then updated on a trial-by-trial basis using a Bayesian update rule. A uniform prior is updated on each trial to form the posterior, which is calculated as the likelihood of an individual's choice given the discounting parameter (log k or log α), and log β, weighted by the prior' (Chapter 2, section 2.3.1, pp. 43-44). Value and choice: V = M / (1 + kD) (Eq. 1, p. 42, temporal discounting); P_LL = 1 / (1 + e^{−β(V_LL − V_SS)}) (Eq. 3, p. 43)
```

**Social term (LLM generated):**

```text
No social term inside the model: the other agents' (close friend/partner vs stranger) choices are generated from the same equations with log k set at ±1 of the participant's own log k and log β set at 1 (Chapter 2, p. 43); contagion measured as normalised D_KL between Self-block posteriors; surprise at the partner's choice defined in words in Chapter 5 (p. 12; calculation in the chapter's Supplemental Information, not in papers/)
```

**Social parameter(s):** No explicitly social free parameter. Sociality enters as (1) the fixed self-other distance in each agent's discount rate (log k plus or minus 1), (2) the experimentally manipulated social distance of the agent (close friend/partner vs stranger confederate), (3) the derived normalized D_KL index of contagion, and (4) the derived surprise term, which is the neural prediction-error analogue and is the one quantity that showed a social-distance effect (greater in left pMFC for close than distant others).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Log-hyperbolic discounting with softmax, Bayesian trial-by-trial parameter update | hyperbolic discounting value function | 2 | none — no alternative model was fitted or compared in this chapter |

**Comparison metric:** none — a single model was fitted and no formal model comparison is reported

**Fitting method:** individual-level-fit; trial-by-trial Bayesian update of a uniform prior over log k and log beta to a posterior, per block, with priors reset at the start of each Self-block. First-level fMRI GLM had 12 regressors, each with one or two parametric modulators, estimated with the Robust Weighted Least Squares toolbox in SPM12 plus six motion covariates.

**Fitted data:** choice behavior (binary immediate vs delayed choices); model-derived quantities (trial-by-trial log k, surprise, binary subjective value) then entered as parametric modulators of the BOLD signal

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) within a univariate GLM estimated by Robust Weighted Least Squares; ROI beta extraction from seven 10 mm ROIs taken from Garvert et al. (2015), plus whole-brain nonparametric permutation testing (10,000 permutations in FSL, TFCE-corrected, p < .05)

**Analysis type:** both

**Contrasts:**

- Contagion: Self-Offer before vs Self-Offer after making choices for the other, tested separately for close and distant others and as close vs distant (all null in ROIs and whole brain)
- Other Close > Other Distant at Feedback (left postcentral gyrus cluster, k = 370, peak t = 2.75)
- Other Close > Other Distant Surprise (left pMFC, d = .41, BF10 = 1.67)
- Other Close > Other Distant Binary Subjective Value (n.s. in all four learning ROIs)
- One-sample Close Other Feedback and Close Other Surprise (significant in pMFC, right insula, striatum
- left insula surprise only)
- One-sample Distant Other Surprise (significant in left insula, right insula, striatum)

**Key regions:** No brain region tracked contagion. Social distance affected feedback processing: surprise about the other's choice was greater in left posterior medial frontal cortex for close than distant others, and feedback-related activation was greater in left postcentral gyrus (primary somatosensory cortex) for close than distant others. One-sample contrasts showed feedback and surprise responses in pMFC, bilateral insula and striatum, predominantly for the close other.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| mPFC (L) | -12 | 53 | 1 |
| mPFC (R) | 3 | 53 | -11 |
| STS (L) | -51 | -13 | -8 |
| pMFC (L) | -9 | 29 | 58 |
| Insula (L) | -33 | 26 | -5 |
| Insula (R) | 30 | 26 | -8 |
| Striatum (labelled L in Table 2, but the x coordinate is positive) | 9 | 7 | 8 |
| Postcentral gyrus (L) | -46 | -24 | 61 |
| Postcentral gyrus (L) | -36 | -32 | 59 |
| Postcentral gyrus (L) | -34 | -30 | 51 |
| Precentral gyrus (L) | -38 | -26 | 71 |
| Unlabelled (L) | -26 | -24 | 57 |
| Precentral gyrus (L) | -30 | -24 | 69 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens TIM Trio, 32-channel coil, multiband EPI, 2.5 mm isotropic, TR 2 s, TE 34 ms, 76 degree flip, 46 slices) plus behavioural

**Population:** neurotypical adults (university sample, Royal Holloway, University of London), recruited as dyads (mean 21.60 years, SD 5.05 (final sample); exact range not reported)

**Sample size:** N = 32 right-handed participants recruited as 16 pairs of close friends or romantic partners of at least six months' standing (mean relationship length 4.88 years, SD 8.66, range 0.5-34) from the Royal Holloway campus; 2 excluded for head movement over 5 mm, final N = 30 (24 female, 6 male; mean age 21.60, SD 5.05)

**Publication type:** thesis chapter (PhD, Royal Holloway, University of London, 2021); marked 'In preparation for publication'

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The absence of a significant effect can be difficult to interpret, although it is possible that our method of measuring contagion could be responsible for differences in findings between studies
- here, contagion was examined on a trial-by-trial basis, and previous research indicates that trial-by-trial within-subject estimations of subjective value in a TD task may not be reliable, thus, our form of analysis may have meant an effect of contagion was not observed
- here, we also used a block design and compared changes in choice evaluation across blocks as our measure of contagion, whereas previous research has used repetition suppression to measure TD contagion
- counterbalancing the order of close and distant others in our task, and examining activation for each of these individually, may have cancelled out variation between early and late blocks
- although the RWLS toolbox was used in the present experiment (which reduces noise in the data), it is possible that the data is noisy
- as this cluster covers motor areas, we wanted to determine whether this effect could be attributed to residual BOLD signal from motor responses made just before at the choice stage

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak — MEDIUM on space: the chapter never states MNI or Talairach; normalization to a standard SPM EPI template and Harvard-Oxford / Juelich atlas labelling make MNI the strong inference. Striatum ROI hemisphere — LOW: Table 2 labels it left but the coordinate (9, 7, 8) is right-hemisphere; reproduced verbatim with the discrepancy noted. ROI coordinates — HIGH that they are Garvert et al. (2015) centres, not peaks derived from these data. model_params fitted values — cannot be given; this chapter reports no fitted log k or log beta means. contrast list — HIGH. main_result whole-brain peak — MEDIUM: the text names [-46, -24, 61] with t = 2.75 as the maximum, but Table 3 lists larger t values at other voxels in the same cluster. model_mb_mf — MEDIUM: 'Bayesian' inferred.

---

Study ID `f5d1652fe9615a6c2_s6` · [Open this study on the review website](../index.html#paper/thomas2021b)
