# Lindström & Olsson (2015), Study 1 of 4

**Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans**

Lindström, B., & Olsson, A. (2015). Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans. *Journal of Experimental Psychology: General*, *144*(3), 688-703. http://dx.doi.org/10.1037/xge0000071

2015 · peer-reviewed journal · [DOI: 10.1037/xge0000071](https://doi.org/10.1037/xge0000071)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](lindstrom2015f.md) · [Study 3](lindstrom2015g.md) · [Study 4](lindstrom2015h.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Copying under threat is self-reinforcing: because the copied action is followed by the absence of the feared outcome, that absence acts as a reward and locks in the behavior even though the copied action never actually prevented anything. This offers a mechanism by which protective behaviors can become entrenched without ever being tested.

**Research question (LLM generated):** Why people copy another person's choice faithfully when the threat of harm is present and no information about outcomes is available.

**Study focus (LLM generated):** Social avoidance learning; faithful copying of a demonstrator's choice under threat of punishment (rewarding punishment omission)

**Task description:** Wearing shock electrodes calibrated to be 'uncomfortable but not painful', participants observed a computer-controlled demonstrator (presented as a previous participant) choose the same one of two abstract fractals on all 20 observation trials without seeing any consequences, then made 20 choices themselves believing shocks could follow their choices. No shock was ever delivered regardless of choice, so every choice was followed by punishment omission.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed action choices (no outcome information visible). |
| Target (learns about) | World; which action to select to avoid punishment. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_I (individual learning rate), alpha_O (social/observational learning rate), Omega (psychological impact of punishment omission; also scales the softmax) |
| θ, social parameter | alpha_O |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single demonstrator (computerized in Exp 1-3; real prior participant in Exp 4). Experiment 4: multi-agent transmission chain (5 generations x 10 chains, N=50).

**Agent constellation:** Dyadic-observation [medium confidence] (Manifest bundles Experiments 1-4 into a single study entry. The core paradigm across Experiments 1-3 (and the demonstrator phase of Experiment 4) is passive observation of ONE demonstrator's choices (computerized in Exp 1-3, a real prior participant in Exp 4) with no live exchange back, which is why Dyadic-observation was chosen as the representative code. However, Experiment 4 additionally implements a multi-generation transmission chain (5 generations x 10 chains, N=50) across real participants, which structurally matches the spec's Cascade category (sequential chain of transmission across >=3 agents in fixed order); this nuance could not be captured by a single code since only one study_id was provided for the whole paper.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Imitation; Copy strategies; Social threat and fear

**Agent goal:**

- Evaluation: Assigning and updating an action value for each of the two fractals: the observed action gains value through the social learning rate, and the chosen action is then reinforced by the internal reward of avoiding a threatened shock (rewarding punishment omission).
- Action / policy: Choosing which of the two abstract fractals to select on each of 20 choice trials so as to avoid an electric shock.

**Partner type:** artificial (A computer-controlled 'Demonstrator' that chose option A on all 20 observation trials; participants were told it was a previous participant in the experiment. Coded artificial per the rule that the actual counterpart, not the framing, decides.)

**Setting:** lab

**Stimuli:** Abstract fractals (red/green color hue), mild electric shocks (100 ms DC-pulse), "\$" symbol for reward condition (Exp 2).

**Keywords:** Social learning, reinforcement learning, punishment, avoidance, traditions

### Main results and effect sizes

- Experiment 1 (N = 25) tested the paper's first prediction, that people faithfully copy others under threat of punishment even when no punishment is ever delivered: participants watched a computerized demonstrator choose option A on all 20 observation trials, believing their own choices risked mild electric shock, and then chose freely for 20 trials
- Social influence was strong (logistic random-effects regression against 0.5: beta = 3.66, SE = 1.14, p = .001, 95% CI [1.46, 5.89]), with a large majority choosing A on every trial
- The reinforcement-learning model in which successfully avoiding a possible punishment is itself rewarding (rewarding punishment omission) reproduced the empirical choice probabilities, and its parameters correlated with individual behavior in the predicted directions: stronger punishment-omission reinforcement (lower omega, r(23) = -0.49, p = .012) and a higher social learning rate (r(23) = 0.59, p = .002) each predicted more consistent copying
- A model-independent check confirmed the reinforcement mechanism: the choice on trial t was strongly predicted by the choice on t-1 (beta = 7.94, SE = 1.36, z = 5.86), and the very first free choice determined the rest (P(A on trial 2 | A on trial 1) = 1, versus 0.2 following B)
- In interviews, participants said they had wanted to try the other option but had not dared risk punishment, which is the subjective counterpart of the modeled mechanism

**Effect sizes:**

- logistic random-effects regression against 0.5: beta = 3.66, SE = 1.14, p = .001, 95% CI [1.46, 5.89]; lower omega, r(23) = -0.49, p = .012; r(23) = 0.59, p = .002; beta = 7.94, SE = 1.36, z = 5.86

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (observed action choices between two options) [social] |
| Target type | world (which action is safe vs. punished) [non-social] |
| Target content | action/policy (which action to choose to avoid punishment) [non-social] |

## Algorithmic level

**Winning model:** Individual-level RL combining behavior copying and rewarding punishment omission: Q(t+1) = Q(t) + alpha_I x delta(t) with delta(t) = R(t) - Q(t) for own experience, and Q(t+1) = Q(t) + alpha_O x delta(t) with delta(t) = 1 - Q(t) for observed demonstrator choices; fitted per participant by maximum-likelihood optimization. Estimated omission/punishment-value parameter and alpha_O correlated with individual P(A) (r(23) = -0.49 and 0.59).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_I (individual/asocial learning rate): regulates sensitivity to prediction errors from own experience. [Fitted values reported in Supplemental Table 1, not accessible.]
- alpha_O [S] (social/observational learning rate): regulates how strongly observed actions of demonstrator affect expected action values. [Fitted values reported in Supplemental Table 1, not accessible.]
- gamma (inverse temperature / RPO sensitivity): scales reinforcement value of successfully avoiding punishment; lower values = stronger RPO influence, more exploitative behavior. [Fitted values reported in Supplemental Table 1, not accessible.]

**Update rule (LLM generated):**

$$
Q_i(t + 1) = Q_i(t) + \alpha I * \delta (t)
$$

**Social term (LLM generated):**

```text
Observational learning: Q_i(t + 1) = Q_i(t) + αO * δ(t) (Eq. 3); δ(t) = 1 − Q_i(t) (Eq. 4) (Appendix, p. 703): the observed action of the Demonstrator is assumed to have a positive action value R = 1, scaled by the social learning rate αO
```

**Social parameter(s):** alpha_O [S]: social learning rate determining the strength of behavior copying from the demonstrator's observed actions.

**Social parameter, fitted value:** alpha_O

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL with BC + RPO (individual-level model) | Rescorla-Wagner | 3 | MLE |

**Comparison metric:** MLE (maximum-likelihood estimation for individual parameter fitting); no formal model comparison between competing models reported.

**Fitting method:** individual-level-fit (maximum-likelihood optimization, fit individually to each participant's trial-by-trial choices)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (task condition across 4 experiments: punishment omission, reward omission, random (p=.5) shock punishment, and transmission-chain with observation then choice phase under threat of punishment)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 25 (18 women), Karolinska Institutet volunteers; no participant took part in more than one experiment.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (An individual-level RL model (behavior copying + rewarding punishment omission) was fit by MLE to each participant's trial-by-trial choices to describe/validate the copying behavior; params were not compared across conditions as an outcome (the experimental effect was tested via GLMM on P(A), and the parameter interplay was explored in separate agent-based simulations).)

**Code / repository:** not reported

**Limitations (from the paper):**

- The experimental investigation is limited to a specific timescale (brief) and a punishment currency (electric shocks)
- the discrepancy between theoretical scope and experimental investigations is acknowledged
- the model represents the simplest computational implementation and alternative representational accounts (model-based RL) could produce identical behavioral predictions
- the agent-based model did not include heritable traits or strategic interaction
- network-based transmission biases were not modeled
- the focus on direct observation excludes verbal/symbolic social learning
- results may not generalize to situations with external rewards.

**Future directions (from the paper):**

- clarify psychological representation of threat of punishment
- explore how blame/reward contribute to strategic social interactions
- verify/generalize model assumptions (verbal/symbolic vs observation)
- network-based transmission biases by demonstrator identity / network structure
- how general findings are across timescales and punishment currencies
- explore avoidance traditions in more complex environments (>2 actions)

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence -- mean fitted values referenced in Supplemental Table 1 which is not accessible from the main text
- winning_model formula: HIGH confidence -- equations explicitly provided in the Appendix (Equations 1-5)
- wc_guidelines Rule 8: MEDIUM confidence -- qualitative model validation performed but no formal posterior predictive check
- learning_mode target_type: MEDIUM confidence -- categorized as "world" (which action is safe) but could also be interpreted as learning about the demonstrator's policy; the paper frames it as learning which action avoids punishment rather than learning about the demonstrator per se

---

Study ID `ad3e6a3d753e0ec06_s1` · [Open this study on the review website](../index.html#paper/lindstrom2015e)
