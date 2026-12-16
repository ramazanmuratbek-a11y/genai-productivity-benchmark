# The Impact of Generative AI Tools on Employee Productivity and Work Quality in Knowledge-Based Office Tasks

**A Synthetic Benchmark of Working Time and Reply Quality**  
Muratbek Ramazan and Tasbolatkyzy Zhanerke · Narxoz University, Almaty, Kazakhstan  
Research Methods · P641 · Python 3.12

[Read the paper (PDF)](P641_Full_Project/P641_Revised.pdf) · [Open the notebook](P641_Full_Project/bank_chat/RM_bank_chat_final.ipynb) · [View the data](P641_Full_Project/bank_chat/bank_chat_qc_synthetic_2026.csv) · [Browse results](P641_Full_Project/bank_chat/results/) · [Overleaf source](P641_Full_Project/P641_Overleaf.zip) · [Response letter](P641_Full_Project/P641_Response_Letter.pdf)

How does the time difference between AI-assisted and manual replies change when support operators already have ready-made answers? We compare **1,400 simulated chats from 20 fictional operators** across ten topics and seven months. Each operator contributes five manual and five AI-assisted chats per month.

> **All records are synthetic.** No bank customers or employees participated. The customer rating means were set in advance. The results describe this scenario and cannot establish how AI affects real service quality or customer preferences.

## Results at a glance

| Measure | Manual | AI-assisted |
|---|---:|---:|
| Chats | 700 | 700 |
| Mean active time per chat (min) | 14.65 | 13.35 |
| Mean total chat duration (min) | 22.06 | 20.48 |
| Chats with at most 15 active minutes | 53.9% | 82.9% |
| Mean grammar score (out of 100) | 74.71 | 95.04 |
| Mean factual correctness (out of 100) | 95.03 | 90.02 |
| Simulated customer rating of the reply (fixed mean out of 10) | 9.30 | 7.50 |
| Mean operator rating of the AI tool (out of 10) | N/A | 7.74 |

[Group summaries](P641_Full_Project/bank_chat/results/conditions.csv) · [Time distribution](P641_Full_Project/bank_chat/results/distribution.csv) · [Customer ratings](P641_Full_Project/bank_chat/results/customer_ratings.csv) · [Summary statistics](P641_Full_Project/bank_chat/results/metrics.json)

### RQ1. How does active time differ within operators?

Active time equals the elapsed chat duration minus time spent waiting for the customer. For each operator, we compare 35 assisted chats with 35 manual chats. We calculate **AI minus manual** throughout. Negative values mean less time with AI.

Across the 20 operators, the mean paired difference is **−1.30 minutes per chat** (95% paired t interval from −1.84 to −0.77). Eighteen operators have lower mean active time with AI. Omitting one operator at a time gives estimates from −1.39 to −1.12 minutes.

![Lines connect each operator's two mean times. The right panel shows the 20 paired differences and their mean with a 95% interval.](P641_Full_Project/bank_chat/results/paired_time.png)

### RQ2. How does template use change the comparison?

A substantive template provides content about the customer's issue. Greetings and closings are excluded. The regression adjusts for operator, topic and calendar month. It includes an interaction between AI use and template count, with standard errors clustered by operator.

| Substantive templates | Adjusted time difference | Pointwise 95% interval |
|---:|---:|---:|
| 0 | −4.64 min | −5.14 to −4.14 |
| 2 | −0.38 min | −0.91 to +0.15 |
| 3 | +1.74 min | +1.06 to +2.43 |

At two templates the interval includes zero. At three, assisted chats take longer in the model. Treating template count as a category gives the same direction at each count. The estimate at five templates relies on just 15 chats. These comparisons do not establish a rule for when to use AI.

![Orange circles show the linear fit with 95% intervals. Gold diamonds show the categorical fit at each template count.](P641_Full_Project/bank_chat/results/template_checks.png)

[All six template counts and sample sizes](P641_Full_Project/bank_chat/results/template_checks.csv) · [Operator-level differences](P641_Full_Project/bank_chat/results/paired_operators.csv)

### RQ3. What can the quality scores tell us?

The simulation assigns different grammar and correctness ranges to each mode. The customer score describes a hypothetical rating of a reply. The operator score describes the AI tool and is left blank in manual chats.

The [rating generator](P641_Full_Project/bank_chat/add_customer_ratings.py) assigns scores from 6.0 to 8.5 for assisted replies and 8.0 to 10.0 for manual replies. The **−1.80 point gap** follows from the fixed means. The analysis excludes these scores from the time model.

[View the rating distributions](P641_Full_Project/bank_chat/results/customer_ratings.png) · [Read the generation and validation details](P641_Full_Project/bank_chat/README.md)

## Reproduce the analysis

From the repository root, use a Python 3.12 environment and run the following commands.

```sh
cd P641_Full_Project/bank_chat
python -m pip install -r requirements.txt
python run_analysis.py
```

The runner executes all 20 code cells, saves the notebook and regenerates the results. The [run log](P641_Full_Project/bank_chat/results/run_log.json) records the input checksum, package versions and validation checks. The [22-column CSV](P641_Full_Project/bank_chat/bank_chat_qc_synthetic_2026.csv) is ready to analyze. The [21-column baseline](P641_Full_Project/baseline/bank_chat_qc_synthetic_2026.csv) is needed only to regenerate the customer ratings.

To verify the committed results, run **python verify_analysis.py** in the same directory. It regenerates the augmented CSV in a temporary directory and checks the analysis outputs. See the [data provenance and field guide](P641_Full_Project/bank_chat/DATA_PROVENANCE.md) and the [P641 workflow](.github/workflows/p641-analysis.yml).

## Project history and license

The [final response letter](P641_Full_Project/P641_Response_Letter.pdf) explains the change from a proposed writing experiment to a synthetic bank-chat benchmark. The [earlier project guide](https://github.com/ramazanmuratbek-a11y/genai-productivity-benchmark/blob/43b86d6075dac9de181da17863673ae8daec0439/README.md) preserves the writing protocol, software timing exercises and original reproduction instructions. The root-level Python 3.11 workflow covers those earlier exercises. Use the commands above to reproduce P641.

[MIT License](LICENSE)
