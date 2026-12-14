# Eisenegger et al. (2013)

**DAT1 polymorphism determines L-DOPA effects on learning about others' prosociality**

Eisenegger, C., Pedroni, A., Rieskamp, J., Zehnder, C., Ebstein, R., Fehr, E., & Knoch, D. (2013). DAT1 polymorphism determines L-DOPA effects on learning about others' prosociality. *PLoS ONE*, *8*(7), e67820. https://doi.org/10.1371/journal.pone.0067820

2013 · peer-reviewed journal · [DOI: 10.1371/journal.pone.0067820](https://doi.org/10.1371/journal.pone.0067820)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: pharmacological, Healthy adults, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants learned a partner's type from repeated exchange, raising transfers to a generous partner and lowering them to a selfish one. Boosting dopamine with L-DOPA helped or hurt that learning depending on DAT1 genotype, in the inverted-U pattern expected if the drug pushes people past their optimum: carriers assumed to have lower baseline striatal dopamine earned more on L-DOPA and those assumed to have more earned less. The effect appeared only with a generous partner, not a selfish one.

**Research question (LLM generated):** Whether dopamine influences how people learn whether a partner is generous or selfish, and whether that influence depends on a dopamine transporter genotype.

**Study focus (LLM generated):** Prosocial learning / learning about others' prosociality; pharmacogenetic modulation of social reinforcement learning via dopamine (L-DOPA x DAT1 polymorphism interaction)

**Task description:** In a repeated trust-game variant, participants (player A) decided how much of a 10 MU endowment to transfer to a pre-recorded player B over 20 rounds; transfers were tripled but had a 20% chance of being "lost, " and player B could either equalize payoffs or keep everything. Participants were paired with either a prosocial partner (repaying 14/20 rounds) or a selfish partner (repaying 6/20 rounds) and had to learn the partner's type through trial-and-error.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (player B); social feedback — repayment or non-repayment of transfers |
| Target (learns about) | Other (player B); prosocial vs. selfish preferences/personality |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), θ (sensitivity / inverse temperature) |
| Y, fit to | Choice behavior (transfer decisions) |

## Computational level

**Players:** Single agent (participant as player A), dyadic (pre-recorded player B; prosocial or selfish type)

**Agent constellation:** Dyadic-interactive (Player A (participant) is paired with one pre-recorded player B whose repayment decisions were fixed in advance (indicating true prosocial/selfish preference) and randomly distributed across the 20 rounds, independent of player A's actual transfer in a given round. Player B never responds live/contingently to player A's behavior, matching Dyadic-observation despite the repeated trust-game framing and monetary stakes for both.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Trust and trustworthiness; Trait and impression learning; Reciprocity; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting whether the partner will repay the transfer on the coming round.
- Inference: Inferring whether the partner is of the prosocial or the selfish type, given that omitted returns are ambiguous (20% of transfers are lost in transit).
- Action / policy: Choosing how much of the 10 MU endowment to transfer on each of the 20 rounds.

**Partner type:** human (Player B repayment decisions were collected from real participants weeks earlier (each stated in how many of 20 rounds they would repay) and were then randomly distributed across rounds; partner type was either prosocial or selfish.)

**Setting:** lab

**Stimuli:** Monetary transfer decisions, binary social feedback (repayment or no repayment), monetary outcomes

### Main results and effect sizes

- Participants (n = 200) learned their partner's type: average transfers increased across rounds with a prosocial partner (n = 101) and decreased with a selfish partner (n = 99), round × partner type interaction F(10.2,198) = 10.20, partial η² = 0.049; transfers began to diverge by the ninth trial (Z = 3.00)
- A standard reinforcement learning model adequately reproduced the transfer trajectories
- Three-way L-DOPA × DAT1 genotype × partner type interaction on total earnings, F(1,176) = 4.65, partial η² = 0.026
- With a prosocial partner, L-DOPA × DAT1 genotype interacted on learning performance, F(1,89) = 9.66, partial η² = 0.098: 10/10R carriers (assumed lower endogenous striatal dopamine) earned more on L-DOPA (270.9 MU) than placebo (260.2 MU), Z = 2.022; 9/10R carriers (assumed higher dopamine) earned less on L-DOPA (249.3 MU) than placebo (265.7 MU), Z = 1.961, consistent with an inverted-U dose-response
- No dopaminergic effects on learning performance with a selfish partner (all main and interaction p values > 0.454)
- The pharmacogenetic effect was not attributable to baseline prosociality: no drug, partner-type or genotype differences in first-round transfers (all p > 0.202)
- The L-DOPA × DAT1 interaction with a prosocial partner remained significant after controlling for drug side effects measured on visual analogue scales, F(1,86) = 7.76, partial η² = 0.083
- Model parameters: no dopaminergic effects on the learning rate α (all p > 0.316), but a clear L-DOPA × DAT1 interaction on the sensitivity/inverse-temperature parameter θ, F(1,89) = 7.923, partial η² = 0.082
- Expressed as the probability of choosing the transfer with the highest expected value, L-DOPA decreased this probability by 8.6 percentage points in 9/10R carriers and increased it by 13.3 percentage points in 10/10R carriers, locating the pharmacogenetic effect at the point of choice (exploitation) rather than in belief updating

**Effect sizes:**

- Partial eta-squared throughout. Round × partner type on transfers partial η² = 0.049 (F(10.2,198) = 10.20); L-DOPA × DAT1 × partner type on total earnings partial η² = 0.026 (F(1,176) = 4.65); L-DOPA × DAT1 on earnings with prosocial partner partial η² = 0.098 (F(1,89) = 9.66), and partial η² = 0.083 (F(1,86) = 7.76) after controlling for side effects; L-DOPA × DAT1 on the sensitivity parameter θ partial η² = 0.082 (F(1,89) = 7.923). Pairwise drug contrasts reported as Mann-Whitney Z (2.022 and 1.961). No Cohen's d, r or BF reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (interaction partner, player B) [social] |
| Source content | outcomes (repayment or non-repayment of trust) [social] |
| Target type | other (interaction partner, player B) [social] |
| Target content | state (mental state; prosocial vs. selfish personality/preferences) [social] |

## Algorithmic level

**Winning model:** Reinforcement learning model with learning rate (alpha) and sensitivity/inverse temperature parameter (theta) [MEDIUM — formula details are in Materials S1, which is not accessible]

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): determines how strongly feedback changes subjective value of transfer options. No mean fitted value reported in main text. [HIGH for description, cannot_find for values]
- theta (sensitivity / inverse temperature): specifies exploration-exploitation trade-off. No mean fitted value reported in main text. Dopaminergic modulation was found on this parameter. [HIGH for description, cannot_find for values]

**Update rule (LLM generated):**

$$
Q_{i,t+1} = Q_{i,t} + \alpha  D(i) \delta _{Q_{i,t}}
$$

**Social term (LLM generated):**

$$
\delta _{Q_{i,t}} = R_{i,t} - Q_{i,t}
$$

**Social parameter(s):** No explicitly social parameter — the model is a standard RL model applied to social feedback. The sensitivity parameter (theta) was the parameter modulated by the pharmacogenetic manipulation.

### Model comparison

- Referenced in Figure S2 (BIC values of different models employed) — details in Materials S1 which is not accessible. At minimum, a standard RL model was tested
- the paper states multiple models were compared via BIC but specifics are unavailable.

**Comparison metric:** BIC (referenced in Figure S2)

**Fitting method:** Individual-level fit (implied by parameter-level analyses per subject and ANOVA on individual parameters)

**Fitted data:** Choice behavior (transfer decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** mixed (L-DOPA (300 mg) vs placebo administration (randomized, double-blind) crossed with partner type (prosocial vs selfish player) in a repeated trust-game-like learning task; DAT1 genotype as a measured moderator)

**Intervention:** acute pharmacological dopaminergic challenge (single 300 mg dose of L-DOPA with benserazide vs placebo)

**Field of study:** Pharmacology, Neuroscience

**Method:** Behavioral (pharmacogenetic: L-DOPA vs. placebo, double-blind, parallel group)

**Population:** healthy adults (M=23.5)

**Sample size:** N = 200 (205 recruited, 5 excluded: 3 nausea, 2 did not understand instructions); all healthy males; mean age 23.5 years (SD = 3.6). L-DOPA group: n = 99; placebo group: n = 101. DAT1 genotype breakdown: 10/10R = 96, 9/10R = 88, other genotypes excluded from analyses. Prosocial partner: n = 101; selfish partner: n = 99.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (No L-DOPA or L-DOPA x DAT1 effect on learning rate, but a significant L-DOPA x DAT1 interaction on the sensitivity parameter: L-DOPA increased sensitivity in 10/10R carriers and decreased it in 9/10R carriers (mirroring earnings), appearing only with a prosocial partner not a selfish one.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The pharmacogenetic effect may not be uniquely related to social interactions but may rather reflect a relatively broad probabilistic learning mechanism that guides behavior both in social and non-social contexts
- whether the effect is uniquely social or general is a topic for further studies
- players might have relied upon a cognitive mentalizing system on top of neural reward circuitry when making inferences about player B's intentions.

**Future directions (from the paper):**

- Whether our pharmacogenetic effect is uniquely related to social interactions or rather reflects a relatively broad probabilistic learning mechanism that guides behavior both in social and non-social contexts is a topic for further studies.
- Our findings are not only relevant for fundamental research, but potentially constitute a stepping stone for new ways of understanding psychiatric disorders that link the dopaminergic system with distorted perceptions of others' prosocial attitudes.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: LOW — details only in inaccessible Materials S1
- winning_model formula: MEDIUM — described verbally but exact formula in Materials S1
- model_params (fitted values): MEDIUM — no mean fitted values in main text
- WC rules 2, 3, 5, 6: MEDIUM — may be addressed in Materials S1
- social_param: MEDIUM — no explicitly social parameter; standard RL applied to social context

---

Study ID `adaf4feb200605004_s1` · [Open this study on the review website](../index.html#paper/eisenegger2013a)
