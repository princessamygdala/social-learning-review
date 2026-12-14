# Lindström et al. (2015), Study 3 of 4

**Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans**

Lindström, B., & Olsson, A. (2015). Mechanisms of social avoidance learning can explain the emergence of adaptive and arbitrary behavioral traditions in humans. *Journal of Experimental Psychology: General*, *144*(3), 688-703. http://dx.doi.org/10.1037/xge0000071

2015 · peer-reviewed journal · [DOI: 10.1037/xge0000071](https://doi.org/10.1037/xge0000071)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](lindstrom2015e.md) · [Study 2](lindstrom2015f.md) · Study 3 · [Study 4](lindstrom2015h.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Copying persisted even when the demonstrated action was punished on half of the occasions, though more weakly, showing that direct negative experience only partly counteracts what was learned by observation. Socially acquired avoidance is therefore resistant, but not immune, to disconfirming firsthand evidence.

**Research question (LLM generated):** Whether copying survives when the copied action is in fact sometimes punished.

**Study focus (LLM generated):** Social avoidance learning under actually delivered probabilistic punishment; competition between observational copying and direct aversive experience

**Task description:** Identical to Experiment 1 (shock electrodes, computerized demonstrator choosing the same fractal on all 20 observation trials) except that during the participant's own 20 choice trials each choice was actually punished with an electric shock with probability .5. Social influence was still significant but weaker, and choices showed a strong stay-if-unpunished / switch-if-punished pattern.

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

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Imitation; Individual versus social learning trade-off; Social threat and fear

**Agent goal:**

- Prediction: Predicting whether the chosen fractal will be followed by an electric shock; experienced shocks generate prediction errors that produce a strong stay-if-unpunished, switch-if-punished pattern.
- Evaluation: Updating the action value of each fractal from both the observed demonstrator choice and the participant's own experienced shocks and shock omissions.
- Action / policy: Choosing which fractal to select on each of 20 trials under actually delivered probabilistic punishment.

**Partner type:** artificial (Computer-controlled Demonstrator choosing option A on all 20 observation trials, presented as a previous participant.)

**Setting:** lab

**Stimuli:** Abstract fractals (red/green color hue), mild electric shocks (100 ms DC-pulse), "\$" symbol for reward condition (Exp 2).

**Keywords:** Social learning, reinforcement learning, punishment, avoidance, traditions

### Main results and effect sizes

- Experiment 3 (N = 25) repeated Experiment 1 but delivered actual electric shocks on a random half of trials, so that external punishment and internal punishment-omission reinforcement competed
- Copying persisted and remained above chance (beta = 0.75, SE = 0.28, p = .008, 95% CI [0.2, 1.3]) but was markedly less faithful than under pure omission, as the individual-level model had predicted
- Choices depended both on the previous choice (chi2(1) = 6.48, p = .01) and on its interaction with whether a shock had been received (chi2(1) = 34.33), a strong tendency to repeat unpunished choices and switch away from punished ones
- Notably, the demonstrated action was still preferred on average even though it was actually being punished, which the authors take as an indication of how potent social influence is when the environment is believed to be dangerous

**Effect sizes:**

- beta = 0.75, SE = 0.28, p = .008, 95% CI [0.2, 1.3]; chi2(1) = 6.48, p = .01; chi2(1) = 34.33

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (observed action choices between two options) [social] |
| Target type | world (which action is safe vs. punished) [non-social] |
| Target content | action/policy (which action to choose to avoid punishment) [non-social] |

## Algorithmic level

**Winning model:** Same individual-level RL model with behavior copying (alpha_O) and rewarding punishment omission (alpha_I plus the punishment-omission value parameter), fitted per participant by maximum likelihood; model simulations reproduced the reduced but non-zero copying observed here.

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

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N = 25 (17 women); separate sample.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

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

None recorded.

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

Study ID `ad3e6a3d753e0ec06_s3` · [Open this study on the review website](../index.html#paper/lindstrom2015g)
