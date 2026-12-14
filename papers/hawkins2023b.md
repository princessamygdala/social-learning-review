# Hawkins et al. (2023), Study 2 of 2

**From partners to populations: A hierarchical Bayesian account of coordination and convention**

Hawkins, R. D., Franke, M., Frank, M. C., Goldberg, A. E., Smith, K., Griffiths, T. L., & Goodman, N. D. (2023). From partners to populations: A hierarchical Bayesian account of coordination and convention. *Psychological Review*, *130*(4), 977–1016. https://doi.org/10.1037/rev0000348

2023 · peer-reviewed journal · [DOI: 10.1037/rev0000348](https://doi.org/10.1037/rev0000348) · [code/repository](https://github.com/hawkrobe/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: [Study 1](hawkins2023a.md) · Study 2

Tags: code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Pairs who only ever had to tell apart broadly different objects converged on a small set of general labels, while pairs facing fine distinctions built a larger, more specific vocabulary, even though communication succeeded in all conditions. The granularity of a convention is set by the demands of the situations in which it is used rather than by the structure of the object set itself, so shared meanings are as coarse as the group can afford.

**Research question (LLM generated):** Whether the meanings a pair settles on depend on which distinctions their shared context actually requires them to make.

**Study focus (LLM generated):** Context sensitivity of emerging conventions; how referential context shapes the specificity of learned meanings

**Task description:** Pairs of participants played a 96-trial (six blocks of 16) multiplayer reference game over the web with eight objects arranged in a conceptual taxonomy and a fixed, randomly generated vocabulary of 16 nonword labels chosen by click-and-drag; the speaker sent one word, the listener chose an object, both received full feedback and roles swapped each trial. Pairs were assigned between subjects to a coarse, fine or mixed context condition, and afterwards completed a bidirectional post-test probing their final lexicon.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (communication partner); partner's utterance choices and referent selections in context. |
| Target (learns about) | Other / group; partner's system of meaning (lexicon) and community-wide conventions. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (alpha_L = alpha_S = 8; β = 0.8; w_C = 0.24; λ = 2; ε = 0.01) |
| θ, social parameter | $\phi_k$ |
| Y, fit to | choice behavior (utterance selection, referent selection, utterance length, communicative accuracy, vocabulary size, alignment) |

## Computational level

**Players:** Multi-agent (dyads within small fully connected networks of 4), symmetric (roles swap each block). Experiment 1: N=92 participants in 23 networks of 4. Experiment 2: N=278 participants in 127 dyads.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Advice, instruction and communicated information; Language and communication; Belief and knowledge inference; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Predicting which of the four displayed objects the partner will select in response to a given nonword.
- Inference: Inferring the partner's evolving lexicon, that is which of the eight objects each of the 16 nonwords currently picks out for them.
- Action / policy: Choosing which single word from the 16-word bank to send on each trial as speaker.
- Simulation / planning: The speaker simulates an imagined listener's interpretation of each candidate word in the current context to select the word most likely to identify the target.
- Rule acquisition: Forming a shared lexicon at the level of generality the context demands: four general terms (red, blue, striped, spotted) in the coarse condition versus eight object-specific terms in the fine condition.

**Partner type:** human (One other human Mechanical Turk participant, paired over the web for the whole session, with roles swapping each trial.)

**Setting:** online

**Stimuli:** Abstract tangram figures (Experiment 1); hierarchically structured colored shapes with artificial nonsense-word labels (Experiment 2).

**Keywords:** communication, learning, convention, generalization, coordination

### Main results and effect sizes

- The context-sensitivity experiment (n = 36 dyads: 12 coarse, 12 fine and 12 mixed after excluding disconnections, from 278 recruited) used an artificial-language repeated reference game with objects embedded in a three-level taxonomy of shape, color and texture, and a fixed vocabulary of 16 pronounceable nonsense words, over six blocks of 16 trials
- Context was manipulated between subjects: in the fine condition every trial's distractor was a subordinate-level neighbor requiring the finest distinction, in the coarse condition distractors always differed at the central level, and the mixed condition randomized between the two
- Pairs in all conditions started near chance (proportion correct on the first trial 0.19, 95% CI [0.13, 0.27]) and learned to communicate (mixed-effects logistic regression z = 14.4), with accuracy differing by condition (chi2(2) = 10.8, p = .004): the coarse condition was easiest, the fine condition hardest, mixed in between, matching the simulations qualitatively although human coordination was slower than the model predicted
- The lexicons that emerged were shaped by the context they had to serve: the effective vocabulary size, measured as unique words produced per repetition block, was smaller in the coarse condition (m = 5.5) than in the mixed (m = 7.9, t(95) = 13.2) or fine (m = 8.3, t(95) = 13.3) conditions, and shrank over time in the coarse condition while staying flat in the fine one (interaction b = 0.39, t(95) = 3.4)
- A posttest asking which objects each word could refer to showed why: coarse-condition participants reported more general terms (m = 2.3) than mixed (m = 0.47, t(91.8) = 8.8) or fine (m = 0.04, t(90.2) = 9.2) participants, with the modal fine-condition system being exactly eight specific terms and the modal coarse-condition system exactly four general terms
- The simulations produced the same pattern from recursive pragmatic reasoning alone, with only 9% of words taking subordinate-level meanings in the coarse condition against 79% in the fine condition (chi2(1) = 436), so ad hoc conventions form at the highest level of abstraction that still satisfies the local communicative need
- The authors read this as a mechanism linking synchronic dyadic coordination to the diachronic balance of efficiency and expressivity in a community's lexicon

**Effect sizes:**

- mixed-effects logistic regression z = 14.4; chi2(2) = 10.8, p = .004; m = 5.5; m = 7.9, t(95) = 13.2; m = 8.3, t(95) = 13.3; interaction b = 0.39, t(95) = 3.4; m = 2.3; m = 0.47, t(91.8) = 8.8; m = 0.04, t(90.2) = 9.2; chi2(1) = 436

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (communication partner) [social] |
| Source content | action/policy (utterance production and referent selection behavior) [social] |
| Target type | other (partner) / group (community) [social] |
| Target content | state (mental state; partner's lexical/semantic system of meaning) [social] |

## Algorithmic level

**Winning model:** Same CHAI model, simulated at alpha_L = alpha_S = 8 with memory discounting beta = 0.8 across 400 trajectories, compared qualitatively to human learning curves and lexicon compression; human data analyzed with mixed-effects logistic and linear regressions (accuracy improved z = 14.4; effective vocabulary smaller in coarse m = 5.5 vs mixed m = 7.9 and fine m = 8.3).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / hierarchical induction

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\alpha_S$: speaker soft-max optimality parameter (set to 4 or 8 in simulations) [S]
- $\alpha_L$: listener soft-max optimality parameter (set to 4 or 8 in simulations) [S]
- \$w_C\$: weight of informativity vs. parsimony in speaker utility (set to 0.24)
- $\beta$: memory decay/discounting parameter (set to 0.8)
- $\lambda$: concentration scaling factor for Dirichlet hyper-prior (fixed at 2)
- $\phi_k$: partner-specific lexicon parameters (latent, inferred) [S]
- $\Theta$: community-level overhypothesis (latent, inferred) [S]

**Update rule (LLM generated):**

```text
Eq. (5), 'C2: Online Learning via Partner-Specific Inference' (Psychol Rev, p. 981): P(ϕ_k, Θ | D_k) ∝ P(D_k | ϕ_k, Θ) P(ϕ_k, Θ) = P(D_k | ϕ_k) P(ϕ_k | Θ) P(Θ); Eq. (6): P(ϕ_k | D_k) = ∫_Θ P(ϕ_k, Θ | D_k) dΘ; Eq. (7), 'C3: Generalization to New Partners via Hierarchical Induction': P(Θ | D) = ∫_ϕ P(ϕ, Θ | D) dϕ, 'where D = ∪_{k=1}^{N} D_k, ϕ = ϕ_1 × ... × ϕ_N, and N is the number of partners previously encountered'; hierarchical prior Eq. (8) (p. 989): ϕ_k(u) ~ Categorical(Θ), Θ ~ Dirichlet(...)
```

**Social term (LLM generated):**

```text
Eq. (4), 'C1: Representing Variability in Meaning via Structured Uncertainty' (p. 981): L(o | u) ∝ exp{α_L ∫ P_L(ϕ_k) log S_1(u | o, ϕ_k) dϕ_k}; S(u | o) ∝ exp{α_S ∫ P_S(ϕ_k) U(u; o, ϕ_k) dϕ_k} (agents act by marginalizing over their beliefs P(ϕ_k) about the partner's lexicon); Eq. (3): L_0(o | u, ϕ) ∝ L_ϕ(u, o), U(u; o, ϕ) = (1 − w_C) · log L_0(o | u, ϕ) − w_C · c(u), S_1(u | o, ϕ) ∝ exp{α_S · U(u; o, ϕ)}
```

**Social parameter(s):** $\phi_k$ — partner-specific system of meaning (lexicon); $\Theta$ — community-level convention prior representing shared expectations about meaning across partners. Both are social parameters because they encode beliefs about other agents' linguistic representations.

**Social parameter, fitted value:** $\phi_k$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| CHAI (partial-pooling) | Hierarchical Bayesian | 4 | qualitative simulation comparison |
| Complete-pooling | Bayesian (single-level) | 3 | qualitative simulation comparison |
| No-pooling | Bayesian (single-level, partner-independent) | 3 | qualitative simulation comparison |

**Comparison metric:** Qualitative comparison of simulation predictions against empirical behavioral patterns (reversion at partner boundaries, generalization across partners, network convergence, context sensitivity). No formal quantitative model comparison metric (e.g., BIC/AIC) was applied.

**Fitting method:** simulate-and-compare (model simulations compared qualitatively to empirical behavioral data)

**Fitted data:** choice behavior (utterance selection, referent selection, utterance length, communicative accuracy, vocabulary size, alignment)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A — no neuroimaging data

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N = 278 Amazon Mechanical Turk participants in 127 dyads (36 coarse, 38 fine, 53 mixed) after excluding disconnections; preregistered at https://osf.io/2hkjc/ with a target of about 40 games per condition

**Publication type:** peer-reviewed journal

**Preregistered:** Experiment 2 preregistered at https://osf.io/2hkjc/. Experiment 1: Not reported.

**Code / repository:** [https://github.com/hawkrobe/](https://github.com/hawkrobe/)

**Limitations (from the paper):**

- The authors acknowledge: the model is computationally intractable and requires approximation for scaling
- the simulations only consider simple two-word descriptions with homogeneous uncertainty while real descriptions are more heterogeneous
- the model does not account for incremental language processing within a single utterance
- memory mechanisms are simplified (simple decay rather than working memory vs. long-term memory distinctions)
- the model does not capture richer sources of social feedback (e.g., backchannels, repair, gestures)
- the model does not address how perceptual or conceptual representations themselves are adapted through interaction
- network sizes are small and may not scale to real community sizes
- children's difficulties in reference games suggest additional developmental constraints not captured
- the approach does not specify which exact representations are adapted at the process level.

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

- effect_size: LOW — only regression coefficients reported, no standardized effect sizes
- model_comparison_metric: MEDIUM — no formal quantitative metric; qualitative simulation comparison only
- how_model_fit: MEDIUM — simulate-and-compare rather than formal fitting; parameters hand-set
- wc_guidelines rule 4 (fit parameters): HIGH — clearly not fitted
- wc_guidelines rule 7 (compare models on real data): MEDIUM — comparison is qualitative only
- preregistered (Exp 1): LOW — not mentioned

---

Study ID `a631236efa231f350_s2` · [Open this study on the review website](../index.html#paper/hawkins2023b)
