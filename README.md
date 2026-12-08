# The Socioeconomics of Crime

### A Multivariate Analysis of Deprivation, Economic Hardship and Street-Level Crime Across England

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data%20Visualisation-11557C?style=flat-square)

**Author:** Arnab Chakravorty  
**University:** University of Birmingham  
**Programme:** MSc Data Science  
**Year:** 2026  
**Study area:** England  
**Crime observation period:** October 2025 – September 2026

---

## Project Overview

This project investigates how socioeconomic deprivation and economic hardship are associated with street-level crime across England. It integrates multiple public-sector datasets to explore crime patterns at two geographical scales: neighbourhoods and local authorities.

The project demonstrates an end-to-end data analytics workflow, from data preparation and geographical integration to exploratory analysis, statistical interpretation and data visualisation. Its purpose is to identify patterns and relationships, rather than establish causal effects.

## Research Objectives

- Investigate the relationship between neighbourhood deprivation and recorded street-level crime.
- Examine differences in crime across areas with varying levels of income deprivation.
- Explore associations between economic hardship indicators and crime at council level.
- Integrate heterogeneous government datasets using geographical identifiers.
- Communicate findings through clear statistical summaries and two- and three-dimensional visualisations.

## Analytical Framework

### Part 1 — Neighbourhood Analysis

The neighbourhood analysis uses Lower Layer Super Output Areas (LSOAs) as the geographical unit of observation. Crime records, population estimates and deprivation indicators are integrated using the 2021 LSOA code, `lsoa21cd`.

This component examines the distribution of crime across neighbourhoods and compares crime outcomes across deprivation groups. Population data provide context for comparing areas of different sizes.

### Part 2 — Council-Level Analysis

The council-level analysis investigates the relationship between economic hardship and recorded crime at local authority level. It considers socioeconomic indicators, including homelessness, to explore broader geographical patterns and associations.

Using two geographical scales allows the analysis to distinguish neighbourhood-level patterns from wider local authority trends.

## Data Sources

The project draws on publicly available UK government and public-sector data.

| Dataset | Purpose | Publisher / source portal |
| --- | --- | --- |
| Street-level crime data | Crime categories, locations and monthly recorded incidents | [Police.uk Open Data](https://data.police.uk/data/) |
| English Indices of Deprivation 2025 | Neighbourhood deprivation and income deprivation indicators | [GOV.UK](https://www.gov.uk/) |
| Small-area population estimates | Population context for LSOAs | [Office for National Statistics](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates) |
| Geographical lookup data | Mapping neighbourhoods to local authorities | [ONS Open Geography Portal](https://geoportal.statistics.gov.uk/) |
| Statutory homelessness statistics | Local authority-level economic hardship indicators | [GOV.UK](https://www.gov.uk/) |

The source links above point to publisher portals. The original dataset versions, filenames and download references should be consulted in the project notebook when reproducing the analysis.

Raw datasets are not intended to be redistributed with this portfolio repository. Consult each publisher's licensing and attribution conditions before downloading or reusing the data.

## Methodology

1. **Data ingestion:** Load public datasets and inspect their structure, geographical coverage and observation periods.
2. **Data preparation:** Standardise geographical identifiers, handle missing values and prepare variables for analysis.
3. **Data integration:** Join neighbourhood datasets using `lsoa21cd` and align council-level indicators using compatible geographical identifiers.
4. **Aggregation:** Combine monthly crime records into geographical and period-level summaries.
5. **Exploratory analysis:** Compare crime outcomes across deprivation groups and examine relationships between socioeconomic indicators.
6. **Visualisation:** Communicate distributions and relationships through Matplotlib plots, including selected 3D visualisations.
7. **Interpretation:** Assess observed patterns in the context of data quality, geographical scale and the limitations of observational analysis.

### Key Technical Implementation

One important design choice is the use of `lsoa21cd` as the common geographical join key in the neighbourhood analysis. Monthly crime data are grouped by LSOA and combined with the analytical cohort using a validated one-to-one left join. This helps preserve the cohort and detect unintended duplication during integration.

The `area_totals(start, end)` function supports repeatable aggregation over selected observation periods. It filters monthly records, aggregates crime measures by LSOA and joins the resulting summaries to the cohort.

## Key Findings and Interpretation

The neighbourhood analysis indicates that recorded crime is unevenly distributed across income deprivation groups. The council-level analysis extends this investigation by examining how crime varies alongside measures of economic hardship.

The findings should be interpreted as observational associations. Differences between areas may reflect population characteristics, reporting practices, geographical boundaries and other factors not captured by the analysis. The results do not establish that deprivation or economic hardship causes crime.

For detailed numerical results, statistical outputs and visual evidence, refer to the project notebook.

## Technologies and Skills Demonstrated

| Area | Tools and techniques |
| --- | --- |
| Programming | Python, Jupyter Notebook |
| Data manipulation | Pandas, NumPy |
| Data preparation | Cleaning, missing-value handling, aggregation |
| Data integration | Geographical keys, relational joins, join validation |
| Data analysis | Exploratory data analysis, descriptive statistics, multivariate analysis |
| Data visualisation | Matplotlib, 2D and 3D visualisation |
| Research | Public-sector data sourcing, reproducible analytical workflows, interpretation |

## Running the Project Locally

Clone or download this repository, then create a Python environment and install the core analytical libraries:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas numpy matplotlib notebook
```

Download the source datasets from the publishers listed above. Arrange them according to the paths expected by the notebook and adjust any machine-specific file paths as necessary.

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open the project notebook and execute the cells in order. Additional dependencies, if any, can be identified from the notebook's imports.

## Limitations

- Recorded crime statistics do not capture every offence that occurs.
- Geographical aggregation can conceal variation within neighbourhoods or local authorities.
- Differences in data collection periods, definitions and coverage can affect comparability.
- Missing observations and assumptions about missing data may influence results.
- Observational associations should not be interpreted as causal relationships.

## Academic Context and AI Disclosure

This project was developed as part of my MSc Data Science programme at the University of Birmingham. Generative AI assistance was used during development alongside my own analytical contributions, implementation, code modifications, review and interpretation. The original academic submission contains the relevant declaration of AI use.

## Author

**Arnab Chakravorty**  
MSc Data Science | University of Birmingham

Research interests: Data Science, Artificial Intelligence, Machine Learning and Applied Analytics.

---

*An applied data science project exploring the intersection of socioeconomic conditions, public-sector data and recorded crime in England.*
