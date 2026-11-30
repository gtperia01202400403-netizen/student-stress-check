# EDA Findings (03_eda.ipynb)

All results are from the 610 respondents in the University of Anbar stress survey (Mendeley Data, DOI 10.17632/428whwsk6c.2). Group comparisons use non-parametric tests (Mann-Whitney U for two groups, Kruskal-Wallis for three or more), which do not assume normally distributed scores. Because five scores are tested per grouping variable, we use a stricter cutoff of 0.01 (0.05 / 5, Bonferroni) when judging significance. Results show associations in self-reported data, not causes.

## 1. Stress groups

The dataset authors' K-means `Stress_Class` labels (0, 1, 2) are not in severity order. We named them by each cluster's mean total score (our labelling, not the dataset's):

| Our name | Original label | n | Mean total score | Range |
|---|---|---|---|---|
| Lower | 2 | 159 | 33.1 | 16-47 |
| Moderate | 0 | 241 | 45.6 | 34-55 |
| Higher | 1 | 210 | 58.6 | 48-75 |

The ranges overlap, so the groups are not simple score cutoffs and are relative to this sample.

## 2. Gender (strongest pattern)

| Score | Female | Male | p (Mann-Whitney) |
|---|---|---|---|
| Total | 49.43 | 42.84 | 6.1e-12 |
| Exam and sleep strain | 3.80 | 3.11 | 7.7e-17 |
| Study difficulty | 3.60 | 3.17 | 7.2e-09 |
| Financial | 3.14 | 3.08 | 0.63 (not significant) |
| Social | 2.24 | 1.98 | 0.0013 |

- Female respondents scored higher on every dimension except financial stress.
- Gender and stress group are associated: chi-square = 57.86, df = 2, p = 2.7e-13, Cramer's V = 0.31 (medium).
- 15.2% of females and 42.6% of males are in the Lower group; 41.0% of females and 24.4% of males are in the Higher group.

## 3. Age group

- Total stress does not differ by age group (17-20, 21-22, 23-25, 26+; p = 0.446).
- Financial stress does (p = 0.006): 2.82, 3.23, 3.20, 3.40 across the four groups. The 26+ group has only 54 respondents.
- Other dimensions show no significant difference.

## 4. Stage of study (Stages 1-4; 7 postgraduates excluded as too few)

- Total score: not significant (p = 0.070).
- Exam and sleep strain differs (p = 0.008): 3.23, 3.46, 3.67, 3.57 for Stages 1-4.
- Study difficulty is borderline (p = 0.047) and does not pass the 0.01 cutoff.
- **Confounding check:** within each gender the stage difference in exam and sleep strain is not significant (females p = 0.110, males p = 0.077), although Stage 1 is lowest in both. The pooled result may therefore partly reflect the different gender mix across stages. Subgroups are smaller, so this does not prove stage has no effect.

## 5. Marital status

- Total score: married 47.97 vs single 46.68; within gender, p = 0.851 (female) and p = 0.423 (male).
- Financial score: married 3.44 vs single 3.08; within gender, p = 0.078 (female) and p = 0.360 (male). Only 13 married males exist. This is a possible, unconfirmed difference.

## 6. Implications for the next steps

- Gender is the most promising demographic predictor for the demographics-only model (Direction C); age group, stage, and marital status look weak.
- Any cohort comparison in the self-check tool (Direction B) should be described as relative to this single-university sample.

## 7. Figures

`reports/figures/`: `likert_distributions.png`, `item_correlation_heatmap.png`, `scree_plot.png`, `scores_by_gender.png`, `stress_group_by_gender.png`, `scores_by_age_and_stage.png`.