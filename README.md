# Dietary Nutrient, Cofactor & Drug-Nutrient Interaction Knowledge Graph (`food-nutrient-kg`)

100% redistributable (`US Federal Public Domain`, `CC0-1.0`, `CC-BY-4.0`) nutrition & pharmacology bridge KG built on [Samyama Graph](https://github.com/samyama-ai/samyama-graph), linking **Whole-Food Sources (`USDA FoodData Central`) → Micronutrients & Phytochemicals (`PubChem` / `ChEBI`) → Human Cofactor & CYP/Transporter Enzymes (`HGNC`) → Metabolic Pathways (`Reactome`) → Deficiency & Metabolic Diseases (`MONDO`)**.

```mermaid
flowchart LR
    Country["(:Country)<br/>iso_code"] -- "MONITORS_MICRONUTRIENT" --> Nut["(:Nutrient:Compound)<br/>pubchem_cid · chebi_id"]
    Food["(:FoodSource)<br/>USDA FDC"] -- "CONTAINS_NUTRIENT" --> Nut
    Nut -- "MODULATES_ENZYME<br/>{is_drug_nutrient_interaction}" --> Gene["(:Gene)<br/>HGNC symbol"]
    Gene -- "PARTICIPATES_IN" --> PW["(:Pathway)<br/>reactome_id"]
    Nut -- "DEFICIENCY_ASSOCIATED_WITH" --> Dis["(:Disease)<br/>mondo_id"]
```

## Quick Start

```bash
python3 scripts/validate_kg.py
```
