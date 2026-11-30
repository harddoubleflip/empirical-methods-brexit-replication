# Replication of Colantone and Stanig (2018), “Global Competition and Brexit”

Problem Set 3, Empirical Methods (HS 2026), University of Zurich

Silvan Kälin, Gabriel Prautsch, Hugo Miguel Espositos Ferraez, Sophie Kosima Meierhofer

## Original paper and data

- Paper: Colantone, I., and Stanig, P. (2018). Global Competition and Brexit. *American Political Science Review*, 112(2), 201–218.
- Original replication package: Harvard Dataverse, https://doi.org/10.7910/DVN/AL1A4Q.
- The regional and Wave 8 datasets are taken unchanged from the authors’ replication package. The original authors’ Stata code and output are not included.

## Repository structure

All scripts and required datasets are located in the repository root.

```text
.
├── README.md
├── PS3_report.Rmd                        # master R Markdown report
├── Replication_DB_Regional.dta           # regional data: 167 NUTS-3 regions
├── Replication_DB_Individual_Wave8.dta   # British Election Study, Wave 8
├── table7 (1).py                         # supplementary Python regional robustness check
└── table8.py                             # supplementary Python individual robustness check
```

The Wave 9 dataset, if present, is not used in this report and is not required to reproduce the results.

## Software

- R with R Markdown, knitr, haven, sandwich, lmtest, lme4, AER, numDeriv, ggplot2 and patchwork.
- RStudio (recommended), Pandoc and a LaTeX installation for PDF rendering.
- Python 3 with pandas, statsmodels and Jinja2 for the optional standalone Python scripts (NumPy and SciPy are installed as dependencies).

## How to reproduce the report

1. Clone or download the repository and keep the two required `.dta` datasets in the same directory as `PS3_report.Rmd`.
2. Open `PS3_report.Rmd` in RStudio and click **Knit**. The report installs missing analysis packages automatically and executes its R chunks in order, including data preparation, estimation and table generation. If R Markdown is missing, install it with `install.packages("rmarkdown")`.
3. If PDF rendering fails because LaTeX is not installed, run `install.packages("tinytex"); tinytex::install_tinytex()` in R and knit again.

Alternatively, from the repository root:

```bash
Rscript -e 'rmarkdown::render("PS3_report.Rmd")'
```

The R Markdown file reproduces the entire report, including Tables 7 and 8. Python is not required to knit the report.

## Which code produces which output

| Output | R Markdown chunk(s) | Supplementary Python script |
|---|---|---|
| Figure 4: Import shock, immigration and Leave vote share | `figure4` | — |
| Table 1: Regional-level results | `table1-models`, `table1` | — |
| Table 3: Individual-level results | `table3-probit`, `table3-hierarchical`, `table3-ivprobit`, `table3` | — |
| Table 5: Attitudes towards immigration | `table5-models`, `table5` | — |
| Table 6: Omitted variable bias | `table6` | — |
| Table 7: Regional geographical robustness | `table7` | `table7 (1).py` |
| Table 8: Individual-level geographical robustness | `table8` | `table8.py` |

Data preparation is performed in the R Markdown chunks `regional-data`, `individual-data`, `table5-models` and `table8`. The R code is also printed in the report appendix.

## Optional: standalone Python robustness checks

From the repository root, install the Python packages and run:

```bash
python3 -m pip install pandas statsmodels jinja2
python3 "table7 (1).py"
python3 table8.py
```

The scripts run independently and export CSV and LaTeX tables to the working directory. The R Markdown implementation is the source of the tables in the knitted PDF. The Python weighted probit uses Statsmodels' frequency weights and may issue a clustered-covariance warning; standard errors and p-values may differ slightly between implementations.

## Notes on replication

The original analysis was conducted in Stata. We reimplemented the replication and extensions in R, with supplementary Python scripts for the geographical robustness checks. The authors' do-file refers to `immigrant_arrival`; the variable in the dataset is `immigrant_arrivals`.
### Figure 5: Geographical boundaries

Run `python figure5_map.py` to reproduce Figure 5.

The script combines the regional replication data with
historical NUTS 2013 boundaries from Eurostat GISCO.

Required Python packages: pandas, geopandas, matplotlib.
An internet connection is required to retrieve the boundaries.
