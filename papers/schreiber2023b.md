# Schreiber (2023), Study 2 of 2

**The role of neurocomputational decision processes in affect-based impulsivity in borderline personality**

Schreiber, A. M. (2023). *The role of neurocomputational decision processes in affect-based impulsivity in borderline personality* [Doctoral dissertation, University of North Carolina at Chapel Hill]. University of North Carolina at Chapel Hill.

2023 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](schreiber2023a.md) · Study 2

Tags: online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Negative mood strengthens the joint influence of immediate and future value on how hard people work, and trait impulsivity is tied to more vigorous pursuit of immediate rewards late in a sequence. Effort, not only choice, carries the signature of affect-driven impulsivity, though model comparison among the sequence-learning variants was inconclusive here, so the precise form of discounting is not well identified.

**Research question (LLM generated):** Whether the same influences of mood and impulsivity appear in how vigorously people pursue socially framed actions, not only in which actions they choose.

**Study focus (LLM generated):** Pavlovian invigoration of social action selection: how incidental affect, negative urgency and borderline symptoms modulate vigor of responding and effort-discounted learning in the social decision tree

**Task description:** Participants performed SDTTv, an adaptation of the Social Decision Tree Task in which, after selecting an action, they had three seconds to press the action button repeatedly under time pressure; vigorous pressing increased social influence points gained on positive outcomes and reduced points lost on negative outcomes. Structure was otherwise as in Study 1 (40 epochs, 6 moves per epoch, six locations, two available actions per location), with a negative or neutral affect induction beforehand.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; reward outcomes (social influence points) on chosen actions in SDTT; social cues (avatars) serve as Pavlovian stimulus influences |
| Target (learns about) | World; optimal action sequences in the decision tree; relative value of social vs. nonsocial actions |
| f, model | Q-learning or temporal-difference |
| θ, parameters | α, β, gamma_SS_early, gamma_SNS_early, gamma_NSS_early, gamma_NSNS_early, gamma_SS_late, gamma_SNS_late, gamma_NSS_late, gamma_NSNS_late, λ (effort discounting) |
| θ, social parameter | γ_SS_early |
| Y, fit to | choice behavior (Study 1 and Study 2) |

## Computational level

**Players:** Single agent (participant), multi-target (fictional townspeople avatars)

**Agent constellation:** Individual

**Topic (LLM generated):** Learning strategies, modalities and selection; Strategy arbitration and selection; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Evaluation: Weighing each action's immediate outcome against its future value, and weighing the effort of rapid repeated pressing against the extra points gained or losses avoided.
- Action / policy: Selecting an action at each move and then determining how vigorously to press the action button during the three-second window, which scales gains upward and losses downward.
- Simulation / planning: Simulating and evaluating six-move sequences through the same six-location, twelve-action tree in order to choose the next action, now under time pressure introduced by the vigor phase.

**Partner type:** artificial (Fictional townspeople avatars attached to socially framed actions; no responsive agent.)

**Setting:** online

**Stimuli:** Avatars of fictional townspeople, social action labels (e.g., "Grocery shop with Aniyah"), nonsocial action labels, affective images from IAPS with mood-congruent music, social influence points as feedback.

### Main results and effect sizes

- Study 2 (N = 77 analyzed, an independent sample; N = 63 with adequate model fit) used SDTTv, which adds a three-second vigor phase after each action selection in which repeated button presses increase points gained, and dropped the positive-affect arm, leaving negative and neutral inductions
- The SARSA family again fit best (exceedance probability 0.995) but the comparison among its variants was equivocal (el SS 0.48, el 0.41, SS 0.14); the el SS variant was carried forward for the individual-difference analyses only so that results would be directly comparable to Study 1, and the author explicitly treats Study 2 as a replication test in which effects not observed in both studies are interpreted cautiously
- The vigor measure, available only in this study, confirmed the Pavlovian account from a second angle: immediate value amplified vigor (t(95.55) = 4.36) and did so particularly for social actions (t(18263.25) = 6.90), with high future value amplifying that effect early in an epoch (t(18244.08) = 3.40; simple slopes 2.31 versus -0.09) and immediate value predicting vigor for social actions late in an epoch (t(18238.94) = 2.353, p = 0.019) while future value did not (t(18230.85) = -4.46)
- Negative affect invigorated behavior as hypothesized, amplifying the multiplicative effect of immediate and future value on vigor (t(18218.72) = 2.07, p = 0.038; simple slopes 4.15 negative versus 2.67 neutral), but contrary to prediction this was not specific to social actions, appearing for both social and nonsocial ones (t(17840.67) = 1.97, p = 0.049); increases in self-reported arousal carried the effect (t(18073.44) = 2.41, p = 0.016)
- Several cRL effects appeared in Study 2 but not Study 1: negative relative to neutral affect heightened discounting late in learning on social-then-nonsocial sequences (t(61) = 3.01, p = 0.004), and decreases in valence following the neutral induction heightened discounting early in learning (t(59) = 2.22, p = 0.030), which the author reads as preliminary evidence that negative affect disrupts computations incorporating future value
- Negative urgency again amplified the sunset effect, heightening the tendency for immediate value to invigorate behavior late in an epoch (t(18232.03) = -2.46, p = 0.014), and in Study 2 only was associated with heavier discounting late in learning on nonsocial-then-social sequences (t(62) = -2.02, p = 0.048); higher arousal following the neutral induction attenuated discounting in high negative urgency participants (t(55) = 2.50, p = 0.015; t(55) = 2.17, p = 0.035)
- The one discounting effect replicating across both studies was for borderline symptoms, which predicted heightened discounting late in learning (t(62) = -2.32, p = 0.024 here; t(348) = -2.30, p = 0.022 in Study 1), and borderline symptoms also moderated the joint effect of immediate and future value on vigor across the epoch (t(91485.22) = -2.91, p = 0.004), again dissociating from negative urgency, which acted on immediate value alone

**Effect sizes:**

- t(95.55) = 4.36; t(18263.25) = 6.90; t(18244.08) = 3.40; simple slopes 2.31 versus -0.09; t(18238.94) = 2.353, p = 0.019; t(18230.85) = -4.46; t(18218.72) = 2.07, p = 0.038; simple slopes 4.15 negative versus 2.67 neutral; t(17840.67) = 1.97, p = 0.049; t(18073.44) = 2.41, p = 0.016; t(61) = 3.01, p = 0.004; t(59) = 2.22, p = 0.030; t(18232.03) = -2.46, p = 0.014; t(62) = -2.02, p = 0.048; t(55) = 2.50, p = 0.015; t(55) = 2.17, p = 0.035; t(62) = -2.32, p = 0.024 here; t(348) = -2.30, p = 0.022 in Study 1; t(91485.22) = -2.91, p = 0.004

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (social influence points received after each action) [non-social] |
| Target type | world [non-social] |
| Target content | action/policy (optimal action sequences through the decision tree) [non-social] |

## Algorithmic level

**Winning model:** SARSA family again fits best (exceedance probability = 0.995), but the comparison among SARSA variants is equivocal (SARSA - el SS EP = 0.48, SARSA el EP = 0.41, SARSA SS EP = 0.14); the author extracted SARSA - el SS parameters for comparability with Study 1 rather than because it clearly won. All models were augmented with a per-subject effort-discounting parameter to capture vigor.

**Family:** Q-learning or temporal-difference

**Family, as the paper names it (from the paper):** SARSA (temporal-difference RL; partial model-based)

**Class:** Prediction error learning (reinforcement learning with one-step lookahead)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- α (learning rate): governs speed of value updating
- β (softmax inverse temperature): governs choice stochasticity
- γ_SS_early [S]: discount parameter when both current and next action are social, early in learning
- γ_NSNS_early: discount parameter when both current and next action are nonsocial, early in learning
- γ_SNS_early [S]: discount parameter when current action is social and next is nonsocial, early in learning
- γ_NSS_early [S]: discount parameter when current action is nonsocial and next is social, early in learning
- γ_SS_late [S]: discount parameter when both current and next action are social, late in learning
- γ_NSNS_late: discount parameter when both current and next action are nonsocial, late in learning
- γ_SNS_late [S]: discount parameter when current action is social and next is nonsocial, late in learning
- γ_NSS_late [S]: discount parameter when current action is nonsocial and next is social, late in learning
- λ (effort discounting, Study 2 only): sensitivity to number of key presses required
- Mean fitted values not reported in the text (descriptive statistics referenced in Tables 6 and 7 but not directly readable from the .txt extraction).

**Update rule (LLM generated):**

```text
Q(s_t, a_t) = Q(s_t, a_t) + α(r_{t+1} + γQ(s_{t+1}, a_{t+1}) − Q(s_t, a_t)) (Table 3 'Mathematical specification of SARSA models tested', p. 116–118; also Eq. 3, p. 9: Q(a_{t+1}, s_{t+1}) = Q(a_t, s_t) + α(r_t − γ ∗ Q(a_{t+1}, s_{t+1}) − Q(a_t, s_t)))
```

**Social term (LLM generated):**

```text
SARSA – el SS: γ = γ_{e−ss} if a_t and a_{t+1} are social and early in learning; γ_{e−nsns} if a_t and a_{t+1} are nonsocial and early in learning; γ_{e−sns} if a_t is social and a_{t+1} is nonsocial and early in learning; γ_{e−nss} if a_t is nonsocial and a_{t+1} is social and early in learning; and the four corresponding late-in-learning γ (Table 3, p. 118)
```

**Social parameter(s):** γ discount parameters conditioned on social vs. nonsocial action type at trial t and t+1 [S] -- these capture how the social nature of the current and planned next action modulates discounting of future value; higher discounting for social actions reflects Pavlovian bias toward immediately valuable social actions.

**Social parameter, fitted value:** γ_SS_early

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Qlearn | Q-learning (model-free) | 2 | BMS EP |
| SARSA | SARSA (partial MB) | 3 | BMS EP |
| Discount | Tree search (model-based) | 2 | BMS EP |
| Learned Discount | Tree search + learning (model-based) | 3 | BMS EP |
| Pruning | Tree search with pruning (model-based) | 3 | BMS EP |
| Learned Pruning | Tree search + learning with pruning (model-based) | 4 | BMS EP |
| lp (mixed) | Dual-controller (mixed MB/MF) | 5 | BMS EP |
| Learned lp (mixed) | Dual-controller + learning (mixed MB/MF) | 6 | BMS EP |
| SARSA-el | SARSA (early/late γ) | 4 | BMS EP |
| SARSA-S | SARSA (social/nonsocial at t) | 4 | BMS EP |
| SARSA-futS | SARSA (social/nonsocial at t+1) | 4 | BMS EP |
| SARSA-SS | SARSA (social at t and t+1) | 6 | BMS EP |
| SARSA-el S | SARSA (early/late x social at t) | 6 | BMS EP |
| SARSA-el futS | SARSA (early/late x social at t+1) | 6 | BMS EP |
| SARSA-el SS | SARSA (early/late x social at t x social at t+1) | 10 | BMS EP |
| SARSA-bias | SARSA + social bias | 4 | BMS EP |
| SARSA-el bias | SARSA (early/late) + social bias | 5 | BMS EP |

**Comparison metric:** Bayesian Model Selection (BMS) exceedance probability (EP)

**Fitting method:** individual-level-fit (using VBA Toolbox in MATLAB, Bayesian estimation at individual level within mixed-effects framework)

**Fitted data:** choice behavior (Study 1 and Study 2)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only
- no neuroimaging)

**Key regions:** N/A (behavioral study only; neural account is theoretical -- proposes mPFC for goal-directed, mesolimbic DA / NAcc for Pavlovian, but these were not tested empirically)

### Peak coordinates (MNI)

N/A -- no neuroimaging data collected

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** online / behavioral

**Population:** clinical (18–84)

**Sample size:** N = 77 analyzed (81 completed; 4 excluded for incomplete questionnaires or failed attention checks); 49 female, 26 male, 2 nonbinary/other; mean age 38 (SD = 13, range 19-77); 71% non-Hispanic White. Randomized to neutral n = 39 or negative n = 38 affect induction; no positive-affect arm. Parameter analyses restricted to the N = 63 with adequate model fit (R^2 > 0.6; 14 excluded). Independent sample from Study 1.

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Community sample relied on self-report measures of personality and psychopathology rather than clinical diagnosis
- cannot make inferences about clinical BPD sample
- three affect inductions did not produce statistically similar increases in arousal (positive induction did not change arousal, neutral induction decreased arousal)
- best-fitting model was SARSA rather than the expected mixed MB/MF model, so discounting of future value was not explained by pruning as predicted
- differences in task design from prior decision-tree tasks (fixed 6-move epoch, no pre-planning of full action sequence) may account for the preference for SARSA over full model-based models.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: not coded; target: none; context: none |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- doi: LOW -- not found in the extracted text; likely available through ProQuest but not stated in the dissertation itself.
- winning model formula: MEDIUM -- formula described in text but the .txt extraction renders mathematical symbols as (cid:X) codes, making exact formula reconstruction approximate.
- model_params mean fitted values: LOW -- Tables 6-7 referenced but not readable from .txt extraction.
- social learning classification: MEDIUM -- task includes social cues but no genuine social interaction.
- effect_size: MEDIUM -- many test statistics reported but formal effect sizes (Cohen's d, etc.) not computed; z-values and t-values reported.

---

Study ID `acc0853d58c451c9c_s2` · [Open this study on the review website](../index.html#paper/schreiber2023b)
