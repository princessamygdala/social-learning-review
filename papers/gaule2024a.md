# Gaule et al. (2024), Study 1 of 2

**Social learning and preferences in adolescents with conduct problems and varying levels of callous-unemotional traits**

Gaule, A., Bevilacqua, L., Molleman, L., van den Bos, W., van Duijvenvoorde, A. C., Roberts, R., Pease, C. R., McCrory, E., & Viding, E. (2024). Social learning and preferences in adolescents with conduct problems and varying levels of callous-unemotional traits. *JAACAP Open*, *2*(2), 79–89. https://doi.org/10.1016/j.jaacop.2023.12.008

2024 · peer-reviewed journal · [DOI: 10.1016/j.jaacop.2023.12.008](https://doi.org/10.1016/j.jaacop.2023.12.008)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](gaule2024b.md)

Tags: behavioral, Clinical or lesion, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Both conduct-problem groups distinguished trustworthy from untrustworthy social environments less sharply than their typically developing peers, despite comparable non-social learning and comparable prior expectations, pointing to a difficulty specific to learning about people. The intended learning model could not be fitted, so the conclusion rests on simpler trial-to-trial choice patterns.

**Research question (LLM generated):** Whether adolescent boys with conduct problems are worse at learning how trustworthy people from different social environments are.

**Study focus (LLM generated):** Learning partner trustworthiness from social environment cues in adolescent boys with conduct problems and varying callous-unemotional traits.

**Task description:** One sample of 151 boys completed five tasks in fixed order: Dictator Game, Ultimatum Game, Non-Social Learning Game, Trust Game, Coordination Game. 30 trials per game, each a one-shot interaction with a new anonymous player whose predetermined choice is revealed after the participant chooses; the player's social environment is coded by background color. Trust Game: 15 trials draw a player from the Trustworthy environment (73% cooperative) and 15 from the Untrustworthy environment (27%), with deviating choices fixed on trials 4, 8, 12 and 14. Payoff maximization requires trusting in the Trustworthy environment and withholding trust in the Untrustworthy one.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (anonymous partner players); partner's cooperative/uncooperative choices (X or Y) in economic games |
| Target (learns about) | Other (social environment/partner); trustworthiness and friendliness of social partners |
| f, model | regression or descriptive (no learning rule) |
| θ, social parameter | LOW |
| Y, fit to | choice behavior<br>- Confidence: HIGH |

## Computational level

**Players:** Single agent (participant), multi-target (partners from 2 social environments per game: trustworthy/untrustworthy in Trust Game; friendly/unfriendly in Coordination Game)

**Agent constellation:** Group [medium confidence] (Trust Game and Coordination Game (Westhoff et al. 2020 paradigm): participants interact across trials with players representing a 'social environment' (trustworthy/untrustworthy or friendly/unfriendly), with the partner's predetermined choice shown each trial and background color signaling group membership rather than a single persistent individual identity. Coded as Group (multi-partner, environment-level exposure) rather than Dyadic-interactive because the task is described as sampling from a population/environment rather than one fixed partner.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity; Fairness and inequity

**Agent goal:**

- Prediction: Anticipating whether the current anonymous player will choose X or Y given the environment they are drawn from; the reinforcement-learning model formalizes this as an expectation p updated by a prediction error with learning rate lambda, initialized at the group's measured prior.
- Evaluation: Valuing the possible outcomes under disadvantageous inequality aversion (the alpha term in the Trust Game weight wA = pt*a + (1 - pt)*[b - alpha(b' - b)]), which determines whether extending trust is subjectively worth its monetary return.
- Action / policy: Choosing on each of 30 trials whether to trust (A) or withhold trust (B), which should track the environment the partner comes from.

**Partner type:** human (Anonymous other players whose X/Y choices are real pre-recorded responses to the same game from a Dutch adolescent sample of the same age range collected by Westhoff et al.; deviating choices were fixed at trials 4, 8, 12 and 14. Corrects the parent row's 'mixed', which reflected the separate non-social computer-partner task that is not part of this row.)

**Setting:** lab

**Stimuli:** Abstract economic game matrices (rows of boxes labeled A and B), stick figure partners with colored backgrounds indicating social environment, monetary outcomes (dots)

**Keywords:** aggression, conduct problems, callous-unemotional traits, social learning, collaboration

### Main results and effect sizes

- Participant-group x partner-group interaction: CP/HCU vs TD B = -0.565, p < .001; CP/LCU vs TD B = -0.478, p = .002; CP groups do not differ (p = .593)
- Win-stay/lose-shift: staying after a win B = 0.312, p = .004; CP/HCU show an anti-correlated pattern relative to TD B = -0.420, p = .012
- Prior expectations elicited before this game showed no group differences (all p > .755)

**Effect sizes:**

- B = -0.565 (CP/HCU vs TD); B = -0.478 (CP/LCU vs TD); B = 0.312 (stay after win); B = -0.420 (CP/HCU anti-correlated)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous partner players from different social environments) [social] |
| Source content | action/policy (partner's choice of X or Y, reflecting cooperation level) [social] |
| Target type | other (partner/social environment) [social] |
| Target content | state (mental state; trustworthiness/friendliness of social environment) [social] |

## Algorithmic level

**Winning model:** Reinforcement learning model attempted but FAILED to fit — learning rate estimates were too low to interpret for any group. Authors resorted to win-stay/lose-shift heuristic analysis instead. No winning computational model.

**Family:** regression or descriptive (no learning rule)

**Family, as the paper names it (from the paper):** Generalized linear mixed model (no learning model fitted)

**Class:** descriptive; win-stay lose-shift analysis

**MB / MF / Bayesian:** unclear

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- LOW — full parameter specification stated to be in Supplement 4 (not accessible from main text)

**Update rule (LLM generated):**

```text
Attempted (not reported) RL model: p_{t+1} = p_t + λ · PE, where PE = p – choice of other (1 if X, 0 otherwise); w_{A, t} = p_t · a + (1 − p_t) · b and w_{B, t} = p_t · c + (1 − p_t) · d; Pr(A) = [1 + e^{−θ(w_A − w_B)}]^{−1} (Supplement 4 'Computational Modelling'); reported analyses are logistic GLMMs on choice and win-stay/lose-shift rates (Supplement 4, Table S1, Table S9)
```

**Social term (LLM generated):**

```text
In the extended (unreported) RL variants for the Trust Game the option weight was penalized by cohort-mean disadvantageous inequality aversion: w_A = p_t · a + (1 − p_t) · [b − α · (b′ − b)] (Supplement 4); no social parameter enters the reported GLMM/win-stay-lose-shift analyses
```

**Social parameter(s):** LOW — could not be meaningfully estimated; details in inaccessible supplement

**Social parameter, fitted value:** LOW

### Model comparison

- MEDIUM — model details referenced to Supplement 4
- only general description available in main text

**Comparison metric:** Not reported — model fitting failed

**Fitting method:** MEDIUM — inferred from description of fitting to binary choices; procedure details in supplement

**Fitted data:** choice behavior
- Confidence: HIGH

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | No |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A
- Confidence: HIGH

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** mixed (Trust and Coordination economic games with social (human) vs non-social (computer) partners varying in cooperation (trustworthy/untrustworthy, friendly/unfriendly); quasi-experimental clinical groups CP/HCU vs CP/LCU vs TD)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral
- Confidence: HIGH

**Population:** adolescents (11–16)

**Sample size:** N = 151 boys aged 11-16 (46 CP/HCU, 46 CP/LCU, 59 TD), from mainstream and alternative-provision schools in London and the Home Counties. 155 tested; 4 CP removed for autism diagnosis or severe learning difficulties. Groups matched on IQ (means 86-90), pubertal status and substance use; they differ on age, hyperactivity, emotional and peer problems, all run as covariates.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported
- Confidence: HIGH

**Code / repository:** not reported

**Limitations (from the paper):**

- our tasks were too complex for our CP participants, which led to more difficulty differentiating social environments"
- "behavior across groups was generally erratic for all of our economic tasks, to the extent that we were unable to fit computational models"
- "all of our groups had a mean level of IQ that was below average… this may limit the suitability of current tasks and computational models for elucidating the mechanisms underlying atypical behavior in CP"
- "we were unable to investigate expectation updating because of poor model fit"
- "we were unfortunately unable to compare whether groups were similar with respect to ethnicity due to low return rates of parent questionnaires"
- "substantial heterogeneity in the responses within each group"

**Future directions (from the paper):**

- relate differentiation of (un)trustworthy environments to parent ratings and maltreatment history
- investigate wider range of motivational factors (guilt aversion, greed, altruism)
- extend to prior beliefs about trusted communicators (teachers, parents, friends)
- delineate whether salience of social cues modulates ability to take cues into account
- systematic exploration of the model space, with task development
- optimize tasks/computational measures to capture social mechanisms more sensitively

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/aa56074d11a12abcd.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa56074d11a12abcd_s1` · [Open this study on the review website](../index.html#paper/gaule2024a)
