# Data Directory

This directory contains the datasets and indexes used by MediMatch AI.

## Required Files

### 1. cleaned_clinical_drugs_dataset.csv
Main drug database containing:
- Drug names and IDs
- SMILES notation
- Chemical properties (LogP, LogD, PSA)
- Biological targets
- Mechanism of action
- Clinical development phase
- Toxicity alerts

**Note**: This file is not included in the repository due to size. Please obtain it from the appropriate source or contact the maintainers.

### 2. pharmasage_kg_triples_cleaned.csv
Knowledge graph triples containing:
- Head entity (drug/target/disease)
- Relation type
- Tail entity

Used for knowledge graph visualization.

### 3. pharmasage_rag_facts.csv
Factual information for RAG (Retrieval-Augmented Generation) system.

### 4. formatted_data.jsonl
Formatted training data for fine-tuning models.

## Optional Files

### FAISS Index Files
- `kg_faiss_index.faiss` - Vector index for similarity search
- `kg_faiss_metadata.pkl` - Metadata for FAISS index

These files enable fast semantic search over the knowledge graph. If not present, the application will run without RAG functionality.

## Data Sources

The data used in this project comes from:
- Public drug databases
- Clinical trial registries
- Scientific literature
- Pharmaceutical knowledge bases

## Privacy & Compliance

All data used in this project is from publicly available sources. No proprietary or confidential information is included.

## Adding Your Own Data

To use your own drug dataset:

1. Ensure your CSV has the following columns:
   - `drug_id`
   - `drug_name`
   - `SMILES`
   - `logP`, `logD`, `psa`
   - `target`, `mechanism_of_action`
   - `max_phase`
   - `toxicity_alert`

2. Place the file in this directory as `cleaned_clinical_drugs_dataset.csv`

3. Restart the application

## File Sizes

Due to GitHub file size limitations, large data files are not included in the repository. Please download them separately or generate them using the provided notebooks.

## Questions?

If you need access to the data files or have questions about data format, please open an issue on GitHub.

