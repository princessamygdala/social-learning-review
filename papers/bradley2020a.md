# Bradley et al. (2020)

**Victory is its own reward: Oxytocin increases costly competitive behavior in schizophrenia**

Bradley, E. R., Brustkern, J., De Coster, L., van den Bos, W., McClure, S. M., Seitz, A., & Woolley, J. D. (2020). Victory is its own reward: Oxytocin increases costly competitive behavior in schizophrenia. *Psychological Medicine, 50*, 674–682. https://doi.org/10.1017/S0033291719000552

2020 · peer-reviewed journal · [DOI: 10.1017/S0033291719000552](https://doi.org/10.1017/S0033291719000552)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: pharmacological, Clinical or lesion, Pharmacology, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Modeling the auction with separate terms for winning and for monetary payoff shows that the pull toward beating other people is a distinct component of value rather than a byproduct of poor learning or risk seeking. Oxytocin raised the weight placed on winning without altering learning rate or choice consistency, and in patients this translated into persistent costly overbidding, locating the drug effect in social reward valuation rather than in learning itself.

**Research question (LLM generated):** Whether the value of winning a competition against others can be separated from the value of money, and whether oxytocin changes that social component in schizophrenia.

**Study focus (LLM generated):** Social reward learning in competitive bidding; oxytocin effects on sensitivity to social reward in schizophrenia

**Task description:** Participants bid against five virtual players over 35 trials in a common-value auction, where overbidding increases the chance of winning (social reward) but leads to monetary losses. Before bidding, participants were taught the optimal risk-neutral strategy (RNNE), creating a measurable tension between monetary and social reward.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint social/monetary outcomes from competitive auction; other (virtual competitors' bids determine win/loss); self (own bid determines outcome) |
| Target (learns about) | Own bidding policy (non-social); subjective value of social reward from winning (social) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | rho_win, rho_loss, α, θ |
| θ, social parameter | ρ_win |
| Y, fit to | choice behavior (bid factor across 35 trials) |

## Computational level

**Players:** Single agent (participant), multi-target (5 virtual opponents)

**Agent constellation:** Group (Participant bids each trial against 5 co-present virtual opponents in a common-value auction (deceptively framed as live humans); opponents do not individually respond to the learner's specific actions, and there is no network/hierarchy structure or sequential chain, so Group (multi-partner rounds) fits best.)

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Competition; Pharmacological intervention; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Evaluation: Estimating the subjective value of winning the auction (rho_win) and of losing it (rho_loss) relative to the monetary gain or loss produced by each bid factor.
- Action / policy: Selecting a bid on each of 35 trials, i.e. adjusting the bid factor upward or downward relative to the taught risk-neutral (RNNE) strategy across trials.

**Partner type:** artificial (Five virtual competitors; participants were told the other players were at different locations, but no one was bidding in real time. Four participants who did not believe they played against humans were excluded.)

**Setting:** lab

**Stimuli:** Virtual suitcase items with estimated value ranges, photos of virtual competitors and participant, monetary outcomes, win/loss feedback sounds

**Keywords:** Auctions, computational modeling, decision-making, oxytocin, psychosis, reinforcement learning, reward, schizophrenia

### Main results and effect sizes

- Main Results:
- Group x trial interaction on bid factor: controls decreased bids over time (b = -0.0075, t = -4.58, p = 4.7e-06), patients did not (b = -0.0026, t = -1.35, p = 0.18) (group x trial: b = 0.0053, t = 2.18)
- Drug x trial interaction on bid factor: placebo group decreased bids over time (b = -0.0074, t = -4.40), oxytocin group did not (b = -0.003, t = -1.62) (drug x trial: b = 0.0049, t = 2.01)
- Oxytocin increased social motivation to win (ρ_win) in schizophrenia (Mann-Whitney U = 30.00, p < 0.001) and trend-level in controls (U = 227.00, p = 0.10)
- Kruskal-Wallis across 4 groups for ρ_win: H(3) = 19.49, p < 0.001
- No group or drug differences for ρ_loss (H(3) = 0.62, p = 0.891), α (H(3) = 2.89, p = 0.442), or θ (H(3) = 0.51, p = 0.918)
- Trial-by-trial analysis: Group x Drug interaction on bid adjustment, F(1,75) = 162.35, p < 0.001, ηp² = 0.68
- Schizophrenia oxytocin vs placebo bid-outcome correlation: t(30) = 17.02, d > 1
- No group or drug effects on Devil's Task (risk-taking control)

**Effect sizes:**

- ηp² = 0.68 (Group x Drug interaction on trial-by-trial bid adjustment); d > 1 (schizophrenia OT vs PL bid-outcome correlation)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (virtual competitors in auction) -- **joint** (outcome jointly determined by own bid and others' bids) [social] |
| Source content | outcome (monetary win/loss from auction) [non-social] |
| Target type | self (own bidding strategy) [non-social] |
| Target content | action/policy (optimal bid factor) [non-social] |

## Algorithmic level

**Winning model:** RL with social preferences (4 params: ρ_win [S], ρ_loss [S], α, θ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with social utility

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- ρ_win [S]: Social value of winning the auction (additional utility from winning beyond monetary outcome). No mean fitted value reported across full sample; significant difference between groups: higher in schizophrenia+OT condition.
- ρ_loss [S]: Disutility of losing the auction (aversive value of not winning, independent of monetary loss). No group or drug differences (H(3) = 0.62, p = 0.891).
- α: Learning rate governing update of expected value based on prediction error. No group or drug differences (H(3) = 2.89, p = 0.442).
- θ: Response variability / noise parameter in softmax decision function. No group or drug differences (H(3) = 0.51, p = 0.918).

**Update rule (LLM generated):**

$$
\delta (\kappa ) = U(\kappa ) - V(\kappa ); V(\kappa ) = V(\kappa ) + \alpha \cdot \delta
$$

**Social term (LLM generated):**

```text
U_i = χ_0 − b_i + ρ_win if the i-th participant is the winner; −ρ_loss otherwise (Supplementary Information, S2.4.1; ρ_win = social value of winning, ρ_loss = disutility of losing beyond the monetary outcome)
```

**Social parameter(s):** ρ_win — the additional utility derived from winning the auction (social status reward), beyond monetary outcome. Significantly increased by oxytocin in schizophrenia group (U = 30.00, p < 0.001).

**Social parameter, fitted value:** ρ_win

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full RL (ρ_win + ρ_loss + α + θ) | Rescorla-Wagner | 4 | BIC = 18269 |
| Base RL (α + θ only) | Rescorla-Wagner | 2 | BIC = 21238 |
| RL + ρ_loss (α + θ + ρ_loss) | Rescorla-Wagner | 3 | BIC = 21367 |
| RL + ρ_win (α + θ + ρ_win) | Rescorla-Wagner | 3 | BIC = 18924 |

**Comparison metric:** BIC (Bayesian Information Criterion)

**Fitting method:** individual-level-fit (simplex optimization algorithm in Matlab, individual parameter estimates compared across groups)

**Fitted data:** choice behavior (bid factor across 35 trials)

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

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Psychology

**Method:** behavioral (pharmacological manipulation: oxytocin vs. placebo, double-blind RCT)

**Population:** mixed (M=43.16 (SD=13.69))

**Sample size:** N = 88 (51 healthy controls [26 PL, 25 OT], 37 schizophrenia patients [22 PL, 15 OT]); all male; after exclusions from original N = 93 (54 controls, 39 patients). Ages: controls PL M = 43.16 (SD = 13.69), controls OT M = 44.88 (SD = 12.21); patients PL M = 46.23 (SD = 13.6), patients OT M = 40.47 (SD = 12.23).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Despite the interactive nature of the Auction Game and steps we took to maximize the feeling of being in a real social context, it does not reflect the true complexity of real-world interaction"
- "we did not include a condition in which participants played against a computer to control for impairments in nonsocial reinforcement learning"
- "we did not assess cognition, which is relevant given that cognitive limitations are a potential cause of overbidding in healthy people and cognitive impairment has been linked to deficits in reinforcement learning in schizophrenia"
- "we enrolled only men in this study, and results are not generalizable to women given oxytocin's sexually dimorphic effects"
- "the pharmacodynamics of intranasal oxytocin are poorly understood"
- "our sample size is modest
- replication and extension of our findings by others is critical

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence — mean fitted values for all parameters not reported; only non-parametric group comparisons provided
- winning_model formula: MEDIUM confidence — exact equations in the text have missing symbols (likely due to PDF-to-text extraction artifacts); full model described in van den Bos et al. (2013b) and partially in supplement
- effect_size: HIGH confidence — ηp² = 0.68 and d > 1 directly reported

## Task figure

![Task figure](../task_figures/a00410a50b2a7157b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a00410a50b2a7157b_s1` · [Open this study on the review website](../index.html#paper/bradley2020a)
