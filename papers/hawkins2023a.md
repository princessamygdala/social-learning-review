# Hawkins et al. (2023), Study 1 of 2

**From partners to populations: A hierarchical Bayesian account of coordination and convention**

Hawkins, R. D., Franke, M., Frank, M. C., Goldberg, A. E., Smith, K., Griffiths, T. L., & Goodman, N. D. (2023). From partners to populations: A hierarchical Bayesian account of coordination and convention. *Psychological Review*, *130*(4), 977–1016. https://doi.org/10.1037/rev0000348

2023 · peer-reviewed journal · [DOI: 10.1037/rev0000348](https://doi.org/10.1037/rev0000348) · [code/repository](https://github.com/hawkrobe/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Studies in this paper: Study 1 · [Study 2](hawkins2023b.md)

Tags: code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Speakers grew more efficient with each partner, gave up some of that efficiency when a new partner arrived, and nonetheless started each new interaction more efficiently than the last, a pattern captured by treating partner-specific and community-level expectations as levels of the same hierarchy that share information partially. The abstractness of the conventions that emerged depended on what distinctions the group actually had to make, so shared language settles at the level of generality that communication in that community requires.

**Research question (LLM generated):** How expectations formed with one conversational partner carry over to new partners, and what determines how general the resulting conventions become.

**Study focus (LLM generated):** Convention formation across partners; partial pooling of linguistic expectations from partners to a network/population

**Task description:** Participants in fully connected four-person networks played a series of three repeated natural-language reference games over the web, alternating speaker and listener roles and using free-form chat to identify one of four abstract tangram figures. After 16 trials (four repetition blocks x four targets) with one partner they were swapped, round-robin, to the next neighbor and played again.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (communication partner); partner's utterance choices and referent selections in context. |
| Target (learns about) | Other / group; partner's system of meaning (lexicon) and community-wide conventions. |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none fitted (alpha_S, alpha_L set to 4 or 8; w_C = 0.24; β = 0.8; λ = 2; ε = 0.01) |
| θ, social parameter | $\phi_k$ |
| Y, fit to | choice behavior (utterance selection, referent selection, utterance length, communicative accuracy, vocabulary size, alignment) |

## Computational level

**Players:** Multi-agent (dyads within small fully connected networks of 4), symmetric (roles swap each block). Experiment 1: N=92 participants in 23 networks of 4. Experiment 2: N=278 participants in 127 dyads.

**Agent constellation:** Network (Confirmed in main text (Behavioral Experiment, N=92 participants placed in fully-connected networks of 4, round-robin scheduling with three neighbors, network-convergence analysis) that connectivity structure is explicitly modeled and central to the paper's hierarchical account; the manifest study entry also includes a second, purely-dyadic experiment (N=278 in 127 dyads), but Network was chosen as the single best-fit label given the paper's core network-structure manipulation and modeling focus.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Norms, conformity and collective influence; Groups, identity and social structure; Advice, instruction and communicated information; Language and communication; Belief and knowledge inference; Cooperation, collaboration and coordination; Collective decision-making; Cultural transmission

**Agent goal:**

- Prediction: Predicting which tangram the current listener will select given a candidate referring expression.
- Inference: Inferring the current partner's lexicon (which words that partner takes to pick out which tangram) from their referent choices and chat behavior.
- Action / policy: Choosing which referring expression to produce on each trial, in particular whether to reduce to a short label or revert to a long description.
- Simulation / planning: The speaker simulates an imagined literal listener's interpretation of each candidate utterance (RSA recursion inside CHAI) in order to trade informativity against utterance cost.
- Rule acquisition: Abstracting a community-level convention (a shared prior over word-object mappings) away from a sequence of partner-specific lexica, so that expectations transfer to a stranger.

**Partner type:** human (Three other human Mechanical Turk participants, identified by colored avatars so that partner identity was stable and visible within each block.)

**Setting:** online

**Stimuli:** Abstract tangram figures (Experiment 1); hierarchically structured colored shapes with artificial nonsense-word labels (Experiment 2).

**Keywords:** communication, learning, convention, generalization, coordination

### Main results and effect sizes

- The network experiment (N = 92 recruited on Mechanical Turk, forming 23 fully connected networks of four) had each participant play three successive repeated reference games with abstract tangram stimuli, one with each of their three neighbors in a round-robin schedule, 16 trials per partner with identifiable partners rather than anonymized ones
- The design tests partial pooling against two alternatives: a complete-pooling account that ignores partner identity and updates one monolithic representation, and a no-pooling account that starts from scratch with each partner
- All three predicted effects appeared. Speakers shortened their descriptions across repetitions with each individual partner (b = -0.19, t(34) = -9.88), reverted to longer utterances at partner boundaries (b = 0.43, t(22) = 4.4), and gradually shortened even the very first description given to each new partner, before any partner-specific information was available (b = -0.2, t(516.5) = -6.07)
- The partial-pooling model is the only one of the three that predicts all three: complete pooling predicts no reversion at partner boundaries and no-pooling predicts no gradual shortening across them
- Convergence across the network followed the same logic: alignment between participants who were not currently interacting increased across partner swaps while alignment within the current pair stayed high (pair type by partner number interaction b = -0.85, z = -5.69), so hierarchical inference produced emergent consensus without any pair ever negotiating with the network as a whole
- A secondary prediction separated partial from complete pooling directly: complete pooling predicts within-pair convergence should drop from the first to the second partner because the first partner's conventions continue to exert influence, and no such drop appeared (z = -0.66, p = .511)
- The reversion at partner boundaries also rules out a practice-based alternative in which improvements over time simply reflect growing task familiarity, since a speaker merely getting better at describing tangrams would not revert when the partner changed

**Effect sizes:**

- b = -0.19, t(34) = -9.88; b = 0.43, t(22) = 4.4; b = -0.2, t(516.5) = -6.07; pair type by partner number interaction b = -0.85, z = -5.69; z = -0.66, p = .511

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (communication partner) [social] |
| Source content | action/policy (utterance production and referent selection behavior) [social] |
| Target type | other (partner) / group (community) [social] |
| Target content | state (mental state; partner's lexical/semantic system of meaning) [social] |

## Algorithmic level

**Winning model:** CHAI (continual hierarchical adaptation through inference): hierarchical Bayesian model with partner-specific and population-level lexicon layers, evaluated as partial pooling against complete-pooling and no-pooling variants by comparing simulated to empirical curves; human data analyzed with mixed-effects regressions (utterance length reduced within partner b = -0.19, t(34) = -9.88; increased at partner swaps b = 0.43, t(22) = 4.4).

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

**Study design:** experiment (partner identity swaps and communicative context in repeated reference games)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 92 Amazon Mechanical Turk participants in 23 fully connected networks of four

**Publication type:** peer-reviewed journal

**Preregistered:** Experiment 2 preregistered at https://osf.io/2hkjc/. Experiment 1: Not reported.

**Role of modeling:** characterization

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

- An open question is to what extent ad hoc convention formation in adults is the same as word learning in children and how it is different.
- To resolve these questions, future work will need to develop new methods for eliciting children's expectations about partner specificity and variability of meanings.
- Directly comparing behavior in repeated reference games across different modalities is therefore necessary to determine which adaptation effects, if any, are robust and attributable to modality-general mechanisms.
- There remain many possible process-level mechanisms that may perform this computation, raising the questions of exactly which representations should be adapted and what is required to scale models of adaptation to more naturalistic language.
- There remain a number of limitations to address in future work, including how to incorporate incremental feedback into lexical updates, how to define a more satisfying notion of compositional semantics for incrementally constructed utterances, and how to maintain representations of partner-specific parameters alongside community-wide parameters in memory.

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

Study ID `a631236efa231f350_s1` · [Open this study on the review website](../index.html#paper/hawkins2023a)
