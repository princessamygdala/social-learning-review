# Zhang (2018)

**Behavioral and neurocomputational foundations of social influence in human decision-making**

Zhang, L. (2018). *Behavioral and neurocomputational foundations of social influence in human decision-making* (Doctoral dissertation, Universität Hamburg). Universitätsklinikum Hamburg-Eppendorf, Institut für Systemische Neurowissenschaften.

2018 · thesis (doctoral dissertation)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Being told that the other agents are expert increases how readily people abandon their own choice when the agents disagree with them, but it does not change the confidence they place in that choice and does not improve accuracy. Influence in this setting works as an immediate pull from disagreement rather than as learning from the others' track record, so social influence can move behavior without making it better informed.

**Research question (LLM generated):** Whether beliefs about how competent other agents are change how much their choices sway a person's own decisions during reversal learning.

**Study focus (LLM generated):** Expectation-biased social influence learning; how expectations about computer agents' expertise bias social influence in goal-directed learning.

**Task description:** Participants performed a probabilistic reversal learning task with 4 computer agents (framed as either intelligent or unintelligent), making initial choices and bets, observing agents' choices simultaneously, then adjusting choice and bet before receiving outcome feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes); group (4 computer agents; instantaneous choices only -- no observational learning from outcomes) |
| Target (learns about) | World; stimulus-reward contingencies |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (learning rate), β(V_self), switch bias, β(V_chn − V_unchn) [2nd choice], β(w.N_against) [2nd choice], bet bias, β(V_chn − V_unchn) [bet], β(w.N_with) [bet change], β(w.N_against) [bet change], τ (ordered-logit threshold) |
| θ, social parameter | beta |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 computer agents; between-group: intelligent vs unintelligent framing). Not genuine multi-agent -- agents are replayed human choice sequences.

**Agent constellation:** Group (Participant plays the same probabilistic reversal-learning/betting task with 4 simulated computer agents (real co-players replaced by computer agents framed as either using an 'intelligent' learning algorithm or 'unintelligent' random choices), whose choices/outcomes are revealed simultaneously each round. Agents are not live/responsive co-players, but the task structure exposes the learner to multiple (4) others at once without any network or hierarchy structure, closest to Group.)

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Conformity and majority influence; Source credibility and expertise; Social cue integration; Individual versus social learning trade-off; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of two abstract fractals is currently the rewarded option under reversing contingencies.
- Evaluation: Valuing each fractal by integrating own reward history with the four agents' revealed choices, and expressing confidence in that value as a wager (bet 1-3).
- Action / policy: Deciding whether to switch the initial choice and whether to raise or lower the bet after seeing the agents' choices.

**Partner type:** artificial (Four on-screen computer agents; choice sequences were replayed from a subset of participants in the main study but were framed to participants as either intelligent learning algorithms or random-choosing programs.)

**Setting:** lab

**Stimuli:** Abstract fractals (2 options), computer icons, binary reward feedback (win/loss of 20 cents multiplied by bet), confidence bets (1, 2, or 3).

### Main results and effect sizes

- Main Results:
- Direction main effect on choice switch probability (F(1,74) = 68.05, p < 0.0001)
- Coherence main effect on choice switch probability (F(1,199) = 49.13, p < 0.0001)
- No group main effect on choice switch probability (F(1,66) = 0.148, p = 0.702)
- Group x direction interaction on choice switch (F(1,74) = 6.55, p = 0.013)
- Direction x coherence interaction significant only for intelligent computers (F(1,144) = 4.16, p = 0.043), not unintelligent (F(1,116) = 0.003, p = 0.98)
- Expectation did NOT improve learning: no type (1st vs 2nd choice) main effect on accuracy
- Direction main effect on bet difference (F(1,144) = 71.55, p < 0.0001)
- No group x direction interaction on bet difference -- expectation shifts choice but not bet
- M2b (fictitious RL + instantaneous social influence) wins in both groups
- beta(w.N_against): intelligent group mean = 3.23, 95% HDI [2.37, 4.04]; unintelligent group mean = 1.42, 95% HDI [0.36, 2.34]
- Between-group difference in beta(w.N_against): mean diff = 1.81, 95% HDI [0.62, 3.13]
- No observational learning effect in either group (M6a, M6b did not converge)

**Effect sizes:**

- No standardized effect sizes (Cohen's d, etc.) reported for behavioral results; only F-statistics and correlations

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/punishment) [non-social] |
| Target type | world (stimulus-reward contingencies) [non-social] |
| Target content | stimulus (which option is currently better) [non-social] |

## Algorithmic level

**Winning model:** M2b: Fictitious-update RL with instantaneous social influence (no observational learning component). "RW fictitious + instantaneous SI

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- eta (learning rate)
- beta(V_self): weight of own value on 1st choice
- switch bias
- beta(V_chn - V_unchn): value difference effect on 2nd choice
- beta(w.N_against) [S]: effect of dissenting social info on switch (intelligent: mean 3.23; unintelligent: mean 1.42)
- beta(bet bias), beta(V_chn - V_unchn, bet), beta(w.N_with) [S], beta(w.N_against, bet) [S], tau

**Update rule (LLM generated):**

$$
V^{chn}_t = V^{chn}_{t-1} + \eta  \delta ^{chn}_{t-1}; \delta ^{chn}_{t-1} = R_{t-1} - V^{chn}_{t-1}; V^{unchn}_t = V^{unchn}_{t-1} + \eta  \delta ^{unchn}_{t-1}; \delta ^{unchn}_{t-1} = -R_{t-1} - V^{unchn}_{t-1}
$$

**Social term (LLM generated):**

```text
V_t(switch) = β_bias + β_vdiff (V^chn_t − V^unchn_t) + β_against w.N_against (Eq. 3.8, Chapter 3, p. 37), where w.N_against is the preference-weighted number of co-players choosing against the participant's 1st choice, normalized to [0,1]
```

**Social parameter(s):** beta(w.N_against) [S] -- instantaneous social influence on choice switching; significantly larger in intelligent computer condition.

**Social parameter, fitted value:** beta

### Model comparison

- M1a: Simple RL. Family: RW. Metric: LOOIC
- M1b: RL + fictitious update. Family: RW. Metric: LOOIC
- M2a: M1a + instantaneous SI. Family: RW. Metric: LOOIC
- M2b: M1b + instantaneous SI. Family: RW. Metric: LOOIC (WINNER in both groups)
- M3: M2b + OL (others' RL update). Family: RW. Metric: LOOIC
- M4: M2b + OL (others' action preference). Family: RW. Metric: LOOIC
- M5: M2b + OL (others' current reward). Family: RW. Metric: LOOIC
- M6a, M6b: Did not converge -- excluded

**Comparison metric:** LOOIC

**Fitting method:** individual-level-fit (hierarchical Bayesian analysis; Stan/HMC)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (real-time multiplayer social influence in a probabilistic reversal-learning task (group opinion direction with/against own choice and coherence 2:2/3:1/4:0); follow-up framing of computer agents as intelligent vs unintelligent)

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults (19–34)

**Sample size:** Study 2: N = 65 (34 females; mean age 23.21 +/- 3.44; range 19-34); experimental group (intelligent computers) N = 36 (19 females), control group (unintelligent computers) N = 29 (15 females). 9 excluded for non-responding.

**Publication type:** thesis (doctoral dissertation)

**Preregistered:** Not reported

**Role of modeling:** characterization (Model comparison (LOOIC) favored models combining instantaneous social influence with observational learning in the main study (M6b), whereas in the follow-up both agent-framing groups were best fit by a simpler model with social influence but no observational-learning component.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note: observational learning models did not converge for computer agent data so could not be formally tested
- social information from even "intelligent" computers was weaker than from real humans, consistent with human vs computer partner differences in prior literature
- the current study only examined behavioral patterns, no neural data.

**Future directions (from the paper):**

- One solution is to apply brain stimulation (e.g., TMS) over the rTPJ and assess whether downregulating the neural activity in the rTPJ disrupts the integration of social information into individual's own decision-making process.
- Another approach that helps to establish the causal account, at least at the neural level, is the dynamic causal modeling (DCM), as it overcomes the shortcomings of correlational approaches.
- The payoff structure in the current thesis is independent of group coherence
- both cooperation and competition scenarios are worth investigating in future work.
- Applying multivariate analysis, especially multivariate pattern analysis (MVPA), may provide more insightful information than the univariate analysis used in the current thesis.
- The current thesis may shed light on computational psychiatry, being beneficial to better understand psychiatric illnesses associated with maladaptive social behavior, especially PTSD and autism spectrum disorder.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `ad89fe63f862d25cb_s2` · [Open this study on the review website](../index.html#paper/zhang2018a)
