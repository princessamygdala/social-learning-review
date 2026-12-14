# Gaule et al. (2024), Study 2 of 2

**Social learning and preferences in adolescents with conduct problems and varying levels of callous-unemotional traits**

Gaule, A., Bevilacqua, L., Molleman, L., van den Bos, W., van Duijvenvoorde, A. C., Roberts, R., Pease, C. R., McCrory, E., & Viding, E. (2024). Social learning and preferences in adolescents with conduct problems and varying levels of callous-unemotional traits. *JAACAP Open*, *2*(2), 79–89. https://doi.org/10.1016/j.jaacop.2023.12.008

2024 · peer-reviewed journal · [DOI: 10.1016/j.jaacop.2023.12.008](https://doi.org/10.1016/j.jaacop.2023.12.008)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](gaule2024a.md) · Study 2

Tags: behavioral, Adolescents, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Boys with conduct problems and lower callous-unemotional traits differentiated the two environments less well than peers, while those with high callous-unemotional traits did not differ here, so the social learning difficulty is not uniform across social settings or across subgroups. As in the trust game, the learning model could not be fitted, limiting the mechanistic interpretation.

**Research question (LLM generated):** Whether the same boys also fail to learn how likely partners from friendly versus unfriendly environments are to coordinate with them.

**Study focus (LLM generated):** Learning to coordinate with partners from Friendly versus Unfriendly social environments in adolescent boys with conduct problems and varying callous-unemotional traits.

**Task description:** One sample of 151 boys completed five tasks in fixed order: Dictator Game, Ultimatum Game, Non-Social Learning Game, Trust Game, Coordination Game. 30 trials per game, each a one-shot interaction with a new anonymous player whose predetermined choice is revealed after the participant chooses; the player's social environment is coded by background color. Coordination Game: same 30-trial one-shot-per-partner structure with a different payoff matrix, where the environments are Friendly and Unfriendly.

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

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Cooperation, collaboration and coordination; Fairness and inequity; Preference learning [medium confidence]

**Agent goal:**

- Prediction: Anticipating whether the current anonymous player will choose X or Y given their environment, so the participant's own choice can be matched to it; formalized as an expectation p updated by prediction error with learning rate lambda.
- Evaluation: Valuing the two coordinated outcomes under both advantageous and disadvantageous inequality aversion, which decides whether accepting a disadvantage against an Unfriendly partner, or an advantage against a Friendly one, is subjectively worth its monetary gain.
- Action / policy: Choosing A or B on each of 30 trials so as to match the expected choice of a partner from the current environment.

**Partner type:** human (Anonymous other players whose X/Y choices are real pre-recorded responses to the same game from Westhoff et al.'s Dutch adolescent sample, drawn from Friendly (73% cooperative) and Unfriendly (27%) environments.)

**Setting:** lab

**Stimuli:** Abstract economic game matrices (rows of boxes labeled A and B), stick figure partners with colored backgrounds indicating social environment, monetary outcomes (dots)

**Keywords:** aggression, conduct problems, callous-unemotional traits, social learning, collaboration

### Main results and effect sizes

- Main Results:
- CP/HCU adolescents significantly poorer than TD at differentiating trustworthy/untrustworthy environments in Trust Game (B = −0.565, p < .001)
- CP/LCU adolescents significantly poorer than TD at differentiating trustworthy/untrustworthy environments in Trust Game (B = −0.478, p = .002)
- CP/LCU significantly poorer than TD at differentiating friendly/unfriendly environments in Coordination Game (B = −0.322, p = .031)
- CP/HCU showed anti-correlated win-stay/lose-shift pattern differing from TD in Trust Game (B = −0.420, p = .012)
- No group differences in social preferences (inequality aversion), prior beliefs, or non-social learning
- Computational RL models could not be fit — learning rate estimates too low to interpret across all groups

**Effect sizes:**

- Trust Game: CP/HCU vs TD, B = −0.565; CP/LCU vs TD, B = −0.478 (GLMM coefficients)
- Coordination Game: CP/LCU vs TD, B = −0.322 (GLMM coefficient)
- Trust Game win-stay/lose-shift: CP/HCU vs TD, B = −0.420
- Non-social task win-stay: B = 0.454; Trust Game win-stay: B = 0.312
- Note: Only regression coefficients (B) reported; no standardized effect sizes (d, r, eta-squared) provided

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
In the extended (unreported) RL variants for the Coordination Game social preferences entered both weights: w_A = p_t · [a − α · (a′ − a)], w_B = (1 − p_t) · [d − β · (d − d′)] (Supplement 4); no social parameter enters the reported GLMM/win-stay-lose-shift analyses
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

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** adolescents (11–16)

**Sample size:** N = 151 boys aged 11-16 (46 CP/HCU, 46 CP/LCU, 59 TD). Same sample as the Trust Game row.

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

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; target+context |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/aa56074d11a12abcd.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa56074d11a12abcd_s2` · [Open this study on the review website](../index.html#paper/gaule2024b)
