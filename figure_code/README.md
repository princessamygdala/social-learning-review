# Figure code

Scripts that draw the review's summary figures from the coded study data. Run each from this folder; figures go
to `writeups/figures/` and count tables next to the data.

| Script | Figure | Data |
|---|---|---|
| `scripts/build_ch1_slot_figure.py` | Where the social variable enters the model (698 studies) | `data/clean/social_slots.csv` |
| `scripts/build_x_to_features_figure.py data/figure_pass_2026-11-05/sot_studies_2026-11-25.json writeups/figures/NF_x_to_features.png` | What differed (agent, source, target, setting) and the model features that changed with it | `source_target_coded_2026-11-11.json`, `sot_studies_2026-11-25.json` |
| `scripts/build_prior_flow4_figure.py` | Where the starting belief comes from, how it enters the model and what differed with it | `priors_coded_2026-11-11.json` |
| `scripts/build_uncertainty_flow4_figure.py` | Where the uncertainty was located, where it entered the model and what differed with it | `uncertainty_recoded_v3_2026-11-11.json` |
| `scripts/build_ch4_y_figure.py` | What social learning changed and where the change was measured | `y_pass_2026-11-25/y_codes_merged_2026-11-25.json` |

The data files keep only the fields the scripts use. The codings were made by language-model agents from the full
texts; the coding of what changed agreed with an independent recode of 50 studies on 88 to 100 percent of studies
per code. Requires Python 3 with matplotlib; the scripts set Arial as the font.

The model equations for every study are in `../data_export/models_and_equations.csv`.
