# Lindström et al. (2019), Study 2 of 3

**Social threat learning transfers to decision making in humans**

Lindström, B., Golkar, A., Jangard, S., Tobler, P. N., & Olsson, A. (2019). Social threat learning transfers to decision making in humans. *Proceedings of the National Academy of Sciences*, *116*(10), 4732–4737. https://doi.org/10.1073/pnas.1810180116

2019 · peer-reviewed journal · [DOI: 10.1073/pnas.1810180116](https://doi.org/10.1073/pnas.1810180116) · [code/repository](https://osf.io/xfe72/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](lindstrom2019a.md) · Study 2 · [Study 3](lindstrom2019c.md)

Tags: code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Threat acquired vicariously does not stay confined to the situation in which it was observed: it carries into later decisions where avoiding the feared cue becomes costly, and it behaves like a Pavlovian influence competing with instrumental control rather than like ordinary knowledge. Its strength depends on how affected the observer was by the demonstrator's distress, and it tracks the underlying contingency, reversing when the contingency does.

**Research question (LLM generated):** Whether a threat learned by watching someone else be shocked goes on to bias the observer's own instrumental choices, and whether that bias updates when the contingencies change.

**Study focus (LLM generated):** Observational threat learning transfer to decision making

**Task description:** Participants watched a video of a demonstrator receiving electric shocks paired with one cue (CS+) but not another (CS-). They then made 70 binary choices between these cues, where each choice was probabilistically punished with shocks to themselves; contingencies reversed after 35 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed aversive outcomes (electric shocks to another person) |
| Target (learns about) | World; cue-outcome threat contingencies for self (which cue predicts shock) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, ω (Pavlovian weight) |
| θ, social parameter | ω |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single social source (video demonstrator). Half assigned to No Change group, half to Change group.

**Agent constellation:** Dyadic-observation (Participants passively watch a video of a single demonstrator receiving shocks paired with a cue; the demonstrator does not interact with or respond to the participant.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Social threat and fear; Observational learning; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which cue is followed by shock, acquired from watching the demonstrator's shocks and then applied to the participant's own 70 choices, with contingencies reversing at trial 35.
- Action / policy: Choosing the cue with the lower shock probability on each of 70 trials, under competition between the observationally trained Pavlovian controller and the instrumental controller.

**Partner type:** human (A single human demonstrator seen on pre-recorded video receiving electric shocks; participants rated empathy with, and unpleasantness of watching, this demonstrator afterwards.)

**Setting:** lab

**Stimuli:** Colored geometric shapes (yellow and blue), video of demonstrator receiving electric shocks, electric shocks (aversive US to participant during decision phase)

### Main results and effect sizes

- Main Results:
- Transfer of observational threat learning to decision making: Change group had markedly impaired decision making relative to No Change group (β = −1.73, SE = 0.32, z = −5.38, 95% CI [−2.36, −1.1])
- Change group received 20.4% more shocks during Transfer phase (Wilcox W = 295.5)
- Reversal of transfer after contingency switch (Group × Reversal: χ²(1) = 18.54, p < 0.0001)
- Simple effects Change > No Change in Reversal phase (β = 1.09, SE = 0.40, z = 2.72, 95% CI [0.31, 1.88])
- No reliable difference in transfer size between Exp 1 and Exp 2 (Group × Experiment: χ²(1) = 1.39, p = 0.24)
- Pavlovian weight ω highly similar to Exp 1 (M = 0.50)
- Empathy with demonstrator and unpleasantness of watching moderated transfer strength (Group × unpleasantness: F(1,29) = 5.19; Group × empathy: F(1,29) = 4.56)
- Successful observational threat learning confirmed by SCR (CS+ > CS−, t(38) = 2.36, 95% CI [0.054, 0.7])

**Effect sizes:**

- β = −1.73 (transfer effect); β = 1.09 (reversal simple effect)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator observed via video) [social] |
| Source content | outcome (observed electric shock to demonstrator) [social] |
| Target type | world (cue-outcome threat contingency) [non-social] |
| Target content | stimulus (CS+/CS- threat value for self) [non-social] |

## Algorithmic level

**Winning model:** Competing systems model (Pavlovian + Instrumental RW controllers; 3 params: α, β, ω)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (Pavlovian-Instrumental Transfer)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): M = 0.50 (SD = 0.34)
- β (softmax temperature): M = 0.26 (SD = 0.29)
- ω [S] (Pavlovian weight — relative influence of socially acquired Pavlovian values): M = 0.50 (SD = 0.35), not different from 0.5

**Update rule (LLM generated):**

$$
V_i^{Pavlovian}(t+1) = V_i^{Pavlovian}(t) + \alpha (R(t) - V_i^{Pavlovian}(t)); Q_i^{Instrumental}(t+1) = Q_i^{Instrumental}(t) + \alpha (R(t) - Q_i^{Instrumental}(t))
$$

**Social term (LLM generated):**

```text
Socially (observationally) acquired Pavlovian values enter choice through P(i) = e^{[(1−ω)Q_i^Instrumental + ωV_i^Pavlovian]/β} / Σ_{j=1}^{n} e^{[(1−ω)Q_j^Instrumental + ωV_j^Pavlovian]/β} (SI Appendix Eq. [4], p. 5; ω = relative weight on the Pavlovian system); V_i^Pavlovian is learned from the observed demonstrator's shocks with the same rule V_i^Pavlovian(t+1) = V_i^Pavlovian(t) + α(R(t) − V_i^Pavlovian(t)) (SI Appendix Eq. [1])
```

**Social parameter(s):** ω (Pavlovian weight) [S] — determines the relative influence of observationally acquired Pavlovian threat associations on instrumental decision making. Captures how strongly the socially learned threat values bias choices.

**Social parameter, fitted value:** ω = 0.50 (SD = 0.35)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Competing systems model | Rescorla-Wagner (dual-controller) | 3 | AIC/wAIC |
| One system 1 (same α) | Q-learning (single controller) | 2 | AIC/wAIC |
| One system 2 (different α) | Q-learning (single controller) | 3 | AIC/wAIC |
| Confirmation bias | RL with biased updating | not specified | wAIC |
| IL-D (Instructed learning D) | RL with instructed bonus | not specified | wAIC |
| Outcome bonus | RL with outcome bonus | not specified | wAIC |
| Prior model | RL with prior on Q-values | not specified | wAIC |

**Comparison metric:** AIC (summed), wAIC; additionally Bayesian random effects model comparison (exceedance probability) using both AIC and BIC approximations

**Fitting method:** Individual-level-fit (MLE per subject)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (type of social threat learning (Pavlovian / observational / instructed conditioning) and No Change vs Change contingency between conditioning and decision blocks)

**Field of study:** Neuroscience

**Method:** Behavioral (skin conductance + choice behavior)

**Population:** healthy adults (M=25.9)

**Sample size:** N = 40 (Experiment 2); mean age = 25.9

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The estimated Pavlovian weight omega was similar (~0.5) across Pavlovian and observational experiments, whereas instructed threat was best explained by a prior-on-instrumental-values model, indicating distinct computational mechanisms by learning type.)

**Code / repository:** [https://osf.io/xfe72/](https://osf.io/xfe72/)

**Limitations (from the paper):**

- the robustness, given the large number of predictors, and importance are unknown and requires future investigation" (re: empathy moderation)
- "characterizing the role of [the amygdala] in the transfer of social learning to decision making is an important goal for future research"
- "it is likely that different patterns of connectivity in overlapping neural networks, or multivariate response patterns, underpin the difference between observational and instructed threat learning

**Future directions (from the paper):**

- Whereas the competing systems model suggests that Pavlovian counterconditioning or extinction is needed for overcoming the bias elicited by observational threat learning, the prior model implies that sufficient divergent instrumental experience is enough for overcoming the influence of instruction on decision making. Evaluating such predictions is an important goal for future research.
- Characterizing the role of this brain region [the amygdala] in the transfer of social learning to decision making is an important goal for future research.
- It is likely that different patterns of connectivity in overlapping neural networks, or multivariate response patterns, underpin the difference between observational and instructed threat learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- Experiment 1 eligibility: MEDIUM confidence — Experiment 1 is non-social (Pavlovian conditioning from direct experience), flagged accordingly
- Parameter counts for social advice models (Confirmation bias, IL-D, Outcome bonus): LOW confidence — not explicitly reported, referenced from prior literature
- Prior model α and β mean values for Exp 3: cannot find — not reported separately
- Effect sizes for social advice model comparisons: only wAIC reported, no individual model AIC sums for Exp 3
- Social parameter designation for ω in Exp 1: MEDIUM — ω captures Pavlovian influence but Exp 1 is not social

## Task figure

![Task figure](../task_figures/a82c908cc2a2d6222.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a82c908cc2a2d6222_s2` · [Open this study on the review website](../index.html#paper/lindstrom2019b)
