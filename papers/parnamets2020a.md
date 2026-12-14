# Pärnamets & Olsson (2020)

**Integration of social cues and individual experiences during instrumental avoidance learning**

Pärnamets, P., & Olsson, A. (2020). Integration of social cues and individual experiences during instrumental avoidance learning. *PLoS Computational Biology*, 16(9), e1008163. https://doi.org/10.1371/journal.pcbi.1008163

2020 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1008163](https://doi.org/10.1371/journal.pcbi.1008163) · [code/repository](https://osf.io/8vwjy/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants learned about the reliability of individual partners in parallel with the safety of the options themselves and carried partner reliability into entirely new choice contexts, but the two streams stayed separate: a partner known to be reliable did not shift initial expectations about the new options. Social information is retained as knowledge about the person rather than being absorbed into beliefs about the world.

**Research question (LLM generated):** How people combine another person's gaze cues with their own experience of outcomes when learning to avoid aversive events.

**Study focus (LLM generated):** Social cue integration during instrumental avoidance learning; learning from gaze cues and emotional expressions of social partners to avoid aversive outcomes

**Task description:** Participants made repeated forced choices between two fractal images differing in shock probability (P=.8 vs P=.2), while observing gaze cues from one of four social partners (2 predictive, 2 random; each with fearful or neutral expressions) presented across 12 blocks of 12 trials, with partners re-encountered across novel choice contexts.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (social partner gaze cues + emotional expressions) and self (shock outcomes). Source: other + self. |
| Target (learns about) | World (option safety probabilities) and other (partner reliability/trustworthiness). Target: world + other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β, α+_opt, α−_opt, α+_partner, α−_partner, ω, θ |
| θ, social parameter | α+, partner |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 social partners: 2 predictive, 2 random; each encountered 3 times across novel option contexts)

**Agent constellation:** Dyadic-observation (Participant passively observes gaze/facial cues from one social partner at a time (no live exchange, partner never responds to participant); four different partners are each encountered across separate blocks in sequence, not simultaneously, so this remains a series of one-on-one observational encounters rather than Group exposure.)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Social cue integration; Source credibility and expertise; Social threat and fear

**Agent goal:**

- Prediction: Predicting which of the two fractal options is the safe one (shock probability .2 versus .8) on the current trial.
- Inference: Inferring which of the four partners reliably gaze-cues the dangerous option and which cue at random, and carrying that reliability estimate forward when the same partner reappears with entirely new choice options.
- Evaluation: Combining the learned option safety value with the learned partner reliability value (plus a fixed bonus for fearful expressions) into a single decision value per option.
- Action / policy: Making the forced choice between the two fractal images on each trial to avoid shock.

**Partner type:** undisclosed (Four faces from the KDEF set served as social partners; participants were never told whether the partners were human or computer controlled (the instructed condition was told only that some partners had information about which options were dangerous).)

**Setting:** lab

**Stimuli:** Grayscale fractal images (choice options), KDEF face images (4 female faces with neutral/fearful expressions and gaze cues), mild electric shocks

### Main results and effect sizes

- Participants made more safe choices with predictive vs random partners (b = 0.67, SE = 0.10, 95% CrI = [0.48, 0.85])
- Interaction between partner reliability and emotional expression on safe choices (b = 0.51, SE = 0.14, 95% CrI = [0.23, 0.78])
- Participants transferred cached partner reliability to novel choice contexts (above-chance first-trial performance in blocks 2 and 3 with predictive partners)
- Weak transfer model (Model 9) outperformed strong transfer model, suggesting participants cache partner reliability but do not let it influence initial option estimates
- Response times faster for predictive partners (b_μ = -0.26, SE = 0.029, 95% CrI = [-0.32, -0.21])
- Small positive correlation between AQ scores and option-partner learning rate difference (r = 0.19, SE = 0.11, 95% CrI = [-0.04, 0.39])
- Partner reliability (b = 0.68, SE = 0.27, 95% CrI = [0.15, 1.21]) and number of shocks (b = -0.18, SE = 0.065, 95% CrI = [-0.31, -0.051]) predicted partner helpfulness rankings

**Effect sizes:**

- b = 0.67 (reliability effect on safe choices); b = 0.51 (reliability × emotion interaction); r = 0.19 (AQ × learning rate difference); b = 0.68 (partner reliability on rankings)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (social partner) [social] |
| Source content | action/policy (gaze cue direction + emotional expression) [social] |
| Target type | world (choice option safety probabilities) [non-social] |
| Target content | state (probability of shock for each option) [non-social] |

## Algorithmic level

**Winning model:** RW with weak transfer, emotion bonus (Model 9): 4 LRs (α+, opt, α−, opt, α+, partner, α−, partner), ω (option-partner weighting), θ (fearful expression bonus), β (inverse temperature). 7 free parameters.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-source: option PE + social partner PE)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- β (inverse temperature/gain): Mean = 0.25, 95% CrI = [0.23, 0.28]
- ω (option-partner weighting): Mean = 0.68, 95% CrI = [0.62, 0.73]
- α+, opt (positive option learning rate): Mean = 0.53, 95% CrI = [0.43, 0.63]
- α−, opt (negative option learning rate): Mean = 0.19, 95% CrI = [0.13, 0.27]
- α+, partner [S] (positive partner learning rate): Mean = 0.45, 95% CrI = [0.35, 0.56]
- α−, partner [S] (negative partner learning rate): Mean = 0.33, 95% CrI = [0.26, 0.41]
- θ [S] (emotion bonus for fearful expression): Mean = 0.069, 95% CrI = [0.039, 0.11]

**Update rule (LLM generated):**

$$
\delta  = r_t - p_{x,t}
$$

**Social term (LLM generated):**

```text
Q_x = ω EV_x + (1 − ω) EV_partner + θ if x advised, ω EV_x otherwise (Eq. 7, Model 9 'Emotion bonus'; θ takes a value for fearful partners and 0 for neutral partners) [Methods, p. 20]; partner reliability p̂_partner updated by Eq. 5-6 with α_{+, partner}, α_{−, partner}
```

**Social parameter(s):** - α+, partner / α−, partner: Learning rates for updating partner reliability estimates (positive and negative PE respectively) - θ: Fixed bonus to advised option value when partner displays fearful expression - ω: Weighting between option-derived and partner-derived information (higher = more weight on own experience)

**Social parameter, fitted value:** α+, partner = 0.45 (range 0.35–0.56)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Option only | RW | 3 | LOO-CV ELPD = -4634 |
| Model 2: Gaze only | RW | 3 | LOO-CV ELPD = -6219 |
| Model 3: Equal weighting, weak transfer | RW | 5 | LOO-CV ELPD = -4239 |
| Model 4: Equal weighting, strong transfer | RW | 5 | LOO-CV ELPD = -4340 |
| Model 5: Variable weighting, weak transfer | RW | 6 | LOO-CV ELPD = -4172 |
| Model 6: Variable weighting, strong transfer | RW | 6 | LOO-CV ELPD = -4318 |
| Model 7: Emotion weighting, weak transfer | RW | 7 | LOO-CV ELPD = -4164 |
| Model 8: Emotion weighting, strong transfer | RW | 7 | LOO-CV ELPD = -4329 |
| Model 9: Emotion bonus, weak transfer (WINNING) | RW | 7 | LOO-CV ELPD = -4145 |
| Model 10: Emotion bonus, strong transfer | RW | 7 | LOO-CV ELPD = -4277 |
| Model 11: Arbitration, weak transfer | RW + arbitration | 6 | LOO-CV ELPD = -4188 |
| Model 12: Arbitration, strong transfer | RW + arbitration | 6 | LOO-CV ELPD = -4306 |
| Model 13: Arbitration + emotion bonus, weak transfer | RW + arbitration | 7 | LOO-CV ELPD = -4155 |
| Model 14: Arbitration + emotion bonus, strong transfer | RW + arbitration | 7 | LOO-CV ELPD = -4266 |
| HGF (Hierarchical Gaussian Filter) | HGF | not specified | AIC weights: Model 9 preferred for 80/81 participants, median AICw = 1.0 |

**Comparison metric:** LOO-CV (leave-one-out cross-validation) to estimate expected log predictive density (ELPD). Also AIC weights for HGF comparison.

**Fitting method:** individual-level-fit (hierarchical Bayesian; parameters fit hierarchically to each participant as deviations from population average using MCMC/NUTS in Stan)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (partner reliability (predictive vs random) x facial emotion (fearful vs neutral) within-subject, plus instruction (naive vs instructed) between-subject)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 81 (40 naïve condition, 41 instructed condition); student population and local community at Karolinska Institutet

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The winning RL model encoded the emotion manipulation via an emotion-bonus parameter θ and ω captured relative weighting of own experience vs partner advice; modeling primarily described the integration mechanism rather than being an intervention target.)

**Code / repository:** [https://osf.io/8vwjy/](https://osf.io/8vwjy/)

**Limitations (from the paper):**

- Relative anonymity of partners limits ecological validity
- could be improved by giving participants more information about partners (group belonging, status, trustworthiness)
- task could be ported to virtual reality for increased realism
- social partners were either fully predictive or fully random — future work should explore varying levels of partner reliability
- close comparison between Models 9 and 13 not fully settled
- further experimentation needed targeting neural correlates
- AQ findings exploratory and should be replicated
- important to compare reward and punishment feedback within-subjects

**Future directions (from the paper):**

- Further experimentation, potentially targeting the neural correlates identified in [18] will be necessary to fully settle how participants weigh information in tasks like ours.
- It will be important to compare reward and punishment feedback conditions within-subjects to determine the role, if any, played by the type of feedback for social cue integration.
- Ecological validity could be improved by giving participants more information about the partners, such as group belonging, status or trustworthiness, information that is typically available during real life interactions.
- Another interesting extension of the current research is to increase realism by porting the task to a virtual reality setting where participants interact with multiple social partners.
- While this design allowed us to clearly contrast the two and consider how learned information about social partner transferred between contexts, future work should explore how varying levels of partner reliability are learned and integrated.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_5 (parameter recovery): MEDIUM confidence — model recovery was done but parameter recovery specifically not reported
- concerns about model identifiability between Models 9 and 13: HIGH confidence (directly stated by authors)
- AQ findings: authors themselves note these are exploratory

## Task figure

![Task figure](../task_figures/a0ce362f529aa5f00.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0ce362f529aa5f00_s1` · [Open this study on the review website](../index.html#paper/parnamets2020a)
