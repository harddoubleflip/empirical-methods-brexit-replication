# Global Competition and Brexit — Empirical Replication

**Empirical Methods · Problem Sets 3 and 4 · University of Zurich · HS 2026**

Replication and robustness analysis of Colantone and Stanig (2018), *Global Competition and Brexit*.

## Interactive website (Problem Set 4)

**[TRADE × VOTE — Explore the replication](https://harddoubleflip.github.io/empirical-methods-brexit-replication/)**

The site explains the research question and main findings for a general audience. It includes interactive regional charts, regression comparisons, geographical robustness results, omitted-variable sensitivity checks, and three exam-style questions.

- **Website source:** `docs/index.html`
- **Repository:** https://github.com/harddoubleflip/empirical-methods-brexit-replication
- **Hosting:** GitHub Pages, deployed **from the `main` branch and the `/docs` folder**.
- **Technology:** Static HTML, CSS and JavaScript. No backend or installation is needed to visit the website.

### GitHub Pages deployment

The repository uses GitHub Pages' **Deploy from a branch** option, not a custom GitHub Actions workflow.

In the repository, open **Settings → Pages → Build and deployment**, and use:

| Setting | Value |
|---|---|
| Source | Deploy from a branch |
| Branch | `main` |
| Folder | `/docs` |

GitHub Pages publishes the contents of `docs/` when changes to that branch are deployed. There is **no `.github/workflows/deploy.yml` file**, and none is required for this configuration. A `.nojekyll` file is not included; it is not required by the current static site.

The website link above is the intended published address. To verify a new deployment, visit the link after pushing your changes to `main`.

## Original paper and data

Colantone, I., and Stanig, P. (2018). “Global Competition and Brexit.” *American Political Science Review*, 112(2), 201–218.

- **Original replication package:** [Harvard Dataverse](https://doi.org/10.7910/DVN/AL1A4Q)
- **Regional data:** `Replication_DB_Regional.dta` (167 NUTS-3 regions in the analysis)
- **Individual data:** `Replication_DB_Individual_Wave8.dta` (British Election Study, Wave 8)
- **Additional file:** `Replication_DB_Individual_Wave9.dta` is retained in the repository but is **not used** by the current report or website.

The original authors' complete Stata code is not included in this repository. The analysis is reimplemented in R, with optional Python robustness-check scripts.

## Repository structure

```text
.
├── README.md
├── PS3_report.Rmd                       # Main report and reproducible R analysis
├── Replication_DB_Regional.dta          # Regional dataset
├── Replication_DB_Individual_Wave8.dta  # Individual dataset used in report
├── Replication_DB_Individual_Wave9.dta  # Retained; not required for this report
├── table7.py                            # Regional geographical robustness
├── table8.py                            # Individual-level probit robustness
├── figure5_map.py                       # Optional historical map script; not used in current report
└── docs/                                # Site published by GitHub Pages
    ├── index.html                       # Published standalone web page
    ├── css/
    │   └── style.css                    # Reference stylesheet
    ├── js/
    │   ├── app.js                       # Reference interaction code
    │   └── data.js                      # Reference chart/table data
    └── assets/
        └── nuts-map.png                 # Retained asset; not displayed on the site
```

**Note on website editing:** The published `docs/index.html` embeds its CSS, JavaScript and data. The separate files under `docs/css/` and `docs/js/` are reference copies, **not** files loaded by the published HTML. When changing the website, make the corresponding changes in `docs/index.html` as well.

## Reproducing Problem Set 3

### Requirements

- R and R Markdown (`rmarkdown`, `knitr`)
- R packages: `haven`, `sandwich`, `lmtest`, `lme4`, `AER`, `numDeriv`, `ggplot2`, `patchwork`
- Pandoc and a LaTeX distribution to produce the PDF (RStudio and TinyTeX are convenient options)

### Run the report

1. Clone or download this repository.
2. Keep `Replication_DB_Regional.dta` and `Replication_DB_Individual_Wave8.dta` in the repository root alongside `PS3_report.Rmd`.
3. Open `PS3_report.Rmd` in RStudio and click **Knit**. The document runs its data preparation and estimation code and produces the replication report, including the geographical robustness tables.

Alternatively, from the repository root:

```bash
Rscript -e 'rmarkdown::render("PS3_report.Rmd")'
```

The R Markdown script checks for missing analysis packages and attempts to install them. If PDF rendering fails for lack of LaTeX, install TinyTeX in R:

```r
install.packages("tinytex")
tinytex::install_tinytex()
```

The report includes the main replications and extensions: Figure 4; Tables 1, 3 and 5–8; and the accompanying discussion. **The earlier optional geographical map (Figure 5) is not included in the current report.**

## Optional Python robustness checks

The R Markdown report is the primary source for its tables. Two independent Python scripts reproduce the additional geographical specifications:

| Script | Output | Input file |
|---|---|---|
| `table7.py` | Regional robustness (Table 7) | `Replication_DB_Regional.dta` |
| `table8.py` | Individual weighted-probit robustness (Table 8) | `Replication_DB_Individual_Wave8.dta` |

Install packages and run from the repository root:

```bash
python3 -m pip install pandas statsmodels
python3 table7.py
python3 table8.py
```

Each script prints its regression table and writes a CSV and LaTeX table (`table7.csv` / `table7.tex`, or `table8.csv` / `table8.tex`) into the working directory. Optional `--output-dir` and data-file path arguments are supported.

**Inference caveat:** `table8.py` uses Statsmodels' weighted GLM with cluster-robust covariance. Statsmodels may warn that clustered covariance is not fully supported with frequency weights; the matching outputs alone do not remove this limitation. Consult the R analysis for the report's principal results.

### Optional geographical map script

`figure5_map.py` is kept for reference but is **not part of the current report or website**. It uses the regional data and retrieves historical NUTS 2013 boundaries from Eurostat GISCO. It requires `pandas`, `geopandas`, `matplotlib` and internet access.

## Previewing the website locally

You can open `docs/index.html` directly in a browser. Alternatively, from the repository root:

```bash
python3 -m http.server 8000 --directory docs
```

Then open http://localhost:8000.

The interactive website contains summary data and reported model results; it does **not** re-estimate all regressions in the browser. The source of the underlying regression calculations is `PS3_report.Rmd`. The website's reported coefficients and standard errors are displayed at rounded precision.

## Methodological scope

The project studies the association between regional exposure to Chinese import competition and support for Leave, using regional regressions, individual-level survey models, and robustness checks for alternative fixed effects and geographic clustering. The robustness checks assess sensitivity to model specification; they do not, by themselves, establish a causal effect.
