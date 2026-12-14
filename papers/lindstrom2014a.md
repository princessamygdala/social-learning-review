# Lindstrom et al. (2014)

**Racial bias shapes social reinforcement learning**

Lindstrom, B., Selbing, I., Molapour, T., & Olsson, A. (2014). Racial bias shapes social reinforcement learning. Psychological Science, 25(3), 711-719. https://doi.org/10.1177/0956797613514093

2014 · peer-reviewed journal · [DOI: 10.1177/0956797613514093](https://doi.org/10.1177/0956797613514093)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do threatening and friendly facial expressions of racial in-group and out-group individuals reinforce avoidance behavior in a reinforcement-learning task, and whether this social reinforcement learning (and its computational subprocesses, outcome evaluation vs outcome learning) is modulated by individual differences in racial bias.

**Study focus (LLM generated):** How markers of racial-group belonging (in-group vs out-group faces) interact with emotional facial expressions (threatening vs friendly) when those faces act as reinforcers in an instrumental learning task, and how individual differences in explicit (Modern Racism Scale) and implicit (race IAT) racial bias modulate that learning. The computational aim is to adjudicate between two hypotheses about which subprocess social reinforcement acts on: outcome evaluation (OE; the value assigned to the social outcome) versus outcome learning (OL; the rate at which an unexpected social outcome is converted into future behavior).

**Task description:** Participants of European descent performed a probabilistic two-choice instrumental task in which they repeatedly chose between two abstract fractals and learned by trial and error which choice led to the least exposure to an emotional face (angry or happy, depending on block); the optimal fractal was followed by the emotional face on 30% of trials and the suboptimal fractal on 70%, with a neutral face otherwise, and this face presentation was the only feedback. The design crossed racial group of the face (White in-group vs Black out-group) with emotion (threatening vs friendly) across 16 blocks of 30 trials each, and after the task participants completed a Swedish Modern Racism Scale and a race IAT.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; emotional facial expressions (angry or happy) of racial in-group and out-group individuals, received as the outcome of one's own choice |
| Target (learns about) | world; the action values of two abstract fractals, i.e. which choice minimizes exposure to the emotional face |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_friendly_ingroup, alpha_friendly_outgroup, alpha_threatening_ingroup, alpha_threatening_outgroup (learning rates after the emotional outcome), alpha_neutral_ingroup, alpha_neutral_outgroup (learning rates after the neutral outcome), β (softmax inverse temperature) |
| Y, fit to | choice behavior (trial-by-trial binary choice between the two fractal options) |

## Computational level

**Players:** Single agent (participant); no interactive partner. Social reinforcement is delivered by static photographs of unfamiliar racial in-group (White) and out-group (Black) individuals (84 face stimuli), who never act contingently on the participant.

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Groups, identity and social structure; Social stimuli as reinforcers; Prejudice and intergroup bias

**Agent goal:**

- Prediction: Predicting, per fractal, the likelihood of exposure to the emotional (angry or happy) face, via Q-values updated by prediction errors with condition-specific learning rates (four for emotional in-/out-group outcomes, two for neutral in-/out-group outcomes).
- Evaluation: Evaluating the outcome value of the social reinforcer (threatening vs friendly, in-group vs out-group face); the outcome-evaluation (OE) hypothesis fitted separate outcome-value parameters per condition and was tested against the outcome-learning (OL) hypothesis.
- Action / policy: Selecting which of two abstract fractals to choose so as to minimize exposure to the emotional face (optimal fractal followed by the emotional face on 30% of trials vs 70% for the suboptimal one), via a softmax over Q-values.

**Partner type:** none (No social counterpart: reinforcers were static grayscale photographs of 84 unfamiliar faces (NimStim and CVL databases) that never acted contingently on the participant; no partner, real or fictional, was described to participants.)

**Setting:** lab

**Stimuli:** 50 abstract fractal images as choice stimuli; 84 grayscale, size-cropped face photographs from the NimStim Set of Facial Expressions and the Center for Vital Longevity Face Database, balanced for race (42 Black, 42 White), emotional expression (48 neutral, 20 happy, 20 angry) and gender (42 male, 42 female); face gender randomized per block.

### Main results and effect sizes

- Three-way Emotion x Racial Group x MRS interaction on the probability of choosing the instrumentally optimal action (Wald chi-square(1) = 19.88): participants with higher explicit racial bias performed best when reinforced by threatening out-group faces, whereas participants with lower explicit racial bias performed best when reinforced by friendly out-group faces; simple effects showed explicit bias modulated behavior only when the reinforcing faces were out-group.
- Racial Group x IAT interaction (Wald chi-square(1) = 6.82): implicit racial bias was negatively related to the probability of avoiding in-group faces (beta = -1.02, SE = 0.08), an effect attenuated for out-group faces (simple interaction beta = 0.86, SE = 0.27); i.e. higher implicit bias was associated with better avoidance of both threatening and friendly out-group faces relative to in-group faces.
- MRS and IAT scores were not significantly correlated across participants (r(28) = .30), indicating separable but partially overlapping modulators.
- Model comparison across 11 candidate models favored the outcome-learning model OL2 (6 condition-specific learning rates plus a softmax beta), which had a higher delta-AIC and fewer free parameters than every competing model; the mean delta-AIC advantage of OL2 over the three outcome-evaluation models was 8.3, and the more complex alternatives (OL3, H4, H5; 2 to 10 additional parameters) did not fit significantly better.
- The superior fit of a pure learning-rate model over both outcome-value models and hybrid models supports the outcome-learning hypothesis over the outcome-evaluation hypothesis: the different social reinforcers were valued similarly but differed in the rate at which they were converted into future avoidance.
- Of the six fitted learning rates, only the learning rate for threatening racial-out-group faces correlated with racial bias, and it did so for both measures (MRS r(28) = .44; IAT r(28) = .45).

**Effect sizes:**

- r(28) = .44 (MRS score with the threatening out-group learning rate); r(28) = .45 (IAT score with the threatening out-group learning rate); r(28) = .30 (MRS with IAT, nonsignificant); unstandardized logistic mixed-model coefficients beta = -1.02 (SE = 0.08) for IAT on avoidance of in-group faces and beta = 0.86 (SE = 0.27) for the out-group simple interaction; mean delta-AIC = 8.3 for OL2 over the OE models. NOTE: the omnibus behavioral interactions are reported only as Wald chi-square test statistics with degrees of freedom equal to the parameter difference between compared models; no standardized effect sizes (d, eta-squared, R-squared, standardized beta) are reported anywhere in the main text.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (unfamiliar individuals depicted by photographed faces, categorized by racial group: White in-group vs Black out-group relative to the White European-descent participants). Note: the faces are static, pre-recorded photographs, not agents responding contingently to the participant, so 'other' here is a depicted rather than an interacting other. [social] |
| Source content | outcome - exposure (or non-exposure) to an emotional facial expression, angry (threatening) or happy (friendly) depending on block, with a neutral face as the alternative outcome. The emotional expression is the reinforcer; its social value is not instructed and must be estimated from behavior. [social] |
| Target type | world - the arbitrary stimulus-outcome contingencies of the two abstract fractal choice options (optimal option followed by the emotional face on 30% of trials, suboptimal on 70%). [non-social] |
| Target content | action/policy - the value of each of the two available choices, i.e. which action minimizes exposure to the emotional face. [non-social] |

## Algorithmic level

**Winning model:** OL2: Q-learning (delta rule) with six condition-specific learning rates and one softmax inverse temperature (7 free parameters). Update: Q_i(t+1) = Q_i(t) + alpha * delta(t), with delta(t) = R(t) - Q_i(t). Four alphas govern updating after the emotional ('incorrect') outcome in each cell of the design (friendly in-group, friendly out-group, threatening in-group, threatening out-group) and two govern updating after the neutral ('correct') outcome for out-group and in-group faces respectively; a single beta governs how deterministically Q-value differences translate into choices.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner-form delta-rule value update) with a softmax choice rule

**Class:** prediction error learning (instrumental action-value learning for avoidance)

**MB / MF / Bayesian:** MF (model-free; Q-learning with a delta-rule update and softmax action selection)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- 7 free parameters in the winning model OL2: six learning rates plus one softmax inverse temperature. alpha_friendly_ingroup [S], alpha_friendly_outgroup [S], alpha_threatening_ingroup [S], alpha_threatening_outgroup [S] (each governing value updating after the emotional, i.e. 'incorrect', outcome in that condition); alpha_neutral_ingroup [S] and alpha_neutral_outgroup [S] (governing value updating after the neutral, i.e. 'correct', outcome); beta (softmax inverse temperature, regulating how deterministically Q-value differences are translated into choices). All six alphas are social in that each is indexed to the racial group and/or emotional expression of the reinforcing face. MEAN FITTED VALUES ARE NOT REPORTED anywhere in the main text; they would be in Table S1/S2 of the Supplemental Material, which is not present in the local corpus.

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha  \times  \delta (t); \delta (t) = R(t) - Q_i(t)
$$

**Social term (LLM generated):**

```text
No separate social term: in the winning model OL2 the learning rate α in Q_i(t+1) = Q_i(t) + α × δ(t) takes one of six values depending on the condition of the reinforcing face (friendly in-group, friendly out-group, threatening in-group, threatening out-group for the emotional outcome; in-group, out-group for the neutral outcome), and R(t) is the outcome value of the social reinforcer (Results p. 715; Model Specification in the Supplemental Material, not in the local corpus)
```

**Social parameter(s):** alpha_threatening_outgroup [S]: the learning rate governing how strongly exposure to a threatening (angry) racial-out-group face updates the value of the action that produced it. This was the only one of the six learning rates that correlated with racial bias, and it did so for both bias measures (MRS r(28) = .44; IAT r(28) = .45), which the authors interpret as the computational locus of the racial-bias effect. The remaining five learning rates (friendly in-group, friendly out-group, threatening in-group, neutral in-group, neutral out-group) are also social parameters in the sense that each is defined by the race and/or emotion of the reinforcing face.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| baseline | Q-learning | not reported (described only as having the same fixed parameters across conditions, i.e. not taking the experimental design into account); used as the delta-AIC reference | AIC (reference point) |
| OL1 (outcome learning 1) | Q-learning, condition-specific learning rates | 5 | AIC; significantly worse than OL2 (p < .001) |
| OL2 (outcome learning 2) - WINNER | Q-learning, 6 condition-specific learning rates + softmax beta | 7 | AIC; highest delta-AIC with fewest parameters |
| OL3 (outcome learning 3) | Q-learning, condition-specific learning rates | 9 | AIC; not significantly better than OL2 despite 2 extra parameters |
| OE1 (outcome evaluation 1) | Q-learning, condition-specific outcome-value parameters, fixed learning rate | 6 | AIC; significantly worse than OL2 (p < .01) |
| OE2 (outcome evaluation 2) | Q-learning, condition-specific outcome-value parameters, fixed learning rate | 8 | AIC; significantly worse than OL2 (p < .01) |
| OE3 (outcome evaluation 3) | Q-learning, condition-specific outcome-value parameters, fixed learning rate | 10 | AIC; significantly worse than OL2 (p < .01) |
| H1 (hybrid 1) | Q-learning, both outcome-value and learning-rate parameters | 5 | AIC; significantly worse than OL2 (p < .001) |
| H2 (hybrid 2) | Q-learning, both outcome-value and learning-rate parameters | 5 | AIC; significantly worse than OL2 (p < .001) |
| H3 (hybrid 3) | Q-learning, both outcome-value and learning-rate parameters | 9 | AIC; significantly worse than OL2 (p < .05) |
| H4 (hybrid 4) | Q-learning, both outcome-value and learning-rate parameters | 13 | AIC; not significantly better than OL2 despite 6 extra parameters |
| H5 (hybrid 5) | Q-learning, both outcome-value and learning-rate parameters | 17 | AIC; not significantly better than OL2 despite 10 extra parameters |

**Comparison metric:** AIC. Models were compared as delta-AIC relative to a fixed-parameter baseline model that did not take the experimental design into account (delta = AIC_baseline - AIC_candidate; Fig. 3, error bars +1 SD), with pairwise AIC differences relative to OL2 tested for significance. The mean delta-AIC between OL2 and the three OE models was 8.3, which the authors describe as strong support for the OL over the OE hypothesis following Burnham and Anderson (2002).

**Fitting method:** individual-level-fit

**Fitted data:** choice behavior (trial-by-trial binary choice between the two fractal options)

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

- N/A (no neuroimaging in this study)

**Key regions:** N/A (no neuroimaging in this study). The Discussion speculates about a possible striatal / medial-prefrontal correlate of learning-rate differences, but only by citing van den Bos et al. (2012); no neural data of the authors' own are reported.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (laboratory), with two individual-difference measures (Modern Racism Scale, race Implicit Association Test) and computational reinforcement-learning modeling. No neuroimaging.

**Population:** Healthy adult volunteers (nonclinical community/university sample), all of European descent (White), recruited in Sweden; compensated with two movie vouchers (Not reported in the main text (only sex breakdown, 20 female and 10 male, and 'European decent' are given); no supplement available to check)

**Sample size:** N = 30 (20 female, 10 male), all volunteers of European descent; correlations are reported with 28 degrees of freedom, consistent with N = 30. Age range and mean age are NOT reported in the main text, and no supplement is available.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our data do not allow us to differentiate between these and other possible explanations (regarding whether the low-bias advantage for friendly out-group faces reflects effortful downregulation of automatic negative attitudes or a confirmation-bias-induced salience effect)
- Our results do not allow us to conclusively determine whether the observed learning bias generalizes to all types of out-groups or whether it is specific to Black faces shown to White participants
- Race is a salient, but nonexclusive, marker of group membership

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- how_model_fit (MEDIUM): 'individual-level-fit' is inferred, not stated in the main text. The inference is that parameter estimates were correlated with MRS and IAT scores across participants with df = 28, which requires one estimate per participant; the actual fitting procedure is described only in the Parameter Fitting section of the unavailable Supplemental Material. | model_params, mean fitted values (LOW / absent): no numerical parameter estimates appear in the main text; they are referred to Table S1/S2 of the unavailable supplement. | all_models_tested formulas (LOW): model names, parameter counts and pairwise significance are HIGH-confidence (read directly off Fig. 3 and its caption), but the algebraic specification of each candidate model is MEDIUM-to-LOW because it exists only in the unavailable supplement; the descriptions given here are paraphrases of the OE/OL/hybrid logic stated in the main text. | winning_model parameter count (HIGH, but note a within-paper discrepancy): the Results text says OL2 'included six learning-rate parameters' while Fig. 3 lists OL2 as having 7 free parameters; the Fig. 3 caption resolves this by stating that all models included a free softmax beta, so 6 alphas + 1 beta = 7. | wc_rule4 (MEDIUM): parameter fitting is clearly performed and a Parameter Fitting section is cited, but the main text never names the estimation method (MLE vs Bayesian), so 'Yes' rests on the fact of fitting rather than on a stated method. | wc_rule10 (HIGH for 'No'): no data-availability or code-availability statement appears in the article. | population_age_range (absent): not reported. | model_comparison_metric, the +1 SD error bars and pairwise p values on AIC differences (MEDIUM): read directly from the Fig. 3 caption, but the underlying procedure is not described. | effect_size (HIGH): all values listed are quoted directly; the absence of standardized effect sizes for the omnibus interactions is a property of the paper, not of the extraction.

---

Study ID `574cfd70fadcf0cbc_s1` · [Open this study on the review website](../index.html#paper/lindstrom2014a)
