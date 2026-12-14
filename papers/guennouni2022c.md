# Guennouni (2022), Study 3 of 5

**Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 5**

Guennouni, I. (2022). Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 5.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](guennouni2022a.md) · [Study 2](guennouni2022b.md) · Study 3 · [Study 4](guennouni2022d.md) · [Study 5](guennouni2022e.md)

Tags: online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Coaching people to respond less impulsively to a betrayal kept their cooperation from declining, and raised returns even before the betrayal occurred, but nothing carried over to a different game. Interventions on exchange behavior can work while remaining bound to the setting in which they were trained.

**Research question (LLM generated):** Whether a brief cognitive intervention can stop a single betrayal from collapsing cooperation.

**Study focus (LLM generated):** Cooperation repair; cognitive intervention effects on trust behavior; HMM characterization of behavioral state changes post-intervention

**Task description:** Participants (N=318) played as trustees in two 15-round repeated Trust Games against HMM artificial investor agents, with a pre-programmed defection (very low investment) in each game. Between games, participants received either a cognitive intervention promoting non-impulsive responses to defection, or a control (anagrams). A third phase involved 7 rounds of a Prisoner's Dilemma.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (artificial investor agent); investment behavior as signal of trust/cooperation |
| Target (learns about) | Other (artificial investor agent); latent cooperative state; how to maintain cooperative relationships |
| f, model | hidden Markov or change-point model |
| θ, parameters | μ_s, σ_s (per state, 5 states); β_0, s, s', β_1, s, s' (investment), β_2, s, s' (three-level group contrast) transition coefficients; initial state probabilities |
| θ, social parameter | Latent trustee states |
| Y, fit to | choice behavior (trustee returns as proportion of received investment) |

## Computational level

**Players:** Single agent (participant as trustee), single target (HMM artificial investor agent); also repeated Prisoner's Dilemma against Tit-for-Tat agent

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Punishment and sanctioning; Trust and trustworthiness

**Agent goal:**

- Prediction: Predicting how the investor will respond on subsequent rounds to a punitive versus a generous return after its low investment.
- Inference: Inferring the investor's latent trust state and the meaning of the sudden low investment (a transgression versus noise), and rating the partner on trustworthiness, friendliness, cooperativeness and selfishness at the end of each game.
- Action / policy: Deciding how much of the tripled investment to return after the defection, i.e. whether to retaliate with a low return or to coax the investor back with a high return, and whether to cooperate or defect in the subsequent Prisoner's Dilemma.

**Partner type:** artificial (The investor was in every phase the same artificial agent driven by the three-state HMM of Chapter 3; participants were told they faced a different player in each of the three phases and were debriefed at the end that it had been one computer agent throughout. The repeated Prisoner's Dilemma phase used a Tit-for-Tat agent.)

**Setting:** online

**Stimuli:** Trust game interface (investment/return decisions), emotion self-report grid (valence × arousal), Prisoner's Dilemma payoff matrix, intervention text

### Main results and effect sizes

- Chapter 5 (N = 318) had participants play as trustee in two 15-round repeated Trust Games against hidden-Markov-model investor agents, each containing a pre-programmed defection, with a cognitive intervention promoting non-impulsive reasoning administered between games to half the sample
- The intervention changed how participants responded to the defection: returns rose from the pre-defection to the post-defection trial in the intervention group but not the control group (F(1,314.2) = 26.9), with a main effect of condition (F(1,315.31) = 9.52, p = 0.002)
- Returns tracked the investment received (F(1,9208) = 373.6) and did so differently by condition (F(1,9207) = 45.38), with investment having less influence on returns in the intervention group, and a further interaction of game number, condition and investment (F(1,8988) = 24.6)
- Overall returns were higher in the intervention condition across games (F(1,317) = 8.7, p = 0.003) and higher in the second game than the first (F(1,317) = 8.3, p = 0.003)
- The intervention prevented the erosion of returns that followed defection in the control group: control participants returned less in the second game (delta M = -0.03, 95% CI [-0.05, -0.02], t(316.54) = -4.85) while intervention participants returned more (delta M = 0.02, t(319.69) = 2.34, p = .020), and the drop immediately after the low-investment trial appeared only in the control group (delta M = 0.05, t(318.26) = 3.00, p = .003 for the control; delta M = -0.04, t(317.20) = -5.19 in the opposite direction for the intervention)
- Self-reported emotion tracked the interaction closely, with valence and arousal correlated (r = 0.52) and each correlated with investment (r = 0.47 and r = 0.50), and the defection lowering valence (delta = 0.11, 95% CI [0.05, 0.18], t = 3.72)
- Participants rated the second, defecting player as less cooperative (delta M = 0.42, t(317) = 3.10, p = .002), less trustworthy (delta M = 0.43, t(317) = 3.19, p = .002), less friendly (delta M = 0.40, t(317) = 3.36, p = .001) and more selfish (delta M = -0.36, t(317) = -2.76, p = .006), and intervention participants rated players marginally higher on cooperativeness (p = .052) and lower on selfishness (p = .042)
- Fitting hidden Markov models to the returns across five specifications of the transition function, a five-state model distinguishing pre-manipulation, post-control and post-intervention groups fit best and beat every nested alternative by likelihood ratio test (against post-control-only contrast chi2(40) = 138.82; against post-intervention-only contrast chi2(40) = 265.73; against a pre-versus-post contrast chi2(40) = 125.67), which is the evidence that trustees in the three groups behaved differently rather than the intervention merely shifting everyone
- Differences in the proportion of participants occupying particular latent states were significant across the relevant comparisons (chi2(1) = 8.26, p < 0.01; chi2(1) = 14.70; chi2(1) = 16.08)

**Effect sizes:**

- F(1,314.2) = 26.9; F(1,315.31) = 9.52, p = 0.002; F(1,9208) = 373.6; F(1,9207) = 45.38; F(1,8988) = 24.6; F(1,317) = 8.7, p = 0.003; F(1,317) = 8.3, p = 0.003; delta M = -0.03, 95% CI [-0.05, -0.02], t(316.54) = -4.85; delta M = 0.02, t(319.69) = 2.34, p = .020; delta M = 0.05, t(318.26) = 3.00, p = .003 for the control; delta M = -0.04, t(317.20) = -5.19 in the opposite direction for the intervention; r = 0.52; r = 0.47 and r = 0.50; delta = 0.11, 95% CI [0.05, 0.18], t = 3.72; delta M = 0.42, t(317) = 3.10, p = .002; delta M = 0.43, t(317) = 3.19, p = .002; delta M = 0.40, t(317) = 3.36, p = .001; delta M = -0.36, t(317) = -2.76, p = .006; against post-control-only contrast chi2(40) = 138.82; against post-intervention-only contrast chi2(40) = 265.73; against a pre-versus-post contrast chi2(40) = 125.67; chi2(1) = 8.26, p < 0.01; chi2(1) = 14.70; chi2(1) = 16.08

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (artificial HMM investor agent modeled on human behavior) [social] |
| Source content | action/policy (investment amounts) + outcome (net gains from cooperation) [social] |
| Target type | other (artificial investor) [social] |
| Target content | state (mental state — cooperative intentions / trust level) [social] |

## Algorithmic level

**Winning model:** HMM-full: 5-state HMM with transition function dependent on investment received and three-level group contrast (pre-manipulation, post-control, post-intervention)

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Hidden Markov Model

**Class:** Descriptive state-space model (of participant trustee behavior)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- HMM trustee: μ_s, σ_s (mean and SD of truncated Gaussian response per state s); β_0, s, s', β_1, s, s' (investment coefficient), β_2, s, s' (group contrast coefficient) for transition function
- 5 states ordered by mean return (state 1 = ~0% return to state 5 = ~67% return)
- HMM investor: same 3-state model as Chapters 3–4

**Update rule (LLM generated):**

```text
P(S_{t+1} = s' | S_t = s, X_t = x) = exp(β_{0, s, s'} + β_{1, s, s'} inv + β_{2, s, s'} x) / Σ_{s''} exp(β_{0, s, s''} + β_{1, s, s''} inv + β_{2, s, s''} x), 'where inv is a variable representing the investment received, x is a dummy variable to characterise the group that the participant belongs to' [Chapter 5, Section 5.2 (HMM trustee model), pp. 165-166]; response function: discretised Gaussian over possible proportional returns via the cumulative Normal with cut-offs halfway between proportions (p. 165)
```

**Social term (LLM generated):**

```text
β_{1, s, s'} inv term in the transition function, 'inv is a variable representing the investment received' [Chapter 5, p. 165]
```

**Social parameter(s):** Latent trustee states (1–5) encode levels of cooperative behavior / trustworthiness [S]; transition function modulated by investment (proxy for partner's trust) [S]

**Social parameter, fitted value:** Latent trustee states

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HMM-inv (investment only) | HMM | varies by states | BIC |
| HMM-ctrl (post-control contrast) | HMM | varies | BIC |
| HMM-coax (post-intervention contrast) | HMM | varies | BIC |
| HMM-prepost (pre vs post) | HMM | varies | BIC |
| HMM-full (three-level contrast) | HMM | varies | BIC |

**Comparison metric:** BIC (for model selection); likelihood-ratio test (for comparing nested models)

**Fitting method:** group-level-fit (HMM fitted to pooled trustee data across participants)

**Fitted data:** choice behavior (trustee returns as proportion of received investment)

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
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults (M=31.3)

**Sample size:** N=318 (mean age 31.3); split between intervention and control conditions

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "The intervention could benefit from being more interactive, with visual inputs such as cartoons or short videos"
- "we selected trustees from the general population, which might not suffer from the inability or unwillingness to repair relationships"
- "the choice of the task to measure transfer of intervention learning could be made better by involving less popular paradigms"
- "asking people about how they felt in the control condition might have affected how they behaved and might constitute an intervention in itself

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM — automated opponent)

---

Study ID `a0cbdcc9dfd3eb389_s3` · [Open this study on the review website](../index.html#paper/guennouni2022c)
