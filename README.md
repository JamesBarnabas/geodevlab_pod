# 🗺️ Automated Spatial Data QA & Validation Tool

<p align="center">
  **A Modular Python Application for Spatial Data Quality Assurance and Validation**
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13%2B-blue?logo=python&logoColor=white" alt="Python 3.13+">
  <img src="https://img.shields.io/badge/GeoPandas-Spatial%20Processing-green" alt="GeoPandas">
  <img src="https://img.shields.io/badge/Testing-Pytest-orange?logo=pytest&logoColor=white" alt="Pytest">
  <img src="https://img.shields.io/badge/Status-Integrated-success" alt="Integrated">
</p>

---

## 📌 Project Overview

The **Automated Spatial Data QA & Validation Tool** is a modular Python-based application designed to automate quality assurance and validation checks on vector spatial datasets.

It provides a reusable and non-destructive workflow for identifying common spatial data quality issues before datasets are used for further geospatial analysis.

The application is designed to work with datasets from different geographical locations and projects rather than being restricted to a particular study area.

## 📑 Table of Contents

1. [Project Objectives](#-project-objectives)
2. [Key Features](#-key-features)
3. [System Architecture](#-system-architecture)
4. [Project Structure](#-project-structure)
5. [Technology Stack](#-technology-stack)
6. [Installation and Setup](#-installation-and-setup)
7. [Running the Application](#-running-the-application)
8. [Configuration](#-configuration)
9. [Understanding the Reports](#-understanding-the-reports)
10. [Testing](#-testing)
11. [Contribution Guidelines](#-contribution-guidelines)
12. [Project Scope](#-project-scope)

---

## 🎯 Project Objectives

The project aims to:

- Automate common spatial data quality assurance and validation tasks.
- Identify missing and blank attribute values.
- Detect duplicate records within spatial datasets.
- Identify missing, empty and invalid geometries.
- Check for missing or mismatched Coordinate Reference Systems (CRS).
- Identify spatial features outside a specified Area of Interest (AOI).
- Generate structured quality assurance reports.
- Provide clear processing logs and error messages.
- Support reusable, modular and non-destructive spatial data workflows.

## ✨ Key Features

| Feature | Description |
|---|---|
| Spatial Data Ingestion | Discovers and loads supported vector datasets. |
| CRS Validation | Identifies missing CRS information and CRS mismatches. |
| Schema Validation | Checks for required attribute fields. |
| Attribute Validation | Identifies missing and blank attribute values. |
| Duplicate Detection | Identifies duplicate records using selected fields or complete records. |
| Geometry Validation | Detects missing, empty and invalid geometries. |
| AOI Analysis | Evaluates the spatial relationship between features and a supplied study boundary. |
| Integrated Processing | Executes the validation modules through one processing pipeline. |
| Automated Reporting | Generates detailed JSON and summary CSV reports. |
| Logging | Records processing activities and errors. |

## 🏗️ System Architecture

The application follows a modular architecture in which each component performs a specific task.

```text
                 SPATIAL INPUT DATA
                         |
                         ▼
                 MODULE 1
                 DATA INGESTION
                         |
                         ▼
             ┌───────────┼───────────┐
             ▼           ▼           ▼
          MODULE 2    MODULE 3    MODULE 4
          CRS &       ATTRIBUTE   GEOMETRY
          SCHEMA      VALIDATION  & AOI
          VALIDATION
             └───────────┼───────────┘
                         |
                         ▼
                  MODULE 5
              INTEGRATION PIPELINE
                         |
                         ▼
                QUALITY ASSESSMENT
                         |
                         ▼
                   REPORTING
                  /          \
                 ▼            ▼
             JSON REPORT   CSV REPORT
```

### The Five Functional Modules

| Module | Responsibility | Main Location |
|---|---|---|
| 1. Data Ingestion | Discovers and loads spatial datasets. | `src/ingestion/` |
| 2. CRS and Schema | Checks coordinate reference systems and required fields. | `src/validation/crs_schema.py` |
| 3. Attribute Validation | Checks missing values, blank values and duplicates. | `src/validation/attributes.py` |
| 4. Geometry and AOI | Checks geometry quality and optional AOI relationships. | `src/validation/geometry_aoi.py` |
| 5. Integration and Reporting | Coordinates validation and generates reports. | `src/pipeline.py`, `src/reporting/` |

### Supporting Components

- `config_loader.py` — Loads project configuration from YAML.
- `logger.py` — Configures application logging.
- `pipeline.py` — Coordinates the integrated quality assurance workflow.
- `report_generator.py` — Creates JSON and CSV reports.
- `geodevlab_pod/__init__.py` — Provides the main application entry point.

## 📁 Project Structure

```text
geodevlab_pod/
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── input/
│   └── output/
│
├── logs/
│
├── src/
│   ├── common/
│   │   └── logger.py
│   │
│   ├── ingestion/
│   │   └── loader.py
│   │
│   ├── validation/
│   │   ├── crs_schema.py
│   │   ├── attributes.py
│   │   └── geometry_aoi.py
│   │
│   ├── reporting/
│   │   └── report_generator.py
│   │
│   ├── geodevlab_pod/
│   │   └── __init__.py
│   │
│   ├── config_loader.py
│   └── pipeline.py
│
├── tests/
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| GeoPandas | Spatial data processing |
| Shapely | Geometry operations and validation |
| Pyogrio | Vector data input/output |
| Pandas | Tabular data processing |
| PyYAML | YAML configuration management |
| Pytest | Automated testing |
| uv | Python dependency and project management |
| Git and GitHub | Version control and collaboration |

## ⚙️ Installation and Setup

### Prerequisites

Ensure the following are installed:

- Python 3.13 or later
- Git
- uv

### 1. Clone the repository

```bash
git clone https://github.com/JamesBarnabas/geodevlab_pod.git

cd geodevlab_pod
```

### 2. Install project dependencies

```bash
uv sync
```

This installs the dependencies specified in the project configuration and prepares the virtual environment.

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

## ▶️ Running the Application

### Step 1: Prepare the input datasets

Place the spatial datasets you want to validate inside:

```text
data/input/
```

The application currently supports:

| Format | Extension |
|---|---|
| GeoPackage | `.gpkg` |
| GeoJSON | `.geojson` |
| Shapefile | `.shp` |

Recursive discovery can also locate supported datasets in subdirectories.

### Step 2: Run the application

From the project root directory:

```bash
uv run python -c "from src.geodevlab_pod import main; main()"
```

### Step 3: Review the processing summary

The application displays:

- Overall quality status.
- Number of datasets discovered.
- Number of datasets successfully loaded.
- Number of failed datasets.
- Total features processed.
- Total validation findings.

### Example processing summary

```text
Starting Spatial Data QA Tool...

Quality Assessment Summary
--------------------------
Overall Status: WARNING
Datasets Discovered: 1
Datasets Loaded: 1
Datasets Failed: 0
Total Features: 127
Issues Found: 377

Reports Generated
-----------------
Detailed JSON: data\output\detailed_qa_report.json
Summary CSV: data\output\qa_summary_report.csv

Quality assessment completed.
```

*The example illustrates a successful processing run in which quality issues were identified.*

## 🔧 Configuration

Application settings are managed through:

```text
config/config.yaml
```

The YAML configuration allows users to customise input, output, logging and optional validation settings without modifying the validation modules.

### Complete configuration example

```yaml
# Project configuration

project:
  name: "Automated Spatial Data QA Tool"

# Input data settings
input:
  directory: "data/input"
  supported_formats:
    - ".gpkg"
    - ".geojson"
    - ".shp"
  recursive: true

# Output data settings
output:
  directory: "data/output"

# Logging settings
logging:
  directory: "logs"
  level: "INFO"
  filename: "ingestion.log"

# Optional validation settings
validation:
  expected_crs: null
  required_fields: null
  duplicate_fields: null
  aoi_path: null
```

### Optional validation parameters

| Parameter | Description | Example |
|---|---|---|
| `expected_crs` | Expected CRS for input datasets. | `"EPSG:32632"` |
| `required_fields` | Attribute fields that must exist and contain values. | `["set_id", "set_name"]` |
| `duplicate_fields` | Fields used to identify duplicate records. | `["set_id"]` |
| `aoi_path` | Location of an optional AOI dataset. | `"data/aoi/study_area.gpkg"` |

**Important:** Use YAML `null` when an optional setting is not required.

For AOI analysis, the supplied boundary dataset must have usable geometries and a defined CRS. The application handles CRS differences during the spatial comparison.

The validation workflow does not automatically correct or delete the original input records.

## 📊 Understanding the Reports

The application generates two reports in the configured output directory.

### 1. Detailed JSON Report

**File:** `detailed_qa_report.json`

Contains detailed results from the integrated quality assurance process, including:

- Overall assessment status.
- Dataset ingestion summary.
- Total features processed.
- Validation findings.
- Individual dataset results.
- Results from each validation module.
- Failed dataset information.

### 2. Summary CSV Report

**File:** `qa_summary_report.csv`

Provides a simplified tabular summary containing:

| Column | Description |
|---|---|
| Dataset | Name of the processed dataset. |
| Status | Dataset quality assessment status. |
| Total Features | Number of features processed. |
| Issues Found | Number of validation findings. |

### Quality Assessment Status

The application uses three assessment statuses:

| Status | Meaning |
|---|---|
| 🟢 PASSED | No issues were reported by the validation checks. |
| 🟡 WARNING | One or more quality issues were identified. |
| 🔴 FAILED | A validation operation failed or dataset ingestion failed. |

**Note:** The reported issue count represents validation findings. A feature may contribute findings from multiple validation modules, so the total does not necessarily represent the number of unique problematic features.

## 🧪 Testing

Automated tests are maintained in the `tests/` directory.

Run the complete test suite using:

```bash
uv run pytest -v
```

The test suite verifies the functionality of the individual modules and the integrated processing workflow.

## 🤝 Contribution Guidelines

This project is developed collaboratively. Each contributor is expected to work on their assigned module using a separate Git branch.

### Development branches

| Module | Suggested branch |
|---|---|
| Module 1 – Ingestion | `module-1-ingestion` |
| Module 2 – CRS and Schema | `module-2-crs-schema` |
| Module 3 – Attributes | `module-3-attributes` |
| Module 4 – Geometry and AOI | `module-4-geometry-aoi` |
| Module 5 – Integration and Reporting | `module-5-integration-reporting` |

### Development locations

| Module | Location |
|---|---|
| Module 1 | `src/ingestion/` |
| Module 2 | `src/validation/crs_schema.py` |
| Module 3 | `src/validation/attributes.py` |
| Module 4 | `src/validation/geometry_aoi.py` |
| Module 5 | `src/pipeline.py` and `src/reporting/` |

### Collaboration workflow

1. Clone the shared repository.
2. Pull the latest changes from `main`.
3. Create a branch for the assigned module.
4. Develop the module and its corresponding tests.
5. Run the full test suite.
6. Commit and push the changes.
7. Open a Pull Request against `main`.
8. Allow the changes to be reviewed before merging.

### Development principles

- Keep modules reusable and independently testable.
- Follow established naming and coding conventions.
- Include appropriate error handling and logging.
- Write tests for new functionality.
- Do not modify original input datasets during validation.
- Ensure changes do not break existing modules.
- Maintain clear documentation.

## 📍 Project Scope

The tool is intended to provide a general-purpose spatial data quality assurance workflow applicable to vector datasets from different projects and geographical locations.

Its primary focus is identifying, documenting and reporting spatial data quality issues through a modular and non-destructive processing workflow.

---

<p align="center">
  **Automated Spatial Data QA & Validation Tool**
  <br>
  <sub>Modular • Reusable • Non-destructive • Geospatial</sub>
</p>
