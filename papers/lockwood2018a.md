# Lockwood et al. (2018)

**Neural mechanisms for learning self and other ownership**

Lockwood, P. L., Wittmann, M. K., Apps, M. A. J., Klein-Flügge, M. C., Crockett, M. J., Humphreys, G. W., & Rushworth, M. F. S. (2018). Neural mechanisms for learning self and other ownership. *Nature Communications*, *9*, 4747. https://doi.org/10.1038/s41467-018-07231-9

2018 · peer-reviewed journal · [DOI: 10.1038/s41467-018-07231-9](https://doi.org/10.1038/s41467-018-07231-9)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People acquire self-related associations faster and more accurately than associations for a friend or a stranger, and ownership is learned through the same error-driven mechanism used for reward, with a general striatal error signal, self-related value in ventromedial prefrontal cortex, and a gyral cingulate signal specific to strangers. Shared learning machinery is combined with agent-specific valuation.

**Research question (LLM generated):** Whether learning which objects belong to whom is biased toward the self, and how the brain distinguishes ownership by oneself from ownership by others.

**Study focus (LLM generated):** Ownership learning -- how people acquire associative representations of object ownership for self, friends, and strangers, and the self-ownership bias in learning.

**Task description:** Participants viewed abstract fractal images and learned by trial and error whether each fractal belonged to themselves, a named best friend, or a named stranger, receiving correct/incorrect feedback after each ownership assignment.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; correct/incorrect feedback on ownership assignment. Source: world. |
| Target (learns about) | Ownership associations between agents (self, friend, stranger) and objects. Target: self / other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self, α_friend, α_stranger, β_self, β_friend, β_stranger |
| θ, social parameter | alpha_self |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (1 friend, 1 stranger)

**Agent constellation:** Individual (Friend and stranger are ownership categories learned about via trial-and-error feedback in a minimal-ownership paradigm; neither is a live interacting partner or present agent in the task.)

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Ownership; Self-other distinction

**Agent goal:**

- Prediction: Predicting, for each fractal, which agent owns it, and updating that prediction from correct/incorrect feedback via ownership prediction errors (OPE) and ownership associative strength (OAS).
- Inference: Attributing each fractal to one of three possible owners (self, friend, stranger) on the basis of accumulated feedback, i.e. inferring the agent-object ownership relation.

**Partner type:** human (Two real human referents named by the participant/experimenter: the participant's own best friend and an unfamiliar stranger. Neither was present and there was no interaction; they served as agent labels in the ownership associations.)

**Setting:** lab

**Stimuli:** Abstract fractal images, binary correct/incorrect feedback, agent labels (mine, friend's name, stranger's name)

### Main results and effect sizes

- Self-ownership bias in initial preferences: participants more likely to label pictures as "mine" with no prior information (F(2,76)=5.26, eta-squared=.12)
- Faster reaction times for correct self-responses vs. friend and stranger (F(2,76)=23.72, eta-squared=.38)
- Higher accuracy for self-ownership (F(2,76)=7.50, eta-squared=.17)
- Self-bias in learning (stay/switch): F(2,76)=8.51, eta-squared=.18
- Confirmation bias in learning: F(1,38)=89.06, eta-squared=.70
- Higher learning rate for self (M=.47) than stranger (M=.34) (F(2,76)=3.14, eta-squared=.08)
- vmPFC tracked OAS for self > stranger (SVC-FWE p<.05); vmPFC tracked OAS for all three agents (all ps<.008)
- Correlation between self learning rate and vmPFC self-OAS response: r(39)=.41
- Correlation between self learning rate and vmPFC self-OPE response: r(39)=.38
- Bilateral ventral striatum signaled OPEs for all agents (FWE whole-brain p<.001)
- ACCg specifically coded OPEs for strangers (FWE-SVC p<.02); ACCg tracked OAS for friend and stranger but not self

**Effect sizes:**

- Self-ownership initial bias: eta-squared=.12
- RT self-bias: eta-squared=.38
- Accuracy self-bias: eta-squared=.17
- Learning stay/switch self-bias: eta-squared=.18
- Confirmation bias: eta-squared=.70
- Learning rate agent effect: eta-squared=.08
- vmPFC self-OAS and self learning rate: r=.41
- vmPFC self-OPE and self learning rate: r=.38

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | self / other (friend) / other (stranger) [social] |
| Target content | state (ownership associations between agents and objects) [social] |

## Algorithmic level

**Winning model:** Associative learning model (Rescorla-Wagner; 3 learning rates: alpha_self, alpha_friend, alpha_stranger; 3 temperature parameters: beta_self, beta_friend, beta_stranger; 6 params total)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_self [S]: learning rate for self-ownership associations (M=.47, SD=.29)
- alpha_friend [S]: learning rate for friend-ownership associations (M=.37, SD=.30)
- alpha_stranger [S]: learning rate for stranger-ownership associations (M=.34, SD=.26)
- beta_self: inverse temperature for self choices (no significant agent differences, F(2,76)=.21, p>.80)
- beta_friend: inverse temperature for friend choices
- beta_stranger: inverse temperature for stranger choices  Starting values: set to each participant's average tendency to select self, friend, or stranger on the first trial (not a free parameter).

**Update rule (LLM generated):**

```text
OPE_chosenAgent(t) = Feedback(t) − OAS_chosenAgent(t) (Eq. 1); OAS_chosenAgent(t+1) = OAS_chosenAgent(t) + α × OPE_chosenAgent(t) (Eq. 2); choice probability via a standard softmax with temperature β (Eq. 3); nLL = −Σ_{t=1}^{N} log(p(chosenAgent_t)) (Eq. 4) (Methods, 'Computational modelling of behavioural data', p. 11)
```

**Social term (LLM generated):**

```text
No separate term: 'We fitted three separate learning rates for self, friend and stranger OAS updates' (Methods, p. 11), i.e. α in Eq. 2 is α_self, α_friend or α_stranger depending on the agent chosen
```

**Social parameter(s):** alpha_self, alpha_friend, alpha_stranger [S] -- separate learning rates for forming ownership associations with self, friend, and stranger agents. The self learning rate was significantly higher than the stranger learning rate (p=.017), reflecting a self-ownership bias in associative learning.

**Social parameter, fitted value:** alpha_self

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full model (3 LRs, 3 betas) | Rescorla-Wagner | 6 | AIC = 14333 |
| Deterministic model | Deterministic/logical | 1 | AIC = 15626 |
| Starting bias as free parameter | Rescorla-Wagner | 8 | AIC = 14600 |
| Counterfactual model | Rescorla-Wagner + counterfactual | 7 | AIC = 15218 |
| Beta only model (LR=1) | Rescorla-Wagner (fixed LR) | 1 | AIC = 14706 |
| One beta and one learning rate | Rescorla-Wagner | 2 | AIC = 14217 |

**Comparison metric:** AIC (Akaike Information Criterion), NLL (Negative Log Likelihood), likelihood ratio test vs. chance model

**Fitting method:** individual-level-fit (minimized negative log likelihood for each subject individually)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) -- OAS and OPE from the computational model used as parametric modulators in the GLM

**Analysis type:** both (whole-brain FWE-corrected and small-volume correction using anatomical mPFC mask)

**Contrasts:**

- Conjunction: OAS for all agents (self AND friend AND stranger) at time of picture -- mPFC (areas 8/9, dmPFC), TPJ
- Conjunction: OPE for all agents at time of outcome -- bilateral ventral striatum, area 8m, area 9 in dmPFC
- Self OAS > Stranger OAS -- vmPFC (area 14m extending into 11m)
- Stranger OAS > Self OAS -- ACCs (negative coding pattern for all agents, strongest for self)
- Stranger OPE > Self OPE -- ACCg (area 24), posterior cingulate, ventral mid-insula
- Stranger OPE (specific) -- ACCg
- OAS friend+stranger (not self) -- ACCg
- dorsal area 11m

**Key regions:** VS, striatum, vmPFC, mPFC, dmPFC, ACC, TPJ, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, dmPFC, ACC, PCC/precuneus, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left ventral striatum (OPE all agents) | -14 | 10 | -8 |
| Right ventral striatum (OPE all agents) | 16 | 6 | -12 |
| Superior frontal gyrus / area 8m (OPE all agents) | -18 | 30 | 56 |
| dmPFC area 9 (OPE all agents) | -6 | 66 | 16 |
| vmPFC area 14m/11m (self OAS > stranger OAS) | -6 | 28 | -14 |
| ACCs (stranger OAS > self OAS; negative coding) | -8 | 12 | 48 |
| ACCg area 24 (stranger OPE) | 10 | 38 | 6 |
| Dorsal area 11m (stranger OPE > self OPE) | 10 | 50 | -6 |
| Posterior cingulate (stranger OPE) | -10 | -26 | 32 |
| Ventral mid-insula BA13 (stranger OPE) | -36 | 8 | -12 |

## Study methodology, limitations and future directions

**Study design:** experiment (ownership agent (self / friend / stranger), within-subjects)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (19–34)

**Sample size:** N=39 (1 excluded from original 40 due to neurological abnormalities identified during scanning; 21 females, age 19-34 years, right-handed healthy adults)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Learning rates were higher for self than stranger (self-ownership bias); OAS/OPE neural tracking differed by agent, with the self learning rate correlating with vmPFC OAS/OPE responses.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge that the paradigm uses abstract fractals rather than real material objects
- suggest future studies should examine effects on memory and willingness to pay
- note that the task is deterministic rather than probabilistic
- acknowledge that the spatial gradient analysis for self-other processing in mPFC was not significant
- note that further studies should compare real ownership of take-home objects.

**Future directions (from the paper):**

- The superior frontal gyrus is not often found in studies of associative learning and it would be interesting for future studies to examine further the role of this area in forming ownership associations.
- Future studies could examine the effects of minimal ownership on other aspects of cognition and behavior, for example, by including a post-scanning memory task or asking participants whether they would give up money to view the different fractals.
- It would be interesting for future studies to compare the effects of learning about real material objects that participants would be able to take home after the study.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_comparison_metric: MEDIUM -- Authors used the 6-parameter model despite the 2-parameter model having slightly better AIC; justification is reasonable but worth noting
- coordinates_peak: MEDIUM -- Supplementary Table 2 coordinates could not be extracted from text conversion; all coordinates reported are from the main text only
- wc_guidelines rule 3 (simulate): HIGH confidence that No -- no simulation mentioned anywhere in text or supplement
- wc_guidelines rule 5 (parameter recovery): HIGH confidence that No
- wc_guidelines rule 6 (model recovery): HIGH confidence that No

---

Study ID `afce5b549fc322d8b_s1` · [Open this study on the review website](../index.html#paper/lockwood2018a)
