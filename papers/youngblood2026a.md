# Youngblood et al. (2026)

**Simulation-based inference with deep learning suggests speed climbers combine innovation and copying to improve performance**

Youngblood, M., & Passmore, S. (2026). Simulation-based inference with deep learning suggests speed climbers combine innovation and copying to improve performance. Proceedings of the Royal Society B: Biological Sciences, 293, 20251433. https://doi.org/10.1098/rspb.2025.1433

2026 · peer-reviewed journal · [DOI: 10.1098/rspb.2025.1433](https://doi.org/10.1098/rspb.2025.1433)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 10

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral · neural, Healthy adults, Anthropology / Cultural evolution, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Cumulative cultural evolution and social learning strategies in a real competitive domain: how much competitive speed climbers innovate (modify a route by skipping holds through individual exploration) versus copy (adopt the route of a top competitor through social learning), and what governs the balance, specifically whether innovation and copying depend on an athlete's own current performance, on population size, and on time. The paper also asks whether the observed mix is optimal for minimizing climbing times and for maintaining route diversity.

**Task description:** This is an observational, archival study rather than a task: the authors fitted an agent-based model of innovation and copying to the results of all International Federation of Sport Climbing World Cups and World Championships from 2007 to 2019 (87 competitions, 7724 speed climbing runs, 971 athletes), in which athletes race to the top of a standardized 15 m wall with 20 holds and are scored on time alone. A secondary descriptive analysis used 137 manually transcribed route sequences from the finals of five IFSC World Championships (2012, 2014, 2016, 2018, 2019) to test whether demographic factors explain performance, hold use, or adoption of the 'Reza' innovation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other/group (the route sequences and resulting times of the fastest proportion of competitors in that year) for copying; self/world (exploration of the physical solution space by skipping holds) for innovation. |
| Target (learns about) | World; which sequence of holds on the standardized wall produces the fastest climbing time, i.e. one's own route policy. Not about any person's traits or intentions. |
| f, model | evolutionary or cultural transmission model |
| θ, social parameter | lambda |
| Y, fit to | Archival performance data: the annual distribution of record climbing times from 7724 competition runs by 971 athletes across 87 IFSC competitions, 2007-2019. The secondary analyses used 137 manually video-transcribed route sequences (binary hold usage) from 67 athletes in five World Championship finals, plus publicly sourced age, career start date, height and weight. No choice data, no response times, no self-reports, no neural data; the learning events themselves (acts of copying or innovating) are never observed and are inferred from the time series. |

## Computational level

**Players:** Multi-agent population, competitive and asymmetric in ability: in the model, one agent per real athlete, entering and exiting the sport in the same years as the real climber, so population growth and turnover match the real dataset exactly (91 competitors in 2007, 38 women and 53 men; 314 in 2019, 208 women and 171 men, as printed in the paper). Women and men are modeled as a single population because they copy route sequences from one another, although they are allowed separate athletic improvement parameters. Copying is directed at the fastest proportion tau of the population in a given year.

**Agent constellation:** Group

**Topic (LLM generated):** Learning strategies, modalities and selection; Groups, identity and social structure; Individual versus social learning trade-off; Copy strategies; Cultural transmission

**Agent goal:**

- Evaluation: Evaluating candidate hold sequences by the climbing time they yield, both for one's own innovations (skipping a hold) and for the routes compiled from the fastest competitors, and keeping the best option.
- Action / policy: Selecting which sequence of the 20 standardized holds to climb, and on each year whether to arrive at it by innovating (modifying one's own route) or by copying the preferred route of a top competitor, with individual probabilities mu_i and lambda_i modulated by year, current record time and population size.

**Partner type:** human (The agents in the model stand for real competitive climbers, and the information copied is the route sequences of real top competitors; there is no experimental partner because no one was tested in a task.)

**Setting:** field

**Stimuli:** None in the experimental sense. The real-world materials are the standardized IFSC speed climbing wall (15 m, 20 handholds, side-by-side lanes) and the route sequences climbers use on it; the data are official competition times and, for the validation analysis, video-transcribed hold-by-hold route sequences together with athletes' age, career start date, height and weight collected from Wikipedia, Digital Rock and the IFSC website.

### Main results and effect sizes

- Fitted baseline probabilities: copying 0.37 (95% CI 0.27-0.48) and innovation 0.26 (95% CI 0.17-0.36), i.e. both are used at a fairly high rate with copying only slightly more likely. These are probabilities of ATTEMPTS; the actual realized rates averaged across 10,000 posterior simulations were innovation 0.24 and copying 0.29, making agents about 1.2 times as likely to copy as to innovate.
- After accounting for a negative time trend, innovation was more likely in agents with slower (higher) current record times and less likely as population size increased; copying showed only a very weak time trend and was unaffected by population size or by an agent's current record time.
- Athletic improvement: asymptotic lower bound phi = 0.268 (95% CI 0.251-0.286) for women and 0.490 (95% CI 0.469-0.514) for men; rate alpha = 1.792 (95% CI 1.733-1.855) for women and 2.574 (95% CI 2.430-2.724) for men, implying women spent about 83% less time on handholds in 2019 than in 2007 compared with about 51% for men, but improved at a slower rate.
- Posterior predictive checks: the fitted model reproduced the observed 2019 distribution of climbing times, the common route sequences (including the skipped ninth and seventeenth holds, the optional upper starting hold no. 2, and the 'Reza', hold no. 4), and approximately the number of holds skipped, although it slightly underestimated holds skipped in 2019 (estimated median of four) and overestimated the number of distinct routes in 2019 (about 24 simulated versus 15.02, 95% CI 3.51-26.53, estimated from the real 2019 World Championship data with an unseen-species model).
- Parameter recovery from the held-out testing set: R-squared = 0.70 (baseline innovation), 0.76 (baseline copying), 0.92 (lower bound of improvement, men), 0.91 (lower bound, women), 0.58 and 0.54 (rate of improvement, men and women), approximately 0.21-0.61 for the interaction terms, and 0.02 for tau, the proportion of top climbers copied from, which was not recoverable but was retained as a free parameter to avoid biasing the copying estimate.
- Optimality analysis over an 11 x 11 grid of innovation and copying probabilities (1000 simulations per cell): the fitted copying level sits within the optimal zone for average agents and just above it for the best agents, but much higher innovation would improve times for both; the estimated 'sweet spot' for most climbers is an innovation probability of about 0.7 with copying about 0.3.
- Route diversity was maximized (about 80 routes) at intermediate innovation with rare copying, but that regime produced very poor times; the fitted model shows an initial 2-5 year rise in route richness and Shannon diversity followed by a 7-10 year decay.
- Transcribed route sequences: age (estimate -0.179, 95% CrI [-0.368, 0.011]), career length (0.074, [-0.136, 0.283]), height (0.039, [-0.180, 0.294]) and weight (-0.083, [-0.309, 0.123]) had no credible effect on climbing time; none of age, career, height, weight, gender or 2016 rank predicted adoption of the 'Reza' in 2018/2019 (all 95% CrIs overlapping zero). Height and weight did affect use of some holds: taller and heavier climbers were more likely to use hold 2 (height 2.100, 95% CrI [0.695, 3.478]; weight 1.201 in the supplement table, marked significant in the main text at 1.457) and less likely to use hold 14 (height -1.633, [-2.910, -0.471]; weight -1.386, [-2.809, -0.016]); taller climbers were less likely to use hold 5 (-1.915, [-3.213, -0.755]). 62.5% of holds showed no demographic effect.

**Effect sizes:**

- No conventional effect sizes (no d, eta-squared, BF, OR). The paper reports Bayesian posterior medians with 95% credible/confidence intervals and parameter-recovery R-squared values. Key posteriors: copying 0.37 [0.27, 0.48]; innovation 0.26 [0.17, 0.36]; realized rates copying 0.29 and innovation 0.24 (ratio about 1.2); phi_women 0.268 [0.251, 0.286]; phi_men 0.490 [0.469, 0.514]; alpha_women 1.792 [1.733, 1.855]; alpha_men 2.574 [2.430, 2.724]. Recovery R-squared: 0.70 innovation, 0.76 copying, 0.92 and 0.91 improvement lower bounds (men, women), 0.58 and 0.54 improvement rates, approximately 0.21-0.61 interactions, 0.02 for tau. Regression estimates with 95% credible intervals for the transcribed-sequence analyses are listed in main_result (Tables 2-4 and supplementary Table S3); the only intervals excluding zero concern height and weight effects on holds 2, 5 and 14. Real 2019 route count from an unseen-species estimator: 15.02 [3.51, 26.53].

### Source and target

| Role | Coded value |
|---|---|
| Source type | other/group (the pool of the fastest proportion tau of climbers in that year, whose preferred route sequences are compiled and compared) for copying; self/world (one's own exploration of the physical solution space of the wall, constrained by the rule that the first hold cannot be skipped and that no more than 1.65 m may be traversed without touching a hold) for innovation. [social for copying, non-social for innovation; the model contains both and estimates their relative weight] |
| Source content | action/policy (another climber's route sequence, i.e. which of the 20 standardized holds they use and how long they spend on each) together with outcome (that route's resulting climbing time, which is what makes it worth copying; copying is success-biased, restricted to the top tau of climbers). [social for copying] |
| Target type | world (the physical solution space of the standardized 15 m wall with 20 holds, i.e. which route sequence is fastest). Although the information source is other people, what is ultimately learned is a fact about the wall and one's own body, not about any person. [non-social] |
| Target content | action/policy (one's own route sequence: the binary vector of holds used and the associated per-hold time multipliers), evaluated by the resulting record time. [non-social] |

## Algorithmic level

**Winning model:** A single agent-based model of cumulative cultural evolution in speed climbing, fitted by simulation-based inference. Athlete i's record time in year y is t_yi = r_i * delta_y * sum over h = 1 to 20 of (rho_hi * kappa_hi), where r_i is the reference time per handhold, rho_h a binary vector of holds used, kappa_h a per-hold time multiplier drawn once per agent from a truncated normal (lower bound 0, mean 1, SD 0.5), and delta_y = (1 - phi) * alpha / alpha^(y - 2007) + phi is a bounded exponential decay of athletic improvement with rate alpha and asymptote phi, estimated separately for women and men. Each year every agent may copy with baseline probability lambda and/or innovate with baseline probability mu, with copying resolved first so an agent can copy then modify within one timestep. Copying compiles the preferred routes of the best proportion tau of climbers that year, computes the resulting times including the agent's own, and keeps the best (rho_h, kappa_h). Innovation flips a 1 to a 0 in rho_h, subject to the first hold not being skippable and to never traversing more than 1.65 m (the span of the 'Reza') without touching a hold; after the biased-innovation parameters were dropped, all holds are equally likely to be skipped. Individual probabilities are logit-linear in z-scaled year, population size and own record time: logit(mu_i) = logit(mu) + beta_mu_t * t_yi + beta_mu_n * n_y + beta_mu_y * (y - 2007), and likewise for lambda_i. Fitted posteriors: mu = 0.26 [0.17, 0.36], lambda = 0.37 [0.27, 0.48], phi_w = 0.268, phi_m = 0.490, alpha_w = 1.792, alpha_m = 2.574; tau was not recoverable.

**Family:** evolutionary or cultural transmission model

**Family, as the paper names it (from the paper):** Agent-based / individual-based generative simulation model (exponential-decay performance function plus logit-linear strategy probabilities), with the posterior approximated by amortized neural simulation-based inference (BayesFlow: time-series transformer summary network plus invertible normalizing-flow inference network)

**Class:** Social learning strategy inference within a cumulative cultural evolution framework: estimating the relative use of exploitation (success-biased copying from top performers) versus exploration (innovation), and the conditioning of those strategies on own performance, population size and time; supplemented by an optimality/parameter-search analysis

**MB / MF / Bayesian:** N/A for the RL sense. The learning model is an agent-based generative simulation whose posterior is estimated by amortized Bayesian (neural) inference; it contains no value function, no prediction error and no state-transition model, so model-based versus model-free does not apply. If a label is required for the inference procedure rather than the cognitive model, it is Bayesian.

**Parameters** ([S] marks a social parameter):

- Thirteen free parameters in the final model. mu - baseline (median) innovation probability, prior Uniform(0,1), posterior 0.26 (95% CI 0.17-0.36). beta_mu_y - time trend in innovation, prior Normal(0,1); negative. beta_mu_t - interaction of innovation with own current record time, prior Normal(0,1); positive (slower agents innovate more). beta_mu_n - interaction of innovation with population size, prior Normal(0,1); negative. lambda [S] - baseline (median) copying probability, prior Uniform(0,1), posterior 0.37 (95% CI 0.27-0.48). beta_lambda_y [S] - time trend in copying, prior Normal(0,1); very weak. beta_lambda_t [S] - interaction of copying with own current record time, prior Normal(0,1); no effect. beta_lambda_n [S] - interaction of copying with population size, prior Normal(0,1); no effect. tau [S] - proportion of top climbers whose routes are compiled for copying (the success-bias parameter), prior Uniform(0,1); NOT recoverable (R-squared = 0.02) and no posterior value is reported. alpha_w and alpha_m - rate of athletic improvement for women and men, prior Normal(2,0.5) with lower bound 1, posteriors 1.792 (95% CI 1.733-1.855) and 2.574 (95% CI 2.430-2.724). phi_w and phi_m - asymptotic lower bound of improvement for women and men, prior Uniform(0,1), posteriors 0.268 (95% CI 0.251-0.286) and 0.490 (95% CI 0.469-0.514). Fixed (not free): 20 holds, kappa_h ~ truncated Normal(mean 1, SD 0.5, lower bound 0) sampled once per agent, first hold unskippable, maximum 1.65 m traverse without a hold, reference times derived from real 2007 times divided by 20 and thereafter from empirical times divided by the number of holds used by a random climber that year. Dropped after failing recovery: cD and cR, the two innovation-bias parameters.

**Social parameter(s):** lambda, the baseline copying probability (posterior 0.37, 95% CI 0.27-0.48), is the core social-learning parameter: the per-year probability that an agent compiles and evaluates the preferred routes of the best climbers and adopts the fastest. Its three modifiers beta_lambda_y, beta_lambda_t and beta_lambda_n specify how that social-learning propensity changes over time, with one's own performance, and with population size; all three came out weak or null, which is itself the paper's finding that copying is unconditional whereas innovation is conditioned on performance and population size. tau, the proportion of top climbers copied from, is the success-bias/prestige-bias parameter that defines whose behavior is eligible to be copied; it could not be recovered (R-squared = 0.02) and no estimate is reported, which is a substantive limitation for any claim about WHO is copied. mu and its modifiers are the asocial (individual learning) counterparts against which the social parameters are weighed.

**Social parameter, fitted value:** lambda

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full agent-based model with biased innovation: as the final model but with two additional parameters, cD (preference for skipping holds that leave shorter gaps) and cR (preference for skipping holds that make the path more direct), entering as P(h) proportional to rank(D_h)^(-cD) * rank(R_h)^(-cR) normalized over the 20 holds | Agent-based generative simulation | 15 | Rejected on identifiability, not on fit. Trained on 10,000 simulations (90% training, 10% testing); neither cD nor cR could be recovered by BayesFlow and their inclusion reduced recovery of the other parameters (electronic supplementary material, figure S1). No fit-to-data comparison (no likelihood, BIC, WAIC or posterior predictive comparison) was performed between this variant and the final model. |
| Final agent-based model without biased innovation (all holds equally likely to be skipped) - the model reported throughout | Agent-based generative simulation | 13 | Not compared against an alternative on the real data. Validated instead by (a) parameter recovery on a 1000-simulation held-out testing set (R-squared 0.70 innovation, 0.76 copying, 0.92 and 0.91 improvement asymptotes, 0.58 and 0.54 improvement rates, approximately 0.21-0.61 interactions, 0.02 for tau), (b) a steadily decreasing and stabilizing training loss curve (figure S3), and (c) posterior predictive checks reproducing the 2019 time distribution, common route sequences and approximate number of skipped holds (figure 4). |
| Secondary validation analysis 1: Bayesian multilevel linear model of climbing time on age, career length, height and weight, with name, gender and year as varying intercepts | Bayesian multilevel linear regression (brms/Stan) | 4 | Posterior estimates with 95% credible intervals; all four intervals overlap zero (age -0.179 [-0.368, 0.011]; career 0.074 [-0.136, 0.283]; height 0.039 [-0.180, 0.294]; weight -0.083 [-0.309, 0.123]). R-hat near 1.00 across 10 imputed datasets (supplementary Table S1). |
| Secondary validation analysis 2: Bayesian multivariate multilevel logistic model of usage of each of the eight variable holds (2, 4, 5, 9, 10, 14, 15, 16) on age, career length, height, weight and gender, with name and year as varying intercepts | Bayesian multilevel multivariate logistic regression (brms/Stan) | 5 | Posterior estimates with 95% credible intervals (supplementary Table S3); only height on holds 2, 5 and 14 and weight on holds 2 and 14 have intervals excluding zero. Variance inflation factors < 2. Average R-hat near 1.00. |
| Secondary validation analysis 3: Bayesian logistic model of whether hold 4 was used in 2018 and/or 2019 (0 = adopted the 'Reza') on age, career length, height, weight, gender and 2016 rank, restricted to athletes present in 2016 and in 2018 and/or 2019, excluding Reza Alipour | Bayesian logistic regression (brms/Stan) | 6 | Posterior estimates with 95% credible intervals; all overlap zero (age 0.611, career 1.009, height -0.055, weight -0.620, gender 0.396, past rank 0.073). R-hat near 1.00 across the 10 imputed datasets (supplementary Table S2). |

**Comparison metric:** None in the usual sense. No likelihood-based or predictive model comparison (no BIC, AIC, WAIC, LOOIC, Bayes factor, cross-validated accuracy or LRT) between competing models on the real data was performed. Model selection was driven by parameter identifiability: the variant containing the innovation-bias parameters cD and cR was dropped because those parameters were not recoverable and degraded recovery of the rest. The final model's adequacy was judged by parameter-recovery R-squared on a held-out testing set, by the training loss curve, and by posterior predictive comparison with the observed 2019 climbing times, skipped-hold counts and route sequences.

**Fitting method:** simulate-and-compare via amortized simulation-based (neural) inference at the population level. 100,000 runs of the agent-based model were generated from the priors, split 99,000 training / 1000 testing; BayesFlow was trained for 200 epochs (batch size 32, learning rate 0.0005) with a time-series transformer summary network (four hidden layers of 512 ReLU units) and an invertible inference network (10 affine coupling layers, each four hidden layers of 128 ReLU units, dropout 0.05); the trained networks then produced 10,000 posterior draws for each parameter conditioned on the real annual distribution of record times. The fit is to the population-level distribution of times per year, NOT to individual athletes' choices, so no per-athlete parameters exist. The three secondary regression models were fitted separately by MCMC in Stan (brms, 8 chains x 5000 iterations) to each of 10 multiply imputed datasets, with posteriors pooled by combining draws.

**Fitted data:** Archival performance data: the annual distribution of record climbing times from 7724 competition runs by 971 athletes across 87 IFSC competitions, 2007-2019. The secondary analyses used 137 manually video-transcribed route sequences (binary hold usage) from 67 athletes in five World Championship finals, plus publicly sourced age, career start date, height and weight. No choice data, no response times, no self-reports, no neural data; the learning events themselves (acts of copying or innovating) are never observed and are inferred from the time series.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging in this study)

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The analytic comparisons are: innovation versus copying probability
- the logit-linear modifiers of each (year, own record time, population size)
- women versus men in athletic improvement parameters
- the fitted innovation/copying combination versus an 11 x 11 grid of alternative combinations evaluated on minimum time, median time and number of unique routes in 2019
- and, in the secondary analyses, demographic predictors versus zero.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Anthropology / Cultural evolution, Neuroscience

**Method:** Other (computational modeling of archival/observational human performance data). An agent-based simulation model was fitted to 12 years of competition times by simulation-based inference with deep learning, using BayesFlow amortized neural posterior estimation: 100,000 simulations from the prior (99,000 training, 1000 testing), 200 epochs, batch size 32, learning rate 0.0005, a time-series transformer with four hidden layers of 512 ReLU units learning summary statistics, and an invertible neural network with 10 affine coupling layers of four hidden layers of 128 ReLU units with dropout 0.05, followed by 10,000 posterior draws conditioned on the real annual distributions of record times. The secondary analysis used Bayesian multilevel linear and logistic models in Stan via brms (8 chains, 5000 iterations each) with multiple imputation (10 imputed datasets via random forests in mice) for missing height, weight, age and career data. No neuroimaging, no laboratory task, no participants recruited.

**Population:** Elite professional athletes: competitors at IFSC World Cups and World Championships in speed climbing, 2007-2019, both women and men, from an international field. Not a student, patient, developmental or online convenience sample. The validation subsample of 67 athletes is drawn from World Championship finalists, i.e. the top of that population. (Not reported for the main sample of 971 athletes. Age was collected for the 67-athlete transcription subsample (99% coverage) and used as a predictor, but no mean, SD or range is given anywhere in the paper or supplement.)

**Sample size:** Main analysis: 7724 speed climbing runs from 971 athletes (564 men, 407 women) across 87 IFSC World Cups and World Championships, 2007-2019. Population grew from 91 competitors in 2007 (38 women, 53 men) to 314 in 2019 (208 women, 171 men, as printed). Two data exclusions: the entire 2009 Qinghai World Championship (ranks logged instead of times) and one impossible 2 s run in Poland in 2009. Validation analysis: 137 runs from 67 athletes (32 men, 35 women) across five World Championship finals (2012, 2014, 2016, 2018, 2019), falls excluded, with covariate coverage of age 99%, career start date 96%, height 66% and weight 42%, handled by multiple imputation. Simulation sample: 100,000 model runs (99,000 training, 1000 testing) plus 10,000 posterior draws and 1000 simulations per cell of the 11 x 11 optimality grid. No participants were recruited and no ethical approval was required.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported. No preregistration is mentioned anywhere in the paper or the supplementary material. The study is a retrospective analysis of archival data; all data and code are deposited on Zenodo.

**Code / repository:** not reported

**Limitations (from the paper):**

- We only have access to competition results, whereas climbers primarily try out new route sequences during training, so each instance of innovation and copying in our model should be considered to be the outcome of an entire year of training and competition
- we include both women and men in our model to avoid confounding between-gender copying with within-gender innovation, and even though women and men are allowed to vary in their rate of athletic improvement, there are other factors, like height, that affect climbing strategy and are not included in our model
- we make several simplifying assumptions to reduce the dimensionality and computational cost of our analysis, most notably our model ignores foot positioning and velocity, both of which heavily constrain what is physically possible in speed climbing, which means that our measures of route diversity may be systematically overestimated
- the model appears to be underestimating the true innovation rate, based on the discrepancy between the estimated and the actual number of holds skipped in 2019
- the estimated baseline innovation and copying probabilities in the model are probabilities of attempts, and many attempted cases of copying in the later years will fail
- the number of top climbers that athletes copy from is not recoverable from the data
- there are many other constraints, not included in the model, that restrict the true solution space of the sport (e.g. acceleration, foot placement, height differences), which makes it difficult to conclude whether the observed departures from optimality reflect suboptimal strategies among agents or an underspecified model that does not accurately represent the physical constraints
- the observed number of holds skipped in 2019 may be an overestimate, as the convenience sample comes from the inaugural Olympic speed climbing qualifiers

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule1 (MEDIUM): scored Partial because there is no experiment at all. The archival dataset is uniquely well suited to the question in terms of scale and realism, but it cannot isolate the targeted process: acts of copying and innovation are never observed. A reader who scores Rule 1 only on whether the data can address the process might score Yes; one who requires a designed task might score NA.
- wc_rule2 (MEDIUM): scored Partial because competing social-learning hypotheses are represented as nested parameters within one generative model (innovation versus copying, conditioned or unconditioned on performance and population size) and a second model variant with innovation biases was built and examined, but no alternative model was ever compared against the data.
- wc_rule7 (HIGH): scored No because no model comparison on real data was performed; the cD/cR variant was rejected on recoverability grounds using simulated data only.
- model_mb_mf (MEDIUM): recorded as N/A for the RL sense; the paper contains no value-learning model, so the usual MB/MF coding does not apply. Labeled Bayesian only with reference to the inference procedure.
- n_params (MEDIUM): 13 for the final model and 15 for the biased-innovation variant are my counts from Table 1 plus the supplementary description; the paper never states a parameter count.
- social_param (MEDIUM): my identification of lambda, its three modifiers and tau as the social parameters is an interpretation; the authors do not label parameters as social or asocial, although the innovation/copying contrast maps directly onto individual versus social learning in their own definitions.
- main_result weight estimate for hold 2 (LOW): the main text (Table 3) prints 1.457 and marks it significant, while supplementary Table S3 prints 2.100 for height and 1.201 for weight with the weight credible interval [-0.148, 2.684] overlapping zero. The two tables disagree; I have recorded both and flagged the discrepancy.
- players / population figures (LOW): the paper states the sport grew to '314 in 2019 (208 women, 171 men)', but 208 + 171 = 379, not 314. Reproduced as printed.
- learning_mode target typing (MEDIUM): I coded the learning target as non-social (the physical solution space) even though the source is social, because what is acquired is a route, not knowledge about a person. A reviewer who treats cultural transmission targets as social would code this differently, and this decision matters for how the paper is placed in the taxonomy.
- learning_from / learning_about (MEDIUM): same caveat.

---

Study ID `ca27649d1caacbfb7_s1` · [Open this study on the review website](../index.html#paper/youngblood2026a)
