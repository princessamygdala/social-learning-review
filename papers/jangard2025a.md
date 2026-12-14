# Jangard et al. (2025)

**Dissociating social reward learning and behavior in alcohol use disorder**

Jangard, S., Lindström, B., Khemiri, L., Jayaram-Lindström, N., & Olsson, A. (2025). Dissociating social reward learning and behavior in alcohol use disorder. *Translational Psychiatry*, *15*, 30. https://doi.org/10.1038/s41398-025-03236-3

2025 · peer-reviewed journal (confidence: high) · [DOI: 10.1038/s41398-025-03236-3](https://doi.org/10.1038/s41398-025-03236-3) · [code/repository](https://osf.io/25d8c/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preregistered, code available, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning on behalf of another person was intact in alcohol use disorder, with no group difference in either behavior or fitted learning parameters, so the social difficulties associated with the disorder do not appear to originate in reward learning for others. Prosocial learning was also unrelated to prosocial giving, which indicates that learning what benefits someone else and choosing to benefit them are separate capacities.

**Research question (LLM generated):** Whether people with alcohol use disorder are impaired at learning to gain rewards for another person, and whether such learning relates to how prosocially they act.

**Study focus (LLM generated):** Prosocial learning -- whether individuals with alcohol use disorder (AUD) show deficits in learning to maximize rewards for another person compared to self, and whether prosocial learning relates to prosocial behavior. (

**Task description:** Participants chose between two abstract symbols over 48 trials per condition (prosocial, self, no one; 144 total), where one symbol was rewarded 75% of the time and the other 25%, to maximize points for another participant, themselves, or no one. Prosocial behavior was additionally measured via a dictator game and self-report altruism scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own reward outcome on chosen symbol. |
| Target (learns about) | Stimulus-reward contingencies; reward maximization for other (prosocial), self, or no one. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β |
| Y, fit to | Choice behavior. (Confidence: HIGH) |

## Computational level

**Players:** Single agent (participant), single-target (anonymous interaction partner, deceptive cover story).

**Agent constellation:** Dyadic-interactive [medium confidence] (Closest available category, but is actually unilateral outcome-provision rather than observation: participant's choices determine reward outcomes for a single ostensibly real (deceptive cover story) online interaction partner who never acts and never responds to the participant.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Prosocial and altruistic learning

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is the 75%-rewarded one in the current condition, generating the prediction errors that drive learning.
- Evaluation: Assigning value to a symbol as a function of who receives the points (another person, oneself, or no one), tested via condition-specific learning rates and inverse temperatures.
- Action / policy: Choosing one of the two symbols on each trial, and deciding how many points to transfer in the dictator game.

**Partner type:** artificial (A fictitious partner: participants were told via a cover story that they were connected over the internet to another real, randomly assigned study participant who would receive the points they won. The supplement confirms this was deception with a funnel debriefing; no partner existed. Belief in the cover story did not affect the results.)

**Setting:** lab

**Stimuli:** Abstract symbols (Agathodaimon font letters), binary feedback (100 points or 0 points).

### Main results and effect sizes

- No effect of AUD on prosocial learning (Lab: chi-squared = 0.82, p = .665; Online: chi-squared = 3.03, p = .220)
- No Group x Condition interaction on choice (Lab: chi-squared = 0.82, p = .665; Online: chi-squared = 3.03, p = .220)
- No effect of AUD on main effect of choice (Lab: chi-squared = 0.08, p = .781; Online: chi-squared = 2.49, p = .114)
- No Group x Trial x Condition interaction on learning speed (Lab: chi-squared = 4.20, p = .122; Online: chi-squared = 4.43, p = .109)
- No association between prosocial learning and prosocial behavior (dictator game: Lab chi-squared = 0.07, p = .963; Online chi-squared = 0.16, p = .924)
- No group difference in learning rate alpha (Lab: W = 7353, p = .325; Online: W = 7173, p = .060)
- No group difference in temperature beta (Lab: W = 6726, p = .823; Online: W = 7806, p = .407)
- Two-parameter model best fit (Lab: delta-BIC > 22.60; Online: delta-BIC > 22.08; BIC weight Model 1: Lab = .956, Online = .953)

**Effect sizes:**

- LOW confidence -- no standardized effect sizes (Cohen's d, r, eta-squared) reported anywhere; only chi-squared and W statistics

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward feedback -- 100 points or 0) [non-social] |
| Target type | other (anonymous interaction partner) [prosocial condition] [social] |
| Target content | stimulus (stimulus-reward contingencies / which symbol is more rewarding) [non-social] |

## Algorithmic level

**Winning model:** RW (1 alpha, 1 beta -- same across prosocial, self, and no one conditions). Q(t+1)(a) = Q(t)(a) + alpha * [r(t) - Q(t)(a)]; softmax action selection with temperature beta. (Confidence: HIGH)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (Confidence: HIGH)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): mean = 0.30 (lab), 0.18 (online) -- shared across conditions
- beta (inverse temperature / softmax temperature): mean = 0.69 (lab), 0.77 (online) -- shared across conditions
- No parameter is specifically social [S] in the winning model, since the winning model uses the same parameters across all conditions.  (Confidence: HIGH)

**Update rule (LLM generated):**

```text
Supplementary Methods 'Reinforcement Learning Modeling': Q_{t+1}(a) = Q_t(a) + α * [r_t – Q_t(a)]; softmax choice with temperature β (softmax formula itself not rendered in the .txt)
```

**Social parameter(s):** None in winning model -- the winning model has identical parameters for prosocial and self conditions, meaning no parameter differentiates social from non-social learning. The losing Model 2 (3 alpha, 1 beta) would have had separate alpha_prosocial [S], alpha_self, alpha_noone. (Confidence: HIGH)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (1 alpha, 1 beta) | Rescorla-Wagner | 2 | BIC |
| Model 2 (3 alpha, 1 beta) | Rescorla-Wagner | 4 | BIC |
| Model 3 (3 alpha, 3 beta) | Rescorla-Wagner | 6 | BIC |

**Comparison metric:** BIC (also reported AIC, LL); BIC weights (conditional probability). (Confidence: HIGH)

**Fitting method:** Individual-level fit (parameters estimated per participant). (Confidence: HIGH)

**Fitted data:** Choice behavior. (Confidence: HIGH)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (Confidence: HIGH)

**Analysis type:** N/A (no neuroimaging) (Confidence: HIGH)

**Contrasts:**

- N/A (Confidence: HIGH)

**Key regions:** N/A (Confidence: HIGH)

### Peak coordinates (MNI)

N/A -- no neuroimaging. (Confidence: HIGH)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral (laboratory + online replication). (Confidence: HIGH)

**Population:** clinical (18–24)

**Sample size:** Study 1 (Lab): N = 234 (119 AUD, 115 HC); Study 2 (Online): N = 258 (123 AUD, 135 HC). Total N = 492. Ages 18-24. (Confidence: HIGH)

**Publication type:** peer-reviewed journal (confidence: high)

**Preregistered:** Yes -- pre-registration at OSF (https://osf.io/25d8c/), described as "a general plan for analysis." (Confidence: HIGH)

**Role of modeling:** outcome / biomarker (RL learning rate and temperature were compared between alcohol use disorder and healthy controls (and across prosocial/self/no-one conditions); no significant group differences were found, and a two-parameter model with common alpha/beta across conditions best fit both groups.)

**Code / repository:** [https://osf.io/25d8c/](https://osf.io/25d8c/)

**Limitations (from the paper):**

- Young adult sample (18-24) limits generalizability to older AUD populations where executive function deficits are more pronounced
- heterogeneity between lab and online samples may limit generalizability
- the task is model-free learning only and does not account for model-based learning mechanisms relevant to AUD
- no environmental volatility, which has been shown to be relevant for identifying learning deficits in AUD and social learning in other psychiatric groups. (Confidence: HIGH)

**Future directions (from the paper):**

- Future directions include the need to measure volatility as well as model-based learning processes underlying social learning.
- Previous studies have demonstrated increased deficits in executive functions in AUD in older age groups and our results do not examine possible social learning deficits in relation to AUD at a later stage.
- In other words, the present results could not exclude the possibility of social learning deficits in AUD in richer and more complex learning environments.
- Alternative processes that may underlie compromised social behavior in AUD may also be addressed using task-based behavioral measures based on, for example, social value orientation.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: social; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a33e6f2cfa2002f06.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a33e6f2cfa2002f06_s1` · [Open this study on the review website](../index.html#paper/jangard2025a)
