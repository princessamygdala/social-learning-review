# Guennouni (2022), Study 4 of 5

**Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 3**

Guennouni, I. (2022). Strategic inference in social interaction: An experimental and computational account [Doctoral dissertation, University College London]. Chapter 3.

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](guennouni2022a.md) · [Study 2](guennouni2022b.md) · [Study 3](guennouni2022c.md) · Study 4 · [Study 5](guennouni2022e.md)

Tags: behavioral, Clinical or lesion, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The contribution is descriptive: investors' and trustees' choice sequences were captured by transitions among a few states rather than by continuous adjustment. This gives a compact vocabulary for comparing clinical and healthy exchange behavior without committing to any particular mechanism of learning.

**Research question (LLM generated):** Whether behavior in repeated trust games is well described as movement among a small number of latent behavioral states.

**Study focus (LLM generated):** Descriptive characterization of investor and trustee behavior in repeated Trust Game using Hidden Markov Models

**Task description:** Archival data from 381 ten-round repeated Trust Games were analyzed: 93 games from King-Casas et al. (2008) with healthy investors and a mix of healthy and borderline-personality-disorder trustees, plus 288 games from a larger project on social exchange in borderline and antisocial personality disorder. Hidden Markov Models were fitted to the investors' and trustees' action sequences to characterize their behavior as transitions among a small number of latent states.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (artificial investor agent); investment behavior as signal of trust/cooperation |
| Target (learns about) | Other (artificial investor agent); latent cooperative state; how to maintain cooperative relationships |
| f, model | hidden Markov or change-point model |
| θ, parameters | μ_s, σ_s (per state); β_0, s, s', β_1, s, s' (multinomial logistic transition coefficients on net return / investment); initial state probabilities |
| θ, social parameter | Latent trustee states |
| Y, fit to | choice behavior (trustee returns as proportion of received investment) |

## Computational level

**Players:** Single agent (participant as trustee), single target (HMM artificial investor agent); also repeated Prisoner's Dilemma against Tit-for-Tat agent

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Reciprocity; Trust and trustworthiness [medium confidence]

**Agent goal:**

- Inference: Inferring the partner's latent disposition (the investor's level of trust, the trustee's cooperativeness) from the round-by-round sequence of investments and returns, which is what the latent states of the HMM are taken to represent.
- Action / policy: Choosing how much to invest (investor) or how much of the tripled amount to return (trustee) on each round, modeled as a state-conditional policy whose state transitions depend on the net return received.

**Partner type:** human (Real human dyads. 93 games from King-Casas et al. (2008) with healthy investors and a mix of healthy trustees and trustees with Borderline Personality Disorder, plus 288 games from a project on social exchange in Borderline and Antisocial Personality Disorder.)

**Setting:** lab

**Stimuli:** Trust game interface (investment/return decisions), emotion self-report grid (valence × arousal), Prisoner's Dilemma payoff matrix, intervention text

### Main results and effect sizes

- Chapter 3 analyzed 381 archival ten-round repeated Trust Games (93 from King-Casas et al., 2008, plus 288 from a larger project on social exchange in borderline and antisocial personality disorder), fitting hidden Markov models separately to investors' and trustees' actions to characterize behavior descriptively rather than test an intervention
- For investors, model comparison across two to six states selected a five-state model with a transition function depending on the investor's gain, that is return minus investment (BIC 20,683 at five states against 21,706, 20,946, 20,731 and 20,717 at two, three, four and six)
- For trustees, a four-state model with a transition function depending on the investment received fit best (BIC 19,288 against 19,863, 19,596, 19,320 and 19,474)
- The author nonetheless proceeds with three-state solutions for both roles for interpretability, noting explicitly that the hidden Markov model assumes states are identical across participants and that individual differences in the behavioral signature of low-trust, neutral and high-trust states could inflate the number of states identified
- The three investor states have policies centered on salient values of trust (low, medium, high investment) and the three trustee states on low return, a medium-return state returning about 40% of the multiplied investment with small variability (SD 11%), and a high-return state averaging 50% with high variability (SD 44%), the last reflecting occasional use of very low and very high returns
- Transitions were weaker for trustees than investors: trustees mostly stayed in the low-return state until investment exceeded 15, and direct transitions between low-return and high-return states were very unlikely, passing through the medium-return state instead
- Viterbi decoding showed both roles beginning mostly in the middle state in round 1 and polarizing over the game, with the proportion of medium-investment investors and medium-return trustees falling as low and high states grew
- The multi-state structure supports the existence of distinct strategy regimes and explains the multimodality visible in the raw investment and return histograms, and the fitted investor model supplied the artificial agent used in the later chapters

**Effect sizes:**

- Investor HMM BIC by number of states: 21,706 / 20,946 / 20,731 / 20,683 / 20,717 for 2-6 states (5-state best); trustee HMM BIC: 19,863 / 19,596 / 19,288 / 19,320 / 19,474 (4-state best); three-state trustee policies: medium-return mean 40% of multiplied investment (SD 11%), high-return mean 50% (SD 44%)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (artificial HMM investor agent modeled on human behavior) [social] |
| Source content | action/policy (investment amounts) + outcome (net gains from cooperation) [social] |
| Target type | other (artificial investor) [social] |
| Target content | state (mental state — cooperative intentions / trust level) [social] |

## Algorithmic level

**Winning model:** 5-state HMM for investors (3-state used for parsimony); 4-state HMM for trustees (3-state used). Transition functions depend on investor's net return (for investor model) and investment received (for trustee model).

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Hidden Markov Model

**Class:** Descriptive state-space model (of participant trustee behavior)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- d (depth of planning), IA_self (disadvantageous inequity aversion / "envy"), IA_other (advantageous inequity aversion / "guilt"), Z (endowment consideration); γ (discount factor)

**Update rule (LLM generated):**

```text
Transition: P(S_{t+1} = s' | S_t = s, X_t = x) = exp(β_{0, s, s'} + β_{1, s, s'} x) / Σ_{s''} exp(β_{0, s, s''} + β_{1, s, s''} x) [Chapter 3, Section 3.4, p. 115]; emission (investor): P(I_t = 2 | S_t = s) = [Φ(2.5|μ_s, σ_s) − Φ(1.5|μ_s, σ_s)] / [Φ(20.5|μ_s, σ_s) − Φ(−0.5|μ_s, σ_s)] [Section 3.4, p. 114]; emission (trustee): P(r_t = 0.525 | S_t = s) = [Φ(0.55|μ_s, σ_s) − Φ(0.5|μ_s, σ_s)] / [Φ(1|μ_s, σ_s) − Φ(0|μ_s, σ_s)] [Section 3.5, p. 117]
```

**Social term (LLM generated):**

```text
x in the transition function is the social outcome: for the investor HMM 'the transition function of the HMM depends on the net return to the investor' (Table 3.1 caption, p. 115); for the trustee HMM 'the investment sent as a covariate on the transition function' (Section 3.5, p. 117)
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

**Method:** behavioral

**Population:** healthy adults

**Sample size:** 381 games (93 from King-Casas et al., 2008; 288 from BPD/ASPD project); includes healthy and clinical (BPD, ASPD) participants

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Assuming the AI agents used in the various experiments have a pre-determined way of making decisions and are not learning to adapt to us misses the effect of the opponent's learning"
- "HMM models rely on the Markovian assumption: that the policies in each state and the transition probability between states depend only on the current latent state. This does not necessarily map well to many real-world domains"
- "in fitting HMM models, we implicitly assume that all people to which we fit the model behave in the same way"
- "these models have not yet been tested in more naturalistic contexts"
- "humans actively gather information from their environment and are not passive recipients" — experiments force repeated interaction rather than allowing partner choice.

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

Study ID `a0cbdcc9dfd3eb389_s4` · [Open this study on the review website](../index.html#paper/guennouni2022d)
