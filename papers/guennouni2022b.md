# Guennouni (2022), Study 2 of 5

**Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 4**

Guennouni, I. (2022). Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 4.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](guennouni2022a.md) · Study 2 · [Study 3](guennouni2022c.md) · [Study 4](guennouni2022d.md) · [Study 5](guennouni2022e.md)

Tags: online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Making the partner's hidden state visible through emotion cues led trustees to return more and to tailor returns to that state, particularly for those who had first played without cues. Emotional displays function as usable information about a partner's disposition and support more responsive cooperation.

**Research question (LLM generated):** Whether visible emotional signals from a partner change how a trustee behaves in a repeated exchange.

**Study focus (LLM generated):** Trust learning; effect of emotion cues on social inference and cooperative behavior in repeated Trust Game

**Task description:** Human participants played as trustees in a repeated Trust Game (2 blocks of 50 rounds) against an artificial HMM-based investor agent. In one block, emoji cues displayed the investor's latent state (happy/neutral/unhappy); in the other, no cues were given. Order was counterbalanced.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (artificial investor agent); investment amounts and emotion cues as signals of latent trust state |
| Target (learns about) | Other (artificial investor agent); latent trust state (cooperative disposition) |
| f, model | hidden Markov or change-point model |
| θ, social parameter | The latent trust states |
| Y, fit to | choice behavior (investment data from archival dataset) |

## Computational level

**Players:** Single agent (participant as trustee), single target (HMM artificial investor agent)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Trust and trustworthiness; Emotion inference

**Agent goal:**

- Prediction: Predicting the investor's next investment, and predicting how the investor's state will respond to the size of the return the participant sends.
- Inference: Inferring the investor's latent trust state (low-, medium- or high-trust) from its emoji expression and its sequence of investments.
- Action / policy: Deciding what percentage of the tripled investment to return each round, including sending unusually high returns to coax an unhappy (low-trust) investor back into cooperation.

**Partner type:** artificial (An adaptive artificial investor whose investment policy and state transitions were taken from a three-state HMM fitted to human investors in Chapter 3; it was presented to participants as a 'landowner' character with a face image. The chapter does not state whether participants were told the opponent was a computer.)

**Setting:** online

**Stimuli:** Gamified trust game interface (seeds/tomatoes metaphor), emoji emotion cues (happy/neutral/unhappy landowner images), investment amounts

### Main results and effect sizes

- Main effect of emotion display condition on percentage returns: F(1,58.07) = 6.39, p = 0.01 — higher returns when emotions shown
- Order × Condition interaction: F(1,58.1) = 6.52, p = 0.01; when emotions shown second (after hidden), returns significantly higher in emotion condition (ΔM = 0.04, 95% CI [0.02, 0.06], z = 3.79, p < .001)
- Three-way Order × Condition × Investor State interaction: F(2,5742) = 9.95, p < .001; emotion display led to differentiated coaxing behavior — trustees returned more when investor in low-trust state
- No effect of emotion display on HMM investor behavior (ruling out confound)

**Effect sizes:**

- F(1,58.07) = 6.39 for condition effect; F(2,5742) = 9.95 for three-way interaction

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (artificial investor agent modeled on human behavior) [social] |
| Source content | action/policy (investment amounts) + state (emotional cues to latent trust state) [social] |
| Target type | other (artificial investor) [social] |
| Target content | state (mental state — trust level / cooperative disposition) [social] |

## Algorithmic level

**Winning model:** 3-state HMM investor agent (low-trust, medium-trust, high-trust) with truncated discretized Gaussian response function; transition function depends on investor's net return

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Hidden Markov Model

**Class:** Descriptive state-space model (used to program artificial agent, not fitted to participant behavior in this chapter)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- HMM investor: μ_s, σ_s (mean and SD of truncated Gaussian response per state s); β_0, s, s', β_1, s, s' (multinomial logistic regression coefficients for state transitions as function of net return)
- No model parameters fitted to participant trustee behavior

**Update rule (LLM generated):**

```text
Chapter 4 gives no new equation; Section 4.2.1.2 'Investor Strategy' (pp. 131-132) states 'We use the same dataset and methodology as in Chapter 3 to estimate the parameters of the three-state hidden Markov model for investor actions with the transition function dependent on the investor's net return'. The Chapter 3 equation is: Transition: P(S_{t+1} = s' | S_t = s, X_t = x) = exp(β_{0, s, s'} + β_{1, s, s'} x) / Σ_{s''} exp(β_{0, s, s''} + β_{1, s, s''} x) [Chapter 3, Section 3.4, p. 115]; emission (investor): P(I_t = 2 | S_t = s) = [Φ(2.5|μ_s, σ_s) − Φ(1.5|μ_s, σ_s)] / [Φ(20.5|μ_s, σ_s) − Φ(−0.5|μ_s, σ_s)] [Section 3.4, p. 114]; emission (trustee): P(r_t = 0.525 | S_t = s) = [Φ(0.55|μ_s, σ_s) − Φ(0.5|μ_s, σ_s)] / [Φ(1|μ_s, σ_s) − Φ(0|μ_s, σ_s)] [Section 3.5, p. 117]
```

**Social term (LLM generated):**

```text
'we assumed that the transitions were dependent on the net return received by the investor, which is the amount returned by the trustee minus their investment' [Section 4.2.1.2, p. 131]; net return enters as x in P(S_{t+1} = s' | S_t = s, X_t = x) [Chapter 3, p. 115]
```

**Social parameter(s):** The latent trust states (low-trust, medium-trust, high-trust) encode the social variable of interest — trust level [S]

**Social parameter, fitted value:** The latent trust states

### Model comparison

- HMM models with 2–6 states tested on archival investor data (Chapter 3)
- best: 5-state but 3-state used for parsimony. No model comparison on participant behavior in this chapter.

**Comparison metric:** BIC (for HMM model selection on archival data)

**Fitting method:** group-level-fit (HMM fitted to pooled investor data from archival Trust Game dataset, then used to create artificial agent)

**Fitted data:** choice behavior (investment data from archival dataset)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults (M=28.7 (SD=8.52))

**Sample size:** N=60 (29 male, 30 female, 1 preferred not to say; age M=28.7, SD=8.52)

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "One potential limitation of this study is the absence of emotion measurement of the participants' reaction to both the investments and the emotional cues"
- "in the presence of a stable equilibrium, the investor's state would not change throughout the game" preventing measurement of cooperation repair
- heterogeneity in participant reactions not captured.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_class (MEDIUM — HMM not fitted to participant behavior; used only for agent); winning_model (MEDIUM — no model of participant behavior); eligibility_flag (MEDIUM — automated opponent)

---

Study ID `a0cbdcc9dfd3eb389_s2` · [Open this study on the review website](../index.html#paper/guennouni2022b)
