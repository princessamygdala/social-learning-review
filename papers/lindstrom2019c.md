# Lindström et al. (2019), Study 3 of 3

**Social threat learning transfers to decision making in humans**

Lindström, B., Golkar, A., Jangard, S., Tobler, P. N., & Olsson, A. (2019). Social threat learning transfers to decision making in humans. *Proceedings of the National Academy of Sciences*, *116*(10), 4732–4737. https://doi.org/10.1073/pnas.1810180116

2019 · peer-reviewed journal · [DOI: 10.1073/pnas.1810180116](https://doi.org/10.1073/pnas.1810180116) · [code/repository](https://osf.io/xfe72/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](lindstrom2019a.md) · [Study 2](lindstrom2019b.md) · Study 3

Tags: code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Being told that a cue is dangerous produced interference of similar size, but it operated differently: instruction set an initial expectation that subsequent experience then revised, rather than establishing a defensive response competing with instrumental control. Words and observation deliver comparable behavioral consequences through distinguishable routes.

**Research question (LLM generated):** Whether threat conveyed by verbal instruction affects later decisions in the same way as threat learned by experience or observation.

**Study focus (LLM generated):** Instructed threat learning transfer to decision making

**Task description:** Participants were verbally instructed that one cue (CS+) would be paired with shocks and another (CS-) would not, with instructions repeated before each trial. They never saw the actual CS cues during conditioning (only control stimuli). They then made 70 binary choices between these cues with probabilistic shock punishment; contingencies reversed after 35 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (experimenter); verbal instruction about threat contingencies |
| Target (learns about) | World; cue-outcome threat contingencies for self |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, ρ (prior strength) |
| θ, social parameter | ρ |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), single social source (experimenter providing instructions). Half assigned to No Change group, half to Change group.

**Agent constellation:** Dyadic-observation [medium confidence] (Information comes from a single social source (the experimenter, via repeated verbal instruction) rather than an observed demonstrator's behavior; there is no live back-and-forth exchange. No category exactly captures 'instructed learning from a single source, ' so this is coded as the closest analog to dyadic-observation (single social source, no reciprocal exchange) rather than Individual, since the paper explicitly treats verbal instruction as one of two parallel forms of social threat transmission (paired with study 2's video observation).)

**Topic (LLM generated):** Advice, instruction and communicated information; Affective, moral and prosocial learning; Modulators and contexts of learning; Uncertainty and change; Instruction and teaching; Social threat and fear; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which cue is followed by shock, initially from the verbal instruction alone and then from the participant's own outcomes across 70 choices with a mid-block reversal.
- Action / policy: Choosing the cue with the lower shock probability on each of 70 trials, with instructed values acting as a prior on the instrumental action values at the outset.

**Partner type:** human (The experimenter, who verbally instructed which cue would be followed by shocks; the instruction was additionally displayed for 1 s before each trial to prevent extinction.)

**Setting:** lab

**Stimuli:** Colored geometric shapes (yellow and blue), verbal/text instructions about threat contingencies, control stimuli (red and green triangles during conditioning), electric shocks during decision phase

### Main results and effect sizes

- Main Results:
- Transfer of instructed threat learning to decision making (β = −1.56, SE = 0.32, z = −4.85, 95% CI [−2.19, −0.93])
- Reversal of transfer (Group × Reversal: χ²(1) = 19.6, p < 0.0001)
- Magnitude comparable to Experiment 2 (Group × Reversal × Experiment: χ²(1) = 0.22, p = 0.64)
- Winning model: Prior model (instruction as prior on instrumental Q-values), wAIC = ~1.0
- This is distinct from the Competing systems model that won for observational learning
- Replicated in Experiment 3B (Prior model best: wAIC(Prior) = 1)
- Experiment 3C (instruction + shocks combined) also showed transfer (β = −0.88, SE = 0.38, z = −2.31) and reversal (χ²(1) = 8.1, p = 0.004), with Prior model winning (wAIC ~ 1)
- ρ parameter (prior strength) significantly lower in Exp 3B (M = 0.33) than Exp 3 (M = 0.75), t(63.17) = −3.0

**Effect sizes:**

- β = −1.56 (transfer); ρ M = 0.75 (prior strength, Exp 3); ρ M = 0.33 (prior strength, Exp 3B)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (experimenter providing verbal instruction) [social] |
| Source content | state (communicated threat contingency — verbal information about cue-shock association) [social] |
| Target type | world (cue-outcome threat contingency) [non-social] |
| Target content | stimulus (CS+/CS- threat value for self) [non-social] |

## Algorithmic level

**Winning model:** Prior model (instruction sets initial Q-values; Q_CS+(t=1) = −ρN, Q_CS−(t=1) = ρN; 3 params: α, β, ρ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning

**Class:** Prediction error learning with instruction-based initialization

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): fitted individually (mean not reported separately for Prior model in Exp 3)
- β (softmax temperature): fitted individually
- ρ [S] (prior strength — how strongly instruction determines initial Q-values, 0 ≤ ρ ≤ 1): M = 0.75 (Exp 3); M = 0.33 (Exp 3B)

**Update rule (LLM generated):**

$$
Q_i^{Instrumental}(t+1) = Q_i^{Instrumental}(t) + \alpha (R(t) - Q_i^{Instrumental}(t))
$$

**Social term (LLM generated):**

```text
Q_CS+(t = 1) = −ρN and Q_CS−(t = 1) = ρN, 'where ρ (0 ≤ ρ ≤ 1) is a free parameter and N the number of trials (= 70) in the decision-making block' (SI Appendix, 'Additional details about the Prior - model', p. 15)
```

**Social parameter(s):** ρ (prior strength) [S] — determines how strongly verbal threat instruction sets the initial instrumental action values at the outset of decision making. Higher ρ means stronger influence of social instruction on subsequent choices.

**Social parameter, fitted value:** ρ = 0.75

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Competing systems model | Rescorla-Wagner (dual-controller) | 3 | AIC/wAIC |
| Prior model | Q-learning with instruction prior | 3 | AIC/wAIC |
| Confirmation bias | RL with biased updating | not specified | wAIC |
| IL-D (Instructed learning D) | RL with instructed bonus | not specified | wAIC |
| Outcome bonus | RL with outcome bonus | not specified | wAIC |

**Comparison metric:** AIC/wAIC; additionally Bayesian random effects model comparison (exceedance probability) using both AIC and BIC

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

**Method:** Behavioral (choice behavior)

**Population:** healthy adults (M=25.)

**Sample size:** N = 40 (Experiment 3); mean age = 25. Control experiments: Exp 3B N = 40 (18 women, mean age = 26); Exp 3C N = 40 (25 women, mean age = 24.9); Exp 4 (baseline) N = 25 (18 women, mean age = 27).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The estimated Pavlovian weight omega was similar (~0.5) across Pavlovian and observational experiments, whereas instructed threat was best explained by a prior-on-instrumental-values model, indicating distinct computational mechanisms by learning type.)

**Code / repository:** [https://osf.io/xfe72/](https://osf.io/xfe72/)

**Limitations (from the paper):**

- Evaluating such predictions is an important goal for future research" (re: whether Pavlovian counterconditioning vs. divergent instrumental experience differentially overcome observational vs. instructed bias)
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

Study ID `a82c908cc2a2d6222_s3` · [Open this study on the review website](../index.html#paper/lindstrom2019c)
