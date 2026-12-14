# Hertz (2021)

**Learning how to behave: Cognitive learning processes account for asymmetries in adaptation to social norms**

Hertz, U. (2021). Learning how to behave: Cognitive learning processes account for asymmetries in adaptation to social norms. Proceedings of the Royal Society B: Biological Sciences, 288, 20210293. https://doi.org/10.1098/rspb.2021.0293

2021 · peer-reviewed journal · [DOI: 10.1098/rspb.2021.0293](https://doi.org/10.1098/rspb.2021.0293)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do the features of a norm's behavioral prescription (action versus omission, harmful versus beneficial outcome) and the constraints of cognitive learning processes (individual-level versus group-level attribution) affect learning of and adaptation to new descriptive social norms?

**Study focus (LLM generated):** Norm learning: learning and adapting to descriptive social norms inferred from the observed behavior of group members, and how the behavioral prescription of the norm (action versus omission; harmful versus beneficial outcome for others) biases individual-level learning and group-level attribution

**Task description:** In the online multiplayer Star-harvest Game, the participant moved a colored square on a 10x10 grid with three bot-players, collecting stars and optionally sacrificing a move to "zap" another player with a ray. Zaps were either harmful (sending the zapped player to a three-turn time-out) or beneficial (giving the zapped player a small bonus star), and the three bot-players followed an algorithm implementing one of four descriptive norms (Harm-Action, Harm-Omission, Benefit-Action, Benefit-Omission) for 70 turns, after which a new set of bot-players displayed the opposite action/omission norm for a further 70 turns.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group; three bot-players' observed zapping versus zap-avoidance behavior (their action/omission policy) |
| Target (learns about) | other/group; the probability that a specific target player, and by generalization all group members, will zap (the group's descriptive norm) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w0, w1, w2, w3, LR_Zap, LR_Avoid, G_Zap, G_Avoid, Prior |
| Y, fit to | choice behavior (trial-by-trial decision to zap or not zap an available target player, across both experimental blocks) |

## Computational level

**Players:** Single agent (participant), multi-target (3 bot-players forming one group); zap outcome (harm/benefit) between subjects, norm order (action-first/omission-first) between subjects

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Groups, identity and social structure; Learning strategies, modalities and selection; Affective, moral and prosocial learning; Norm learning; Conformity and majority influence; Group attributes and stereotypes; Structure learning and generalization; Observational learning; Harm and harm avoidance

**Agent goal:**

- Prediction: Predicting the probability that a target player (and, by group-level attribution, any group member) will zap, updated from observed zaps and zap avoidance with separate learning rates for action and omission.
- Inference: Inferring the group's descriptive norm (whether zapping or zap avoidance is the prevailing behaviour) from observations of individual bot-players, with the degree of individual-to-group attribution captured by G_zap and G_avoid.
- Action / policy: Selecting on each turn whether to zap a target player or move toward a star, as a logistic function of the target's estimated zap probability, distance to stars and distance to the target.
- Rule acquisition: Acquiring the behavioural prescription of the current social norm (zap or avoid zapping others) and adapting to a new norm when a new set of players displays the opposite prescription in the second block.

**Partner type:** artificial (Three bot-players governed by norm algorithms; participants 'were not given explicit information regarding the identity of the other players, either if these were humans or bots' and were simply told they would play with other players (author response in the review file). Coded artificial because the counterparts were in fact bots.)

**Setting:** online

**Stimuli:** Colored squares on a 10x10 grid, stars, pink zap ray, time-out zone (harmful zaps) or small bonus star (beneficial zaps)

### Main results and effect sizes

- Block 1 adaptation: participants zapped more when the bot-players actively zapped than when they avoided zapping (Zap Behaviour effect, partial eta-squared = 0.115)
- Block 1: participants zapped more when zaps were harmful than beneficial (Zap Outcome effect, partial eta-squared = 0.122); Zap Behaviour x Zap Outcome interaction not significant (partial eta-squared = 0.008)
- Adaptation between blocks: higher adaptation when moving from an omission norm to an action norm than the reverse (Zap-Behaviour Order effect, partial eta-squared = 0.044)
- Adaptation: Zap-Behaviour Order x Zap-Outcome interaction (partial eta-squared = 0.02), driven by the absence of adaptation in the Harm-Action to Harm-Omission transition; no main Zap-Outcome effect (partial eta-squared < 0.0001)
- The hybrid biased-attribution model (individual-level learning plus weighted group-level attribution) outperformed the individual-level and group-level models, and a model with separate direct/indirect reciprocity parameters, on DIC (numeric DIC values are in Table S1, which was not available in the files read)
- Fitted learning rates: higher for action (zaps) than for omission (avoidance) (Zap Behaviour effect, partial eta-squared = 0.23); higher overall learning rates in the beneficial-zap conditions (Zap Outcome effect, partial eta-squared = 0.07); interaction such that Harm-Omission learning rates were lower than Benefit-Omission (partial eta-squared = 0.052)
- Fitted group-level attribution parameters: higher for omission than for action behaviors (Zap Behaviour effect, partial eta-squared = 0.038); no Zap Outcome effect (partial eta-squared < 0.001); interaction (partial eta-squared = 0.099) showing higher group-level attribution for behaviors with aversive contingency (Harm-Action and Benefit-Omission)
- All decision weights differed from zero in both outcome conditions: overall zap aversion (w0, negative-zap t(135) = -31.8; positive-zap t(112) = -23.36), more zapping when stars were far (w1), more zapping of close targets (w2), and more zapping of targets estimated as likely zappers (w3, negative-zap t(135) = 11.39; positive-zap t(112) = 6.88)

**Effect sizes:**

- partial eta-squared = 0.115 (Zap Behaviour, block 1); partial eta-squared = 0.122 (Zap Outcome, block 1); partial eta-squared = 0.008 (block 1 interaction); partial eta-squared = 0.044 (Zap-Behaviour Order, adaptation); partial eta-squared = 0.02 (Order x Outcome, adaptation); partial eta-squared < 0.0001 (Zap Outcome, adaptation); partial eta-squared = 0.23 (Zap Behaviour on learning rates); partial eta-squared = 0.07 (Zap Outcome on learning rates); partial eta-squared = 0.052 (interaction on learning rates); partial eta-squared = 0.038 (Zap Behaviour on group-level attribution); partial eta-squared < 0.001 (Zap Outcome on group-level attribution); partial eta-squared = 0.099 (interaction on group-level attribution). Supplementary re-analysis on the modeled subset: partial eta-squared = 0.05 (Zap-Behaviour Order), partial eta-squared = 0.024 (Order x Outcome), partial eta-squared < 0.0001 (Zap Outcome). No Cohen's d, r, R-squared, BF or odds ratios are reported; the remaining results are given as F and t statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (individual bot-players) and group (the three bot-players as a group) - **joint** (the model updates both an individual-level and a group-level estimate from the same observation) [social] |
| Source content | action/policy (whether an observed player zapped or avoided zapping when it had the opportunity) [social] |
| Target type | other (the specific target player) and group (all group members / the prevailing norm) - **joint** [social] |
| Target content | action/policy (the estimated probability that the target player, and by generalization the other players, will zap) [social] |

## Algorithmic level

**Winning model:** Biased-attribution model: delta-rule updating of each player's zap probability with separate learning rates for action and omission (LR_Zap, LR_Avoid) plus asymmetric group-level attribution to the other players (G_Zap, G_Avoid), feeding a logistic choice rule over w0-w3 with a free Prior (9 free parameters)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule prediction error updating combined with a logistic (softmax-like) choice function

**Class:** prediction error learning about others' action probabilities, with biased generalization/attribution from the observed individual to the group

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- w0 (baseline tendency to zap): negative-zap conditions -4.5 +/- 0.078, positive-zap conditions -5 +/- 0.11; w1 (weight on distance to star): 1.53 +/- 0.15 / 1.3 +/- 0.21; w2 (weight on distance to target player): -3.36 +/- 0.21 / -1.8 +/- 0.23; w3 [S] (weight on the learned zap probability of the target player): 4.59 +/- 0.22 / 3.74 +/- 0.27; LR_Zap [S] (learning rate for observed zaps/actions): 0.41 +/- 0.012 / 0.44 +/- 0.013; LR_Avoid [S] (learning rate for observed zap-avoidance/omissions): 0.12 +/- 0.01 / 0.3 +/- 0.015; G_Zap [S] (group-level attribution of an observed zap): 0.62 +/- 0.015 / 0.49 +/- 0.014; G_Avoid [S] (group-level attribution of an observed avoidance): 0.57 +/- 0.014 / 0.71 +/- 0.013; Prior (initial zap probability for all players at the start of block 1): 0.45 +/- 0.014 / 0.49 +/- 0.015. Values are mean +/- s.e.m. from Table 1 (negative-zap N = 136; positive-zap N = 113). Per-condition estimates for the four block orders are given in supplementary Table Rev3.

**Update rule (LLM generated):**

```text
ZapProb^p_{t+1} = ZapProb^p_t + { LR_Zap · (1 − ZapProb^p_t) if Z_t = 1; LR_Avoid · (0 − ZapProb^p_t) if Z_t = 0 } (Eq. 3.2); hybrid biased-attribution model adds ZapProb^Others_{t+1} = ZapProb^Others_t + { LR_Zap · (G_Zap − ZapProb^Others_t) if Z_t = 1; LR_Avoid · ((1 − G_Avoid) − ZapProb^Others_t) if Z_t = 0 } (Eq. 3.4); choice: p_t(Zap a target) = σ(w0 + w1 · StarDist_t + w2 · TargetDist_t + w3 · ZapProb^Target_t) (Eq. 3.1) (Section 3(c) 'Computational modelling', pp. 5-6)
```

**Social term (LLM generated):**

```text
The learned variable is the other players' zapping probability: Eq. 3.2 updates ZapProb^p_t of the observed player p from his observed zap (Z_t = 1) or avoidance (Z_t = 0), Eq. 3.4 transfers each observation to all other players scaled by G_Zap / (1 − G_Avoid), and w3 · ZapProb^Target_t in Eq. 3.1 weights the learned zap probability of the target in the participant's own zap decision (pp. 5-6)
```

**Social parameter(s):** G_Zap and G_Avoid: group-level attribution (generalization) parameters specifying how strongly an observed zap or zap-avoidance by one player is transferred to the estimated zap probability of the other group members (0.5 = non-informative transfer; 1 = full group-level norm inference). LR_Zap and LR_Avoid: separate learning rates for updating beliefs about others' zapping from observed actions versus omissions. w3: weight of the learned social estimate (target player's zap probability) on the participant's own decision to zap.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Individual model (originally called reciprocity model) | Rescorla-Wagner delta rule + logistic choice | 7 | DIC |
| Group model (originally called social-norm model) | Rescorla-Wagner delta rule + logistic choice | 7 | DIC |
| Hybrid biased-attribution model (winning) | Rescorla-Wagner delta rule + logistic choice | 9 | DIC |
| Biased-attribution model with separate first-hand (experienced) and second-hand (observed) learning rates | Rescorla-Wagner delta rule + logistic choice | 11 | DIC |

**Comparison metric:** Deviance Information Criterion (DIC), computed per individual

**Fitting method:** individual-level-fit (MCMC Metropolis-Hastings, in-house Matlab code with Marko Laine's MCMC toolbox; DRAM adaptive MCMC cited)

**Fitted data:** choice behavior (trial-by-trial decision to zap or not zap an available target player, across both experimental blocks)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Cognitive science

**Method:** behavioural (online; Amazon Mechanical Turk)

**Population:** healthy adults from the general population (online Amazon Mechanical Turk workers) (Adults; men mean 35.45 (SD 9.75), women mean 39.12 (SD 11.1); explicit minimum and maximum ages not reported)

**Sample size:** N = 276 recruited via Amazon Mechanical Turk (157 men, age mean 35.45, SD 9.75; 119 women, age mean 39.12, SD 11.1). Condition Ns: Harm-Action First N = 76, Harm-Omission First N = 71, Benefit-Omission First N = 63, Benefit-Action First N = 66. No participants excluded from the behavioral analyses; modeling used the N = 248 who zapped at least once (Table 1 reports negative-zap N = 136 and positive-zap N = 113, which sums to 249).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The current study's approach is limited in the sense that the learned social norms may not represent a long-lasting behaviour or tendency, as it does not rely on real-life contexts, such as monetary or resource sharing, which are common in the study of social norms
- some limitations arise from the use of bot-players instead of live-interaction with humans
- participants were not given explicit information regarding the identity of the other players, either if these were humans or bots, and while it is possible that during interactions with humans the patterns observed here will be amplified or different, participants' behaviour in the positive zaps conditions suggests that participants did treat the other players as if they were fellow participants, to some extent
- another limitation of the current experimental design was that the bot-players' behaviour was homogeneous, which meant that it was hard to distinguish between learning from first-hand experience (direct reciprocity) and second-hand observations (third-party reciprocity), and examining how people learn in a non-homogeneous environment, with different people displaying different norms
- participants who never zapped (28 of 276) had to be excluded from model fitting to avoid unreliable parameter estimation.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- ["all_models_tested (MEDIUM): parameter counts for the individual and group models (7) and the biased-attribution model (9) are counted from the equations and Table 1, not stated as counts in the text; Table S1, which would list them, was not available.", "all_models_tested (MEDIUM): the 11-parameter first-hand/second-hand model is described only in the revision letter, which states the description 'is now included in the supplementary materials'; the electronic supplementary material itself was not available to confirm.", "model_mb_mf (MEDIUM): classified as model-free because updating is a pure delta rule over observed zap/avoid events with no transition or outcome model; the paper does not use the MB/MF vocabulary.", "wc_rule3 (MEDIUM): scored Partial because simulations with fixed parameters were run and reported (supplementary Figures Rev8-Rev10), but they were added during revision after model fitting rather than before fitting real data.", "wc_rule8 (MEDIUM): scored Yes on the basis of supplementary Figure Rev6, in which smoothed model-predicted zap rates are overlaid on the observed group-average zapping timeline for all four conditions; this is a predictive check but no formal posterior predictive statistic is reported.", "wc_rule10 (HIGH for data/code availability, but note): the paper gives https://osf.io/f6erm/ for all datasets and code; the link was not opened or verified during this extraction.", "sample_size (MEDIUM): the modeled N is internally inconsistent across the paper (248 in text, 136 + 113 = 249 in Table 1, 130 implied by t(129) in the revision letter).", "effect_size (HIGH as transcribed, but incomplete): the paper reports only partial eta-squared for the ANOVAs; no standardized effect size is given for the model comparison or the parameter t-tests.", "ecological_validity (MEDIUM): interpretive summary, not a single statement in the paper.", "eligibility_flag (HIGH): the automated-agent flag follows directly from the paper's own statement that all three other players were bot-players."]

---

Study ID `138cd6d20af5b495d_s1` · [Open this study on the review website](../index.html#paper/hertz2021a)
