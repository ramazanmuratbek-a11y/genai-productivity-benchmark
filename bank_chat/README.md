# Bank chat support · final synthetic analysis

The study compares operator working minutes and quality-control scores in 1,400 fictional chats. Twenty fictional operators each contribute five AI-assisted and five manual chats per month, May through November 2026. One row is one checked chat. The setting and choice of measures reflect support practice. All quantitative observations were simulated.

## Reproduce

Use Python 3.12 in an isolated environment. From this directory run:

```sh
python -m pip install -r requirements.txt
python run_analysis.py
```

The second command executes all code cells, updates the notebook outputs, validates the CSV and writes the files under `results/`. It runs offline once the packages are available. For interactive exploration, open `RM_bank_chat_final.ipynb` from this directory in Jupyter with the same environment, choose Restart Kernel and Run All, then save. The runner and notebook share the same analysis code. Allow write access to this directory.

## Data and processing

The original input is `bank_chat_qc_synthetic_2026.csv`. Its SHA-256 is recorded in `results/run_log.json`. All names and IDs are fictional. The notebook checks duplicate rows, conflicting IDs, chronology, numeric ranges, the 5 + 5 monthly balance, and blank ratings in manual chats. Operator work time = total chat duration minus waiting for the customer. A substantive template supplies a ready answer about the customer's issue. Greetings and farewells add two to the total template count.

The notebook exports one typed record per line to `results/synthetic_qc_records.jsonl`, preserving all 21 CSV fields, and reads it back for comparison. This is a row-level export of the synthetic CSV. Original conversations, prompts, AI responses and independent event traces were never collected. The run log records input identity, counts, validation and package versions.

## Results

| Quantity | Manual | AI-assisted |
|---|---:|---:|
| Chats | 700 | 700 |
| Mean operator working time, minutes | 14.65 | 13.35 |
| Mean total chat duration, minutes | 22.06 | 20.48 |
| Share handled in at most 15 working minutes | 53.9% | 82.9% |
| Mean grammar score, points out of 100 | 74.71 | 95.04 |
| Mean factual correctness, points out of 100 | 95.03 | 90.02 |

The primary contrast is AI minus manual. Averaging the paired differences across 20 operators gives −1.30 min/chat (paired t 95% interval −1.84 to −0.77). Eighteen operators have a lower mean working time with AI. Among chats with zero substantive templates, the observed difference is −4.89 minutes (187 assisted and 168 manual chats). The notebook includes the corresponding chart and distinguishes observed differences from model estimates.

OLS uses the AI indicator, number of substantive templates, their interaction, and categorical controls for operator, topic and calendar month. The AI contrast at k templates is the AI coefficient plus k times the interaction coefficient. The interaction is +2.13 minutes per template (95% interval +1.89 to +2.37). The adjusted AI contrast is −4.64 minutes at zero templates and +1.74 at three. At two templates its pointwise interval crosses zero. Training-sample R² = 0.500. Regression intervals use CR1 clustered by operator with t(19) reference values. The estimates at five templates have only 7 manual and 8 assisted chats. Treat the curve there cautiously.

## Figures and supporting outputs

- [Working-time distribution](results/active_time_ecdf.png) shows the percentage completed by each working-time threshold.
- [Adjusted AI contrast by template count](results/interaction_contrasts.png) shows point estimates and pointwise 95% intervals.
- `results/conditions.csv`, `zero_templates.csv`, `distribution.csv` and `interaction.csv` contain the underlying numbers. `by_tool.csv` and `by_experience.csv` describe secondary outcomes. All are in `results/`.
- `results/metrics.json` holds the primary paired estimate and interaction. The executed notebook retains the earlier figures and their outputs.

## Interpretation

The unit for the paired comparison is an operator. The 1,400 chats include repeated observations. Duration and quality ranges were chosen during simulation. Template count can also track topic and complexity. The fitted interaction illustrates those design choices. Inference on real bank performance requires independently observed chats and an appropriate study design.
