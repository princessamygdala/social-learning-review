# Cutler et al. (2021)

**Ageing is associated with disrupted reinforcement learning whilst learning to help others is preserved**

Cutler, J., Wittmann, M. K., Abdurahman, A., Hargitai, L. D., Drew, D., Husain, M., & Lockwood, P. L. (2021). Ageing is associated with disrupted reinforcement learning whilst learning to help others is preserved. Nature Communications, 12, 4440. https://doi.org/10.1038/s41467-021-24576-w

2021 · peer-reviewed journal (Nature Communications, open access, published 20 July 2021; received 18 August 2020, accepted 25 June 2021) · [DOI: 10.1038/s41467-021-24576-w](https://doi.org/10.1038/s41467-021-24576-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Older adults or lifespan, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether older adults, compared with young adults, show altered reinforcement learning when learning to obtain rewards for themselves versus for another person (prosocial learning), and whether prosocial learning rates relate to subclinical psychopathic traits.

**Study focus (LLM generated):** Prosocial learning across the lifespan: whether reinforcement learning to obtain rewards for another person (prosocial learning) is preserved in older age while self-relevant reinforcement learning declines, and whether subclinical self-reported psychopathic traits (affective-interpersonal and lifestyle-antisocial subscales of the SRP-IV-SF) relate to prosocial learning rates.

**Task description:** After an elaborate role-assignment procedure in which participants briefly saw and waved to a gloved, unseen 'other participant' (in fact a gender-matched confederate) on the far side of a door, they performed a probabilistic reinforcement learning task choosing between two abstract symbols with 75% and 25% reward probability. Blocks of 16 trials were labelled as played for themselves, for the other participant, or for no one, with points converted into real money (up to GBP 5 each) for the participant in the self condition and for the confederate in the other condition, and into nothing in the no-one condition.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (binary 100 vs. 0 point reward feedback on the chosen symbol). The information source is non-social. |
| Target (learns about) | Symbol-reward contingencies for a specified beneficiary: another person (confederate) in the prosocial condition, oneself in the self condition, no one in the control condition. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_self, alpha_other, alpha_no-one (recipient-specific learning rates), β (shared softmax temperature) |
| Y, fit to | choice behavior (trial-by-trial binary choice between the two symbols; 144 trials per participant, 48 per recipient condition) |

## Computational level

**Players:** Single agent (participant) performing the task; dyadic framing with one anonymous, non-interactive confederate recipient plus a 'no one' control recipient. The confederate never responds, is never met, and was described to participants as unaware that the task was being performed for them, so the design is explicitly non-interactive and non-reputational.

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Self-other distinction; Motivation and social value orientation

**Agent goal:**

- Prediction: Predicting whether each abstract symbol will deliver points (75% vs 25% reward probability) and updating expected value from reward prediction errors with a recipient-specific learning rate.
- Action / policy: Selecting on each trial which of two symbols to choose so as to maximize points for the current recipient (self, other, or no one), via a softmax over learned values.

**Partner type:** human (A gender-matched confederate, seen only as a gloved hand waving through a door during the role-assignment procedure, was the passive beneficiary of points in the prosocial condition; participants never met or interacted with them and were told the confederate was unaware of the task.)

**Setting:** lab

**Stimuli:** Abstract symbols (letters from the Agathodaimon font), a new pair per 16-trial block; binary outcome feedback (100 points or 0 points); the recipient label displayed on every screen ('you', the confederate's name, or 'no one'); a gloved hand and a coin-toss/ball-draw role-assignment procedure to establish the confederate's existence. Presentation v17.

### Main results and effect sizes

- Model comparison: the 3-alpha 1-beta model (separate learning rates for self, other and no one; one shared softmax temperature) won on every measure (exceedance probability = 0.97; delta BIC_int = 122 relative to the next-best model; R-squared = 51%; log model evidence -10801 vs. -10950 for 1alpha1beta, -10857 for 2alpha1beta, -10977 for 3alpha3beta)
- All participants learned in all conditions: performance above the 50% chance level in every recipient x age-group cell (all ts > 15.46) and a significant effect of trial number on trial-by-trial choice (all Zs > 4.48)
- Across age groups, learning rates were higher for self than for another person (recipient [self vs. other]: b = -0.02 [-0.03, -0.01], Z = -4.79) and higher for self than for no one (b = -0.02 [-0.03, -0.01], Z = -4.57)
- The self-vs-other difference was reduced in older adults (recipient [self vs. other] x age-group interaction: b = 0.02 [0.002, 0.03], Z = 2.29); the self-vs-no-one difference did not interact with age (b = 0.008 [-0.006, 0.02], Z = 1.15)
- Older adults learned more slowly than young adults for themselves (W = 3512, Z = -2.63, r(150) = 0.22 [0.06, 0.36])
- Prosocial learning was preserved: no age-group difference in alpha_other, with Bayesian support for the null (W = 3042, Z = -0.86, r(150) = 0.07 [0.003, 0.24], BF01 = 4.26)
- Within young adults, alpha_self > alpha_other (V = 659, Z = -4.04, r(75) = 0.47 [0.26, 0.63]); within older adults there was no self-other difference (V = 1150, Z = -1.45, r(75) = 0.17 [0.01, 0.38], BF01 = 1.08)
- Both groups learned more for self than for no one (young: V = 928, Z = -2.62, r(75) = 0.30 [0.07, 0.51]; older: V = 901, Z = -2.76, r(75) = 0.32 [0.09, 0.53]); no age difference in alpha_no-one and no support for the null (W = 3241, Z = -1.61, r(150) = 0.13 [0.01, 0.29], BF01 = 2.04)
- Only older adults distinguished another person from no one (older: V = 976, Z = -2.37, r(75) = 0.27 [0.05, 0.49]; young: V = 1533, Z = -0.57, r(75) = 0.07 [0.003, 0.31], BF01 = 5.08), showing the older group was not simply insensitive to recipient
- Older adults had lower learning rates overall (b = -0.02 [-0.03, -0.01], Z = -3.73) and higher softmax temperature, i.e. noisier choices (median beta young 0.05, older 0.19; W = 1511, Z = -4.89, r(150) = 0.40 [0.26, 0.53])
- Learning rates predicted task performance (Spearman r(150) = 0.58 [0.46, 0.68]; every recipient x age-group cell r > 0.46); a simulation of 10,000 synthetic participants put the task-optimal alpha at approximately 0.55, above every observed participant learning rate, so higher alpha meant better performance
- Older adults scored lower on both SRP subscales: affective-interpersonal (young mean 24.36, older mean 21.09; W = 3558, Z = -3.15, r(148) = 0.26 [0.11, 0.40]) and lifestyle-antisocial (young 22.89, older 20.27; W = 3471, Z = -2.82, r(148) = 0.23 [0.09, 0.38])
- In older adults, affective-interpersonal psychopathic traits correlated negatively with alpha_other (Spearman r(74) = -0.33 [-0.52, -0.11], FDR-corrected p = 0.03) and with relative prosocial learning alpha_other - alpha_self (r(74) = -0.25 [-0.45, -0.02]); in young adults neither was significant (r(74) = 0.21 [-0.02, 0.42] and r(74) = 0.11 [-0.12, 0.33]); the correlations differed significantly between age groups (Z = 3.28 and Z = 2.18)
- No correlations between SRP scores and alpha_self or alpha_no-one in either group (all r between -0.13 and 0.17), indicating specificity to prosocial learning
- Moderated mediation: a significant indirect effect of age group on relative prosocial learning via affective-interpersonal traits for older adults (unstandardized indirect effect = 0.006 [0.001, 0.01], proportion mediated = 0.30) but not young adults (-0.001 [-0.007, 0.006]); the standard (unmoderated) mediation model showed no indirect effect
- Trial-by-trial choice: main effect of trial (b = 1.70 [1.29, 2.13], Z = 7.97); older adults chose the high-reward option less often (young 80%, older 64%; b = -1.20 [-1.65, -0.70], Z = -4.84) and improved less across trials (trial x age interaction b = -0.81 [-1.34, -0.27], Z = -2.95); accuracy was higher for self (75%) than no one (70%) (b = -0.36 [-0.68, -0.05], Z = -2.28) but not different for other (72%) vs. self (b = -0.22 [-0.49, 0.05], Z = -1.63)
- Results were unchanged after controlling for IQ test performance (WTAR) and, in older adults, for ACE memory and attention subscales; no learning rate correlated significantly with any neuropsychological measure (all |r| <= 0.20)
- Supplement: model fit was significantly worse in older than young participants (median R-squared 72% young vs. 31% older; W = 4218, Z = -4.90, r(150) = 0.40 [0.25, 0.53]); per-age-group Bayesian model selection favored 3alpha1beta in young adults (exceedance probability = 1, expected frequency = 0.78) but 1alpha1beta in older adults (exceedance probability = 0.98, expected frequency = 0.58; 3alpha1beta expected frequency 0.36)

**Effect sizes:**

- Nonparametric effect sizes r (with 95% CIs): self-relevant learning rate age difference r(150) = 0.22 [0.06, 0.36]; prosocial learning rate age difference r(150) = 0.07 [0.003, 0.24] (BF01 = 4.26, evidence for no difference); alpha_no-one age difference r(150) = 0.13 [0.01, 0.29] (BF01 = 2.04); young alpha_self vs. alpha_other r(75) = 0.47 [0.26, 0.63]; older alpha_self vs. alpha_other r(75) = 0.17 [0.01, 0.38] (BF01 = 1.08); young alpha_self vs. alpha_no-one r(75) = 0.30 [0.07, 0.51]; older alpha_self vs. alpha_no-one r(75) = 0.32 [0.09, 0.53]; older alpha_other vs. alpha_no-one r(75) = 0.27 [0.05, 0.49]; young alpha_other vs. alpha_no-one r(75) = 0.07 [0.003, 0.31] (BF01 = 5.08); beta age difference r(150) = 0.40 [0.26, 0.53]; SRP affective-interpersonal age difference r(148) = 0.26 [0.11, 0.40]; SRP lifestyle-antisocial age difference r(148) = 0.23 [0.09, 0.38]; model-fit R-squared age difference r(150) = 0.40 [0.25, 0.53]. Spearman correlations: learning rate x accuracy r(150) = 0.58 [0.46, 0.68]; alpha_other x affective-interpersonal SRP in older adults r(74) = -0.33 [-0.52, -0.11] (young r(74) = 0.21 [-0.02, 0.42]); (alpha_other - alpha_self) x SRP in older adults r(74) = -0.25 [-0.45, -0.02] (young r(74) = 0.11 [-0.12, 0.33]). Unstandardized mixed-effects coefficients: recipient [self vs. other] b = -0.02 [-0.03, -0.01]; recipient [self vs. no one] b = -0.02 [-0.03, -0.01]; age group b = -0.02 [-0.03, -0.01]; recipient [self vs. other] x age group b = 0.02 [0.002, 0.03]; recipient [self vs. no one] x age group b = 0.008 [-0.006, 0.02]; intercept b = 0.09. Standardized mediation coefficients: age group -> relative prosocial learning 0.30 [0.02, 0.57]; age group -> SRP -0.41 [-0.66, -0.16]; SRP -> relative prosocial learning, older 0.24 [-0.41, -0.08] sign as reported -0.24, young 0.04 [-0.19, 0.27]; unstandardized indirect effect older 0.006 [0.001, 0.01], proportion mediated 0.30. Model fit: R-squared = 51%, exceedance probability = 0.97, delta BIC_int = 122. Effect sizes for the fitted learning rate values themselves (e.g. group medians of alpha) are not reported numerically anywhere; only the differences are quantified. No Cohen's d is reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (the participant makes the choice and observes its outcome; no other agent supplies information, demonstrates, advises or is observed) [non-social] |
| Source content | outcome (binary feedback, 100 points or 0 points) [non-social] |
| Target type | recipient-dependent. Social in the prosocial condition: other (an anonymous, gender-matched confederate who receives the money). Non-social in the self condition (self) and in the control condition (no one). |
| Target content | stimulus (the symbol-reward contingency, 75% vs. 25%), tagged by which recipient the reward is destined for. Non-social in form; the social manipulation is carried entirely by the identity of the beneficiary, not by the information source. |

## Algorithmic level

**Winning model:** 3alpha-1beta Rescorla-Wagner model (Model 2). Value update: Q_{t+1}(a) = Q_t(a) + alpha * [r_t - Q_t(a)], with r_t = 1 for reward and 0 for no reward, and with a separate learning rate alpha_self, alpha_other, alpha_no-one for each recipient condition. Choice rule: p(a | Q(a)) = exp(Q_t(a)/beta) / sum_{a'} exp(Q_t(a')/beta), with a single beta shared across all three recipient conditions. 4 free parameters.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating with softmax choice)

**Class:** Prediction error learning, with recipient-specific parameterization (agent-specific learning rates)

**MB / MF / Bayesian:** MF (model-free Rescorla-Wagner value updating from experienced outcomes; no state-transition or forward model, no mentalizing component)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Four free parameters in the winning 3alpha1beta model: alpha_self (learning rate, self condition); alpha_other [S] (prosocial learning rate, other/confederate condition); alpha_no-one (learning rate, control condition); beta (softmax temperature, shared across all three recipient conditions). Reported fitted values: beta median = 0.05 (young) and 0.19 (older), W = 1511, Z = -4.89, r(150) = 0.40 [0.26, 0.53]. Numeric fitted alpha values are NOT reported: Fig. 3a plots group medians of alpha_self, alpha_other and alpha_no-one but no numbers appear in the main text, figure legend or supplement. The available numeric anchors on the learning-rate scale are the robust mixed-effects intercept b = 0.09 and the contrast coefficients (recipient [self vs. other] b = -0.02, recipient [self vs. no one] b = -0.02, age group b = -0.02, interaction b = 0.02), plus the statement that the task-optimal alpha of approximately 0.55 was above the highest learning rate observed in any participant in any condition. All bounded parameters were estimated in Gaussian space and transformed to native space by a sigmoid link, so alphas were bounded to [0, 1].

**Update rule (LLM generated):**

```text
Q_{t+1}(a) = Q_t(a) + α × [r_t − Q_t(a)] with the bracket labelled prediction error δ_t (Eq. 1, Methods 'Computational modelling', p. 10); choice: p_t(a | Q_t(a)) = e^{(Q_t(a)/β)} / Σ_{a′} e^{(Q_t(a′)/β)} (Eq. 2, p. 10)
```

**Social term (LLM generated):**

```text
No separate social term: the 3α1β model applies Eq. 1 with a recipient-specific learning rate (α_self, α_other, α_no-one) depending on whether the points r_t go to the participant, another participant or no one (Methods 'Model comparison', pp. 3 and 10)
```

**Social parameter(s):** alpha_other: the prosocial learning rate, i.e. the rate at which the participant updates symbol-reward expectations when the points are converted into money for the other participant (confederate). This is the parameter the paper's central claims rest on: it did not differ between young and older adults (BF01 = 4.26) and correlated negatively with affective-interpersonal psychopathic traits in older adults (r(74) = -0.33). The derived quantity alpha_other - alpha_self ('relative prosocial learning') is used as the outcome in the mediation analyses.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: 1alpha 1beta | Rescorla-Wagner | 2 | log model evidence = -10950; BIC_int = 21889; exceedance probability = 0.03; R-squared = 51% |
| Model 2: 3alpha 1beta (alpha_self, alpha_other, alpha_no-one; one beta) - WINNING MODEL | Rescorla-Wagner | 4 | log model evidence = -10801; BIC_int = 21607; exceedance probability = 0.97; R-squared = 51% |
| Model 3: 2alpha 1beta (alpha_self, alpha_not-self [other + no one]; one beta) | Rescorla-Wagner | 3 | log model evidence = -10857; BIC_int = 21729; exceedance probability = 0.00; R-squared = 49% |
| Model 4: 3alpha 3beta (alpha_self, alpha_other, alpha_no-one; beta_self, beta_other, beta_no-one) | Rescorla-Wagner | 6 | log model evidence = -10977; BIC_int = 21947; exceedance probability = 0.00; R-squared = 50% |

**Comparison metric:** Laplace approximation to the log model evidence, submitted to random-effects Bayesian model selection (spm_BMS routine, SPM8) to yield exceedance probabilities; integrated Bayesian Information Criterion (BIC_int, lower is better); and model R-squared computed as the squared median choice probability across participants. The supplementary per-age-group comparison used the mbb-vb / VBA toolbox to obtain expected model frequencies and exceedance probabilities separately for young and older participants.

**Fitting method:** individual-level-fit within a hierarchical (empirical-Bayes) scheme: iterative maximum a posteriori (MAP) expectation-maximization. Group-level Gaussians were initialized as uninformative priors (mean 0.1 plus noise, variance 100); the expectation step estimated each participant's parameters by MLE of the log-likelihood of their choice sequence, then the MAP estimate was computed given the group prior, and the group-level Gaussian was recomputed in the maximization step; iterated until the summed posterior log-likelihood changed by < 0.001 or 800 steps. Fitted across the combined young + older sample (a single group prior) as the most conservative test of group differences. MATLAB 2019b. Additionally simulate-and-compare procedures were used for model identifiability (150 synthetic participants per model, 10 repetitions) and parameter recovery (1296 synthetic participants).

**Fitted data:** choice behavior (trial-by-trial binary choice between the two symbols; 144 trials per participant, 48 per recipient condition)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging). The Discussion cites prior work linking self and other outcome learning to distinct brain regions (human neuroimaging and monkey lesion studies), but no neural data were collected here.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (in-person lab study with a live confederate role-assignment procedure), plus computational modeling and neuropsychological/self-report questionnaires (ACE-III, WTAR, SRP-IV-SF). No neuroimaging, no stimulation.

**Population:** healthy adults, two age groups: young adults and older adults (community and university-database recruitment, UK/Oxford). Older adults screened for dementia with the ACE-III (cut-off 82); exclusions for current or previous neurological or psychiatric disorder and for having studied psychology. (young 18-36 (mean 23.07); older 60-80 (mean 69.84); no middle-aged group)

**Sample size:** N = 152 analyzed (75 young adults, aged 18-36, mean 23.07, 44 female; 77 older adults, aged 60-80, mean 69.84, 40 female). 160 recruited (80 per group); 8 excluded before analysis (5 young: 1 current psychiatric diagnosis, 2 had previously studied psychology, 2 incomplete/low-quality data; 3 older: incomplete/low-quality data). A further 2 older adults were excluded from ALL learning-rate analyses as outliers (each had two learning rates > 3 SD above the mean), giving n = 150 (75 young, 75 older) for every analysis involving learning rates. One participant per age group had missing SRP questionnaire data, giving n = 148 for the SRP group comparison and n = 74 per group for the SRP-learning rate correlations. Groups were matched on gender (chi-squared(1) = 0.45), years of education (young mean 14.76, older 15.07) and WTAR IQ score (young 118, older 119). Older adults scoring below the ACE-III dementia cut-off of 82 were not enrolled. Stated power: 88% to detect d = 0.5.

**Publication type:** peer-reviewed journal (Nature Communications, open access, published 20 July 2021; received 18 August 2020, accepted 25 June 2021)

**Preregistered:** Not reported. No preregistration statement, registration number or registry link appears anywhere in the main text, Methods, Data/Code availability statements or the Supplementary Information. Data and analysis/modeling code are openly shared on OSF (https://doi.org/10.17605/osf.io/xgw7h) and a Source Data file accompanies the paper, but sharing is not preregistration.

**Code / repository:** not reported

**Limitations (from the paper):**

- "To test for age-related differences in prosocial learning, we recruited a group of older adults and a group of younger adults. This increases the power to detect differences, but we are unable to assess at what age or how quickly changes take place"
- "while our age groups were matched on years of education and IQ test performance, the recruitment from university databases or issues around self-selection may mean that the levels of education and IQ test performance in our sample are not completely representative of the general population. Further studies could include samples recruited entirely from the community and participants across the whole adult lifespan"
- "Future studies should also assess the timescale after which older participants reach similar ceiling levels of performance as younger adults, or whether they are never able to reach the same level of performance"
- "Of similar importance is the question of whether older adults may be able to sustain higher levels of motivation over an extended period of time compared to younger adults, possibly compensating for slower learning speeds"
- "In this study, due to time constraints and the presence of several conditions, we are only able to derive conclusions from a limited time window"
- "previous research has suggested that individual differences in empathy - the ability to vicariously experience and understand others' affect - might relate to differences in prosocial learning. Empathy is positively associated with affective-interpersonal psychopathic traits and might also relate to motivation to help others. Further studies could also assess how empathy predicts changes in prosocial learning across the lifespan"
- "future studies could manipulate the identity of the recipient as we show preservation in the tendency to help others when there are no particular characteristics known about the other person, but these effects might additionally be modulated by factors such as perceived social distance"
- "our key finding that older adults are relatively more prosocial on a learning task could be interpreted as due to changes in ability, motivation, or a combination of these factors"
- (Supplementary Information) "In some situations, it is important to also run parameter recovery on the other models to show that the behavioural effect of interest cannot be retrieved. However, we only applied parameter recovery to the winning model as by definition the models with 1alpha or 2alpha cannot show the differences in learning rates we find between all three recipient conditions. Differences in beta values between recipients were not of interest for our hypotheses."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params fitted alpha values (LOW / cannot verify): group medians of alpha_self, alpha_other and alpha_no-one are shown only as bars in Fig. 3a. No numeric value for any learning rate appears in the main text, figure legends, Methods or the eight supplementary tables. Only beta medians (0.05 young, 0.19 older) are given numerically. Everything reported on the alpha scale in this row is either a mixed-effects coefficient or a nonparametric test statistic, not a fitted parameter value.
- winning_model / model_params, naming of beta (MEDIUM): the paper is internally inconsistent about beta. Equation 2 is p = exp(Q/beta) / sum exp(Q'/beta), so beta divides value and functions mathematically as a TEMPERATURE, and the Results and Methods describe it accordingly ('a high value for beta means choices seem random'; older adults' higher beta is interpreted as more exploration). The Discussion nonetheless calls it 'the inverse temperature'. I have coded it as a softmax temperature, following the equation and the direction of the reported effect, and flag the paper's own inconsistent label.
- wc_rule8 (MEDIUM): scored Yes. The paper does not present a conventional posterior predictive check overlaying model-simulated choice trajectories on observed data. It does report model R-squared (51%; and separately per age group in the supplement), simulate 10,000 synthetic participants from the winning model to map alpha onto performance, and then confirm the predicted alpha-performance relationship in the real data (r(150) = 0.58, and r > 0.46 in all six recipient x age cells). I judged that sufficient for Yes, but a stricter reader could score Partial.
- wc_rule5 (MEDIUM): scored Yes. Parameter recovery was run (1296 synthetic participants over a 6-point grid per parameter with added noise, refit with the same MAP procedure) and Fig. 2c shows the correlation matrix, but the only numeric summary given is 'all rs > 0.7'; the individual recovery correlations are not tabulated. Recovery was also applied only to the winning model, which the supplement states explicitly.
- effect_size for the mediation path SRP -> relative prosocial learning in older adults (MEDIUM): the figure legend gives the standardized coefficient as -0.24 [-0.41, -0.08], t(72) = -2.97; I have reported it with that sign.
- concerns, first bullet (HIGH that the fact is stated, MEDIUM as an interpretive judgment): the per-age-group model selection result is quoted verbatim from Supplementary Information p. 3. Whether it undermines or supports the main claim is contested; the authors argue it supports it.
- eligibility_flag left empty (MEDIUM as a review-level judgment): the learning SOURCE is entirely non-social (own outcomes, no other agent observed, no advice, no social feedback); only the RECIPIENT of the reward is social. The paradigm is included in this dataset under the same reasoning for Lockwood et al. (2016), Martins et al. (2022), Jansen et al. (2023) and Gueguen et al. (2025), so I have kept the flag empty for consistency. If the review later tightens 'social learning' to require a social information source, this row and its siblings should be reconsidered together, not individually.

---

Study ID `6079ff28549050bbc_s1` · [Open this study on the review website](../index.html#paper/cutler2021a)
