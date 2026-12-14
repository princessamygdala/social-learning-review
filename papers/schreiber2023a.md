# Schreiber (2023), Study 1 of 2

**The role of neurocomputational decision processes in affect-based impulsivity in borderline personality**

Schreiber, A. M. (2023). *The role of neurocomputational decision processes in affect-based impulsivity in borderline personality* [Doctoral dissertation, University of North Carolina at Chapel Hill]. University of North Carolina at Chapel Hill.

2023 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](schreiber2023b.md)

Tags: online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Socially framed options attract choice over and above what they are worth, which suggests a Pavlovian pull toward social action alongside goal-directed planning. Affect-driven impulsivity and borderline symptoms are associated with heavier weighting of immediate value and steeper discounting of what comes later, particularly when a social action is followed by a nonsocial one, so the difficulty looks like a shift in the balance between immediate and prospective value rather than something specific to social content.

**Research question (LLM generated):** Whether induced mood, trait negative urgency, and borderline personality symptoms change how people plan sequences of socially framed actions and how heavily they weight immediate against future rewards.

**Study focus (LLM generated):** Effect of incidental affect and trait negative urgency / borderline personality symptoms on sequential social decision-making and reward discounting during social-influence learning

**Task description:** Participants were told they had recently moved to a fictional town and had to accumulate 'social influence points' by choosing sequences of six actions (each a socially framed activity with a named avatar) per epoch over 40 epochs, from a randomized start location in a six-location, twelve-action decision tree with deterministic transitions and fixed outcomes (+180/+100/+20/-20/-100). Before the task they underwent a validated 4.5-minute image-plus-music affect induction (positive, negative or neutral), with affect grid ratings taken immediately before and after.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; reward outcomes (social influence points) on chosen actions in SDTT; social cues (avatars) serve as Pavlovian stimulus influences |
| Target (learns about) | World; optimal action sequences in the decision tree; relative value of social vs. nonsocial actions |
| f, model | Q-learning or temporal-difference |
| θ, parameters | α (learning rate), β (inverse temperature), gamma_SS_early, gamma_SNS_early, gamma_NSS_early, gamma_NSNS_early, gamma_SS_late, gamma_SNS_late, gamma_NSS_late, gamma_NSNS_late |
| θ, social parameter | γ_SS_early |
| Y, fit to | choice behavior (Study 1 and Study 2) |

## Computational level

**Players:** Single agent (participant), multi-target (fictional townspeople avatars)

**Agent constellation:** Individual (Participant navigates the Social Decision Tree Task alone, choosing between social and nonsocial actions represented by static avatars/named townspeople (e.g., 'have coffee with X'); the avatars are fixed stimuli tied to action choices, not live agents that observe, respond to, or interact with the participant -- pure individual learning with socially-framed content, matching the spec's explicit example.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Strategy arbitration and selection; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Evaluation: Valuing each available action by its immediate outcome (+180/+100/+20/-20/-100 social influence points) against its future value, with an added Pavlovian bias term for socially framed actions.
- Action / policy: Choosing one of two available actions at each of six moves per epoch, across 40 epochs, so as to maximize accumulated social influence points.
- Simulation / planning: Simulating six-move action sequences through the decision tree from a randomized start location and summing their (discounted) social influence points to select the best next action; the competing models differ in whether and how this simulation is truncated (discounting, pruning) or replaced by model-free values.

**Partner type:** artificial (Fictional townspeople avatars attached to the socially framed actions; they never act, respond or provide information, and their pairing with actions was randomized across participants.)

**Setting:** online

**Stimuli:** Avatars of fictional townspeople, social action labels (e.g., "Grocery shop with Aniyah"), nonsocial action labels, affective images from IAPS with mood-congruent music, social influence points as feedback.

### Main results and effect sizes

- Study 1 (N = 388 analyzed; N = 350 with adequate model fit) used the Social Decision Tree Task, in which participants accumulated social influence points by choosing sequences of six socially framed actions per epoch over 40 epochs, after randomization to a positive, negative or neutral affect induction
- Model comparison favored the SARSA family, and among its variants a model estimating discount parameters separately according to whether the agent takes a social action on the current and the next trial and whether it is early or late in learning (exceedance probability 0.983); of the 38 participants excluded for poor fit, only 3 fit a different model adequately
- Choice analyses were run jointly across Studies 1 and 2 with study as a fixed effect, and showed the Pavlovian signature the task was built to detect: a bias toward social actions (z = 9.25), a strong bias toward immediately valuable actions (z = 46.70), and an interaction whereby immediately valuable actions were chosen more when their future value was also high (z = 7.25)
- The balance shifted within an epoch and across the experiment: immediate value guided choice increasingly late in an epoch (z = 34.98) while future value ceased to predict choice there (z = -6.03), and the same shift appeared across trials (immediate value z = 14.48; future value z = -3.31), which the author calls a sunset effect and notes runs contrary to prior decision-tree work in which participants learn to reason model-based
- Contrary to the hypothesis that negative affect blunts goal-directed reasoning, exposure to the negative induction heightened rather than reduced the influence of future value on social choice late in learning (z = -2.05, p = 0.04), while the positive induction heightened sensitivity to immediate value across the epoch (z = 2.90, p = 0.004), so it was positive affect that produced the Pavlovian pattern
- In the cRL parameters, Study 1 alone showed the positive induction associated with less discounting early in learning when a social action was followed by a nonsocial one (t(347) = -2.32, p = 0.02)
- Negative urgency was associated with a bias toward immediately valuable actions and reduced incorporation of future value (z = 2.05, p = 0.040), and, in Study 1 only, with heavier discounting early in learning on social-then-nonsocial sequences (t(348) = -2.00, p = 0.047); its interaction with affect ran opposite to prediction, producing a bias toward social actions under negative and neutral inductions but toward nonsocial actions under the positive one (z = -2.64, p = 0.008), with the same reversal in discounting (t(346) = 1.99, p = 0.048)
- Borderline symptoms dissociated from negative urgency rather than mirroring it: where negative urgency blunted the effect of future value, borderline symptoms enhanced the effect of immediate value on choice late in an epoch, and predicted heavier discounting on social-then-nonsocial sequences both early (t(348) = -2.75, p = 0.006) and late in learning (t(348) = -2.30, p = 0.022)

**Effect sizes:**

- z = 9.25; z = 46.70; z = 7.25; z = 34.98; z = -6.03; immediate value z = 14.48; future value z = -3.31; z = -2.05, p = 0.04; z = 2.90, p = 0.004; t(347) = -2.32, p = 0.02; z = 2.05, p = 0.040; t(348) = -2.00, p = 0.047; z = -2.64, p = 0.008; t(346) = 1.99, p = 0.048; t(348) = -2.75, p = 0.006; t(348) = -2.30, p = 0.022

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (social influence points received after each action) [non-social] |
| Target type | world [non-social] |
| Target content | action/policy (optimal action sequences through the decision tree) [non-social] |

## Algorithmic level

**Winning model:** SARSA - el SS: a SARSA temporal-difference learner estimating separate discount parameters as a function of whether the agent takes a social action on trial t and on t+1, and of whether the participant is early or late in learning (exceedance probability = 0.983 among the SARSA variants; SARSA family favored over the other cRL families).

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

**Study design:** experiment (incidental negative-affect induction (vs. neutral) before a social decision-tree task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** clinical (18–84)

**Sample size:** N = 388 analyzed (404 completed; 16 excluded for incomplete questionnaires, random responding or failed attention checks); 217 female, 163 male, 8 nonbinary/other; mean age 38 (SD = 13, range 18-84); 76% non-Hispanic White. Randomized to affect induction: positive n = 127, negative n = 134, neutral n = 127. Parameter analyses restricted to the N = 350 with adequate model fit (R^2 > 0.6; 38 excluded).

**Publication type:** thesis

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Following the negative-affect induction, individuals prone to affect-based impulsivity (negative urgency) showed heightened Pavlovian/immediate-reward pursuit and steeper discounting, i.e., parameters compared across affect condition and impulsivity level.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Community sample relied on self-report measures of personality and psychopathology rather than clinical diagnosis
- cannot make inferences about clinical BPD sample
- three affect inductions did not produce statistically similar increases in arousal (positive induction did not change arousal, neutral induction decreased arousal)
- best-fitting model was SARSA rather than the expected mixed MB/MF model, so discounting of future value was not explained by pruning as predicted
- differences in task design from prior decision-tree tasks (fixed 6-move epoch, no pre-planning of full action sequence) may account for the preference for SARSA over full model-based models.

**Future directions (from the paper):**

- Incorporating objective measures of changes in GCs (e.g., cortisol) and NE (e.g., pupillometry) during similar decision paradigms would provide a direct test of the roles of these neuroendocrine systems in mediating shifts in decision-making in response to negative affect.
- Future studies could directly examine these aspects of the model using fMRI, non-invasive brain stimulation (e.g., tDCS, TMS), and pharmacological manipulations.
- Adapting the model to directly address the role of positive emotions may provide useful insights for how affect shifts decision-making.
- Incorporating serotonin in the model of affect-based impulsivity may provide a more complete picture of affect-based impulsivity.
- Future research may seek to identify contextual factors that moderate whether negative affect prompts impulsive behaviors or withdrawal behaviors.
- Future work may seek to further elaborate how extraversion and openness relate to congruency of decisions in sequential decision-making tasks.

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

Study ID `acc0853d58c451c9c_s1` · [Open this study on the review website](../index.html#paper/schreiber2023a)
