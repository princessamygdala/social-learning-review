# Connell et al. (2022)

**Modeling variation in empathic sensitivity using go/no-go social reinforcement learning**

O'Connell, K., Walsh, M., Padgett, B., Connell, S., & Marsh, A. A. (2022). Modeling variation in empathic sensitivity using go/no-go social reinforcement learning. *Affective Science*, *3*, 603–615. https://doi.org/10.1007/s42761-022-00119-4

2022 · peer-reviewed journal · [DOI: 10.1007/s42761-022-00119-4](https://doi.org/10.1007/s42761-022-00119-4) · [code/repository](https://github.com/mpc-ucl/emfit)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Fitting outcome sensitivity separately for outcomes affecting oneself and a stranger yields a parameter for how much another person's loss matters, and lower values accompanied more self-reported antisocial aggression while a standard trait empathy questionnaire showed no such relation. Modeling behavior in this way captures an aspect of empathic sensitivity that self-report scales do not.

**Research question (LLM generated):** Whether sensitivity to another person's gains and losses during reinforcement learning can be measured as an individual difference and whether it relates to antisocial traits.

**Study focus (LLM generated):** Empathic sensitivity / prosocial learning -- quantifying individual differences in sensitivity to others' rewards and punishments during reinforcement learning, and their association with antisociality.

**Task description:** Participants completed a go/no-go reinforcement learning task where they learned the correct action (button press or no press) for fractal images, with monetary outcomes (win/loss/no change) affecting themselves, a stranger study partner, or no one across counterbalanced blocks. The task fully crossed action requirement (go/no-go) with valence (win/avoid loss) across 720 trials (60 per trial type per condition).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own action outcomes (monetary feedback: win/loss/no change) |
| Target (learns about) | Other (stranger partner's monetary outcomes) [social condition]; self (own monetary outcomes) [self condition]; world [no-one condition] |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β_win, β_loss, α, x (choice noise), b (go bias), π_win, π_loss, q (initial go bias) |
| θ, social parameter | β_win [S] and β_loss [S] in the social condition |
| Y, fit to | Choice behavior (go/no-go responses) |

## Computational level

**Players:** Single agent (participant), single target (stranger confederate partner)

**Agent constellation:** Dyadic-interactive [medium confidence] (Solo go/no-go reinforcement learning task in which monetary outcomes are directed to self, a single stranger partner, or no one across blocks; the partner is a passive, non-acting recipient of outcomes rather than a live or observed interactive agent, so this is coded Individual despite the social framing (per spec guidance for socially-framed but non-interactive tasks).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning; Empathy and vicarious experience; Harm and harm avoidance

**Agent goal:**

- Evaluation: Valuing the monetary consequence itself according to who receives it: the reward and punishment sensitivity parameters (beta_win, beta_loss) scale the subjective size of a win or loss for the partner relative to the same win or loss for oneself, and the Pavlovian parameters (pi_win, pi_loss) weight the learned affective state of each cue.
- Action / policy: Learning the correct response (button press or withhold) for each of 12 fractal cues so as to win money or avoid losing money for whoever the current block designates.

**Partner type:** human (A trained female confederate introduced face-to-face as a real study partner, separately endowed with \$5 and described as taking away real money; six participants who voiced doubt about the reality of the partner payouts were retained with a coded variable.)

**Setting:** lab

**Stimuli:** Abstract fractal images, monetary feedback (green up-arrow for win, red down-arrow for loss, yellow bar for no change)

**Keywords:** Social learning, Empathy, Antisociality, Behavioral modeling, Reinforcement learning

### Main results and effect sizes

- Main Results:
- Action x valence interaction on accuracy (ηp2 = 0.35, 95% CI [.16, .50])
- Main effect of condition on accuracy (ηp2 = 0.18, 95% CI [.06, .29])
- Main effect of action on accuracy (ηp2 = 0.47, 95% CI [.27, .59])
- Main effect of valence on accuracy (ηp2 = 0.22, 95% CI [.06, .38])
- Overall accuracy above chance (d = 0.90, 95% CI [0.60, 1.20])
- Social β_loss negatively correlated with antisociality (STAB Social Aggression) (r = −.273)
- Social β_win trend-level negative correlation with antisociality (r = −.246)
- Regression: antisociality predicted social β_loss after controlling for demographics and self β_loss (β = −.22; model R2 = .41)
- Regression: antisociality did NOT significantly predict social β_win after controls (β = −.13; model R2 = .35)
- Post-task motivation to avoid partner loss positively correlated with social β_loss (r = .361)
- Trait anxiety positively correlated with self Pavlovian avoidance bias π_loss (r = .258)
- Antisociality positively correlated with social learning rate α (r = .285)
- No significant association between IRI trait empathy and social β or π parameters
- Self-reported motivation: main effect of condition (ηp2 = .44, 95% CI [.30, .54])
- Effort ratings: main effect of condition (ηp2 = .28, 95% CI [.14, .40])

**Effect sizes:**

- Main Results:
- Action x valence interaction on accuracy (ηp2 = 0.35, 95% CI [.16, .50])
- Main effect of condition on accuracy (ηp2 = 0.18, 95% CI [.06, .29])
- Main effect of action on accuracy (ηp2 = 0.47, 95% CI [.27, .59])
- Main effect of valence on accuracy (ηp2 = 0.22, 95% CI [.06, .38])
- Overall accuracy above chance (d = 0.90, 95% CI [0.60, 1.20])
- Social β_loss negatively correlated with antisociality (STAB Social Aggression) (r = −.273)
- Social β_win trend-level negative correlation with antisociality (r = −.246)
- Regression: antisociality predicted social β_loss after controlling for demographics and self β_loss (β = −.22; model R2 = .41)
- Regression: antisociality did NOT significantly predict social β_win after controls (β = −.13; model R2 = .35)
- Post-task motivation to avoid partner loss positively correlated with social β_loss (r = .361)
- Trait anxiety positively correlated with self Pavlovian avoidance bias π_loss (r = .258)
- Antisociality positively correlated with social learning rate α (r = .285)
- No significant association between IRI trait empathy and social β or π parameters
- Self-reported motivation: main effect of condition (ηp2 = .44, 95% CI [.30, .54])
- Effort ratings: main effect of condition (ηp2 = .28, 95% CI [.14, .40])

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own actions and resulting feedback) [non-social] |
| Source content | outcome (monetary win/loss/no-change feedback) [non-social] |
| Target type | other (stranger study partner) [social condition]; self [self condition]; world [no-one condition] [social] |
| Target content | outcome (monetary rewards and punishments for partner) [social condition]; (non-social): outcome [self/no-one conditions] [social] |

## Algorithmic level

**Winning model:** Adapted RW go/no-go: 2βαxb2πq (8 params: β_win, β_loss, α, x, b, π_win, π_loss, q)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- β_win: outcome sensitivity for wins (scales reward in PE). Separate for each condition. [S] in social condition.
- β_loss: outcome sensitivity for losses (scales punishment in PE). Separate for each condition. [S] in social condition.
- α: learning rate (single, constant across conditions). Median values ranged .046–.053 across conditions.
- x: irreducible choice noise parameter.
- b: constant go bias (added to go action weight).
- π_win: Pavlovian bias for wins (positive affective state biases approach). [S] in social condition.
- π_loss: Pavlovian bias for losses (negative affective state biases avoidance). [S] in social condition.
- q: initial go bias (initializes go action weight > 0).  Mean fitted values: Not reported as means; median α ranged from .046 to .053. Exact fitted means for other parameters not provided in main text or supplement (parameters shown only as transformed distributions in Supplementary Fig. 3). **Flagged**: exact mean fitted parameter values not reported.

**Update rule (LLM generated):**

```text
Q_{a, s} = Q_{a, s−1} + α((β_win ∗ r_actual) − Q_{a, s−1}) if s is a possible win, and Q_{a, s} = Q_{a, s−1} + α((β_loss ∗ r_actual) − Q_{a, s−1}) if s is a possible loss; V_t(s_t) = V_{t−1}(s_t) + α((β_win ∗ r_actual) − V_{t−1}(s_t)) (resp. β_loss); W_{a, s} = Q_{a, s} + b + π_win V_t(s_t) if a = go, else Q_{a, s} (resp. π_loss); Probability_{a|s} = [exp(W_{a, s}) / Σ exp(W'_{a, s})](1 − x) + x/2 (Supplemental Formulas, '2βαxb2πq (*winning model)', supplement p. 13; main text Eq. 1 and Table 2)
```

**Social term (LLM generated):**

```text
No separate social term: the same 2βαxb2πq model is fit with condition-specific parameters (self, social, no one) in a pooled fitting distribution, so in the social condition β_win and β_loss scale the outcome r_actual delivered to the partner ('β_win [S] and β_loss [S] in the social condition index sensitivity to the partner's rewards and punishments'; Methods 'Reinforcement Learning Models', p. 607–608)
```

**Social parameter(s):** β_win [S] and β_loss [S] in the social condition -- index sensitivity to the partner's rewards and punishments respectively. β_loss in the social condition was the key parameter negatively associated with antisociality.

**Social parameter, fitted value:** β_win [S] and β_loss [S] in the social condition

### Model comparison

- | Model | Family | n_params | Metric |
- |

**Comparison metric:** Integrated Bayesian Information Criterion (iBIC)

**Fitting method:** Group-level fit (hierarchical expectation-maximization using emfit toolbox; iterates between MAP inference with Laplacian approximation and updating group priors)

**Fitted data:** Choice behavior (go/no-go responses)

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

- N/A (behavioral study)

### Peak coordinates (MNI)

N/A -- no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (Go/no-go social RL: beneficiary (self/partner/no one) x action (go/no-go) x valence (win/loss), fully within-subject)

**Field of study:** Neuroscience

**Method:** Behavioral

**Population:** healthy adults (18–49)

**Sample size:** N = 61 (40 female, 21 male; age M = 23.0, SD = 6.9, range 18-49); recruited from community sample in Washington, DC metro area. 71 enrolled; 10 excluded (2 incomplete, 5 same-action >90%, 3 non-responsive). 6 additional subjects expressed doubt about social condition but were retained.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (sample size was predetermined based on power calculation, but no mention of preregistration)

**Role of modeling:** mediator / correlate (Social-condition beta sensitivity to the partner's loss was negatively correlated with trait antisociality (social aggression), even controlling for self-condition sensitivity.)

**Code / repository:** [https://github.com/mpc-ucl/emfit](https://github.com/mpc-ucl/emfit)

**Limitations (from the paper):**

- Task complexity may have hindered learning performance, as evidenced by small learning rates
- model fits are relative and a superior unspecified model may exist that better accounts for differences between self and social learning
- use of self-report questionnaires that assessed trait but not state empathy
- participant sample overrepresented females
- effect sizes were small suggesting replication in larger and more diverse samples is important
- ecological validity limited as results may not apply to more complex or interactive social situations
- the model does not fully capture subjects' extremely poor performance on no-go to win trial type.

**Future directions (from the paper):**

- Further mapping the role of Pavlovian biases in social behavior will be important
- perhaps designs that induce stress or use non-monetary outcomes such as electric shock will provide more insight on individual differences.
- Fully understanding empathic affect and its behavioral consequences will require implementing diverse modeling techniques (e.g., drift diffusion, hyperbolic discounting) across various social paradigms and across species.
- It will also be important to test alternate hypotheses, such as that our parameters actually measure a different aspect of social sensitivity than our empathy-centered interpretation.
- Future work could better understand the role of task complexity by fitting models that adjust for working memory load or that parameterize the rate of forgetting to account for memory decaying over time between trials.
- An additional limitation was our use of self-report questionnaires that assessed trait but not state empathy
- future paradigms could probe state changes in empathy throughout a social learning task.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence for mean fitted values -- only median α reported (.046-.053); other parameter means not reported, only distributions shown in supplementary figure
- social_param mapping to empathy: LOW confidence -- β parameters were NOT associated with IRI empathy scores despite predictions; interpretation as "empathic sensitivity" is theoretical

## Task figure

![Task figure](../task_figures/a99e972647ad3bec8.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a99e972647ad3bec8_s1` · [Open this study on the review website](../index.html#paper/oconnell2022a)
