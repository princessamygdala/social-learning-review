# Rebholz et al. (2023)

**Bayesian Advice Taking: Adaptive Strategy Selection in Sequential Advice Seeking**

Rebholz, T. R., Hütter, M., & Voss, A. (2023). Bayesian advice taking: Adaptive strategy selection in sequential advice seeking [Preprint]. PsyArXiv. https://doi.org/10.31234/osf.io/y8x92

2023 · preprint · [DOI: 10.31234/osf.io/y8x92](https://doi.org/10.31234/osf.io/y8x92)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do people integrate multiple sequentially sampled pieces of advice into their judgments, and which belief-updating strategies (Bayesian step-by-step compromising, end-of-sequence compromising, choosing self, choosing others) describe inter- and intra-individual differences in sequential advice taking.

**Study focus (LLM generated):** Learning from advice (judge-advisor system with active, sequential advice sampling); how people integrate multiple sequentially sampled external opinions with their own initial belief, and whether the integration strategy is selected adaptively across trials and items

**Task description:** Participants estimated the airline distance between 20 pairs of European cities, first giving an independent best guess plus lower and upper bounds of an 80% confidence interval, then sequentially sampling up to 20 pieces of advice (ostensibly judgments of previous participants) before entering a final best guess and interval, with a performance-contingent bonus for accuracy of the final judgment. Advice values were in fact randomly drawn from normal distributions whose means were manipulated to be close versus intermediately distant from the participant's initial judgment (within subjects) and whose sampling was either free or costly (6 s delay per sample; between subjects).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; sequentially sampled advisors' numeric distance estimates |
| Target (learns about) | world; the true airline distance between two cities (and, in the Step-by-Step model only, the precision/credibility of advice) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | none free (fixed a priori: L_0 = 4 internal sample size; T_0^2 = S_0^2; inputs E_0, S_0, sampled advice A_1..A_K) |
| Y, fit to | self-report judgments and confidence: participants' final numeric distance estimates (log-transformed) and their final 80% confidence-interval bounds converted to a standard deviation (Eq. 16); no choice data, response times or neural data |

## Computational level

**Players:** Single agent (participant), multi-target (up to 20 advisors sampled per trial, ostensibly prior participants); advisors are anonymous, non-interactive and never respond to the participant

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Advice taking; Social information seeking; Social cue integration; Strategy arbitration and selection; Confidence and information weighting

**Agent goal:**

- Inference: Inferring the true airline distance between two European cities (posterior best guess and confidence) by combining one's normally distributed prior belief with each sampled piece of advice; in the Step-by-Step model the precision of advice is inferred alongside from the squared distance of each advice to the current belief.

**Partner type:** artificial (Advice was presented as judgments of previous participants but was in fact randomly drawn from normal distributions whose means were manipulated relative to the participant's own initial judgment (close vs intermediate distance).)

**Setting:** lab

**Stimuli:** Names of 20 European city pairs; participants' own numeric distance estimates and 80% confidence-interval bounds; numeric advice values (others' alleged distance estimates); monetary accuracy bonus

### Main results and effect sizes

- End-of-Sequence Bayesian compromising (equivalent to egocentrically weighted cumulative averaging) predicted final judgments best: mean absolute prediction error (APE) of log final judgment M = 0.1241, 95% CI [0.1172, 0.1309], SD = 0.1746, vs. Step-by-Step compromising M = 0.1341 [0.1266, 0.1416], choosing others M = 0.1864 [0.1752, 0.1977], choosing self M = 0.2189 [0.2070, 0.2309] (n = 2488 trials); both compromising strategies beat both choosing strategies (non-overlapping 95% CIs)
- The ranking reverses for the confidence/spread parameter: APE of final SD was lowest for choosing self M = 0.1127 [0.1063, 0.1190], then Step-by-Step M = 0.1180 [0.1131, 0.1229], End-of-Sequence M = 0.1284 [0.1226, 0.1342], choosing others M = 0.1950 [0.1878, 0.2023]
- Judgment and confidence predictability were only weakly related for three of four strategies (R-squared = 0.05 choosing self, 0.03 Step-by-Step, 0.04 choosing others) but moderately related for End-of-Sequence compromising (R-squared = 0.25)
- Per-participant shares of best-fitting strategy (holistic Kullback-Leibler divergence, n = 127 participants): End-of-Sequence M = 0.3100 [0.2776, 0.3423], Step-by-Step M = 0.2919 [0.2564, 0.3275], choosing self M = 0.2800 [0.2394, 0.3205], choosing others M = 0.1181 [0.0866, 0.1497]; on average 60.19% of strategy selections were some form of compromising
- Strategy shares reversed by advice distance: for close advice, choosing self M = 0.3725 [0.3229, 0.4220] exceeded Step-by-Step M = 0.2438 [0.2042, 0.2833]; for intermediate-distance advice, Step-by-Step M = 0.3383 [0.2965, 0.3801] exceeded choosing self M = 0.1881 [0.1468, 0.2294]
- Virtually all participants' best-fitting strategy varied across items and trials (shares strictly below 100% for most participants and strategies); one participant was perfectly described as a self-chooser across all items, and in the intermediate-distance condition one was perfectly an End-of-Sequence compromiser and two perfectly other-choosers
- Egocentrism was as pronounced as in single advice taking: final judgments were identical to initial judgments on 28.78% of trials, and the Step-by-Step Bayesian weight of advice fell below the equal-weighting benchmark 1/(k+1) on 31.63% of sampling trials; the Step-by-Step WOA never had confidence below perceived advice precision for k > 1 (top-left cell of Table 1 unpopulated)
- The two compromising strategies' advice-weighting measures correlated strongly, Pearson's r(14561) = 0.7632, despite frequent per-participant ranking reversals
- Trials best described by Step-by-Step compromising had smaller final advice samples (M = 4.42 [4.09, 4.75]) than End-of-Sequence (M = 7.47 [7.05, 7.90]) or choosing others (M = 7.05 [6.44, 7.66]); choosing-self trials M = 5.07 [4.68, 5.45]
- Absolute judgment shifts were larger for intermediate advice (M = 0.3824 [0.3636, 0.4012], SD = 0.3390) than close advice (M = 0.0550 [0.0482, 0.0617], SD = 0.1214), t(1560.06) = 32.09; belief SDs decreased more in the close (M = -0.0912 [-0.1011, -0.0812]) than intermediate (M = -0.0592 [-0.0694, -0.0491]) condition, t(2485.51) = -4.41
- Free sampling yielded far more advice (M = 9.2392 [8.9018, 9.5766], SD = 5.9676) than costly sampling (M = 2.6783 [2.5827, 2.7740], SD = 1.7475), t(1395.79) = 36.70
- Contrary total-weight (End-of-Sequence perspective) recency prediction held only partly: later advice carried less total Step-by-Step weight than earlier advice on 16.24% of sampling trials
- Model-space incompleteness: the mean share of choosing-self best fits for final judgment (M = 0.3844 [0.3459, 0.4229]) significantly exceeded the 28.78% of trials on which judgments actually did not change, indicating strategies not included in the comparison

**Effect sizes:**

- Means with 95% CIs and SDs for absolute prediction error, Kullback-Leibler divergence, best-fit shares and sample sizes (see main_result). R-squared for the judgment-vs-confidence predictability relation: 0.05 (choosing self), 0.03 (Step-by-Step), 0.25 (End-of-Sequence), 0.04 (choosing others). Pearson's r(14561) = 0.7632 between the two compromising strategies' advice weights. Welch t-statistics reported for the condition contrasts (t(1560.06) = 32.09 for judgment shift by distance; t(2485.51) = -4.41 for SD change by distance; t(1395.79) = 36.70 for sample size by sampling cost) — the paper reports these as test statistics only and gives no standardized effect size (no Cohen's d, eta-squared, BF, BIC or AIC anywhere).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (up to 20 advisors per trial, presented as participants of a previous study) [social] |
| Source content | state (advisors' expressed judgments, i.e., their beliefs about the world state) [social] |
| Target type | world (the true airline distance between a pair of European cities) [non-social] |
| Target content | state (world state: the true distance), together with the participant's own confidence about it [non-social] |

## Algorithmic level

**Winning model:** End-of-Sequence Bayesian compromising (hierarchical normal-inverse-chi-squared updating): E_K = (L_0/L_K)*E_0 + (K/L_K)*mean(A), with L_K = L_0 + K and S_K^2 = (L_0/L_K)*S_0^2 + (L_0*K/L_K^2)*(mean(A) - E_0)^2 + ((K-1)/L_K)*S_A^2; internal sample size fixed a priori at L_0 = 4, so the strategy is egocentrically weighted cumulative averaging (it reduces to plain cumulative averaging at L_0 = 1). No free parameters were estimated. Qualifier: this model won on final judgment (APE) and on per-participant share of best fits, but Step-by-Step Bayesian compromising predicted final confidence/SD better, and the two strategies' best-fit shares overlap.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (conjugate normal / normal-inverse-chi-squared and scaled inverse-chi-squared updating); comparison set also includes two parameter-free heuristic rules

**Class:** information integration / opinion weighting across sequentially sampled sources, with post hoc trial-level strategy identification

**MB / MF / Bayesian:** Bayesian (two of the four strategies are Bayesian belief-updating accounts; the other two are parameter-free heuristic rules). Not reinforcement learning — no reward prediction error, no MB/MF distinction applies.

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- No free parameters were estimated for any of the four strategies; every prediction is computed deterministically from observed quantities. Fixed/assumed constants: L_0 = 4 (internal sample size, i.e., number of internal judgment samples assumed to underlie the initial judgment; set a priori from Rauhut & Lorenz, 2011, and working-memory arguments; robustness reported qualitatively for L_0 = 3 and L_0 = 5); lambda_0 = L_0 (initial degrees of freedom); T_0^2 = S_0^2 (initial expected advice variance set equal to the participant's own initial variance). Observed inputs: E_0 (initial best guess), S_0 / C_0 = S_0^{-2} (initial confidence, derived from the 80% confidence-interval bounds via Eq. 16), A_1..A_K (the advice actually sampled), K (trial-specific sample size, 1-20). Model-derived latent quantities (computed, not fitted): E_k (updated judgment), C_k (updated confidence), T_k^2 / P_k [S] (belief about advice variance / perceived advice precision), W_{A_k} [S] (step-wise weight of advice), W_{A_k}^K [S] (total End-of-Sequence weight of advice A_k, Eq. 18). Separately, descriptive log-logistic decay curves W = 1/(1 + (k/alpha)^beta) with scale alpha and shape beta were fitted to the Step-by-Step WOA trajectories in Figure 10, but their numeric values are not reported.

**Update rule (LLM generated):**

```text
Ê_K = (L_0/L_K) E_0 + (K/L_K) Ā (13); L_K = L_0 + K (14); Ŝ²_K = (L_0/L_K) S²_0 + (L_0 K / L²_K)(Ā − E_0)² + ((K−1)/L_K) S²_A (15), where Ā = (1/K) Σ_{k=1}^{K} A_k and S²_A = (1/(K−1)) Σ_{k=1}^{K} (A_k − Ā)²; joint prior (θ, τ²) ~ N-Inv-χ²(E_0, L_0; λ_0, T²_0) (12) (Section 'End-of-Sequence' hierarchical Bayesian account, pp. 11-13)
```

**Social term (LLM generated):**

$$
(K/L_K) \bar{A} in \hat{E}_K = (L_0/L_K) E_0 + (K/L_K) \bar{A}
$$

**Social parameter(s):** [S] W_{A_k} — the weight of advice, W_{A_k} = P_k/(C_{k-1} + P_k) (Eq. 11): the weight the judge gives to another person's judgment relative to their own at sampling step k, determined by the relative precision of the two sources. [S] P_k = T_k^{-2} — perceived precision (credibility) of advice, updated on each step by the squared distance of the new advisor's judgment from the current belief (Eq. 10), so that a more deviant advisor is treated as less reliable ('external inconsistency discounting'). Both are internal to the Step-by-Step model only; the End-of-Sequence winner has no step-wise social weight, its advice weight being fixed at K/(L_0 + K). CRITICAL CAVEAT: neither is a free fitted parameter. The only quantity the modelers set is L_0 = 4, which is fixed a priori and which alone determines the degree of egocentric discounting in both compromising models. There is no estimated individual-differences social parameter in this paper.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Choosing Self | heuristic decision rule (descriptive, non-Bayesian) | 0 | APE of log final judgment and of final SD; Kullback-Leibler divergence of the final belief distribution; share of trials on which it is the best-fitting strategy |
| Step-by-Step Bayesian compromising (sequential Bayesian) | Bayesian belief updating (conjugate normal-normal for judgment/confidence plus scaled inverse-chi-squared for advice variance) | 0 | APE of log final judgment and of final SD; Kullback-Leibler divergence; share of best fits |
| End-of-Sequence Bayesian compromising (hierarchical Bayesian) — WINNER on final judgment | Bayesian belief updating (joint normal-inverse-chi-squared prior over judgment and variance) | 0 | APE of log final judgment and of final SD; Kullback-Leibler divergence; share of best fits |
| Choosing Others | heuristic decision rule (descriptive, non-Bayesian) | 0 | APE of log final judgment and of final SD; Kullback-Leibler divergence (1947 of 2488 trials usable; infinite KLD dropped because advice variance is zero when K = 1); share of best fits |

**Comparison metric:** Absolute prediction error (APE) of the log-transformed final judgment and of the final standard deviation, and Kullback-Leibler divergence (Eq. 17) between the predicted and the actual final normal belief distribution as a holistic measure; strategies compared by overlap of 95% CIs, and by the per-trial and per-participant share of trials on which each strategy had the lowest error. No information criterion, likelihood, Bayes factor or exceedance probability is reported anywhere (no BIC, AIC, LOOIC, BMS, LRT, or cross-validation).

**Fitting method:** params-calculated-independently (also simulate-and-compare in spirit): each of the four strategies generates a deterministic prediction of the final belief distribution from the participant's observed initial judgment, observed initial confidence interval, and the advice values they actually sampled, with L_0 = 4 fixed a priori. No maximum-likelihood or Bayesian estimation of participant-level parameters was performed, and there is no group-level or individual-level fitting in the usual sense.

**Fitted data:** self-report judgments and confidence: participants' final numeric distance estimates (log-transformed) and their final 80% confidence-interval bounds converted to a standard deviation (Eq. 16); no choice data, response times or neural data

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- purely behavioral modeling reanalysis)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (modeling reanalysis of a laboratory computer-based experiment: Ache, 2017, Experiment 5)

**Population:** Healthy adults, laboratory sample (data collected at Eberhard Karls University of Tübingen for Ache, 2017, Experiment 5); no clinical or developmental subgroups (Not reported in this paper (reanalysis of Ache, 2017, Experiment 5; demographics are not reproduced here))

**Sample size:** N = 128 collected in Ache (2017, Experiment 5); one participant was excluded completely, so N = 127 participants enter all model analyses (Tables A5-A7 report Obs. = 127). Trial level: 2488 trials analyzed (1242 close-advice, 1246 intermediate-advice) after excluding 48 trials (1.88%) whose confidence intervals did not contain the best guess, 18 trials (0.70%) with lower bounds at or below 1 km, and 6 trials (0.23%) stating deterministic (infinite) confidence. Between-subjects split into free vs costly sampling conditions; the per-condition Ns are not reported in this paper. Age, gender and other demographics are not reported here.

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "empirical findings of overconfidence restrict the applicability of a normative model that implements step-wise judgment updating exclusively based on relative confidence"
- "the typically overestimated level of confidence relative to advice precision threatens the applicability or validity of Equation 3"
- "the mathematical operations necessary to transform the confidence intervals from Experiment 5 of Ache (2017) to unidimensional measures of spread (see Equation 16) introduce error"
- "standard normal quantiles are not in line with assuming small internal samples of size L_0 = 4 in the Bayesian account"
- "we also obtained initial evidence suggesting that the four models may not capture all factors influencing confidence and weighting in multiple advice taking"
- "this divergence of predicted and actual behavior suggests that participants may apply additional strategies that were not contained in our model comparison"
- "An extended model comparison in future research should also include further reasonable strategies for sequential advice seeking"
- "The implementation of End-of-Sequence compromising such that all judges apply the same weighting strategies across items j and time k precludes adaptive judgment aggregation"
- "Whereas this strategy entails a minor advantage over Step-by-Step compromising in terms of prediction performance, it is rather unrealistic in light of findings from the traditional JAS"
- "Sum-to-one constraining implies that the Bayesian account does not allow for over- or underweighting of advice. Therefore, Bayesian updating has similar conceptual problems as the ratio-of-differences formula"
- "the sequential Bayesian account entails opposing kinds of serial weighting patterns depending on the time perspective. Future research could draw on empirically observed order effects ... to render the Step-by-Step compromising model more flexible with respect to serial positioning"
- "Directly asking participants about their perceived internal sample sizes is likely biased and unreliable"
- "more flexible distributional assumptions could easily be implemented at the expense of modeling parsimony and analytical solutions"
- "Therefore, posterior confidence thresholds are natural candidates for defining informative stopping criteria to predict participants' sampling decisions in future research" (i.e., sampling/stopping is not modeled here)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- publication_type (MEDIUM): the manuscript carries no journal information and Crossref returns DOI 10.31234/osf.io/y8x92 as 'posted-content' dated 2023-02-23, with no journal-article version of this title found in a Crossref author search; coded as preprint, but publication status could have changed. NOTE: an earlier extraction in data/review_categorized_batch11.csv (row b11_101) cites this as 'Cognition (2024)' — that venue and year are not supported by anything in the paper or by Crossref and should be corrected. | winning_model (MEDIUM): End-of-Sequence compromising wins on final judgment APE and on mean share of best fits (0.3100), but its lead over Step-by-Step (0.2919) is small with overlapping CIs, and Step-by-Step wins on final SD; describing a single unambiguous winner overstates the separation. | model_mb_mf (HIGH but note): coded 'Bayesian'; the MB/MF distinction is simply inapplicable since no reinforcement learning model is involved. | wc_rule3 (MEDIUM): scored Partial because Figure 1 shows an artificial-data worked example of Step-by-Step compromising and Table 1 derives the model's limiting behavior analytically before the empirical application, but there is no systematic simulation study of generated data. | wc_rule4 (MEDIUM): scored No because no free parameter was estimated by MLE or Bayesian estimation; the models are deterministic predictions from observed data with L_0 fixed a priori. A reader who counts 'the models are Bayesian' as fitting would score this differently, so the reason is recorded here. | wc_rule8 (MEDIUM): scored Partial because prediction error against the observed final judgment and SD, plus the holistic KLD, functions as a predictive check of the winning model, but it is the same computation as the model comparison itself, on the same data, with no out-of-sample or generated-data validation. | model_params fitted values (LOW): the scale (alpha) and shape (beta) of the log-logistic WOA decay curves in Figure 10 are estimated but their numeric values are never reported. | learning_about / target coding (MEDIUM): the primary target is a non-social world quantity; a social target (perceived advisor precision) exists but only inside the Step-by-Step model, not in the winning End-of-Sequence model, so any single-label coding loses information. | sample_size demographics (LOW): age, gender, recruitment and the per-condition Ns of the free vs costly split are absent from this paper. | effect_size (MEDIUM): no standardized effect sizes are reported anywhere; means, CIs, SDs, two R-squared sets, one correlation and three Welch t-statistics are all that exist.

---

Study ID `231514c7371a9ca2c_s1` · [Open this study on the review website](../index.html#paper/rebholz2023a)
