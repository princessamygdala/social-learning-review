# Lindström et al. (2019), Study 1 of 3

**Social threat learning transfers to decision making in humans**

Lindström, B., Golkar, A., Jangard, S., Tobler, P. N., & Olsson, A. (2019). Social threat learning transfers to decision making in humans. *Proceedings of the National Academy of Sciences*, *116*(10), 4732–4737. https://doi.org/10.1073/pnas.1810180116

2019 · peer-reviewed journal · [DOI: 10.1073/pnas.1810180116](https://doi.org/10.1073/pnas.1810180116) · [code/repository](https://osf.io/xfe72/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](lindstrom2019b.md) · [Study 3](lindstrom2019c.md)

Tags: code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A defensive association acquired through direct experience carries into later choice, pushing people away from an option that has become the better one and doing so at a cost. This establishes the non-social baseline against which threat learned from others can be compared, and shows the interference is corrected only slowly when contingencies change.

**Research question (LLM generated):** Whether a cue that has been directly paired with shock continues to distort instrumental choices once those cues are used to make decisions.

**Study focus (LLM generated):** Threat conditioning transfer to decision making (Pavlovian Instrumental Transfer; non-social baseline)

**Task description:** Participants first underwent Pavlovian threat conditioning where one colored shape (CS+) was paired with electric shocks and another (CS-) was not. They then made 70 binary choices between these same cues, where each choice was probabilistically punished with shocks; outcome contingencies reversed after 35 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; direct aversive experience (electric shocks paired with cues) |
| Target (learns about) | World; cue-outcome threat contingencies (which cue predicts shock) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, ω (Pavlovian weight) |
| θ, social parameter | ω |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no social targets. Half assigned to No Change group (CS+ remains higher shock probability), half to Change group (CS+ has lower shock probability in decision phase).

**Agent constellation:** Individual (Direct Pavlovian threat conditioning and subsequent instrumental choice; no social source or partner is involved at all (explicit non-social control/baseline experiment).)

**Topic (LLM generated):** Modulators and contexts of learning; Stress and threat inductions

**Agent goal:**

- Prediction: Predicting which colored shape (CS+ versus CS-) is followed by an electric shock, first during Pavlovian conditioning and then across the 70 decision trials whose contingencies reverse at trial 35.
- Action / policy: Selecting, on each of 70 trials, the cue with the lower probability of shock, under competition between the Pavlovian and instrumental controllers.

**Partner type:** none (No social counterpart; direct experience of shock only.)

**Setting:** lab

**Stimuli:** Colored geometric shapes (yellow and blue), electric shocks (aversive US)

### Main results and effect sizes

- Main Results:
- Transfer of Pavlovian conditioning to decision making: Change group had decreased probability of optimal choice relative to No Change group (β = −1.28, SE = 0.34, z = −3.81, 95% CI [−1.94, −0.62])
- Reversal of transfer effect after contingency switch (Group × Reversal interaction: χ²(1) = 6.86, p = 0.009)
- Simple effects contrast Change > No Change in Reversal phase (β = 0.62, SE = 0.34, z = 1.86, 95% CI [−0.033, 1.29])
- Successful threat conditioning confirmed by SCR (CS+ > CS−, t(38) = 2.33)

**Effect sizes:**

- β = −1.28 (transfer effect); Cohen's d = 0.93 (from power analysis based on prior study, ref. 3)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (electric shock) [non-social] |
| Target type | world (cue-outcome contingency) [non-social] |
| Target content | stimulus (CS+/CS- threat value) [non-social] |

## Algorithmic level

**Winning model:** Competing systems model (Pavlovian + Instrumental RW controllers; 3 params: α, β, ω)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (Pavlovian-Instrumental Transfer)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate, shared between Pavlovian and Instrumental controllers): M = 0.46 (SD = 0.35)
- β (inverse temperature / softmax temperature, 0 < β ≤ 1): M = 0.28 (SD = 0.35)
- ω [S] (Pavlovian weight, relative influence of Pavlovian controller on choice, 0 ≤ ω ≤ 1): M = 0.49 (not significantly different from 0.5)

**Update rule (LLM generated):**

$$
V_i^{Pavlovian}(t+1) = V_i^{Pavlovian}(t) + \alpha (R(t) - V_i^{Pavlovian}(t)); Q_i^{Instrumental}(t+1) = Q_i^{Instrumental}(t) + \alpha (R(t) - Q_i^{Instrumental}(t))
$$

**Social parameter(s):** ω (Pavlovian weight) — determines relative influence of Pavlovian vs. instrumental controller on decision making. In Experiment 1 this is not specifically a social parameter but becomes one when Pavlovian learning is acquired socially (Exp. 2).

**Social parameter, fitted value:** ω = 0.49

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Competing systems model | Rescorla-Wagner (dual-controller) | 3 | AIC/wAIC |
| One system 1 (same α) | Q-learning (single controller) | 2 | AIC/wAIC |
| One system 2 (different α) | Q-learning (single controller) | 3 | AIC/wAIC |

**Comparison metric:** AIC (summed across participants), wAIC (Akaike weights)

**Fitting method:** Individual-level-fit (MLE per subject, BFGS optimization with 10 random starts)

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

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (type of social threat learning (Pavlovian / observational / instructed conditioning) and No Change vs Change contingency between conditioning and decision blocks)

**Field of study:** Neuroscience

**Method:** Behavioral (skin conductance + choice behavior)

**Population:** healthy adults (M=26.7)

**Sample size:** N = 40 (Experiment 1); 69% female across all experiments; mean age = 26.7

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The estimated Pavlovian weight omega was similar (~0.5) across Pavlovian and observational experiments, whereas instructed threat was best explained by a prior-on-instrumental-values model, indicating distinct computational mechanisms by learning type.)

**Code / repository:** [https://osf.io/xfe72/](https://osf.io/xfe72/)

**Limitations (from the paper):**

- Although both relationships are meaningful, their robustness, given the large number of predictors, and importance are unknown and requires future investigation"
- "characterizing the role of [the amygdala] in the transfer of social learning to decision making is an important goal for future research"
- sample sizes based on prior effect sizes that may be inflated.

**Future directions (from the paper):**

- Whereas the competing systems model suggests that Pavlovian counterconditioning or extinction is needed for overcoming the bias elicited by observational threat learning, the prior model implies that sufficient divergent instrumental experience is enough for overcoming the influence of instruction on decision making. Evaluating such predictions is an important goal for future research.
- Characterizing the role of this brain region [the amygdala] in the transfer of social learning to decision making is an important goal for future research.
- It is likely that different patterns of connectivity in overlapping neural networks, or multivariate response patterns, underpin the difference between observational and instructed threat learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source+target |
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

Study ID `a82c908cc2a2d6222_s1` · [Open this study on the review website](../index.html#paper/lindstrom2019a)
