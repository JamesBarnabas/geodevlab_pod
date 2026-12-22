# Integration Guide
## Automated Spatial Data QA & Validation Tool

### 1. Purpose
This document defines how the five project modules will work together to form one reusable spatial data quality assurance and validation tool.

### 2. Module Responsibilities

| Module | Responsibility |
|---|---|
| Module 1: Data Ingestion & Configuration | Discover, load and manage spatial datasets and project configuration. |
| Module 2: CRS & Schema Validation | Check coordinate reference systems and attribute schemas. |
Include:
- Input: A loaded GeoDataFrame and optional validation configuration.
- CRS checks: Identify missing CRS, report the existing CRS, and compare against an expected CRS only when specified.
- Schema checks: Identify available field names and data types. Check required fields only when specified.
- Output: The common validation results format.
- Principle: Do not assume all datasets share the same CRS or schema. Do not automatically modify or reproject input data.
- 
| Module 3: Attribute Validation & Duplicate Detection | Identify missing or blank required attributes and duplicate records. |

- Input: A loaded GeoDataFrame and optional validation configuration.
- Attribute checks: Identify null and blank values. Validate required fields only when specified.
- Duplicate checks: Support exact duplicate detection and duplicate detection based on user-selected fields.
- Output: The common validation results format.
- Principle: Never delete or modify records during validation. Report identified issues for review.
- 
| Module 4: Geometry Validation & AOI Analysis | Identify invalid geometries and features outside the Area of Interest. |

- Input: A loaded GeoDataFrame and optional AOI.
- Geometry checks: Identify missing, empty and invalid geometries.
- AOI analysis: Identify features inside, intersecting and outside the supplied AOI.
- CRS handling: Check CRS compatibility before spatial comparisons.
- Output: The common validation results format.
- Principle: AOI analysis is optional. Never automatically repair, delete or modify original features.
- 
| Module 5: Integration, Reporting & Testing | Integrate the modules, generate reports and test the complete workflow. |

- Input: Loaded spatial datasets and validation results from Modules 2, 3 and 4.
- Integration: Coordinate the execution of validation modules and collect their results.
- Summary reporting: Generate an overall quality status, feature counts and issue summaries.
- Detailed reporting: Identify affected records, feature identifiers, issue types and descriptions.
- Testing: Perform module-level and end-to-end testing.
- Output: Summary and detailed QA reports.
- Principle: Preserve original datasets and handle module errors appropriately.
### 3. General Workflow

1. Discover and load spatial datasets.
2. Pass loaded datasets to the validation modules.
3. Execute the relevant validation checks.
4. Collect and standardise validation results.
5. Combine the results.
6. Generate a final quality assurance report.

### 4. Common Validation Results Format

Every validation module should return a consistent result containing:

- `module`: Name of the validation module.
- `status`: Overall result (PASSED, WARNING or FAILED).
- `total_features`: Number of features examined.
- `issues_found`: Number of issues detected.
- `details`: Description of the findings.

### 5. Development Principles

- The tool must support spatial datasets from different geographical locations.
- Original input datasets must not be modified.
- Each module should perform a clearly defined responsibility.
- Modules should be reusable and independently testable.
- Errors should be handled appropriately and logged.
- Validation results should follow the agreed common format.

### 6. Integration

Module 5 will coordinate the integration of the individual modules into a single workflow. All module contributors should follow the agreed input and output conventions to support successful integration.

