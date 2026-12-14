# Selbing et al. (2014)

**Demonstrator skill modulates observational aversive learning**

Selbing, I., Lindström, B., & Olsson, A. (2014). Demonstrator skill modulates observational aversive learning. *Cognition*, *133*, 128–139. https://doi.org/10.1016/j.cognition.2014.06.010

2014 · peer-reviewed journal · [DOI: 10.1016/j.cognition.2014.06.010](https://doi.org/10.1016/j.cognition.2014.06.010)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When only the demonstrator's choices were visible, copying was calibrated to the demonstrator's skill and grew with experience of a competent one; when outcomes were also visible, learning proceeded from those outcomes instead. Observers select between imitation and vicarious outcome learning depending on what is observable and on how good the model appears to be, rather than imitating indiscriminately.

**Research question (LLM generated):** Whether observers adjust how much they copy a demonstrator's choices, as opposed to learning from the demonstrator's outcomes, according to how skilled the demonstrator is.

**Study focus (LLM generated):** Observational avoidance learning -- how demonstrator skill modulates observational learning from choices vs. consequences in an aversive domain

**Task description:** Participants performed a probabilistic two-choice task where they learned to minimize electric shocks by selecting the less-punished stimulus from pairs of abstract fractals. In addition to individual learning, participants observed a demonstrator (skilled or unskilled) performing the same task under three conditions: no observation, choice observation only, or choice-and-consequence observation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); demonstrator's choices and consequences (shock/no-shock outcomes) |
| Target (learns about) | World; stimulus-outcome contingencies (which choice minimizes shock probability) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_individual, β, α_imitation, α_obs.conseq. |
| θ, social parameter | α_imitation [S] |
| Y, fit to | Choice behavior (binary optimal/suboptimal choices) |

## Computational level

**Players:** Single agent (participant), single demonstrator target (sex-matched confederate presented as another participant). Two between-subjects groups: SD group (skilled demonstrator, n=20) and UD group (unskilled demonstrator, n=20).

**Agent constellation:** Dyadic-observation (Participant passively observes a skilled or unskilled demonstrator confederate perform the same avoidance-learning task (choice-only or choice-and-consequence observation conditions); the demonstrator does not respond to the participant, a classic observational/vicarious learning design.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Mentalizing and social inference; Observational learning; Copy strategies; Social threat and fear; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting which of the two fractals in a pair is more likely to be followed by an electric shock.
- Inference: Inferring the demonstrator's skill (whether their choices track the underlying choice-consequence contingency) from their observed choices and outcomes, with no explicit information about skill level given.
- Action / policy: Choosing the stimulus that minimizes shock probability, and how far to weight imitation of the demonstrator's choice against own experienced outcomes.

**Partner type:** artificial (The demonstrator was introduced as a sex-matched confederate performing the same task, but demonstrator choices were pre-programmed: fast learning to a high performance level (SD group) or random choices throughout (UD group).)

**Setting:** lab

**Stimuli:** Abstract fractals (180x180 px), electric shocks (100ms DC-pulse, primary reinforcer), shock/no-shock symbols, participant and confederate photos

**Keywords:** Observational learning, Avoidance, Skill, Reinforcement learning

### Main results and effect sizes

- Main effect of Observational Learning Condition on performance (χ²(2) = 21.03, p < .001)- Group x Observational Learning Condition interaction (χ²(2) = 8.00, p = .02) -- SD group performed better than UD group during Choice Observation (β = 0.50, SE = 0.24, z = 2.11)- Group x Observational Learning Condition x Block interaction on performance (χ²(2) = 7.51, p = .02) -- SD group increased performance over blocks during Choice Observation (β = 0.67, SE = 0.13, z = 5.06)- Main effect of Group on Imitation (χ²(1) = 101.69, p < .001; β = 1.24, SE = 0.12, z = 10.08)- Group x Observational Learning Condition x Block interaction on imitation (χ²(1) = 4.39, p = .04) -- SD group increased imitation over blocks during Choice Observation (β = 0.57, SE = 0.14, z = 3.94)- CHCO.S winning model predicted ~68% of choices (69% SD, 67% UD)- Between-group difference in fitted imitation rate (t(27.34) = 2.24, p = .03) -- SD group higher- Block x Group interaction for imitation rate parameter (F(1) = 15.14, p < .001) -- imitation rate increased from first to last block for SD group (paired t(19) = 3.81, p < .01, mean increase = 0.20)

**Effect sizes:**

- Effect sizes reported as regression coefficients (β, SE, z) from logistic mixed models and t-tests; no standardized effect sizes (Cohen's d, η²) reported

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (demonstrator's choices) and outcome (consequences of demonstrator's choices -- shock/no shock) [social] |
| Target type | world (stimulus-outcome contingencies) [non-social] |
| Target content | outcome (which choice minimizes shock probability) [non-social] |

## Algorithmic level

**Winning model:** CHCO.S -- Q-learning with separated observational learning: uses observation of consequences only during Choice-Consequence Observation and imitation only during Choice Observation. 4 free params: α_individual, β, α_imitation, α_obs.conseq.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with observational extension)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Mean fitted values for α_individual, β, α_obs.conseq. not reported

**Update rule (LLM generated):**

$$
Q_{selectedchoice}(t+1) = Q_{selectedchoice}(t) + \alpha _{individual} \times  \delta _{consequence}
$$

**Social term (LLM generated):**

```text
Observation of consequences: δ_obs.conseq. = consequence_obs(t) − Q_obs.choice(t) (Eq. A.7); Q_obs.choice(t+0.5) = Q_obs.choice(t) + α_obs.conseq. × δ_obs.conseq. (Eq. A.8). Observation of choices: δ_obs.choice = 1 − q_obs.choice (Eq. A.4); p_obs.choice(t+0.5) = q_obs.choice(t) + α_imitation × δ_obs.choice (Eq. A.5); p_unobs.choice(t+0.5) = 1 − q_obs.choice(t+0.5) (Eq. A.6) (Appendix A.1.2, p. 136-137). CHCO.S applies A.4-A.6 in the Choice Observation condition and A.7-A.8 in the Choice-Consequence Observation condition
```

**Social parameter(s):** α_imitation [S] -- rate at which participant imitates demonstrator's choices; α_obs.conseq. [S] -- rate at which participant updates action values from observing demonstrator's consequences

**Social parameter, fitted value:** α_imitation [S]

### Model comparison

- | Model | Family | n_params | Metric |
- |

**Comparison metric:** AIC weights (wAIC) -- calculated per participant, compared via mean, SD, mean rank order, and number of wins across participants

**Fitting method:** Individual-level fit; parameters fitted per participant over all trials by minimizing negative log-likelihood using MLE (mle2 function in R, BFGS optimization, 40 random starts per participant)

**Fitted data:** Choice behavior (binary optimal/suboptimal choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A -- no neuroimaging

**Key regions:** N/A -- no neuroimaging

### Peak coordinates (MNI)

N/A -- no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (demonstrator skill (skilled vs unskilled demonstrator, between groups) crossed with observational learning condition (no observation / choice only / choice+consequence))

**Field of study:** Psychology

**Method:** Behavioral

**Population:** healthy adults (M=23.85)

**Sample size:** N = 40 (after excluding 2 for below-chance performance from initial 42); SD group n = 20 (13 women, mean age = 23.85, SD = 5.76), UD group n = 20 (9 women, mean age = 25.00, SD = 5.37)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Between-group comparison of the winning model's fitted parameters showed the skilled-demonstrator group had a significantly higher imitation rate than the unskilled group, and temporally-changing models showed the imitation rate increased over blocks only for the skilled-demonstrator group, linking the skill manipulation specifically to learning from observed choices.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: inability to determine the mechanism by which demonstrator skill modulates observational learning (learning the value of imitation vs. skill tracking -- neither supplementary model improved fit)
- cannot conclude from definition of imitation used whether increased imitation reflects copying of demonstrator choices or convergence of two agents learning the same task
- suggest fMRI would be needed to investigate neural mechanisms
- note that some UD group participants continued to imitate random behavior even after several blocks, warranting further investigation.

**Future directions (from the paper):**

- Some participants in the UD group might imitate the demonstrator's random behavior even after observing the demonstrator's choices and consequences for several blocks. This inclination to imitate random behavior deserves further investigation.
- A possible route for a more detailed understanding of how learning is modulated could be to investigate the effects of demonstrator skill on neural activity. For example, by combining RL-modeling and fMRI it would be possible to investigate how demonstrator skill affects the choice prediction error signal in the dorsolateral prefrontal cortex.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

---

Study ID `aaf5da550579ef6f7_s1` · [Open this study on the review website](../index.html#paper/selbing2014a)
