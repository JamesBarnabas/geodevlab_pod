# Automated Spatial Data QA & Validation Tool

## Project Overview

The Automated Spatial Data QA & Validation Tool is a modular Python-based solution designed to automate quality assurance and validation checks on vector spatial datasets.

The tool aims to provide a reusable and non-destructive workflow for identifying common spatial data quality issues before datasets are used for further geospatial analysis.

It is designed to work with spatial datasets from different locations and projects, rather than being restricted to a particular study area.

## Project Objectives

The project aims to:

1. Automate common spatial data quality assurance and validation tasks.
2. Identify missing or blank values in required attribute fields.
3. Detect duplicate records within spatial datasets.
4. Identify invalid geometries.
5. Check for missing or mismatched Coordinate Reference Systems (CRS).
6. Identify spatial features located outside a specified Area of Interest (AOI).
7. Provide clear logs, error messages, and processing summaries.
8. Support reusable, modular, and non-destructive spatial data workflows.

## Project Structure

geodevlab_pod/
|
|-- config/
|-- data/
|-- src/
|-- tests/
|-- logs/
|
|-- .gitignore
|-- .python-version
|-- pyproject.toml
|-- requirements.txt
|-- uv.lock
|-- README.md

## Codebase Guide

The `src/` directory contains the main application code. It is organised into modules based on their responsibilities.

### Source Modules

| Module | Responsibility |
|---|---|
| `config_loader.py` | Loads and manages project configuration settings. |
| `common/logger.py` | Configures application logging. |
| `ingestion/loader.py` | Discovers and loads supported spatial datasets. |
| `common/__init__.py` | Initialises the common utilities package. |
| `ingestion/__init__.py` | Initialises the ingestion package. |
| `geodevlab_pod/__init__.py` | Application package entry point. |

### Understanding the Main Directories

- **src/** – Contains the actual application source code.
- **tests/** – Contains automated tests used to verify application functionality.
- **config/** – Stores configuration files.
- **data/** – Holds spatial datasets used during processing.
- **logs/** – Stores application log files.

### Where Should Contributors Work?

Each team member should develop their assigned functionality within an appropriate module under `src/`.

New modules should be organised according to their responsibilities rather than placing all application code in one file.

Each team member should also provide corresponding tests under `tests/` to verify their implementations.

## Current Development Status

The initial Data Ingestion and Configuration module has been developed.

### Application Entry Point

The application entry point is defined in `src/geodevlab_pod/__init__.py`.

The `main()` function currently serves as a placeholder for the future application workflow. It will be expanded as the ingestion and validation modules are integrated into the main processing pipeline.

Current components include:

- YAML-based configuration loading.
- Application logging setup.
- Loading individual spatial datasets.
- Discovering supported spatial files.
- Batch loading of multiple spatial datasets.
- Error handling during batch loading.
- Automated tests for the implemented components.

Other validation modules will be developed and integrated as the project progresses.

## Installation and Setup

### Prerequisites

The following tools are required:

- Python
- Git
- uv (Python package and project manager)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd geodevlab_pod
```

### 2. Install Dependencies

```bash
uv sync
```

This installs the project dependencies and creates the virtual environment.

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Run Tests

```bash
uv run pytest -v
```

This runs the automated tests to verify the implemented components.

## Contribution Guidelines

This project is being developed collaboratively. Each team member is expected to contribute to the development of their assigned modules.

Each team member should:

1. Work within the existing project structure.
2. Develop their assigned functionality as independent, reusable Python modules.
3. Follow the established coding and naming conventions.
4. Include appropriate error handling and logging where necessary.
5. Write and maintain tests for their implementations.
6. Ensure that their changes do not disrupt existing functionality.
7. Commit and push their contributions to the shared GitHub repository.

All contributions should be tested before being merged into the main project.

## Technology Stack

The project uses the following technologies and libraries:

- **Python:** Core programming language.
- **GeoPandas:** Spatial data processing and analysis.
- **Shapely:** Geometric operations and validation.
- **Pyogrio:** Reading and writing geospatial vector data.
- **Rasterio:** Raster data handling.
- **Pandas:** Tabular data processing.
- **PyYAML:** Configuration file management.
- **Matplotlib:** Data visualisation.
- **Pytest:** Automated testing.
- **uv:** Dependency and project management.
- **Git and GitHub:** Version control and team collaboration.

## Project Scope

The tool is intended to provide a general-purpose spatial data quality assurance workflow that can be applied to vector datasets from different projects and geographical locations.

The initial development focuses on data ingestion and configuration, with additional validation and quality assurance modules to be integrated progressively.


## Team Collaboration Workflow

### 1. Getting the Project

Clone the repository:

```bash
git clone https://github.com/JamesBarnabas/geodevlab_pod.git
cd geodevlab_pod
```

Install project dependencies:

```bash
uv sync
```

### 2. Working on Assigned Modules

Each contributor should work on their assigned module using a separate Git branch.

The main branch (`main`) is protected and should not be used for direct development.

Suggested branch names:

- Module 1: `module-1-ingestion`
- Module 2: `module-2-crs-schema`
- Module 3: `module-3-attributes`
- Module 4: `module-4-geometry-aoi`
- Module 5: `module-5-integration`

### 3. Development Locations

Contributors should place their code in the appropriate project directory:

- Module 1: `src/ingestion/`
- Module 2: `src/validation/`
- Module 3: `src/validation/`
- Module 4: `src/validation/`
- Module 5: `src/reporting/`

### 4. Testing

Contributors should test their code before submitting changes.

Run the project tests using:

```bash
uv run pytest -v
```

### 5. Submitting Contributions

After completing their work:

1. Commit changes to their development branch.
2. Push the branch to GitHub.
3. Open a Pull Request against `main`.
4. Wait for review and approval before merging.

### 6. Development Principles

- Follow the project integration guide.
- Keep modules reusable and independently testable.
- Do not modify original input datasets during validation.
- Handle errors appropriately and use project logging.
- Maintain clear documentation for contributed code.