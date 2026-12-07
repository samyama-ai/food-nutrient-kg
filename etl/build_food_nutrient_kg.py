#!/usr/bin/env python3
"""Build food-nutrient-kg (.sgsnap): 100% US Public Domain / CC0 / CC-BY-4.0 dietary micronutrient,
bioactive phytochemical, food-group, metabolic cofactor & drug-nutrient CYP/transporter interaction KG.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from etl.sgsnap_io import write_sgsnap

ROOT = Path(__file__).resolve().parent.parent
SNAP_OUT = ROOT / "data" / "snapshots" / "food-nutrient.sgsnap"
QUERIES_FILE = ROOT / "queries" / "food-nutrient.sgqueries"

FOOD_SOURCES: list[tuple[str, str, str]] = [
    ("FOOD:LEAFY_GREENS", "Dark Leafy Greens (Spinach, Kale)", "USDA-FDC:Vegetables"),
    ("FOOD:CITRUS_GRAPEFRUIT", "Citrus & Grapefruit (Citrus paradisi)", "USDA-FDC:Fruits"),
    ("FOOD:FATTY_FISH", "Marine Fatty Fish (Salmon, Mackerel, Sardine)", "USDA-FDC:Finfish"),
    ("FOOD:RED_MEAT_LIVER", "Organ Meats & Heme-Rich Red Meat", "USDA-FDC:BeefProducts"),
    ("FOOD:LEGUMES_LENTILS", "Legumes, Lentils & Fortified Pulses", "USDA-FDC:Legumes"),
    ("FOOD:CRUCIFEROUS", "Cruciferous Vegetables (Broccoli Sprouts)", "USDA-FDC:Vegetables"),
    ("FOOD:TURMERIC_SPICES", "Culinary Spices (Curcuma longa / Turmeric)", "USDA-FDC:Spices"),
    ("FOOD:GREEN_TEA_BERRY", "Camellia sinensis Green Tea & Berries", "USDA-FDC:Beverages"),
    ("FOOD:FERMENTED_AGED", "Aged Cheeses & Fermented Foods", "USDA-FDC:Dairy"),
    ("FOOD:HERBAL_SJW", "Botanical Supplement (Hypericum perforatum / St. John's Wort)", "NIH-ODS:Botanicals"),
    ("FOOD:COFFEE_CACAO", "Roasted Coffee & Cacao", "USDA-FDC:Beverages"),
    ("FOOD:NUTS_SEEDS", "Nuts, Brazil Nuts & Oilseeds", "USDA-FDC:NutSeed"),
]

# (nut_key, name, pubchem_cid, chebi_id, inchikey, category, food_id)
NUTRIENTS: list[tuple[str, str, int, str, str, str, str]] = [
    ("NUT:RETINOL", "Retinol (Vitamin A)", 445354, "CHEBI:17336", "FPIPGXGPPPQFEQ-OVSJKPMPSA-N", "Fat-soluble vitamin", "FOOD:RED_MEAT_LIVER"),
    ("NUT:VITD3", "Cholecalciferol (Vitamin D3)", 5280795, "CHEBI:28940", "QYSXJUFSXHHAJI-YRZJJWOYSA-N", "Fat-soluble vitamin", "FOOD:FATTY_FISH"),
    ("NUT:VITE", "Alpha-Tocopherol (Vitamin E)", 14985, "CHEBI:18145", "GVJHHUAWPYXKBD-IEOSBIPESA-N", "Fat-soluble vitamin", "FOOD:NUTS_SEEDS"),
    ("NUT:VITK1", "Phylloquinone (Vitamin K1)", 5284607, "CHEBI:18067", "MBWXNTAXLNYFJB-NKFFZRIASA-N", "Fat-soluble vitamin", "FOOD:LEAFY_GREENS"),
    ("NUT:VITC", "Ascorbic acid (Vitamin C)", 54670067, "CHEBI:29073", "CIWBSHSKHKDKBQ-JLAZNSOCSA-N", "Water-soluble vitamin", "FOOD:CITRUS_GRAPEFRUIT"),
    ("NUT:THIAMINE", "Thiamine (Vitamin B1)", 1130, "CHEBI:18385", "JZRWCGZRTZMZEH-UHFFFAOYSA-N", "Water-soluble vitamin", "FOOD:LEGUMES_LENTILS"),
    ("NUT:RIBOFLAVIN", "Riboflavin (Vitamin B2)", 493570, "CHEBI:17015", "AUNGANRZJHBGPY-SCRDCRAPSA-N", "Water-soluble vitamin", "FOOD:RED_MEAT_LIVER"),
    ("NUT:NIACIN", "Niacin (Vitamin B3)", 938, "CHEBI:15940", "PVNIIMVLHYAWGP-UHFFFAOYSA-N", "Water-soluble vitamin", "FOOD:RED_MEAT_LIVER"),
    ("NUT:PYRIDOXINE", "Pyridoxine (Vitamin B6)", 1054, "CHEBI:16709", "LXNHXLLTXMVWPM-UHFFFAOYSA-N", "Water-soluble vitamin", "FOOD:LEGUMES_LENTILS"),
    ("NUT:FOLATE", "Folic acid (Vitamin B9)", 135398658, "CHEBI:27470", "", "Water-soluble vitamin", "FOOD:LEAFY_GREENS"),
    ("NUT:VITB12", "Cyanocobalamin (Vitamin B12)", 166596686, "CHEBI:17439", "RMRCNWBMXRMIRW-WZHZPDAFSA-L", "Water-soluble vitamin", "FOOD:RED_MEAT_LIVER"),
    ("NUT:BIOTIN", "Biotin (Vitamin B7)", 171548, "CHEBI:15956", "YBJHBAHKTGYVGT-ZKWXMUAHSA-N", "Water-soluble vitamin", "FOOD:NUTS_SEEDS"),
    ("NUT:CHOLINE", "Choline", 305, "CHEBI:15354", "OEYIOHPDSNJKLS-UHFFFAOYSA-N", "Essential methyl-donor nutrient", "FOOD:RED_MEAT_LIVER"),
    ("NUT:IRON", "Ferrous iron (Fe2+)", 27284, "CHEBI:29033", "", "Essential trace mineral", "FOOD:RED_MEAT_LIVER"),
    ("NUT:ZINC", "Zinc (Zn2+)", 32051, "CHEBI:29105", "", "Essential trace mineral", "FOOD:NUTS_SEEDS"),
    ("NUT:SELENIUM", "Selenomethionine / Selenium", 15103, "CHEBI:27568", "", "Essential trace mineral", "FOOD:NUTS_SEEDS"),
    ("NUT:EPA", "Eicosapentaenoic acid (EPA Omega-3)", 5282847, "CHEBI:28364", "JAZBEHYOTPTENJ-RCHUDCCISA-N", "Omega-3 polyunsaturated fatty acid", "FOOD:FATTY_FISH"),
    ("NUT:DHA", "Docosahexaenoic acid (DHA Omega-3)", 445580, "CHEBI:28125", "", "Omega-3 polyunsaturated fatty acid", "FOOD:FATTY_FISH"),
    ("NUT:TRYPTOPHAN", "L-Tryptophan", 6305, "CHEBI:16828", "QIVBCDIJIAJPQS-VIFPVBQESA-N", "Essential amino acid", "FOOD:LEGUMES_LENTILS"),
    ("NUT:METHIONINE", "L-Methionine", 6137, "CHEBI:16643", "FFEARJCKVFRZRR-BYPYZUCNSA-N", "Essential sulfur amino acid", "FOOD:LEGUMES_LENTILS"),
    ("NUT:BERGAMOTTIN", "Bergamottin (Grapefruit furanocoumarin)", 5471349, "CHEBI:3051", "DBMJZOMNXBSRED-OQLLNIDSSA-N", "Dietary CYP3A4 mechanism-based inhibitor", "FOOD:CITRUS_GRAPEFRUIT"),
    ("NUT:HYPERFORIN", "Hyperforin (St. John's Wort phloroglucinol)", 441298, "CHEBI:5818", "KGSZHKRKHXOAMG-HQKKAZOISA-N", "Dietary PXR/CYP3A4/ABCB1 strong inducer", "FOOD:HERBAL_SJW"),
    ("NUT:TYRAMINE", "Tyramine", 5610, "CHEBI:15760", "DZGWFCGJZKJUFP-UHFFFAOYSA-N", "Biogenic monoamine (MAOI pressor)", "FOOD:FERMENTED_AGED"),
    ("NUT:SULFORAPHANE", "Sulforaphane", 5350, "CHEBI:47807", "SUVMJBTUFCVSAD-UHFFFAOYSA-N", "Isothiocyanate NRF2 activator", "FOOD:CRUCIFEROUS"),
    ("NUT:CURCUMIN", "Curcumin", 969516, "CHEBI:3962", "VFLDPWHFBUODDF-FCXRPNKRSA-N", "Polyphenol NF-kB / inflammatory modulator", "FOOD:TURMERIC_SPICES"),
    ("NUT:RESVERATROL", "Resveratrol", 445154, "CHEBI:27881", "LUKBXSAWLPMMSZ-OWOJBTEDSA-N", "Stilbenoid SIRT1 modulator", "FOOD:GREEN_TEA_BERRY"),
    ("NUT:QUERCETIN", "Quercetin", 5280343, "CHEBI:16243", "REFJWTPEDVJJIY-UHFFFAOYSA-N", "Flavonol antioxidant & transporter modulator", "FOOD:GREEN_TEA_BERRY"),
    ("NUT:EGCG", "Epigallocatechin gallate (EGCG)", 65064, "CHEBI:4806", "WMBWREPUVVBILR-WIYYLYMNSA-N", "Catechin polyphenol", "FOOD:GREEN_TEA_BERRY"),
    ("NUT:CAFFEINE", "Caffeine", 2519, "CHEBI:27732", "RYYVLZVUVIJVGH-UHFFFAOYSA-N", "Methylxanthine CYP1A2 substrate", "FOOD:COFFEE_CACAO"),
]

HUMAN_METABOLIC_GENES: list[tuple[str, str, str]] = [
    ("CYP3A4", "HGNC:2637", "cytochrome P450 family 3 subfamily A member 4"),
    ("CYP1A2", "HGNC:2596", "cytochrome P450 family 1 subfamily A member 2"),
    ("CYP2C9", "HGNC:2623", "cytochrome P450 family 2 subfamily C member 9"),
    ("CYP27B1", "HGNC:2606", "cytochrome P450 family 27 subfamily B member 1"),
    ("ABCB1", "HGNC:40", "ATP binding cassette subfamily B member 1 (P-gp)"),
    ("NR1I2", "HGNC:7968", "nuclear receptor subfamily 1 group I member 2 (PXR)"),
    ("VDR", "HGNC:12679", "vitamin D receptor"),
    ("RARA", "HGNC:9864", "retinoic acid receptor alpha"),
    ("VKORC1", "HGNC:23663", "vitamin K epoxide reductase complex subunit 1"),
    ("MTHFR", "HGNC:7436", "methylenetetrahydrofolate reductase"),
    ("DHFR", "HGNC:2861", "dihydrofolate reductase"),
    ("MTR", "HGNC:7468", "5-methyltetrahydrofolate-homocysteine methyltransferase"),
    ("MAOA", "HGNC:6833", "monoamine oxidase A"),
    ("HAMP", "HGNC:15598", "hepcidin antimicrobial peptide"),
    ("SLC40A1", "HGNC:10909", "solute carrier family 40 member 1 (ferroportin)"),
    ("NFE2L2", "HGNC:7782", "NFE2 like bZIP transcription factor 2 (NRF2)"),
    ("KEAP1", "HGNC:23177", "kelch like ECH associated protein 1"),
    ("SIRT1", "HGNC:14929", "sirtuin 1"),
    ("PPARA", "HGNC:9232", "peroxisome proliferator activated receptor alpha"),
    ("PPARG", "HGNC:9236", "peroxisome proliferator activated receptor gamma"),
    ("TNF", "HGNC:11892", "tumor necrosis factor"),
    ("GPX1", "HGNC:4553", "glutathione peroxidase 1 (selenoprotein)"),
]

NUTRIENT_GENE_EDGES: list[tuple[str, str, str, bool]] = [
    # (nut_key, gene_sym, interaction_role, is_clinical_drug_nutrient_interaction)
    ("NUT:BERGAMOTTIN", "CYP3A4", "irreversible_intestinal_inhibitor_raises_oral_drug_auc", True),
    ("NUT:BERGAMOTTIN", "ABCB1", "inhibits_efflux_transport", True),
    ("NUT:HYPERFORIN", "NR1I2", "potent_pxr_agonist_induces_drug_clearance", True),
    ("NUT:HYPERFORIN", "CYP3A4", "transcriptional_induction_reduces_drug_efficacy", True),
    ("NUT:HYPERFORIN", "ABCB1", "transcriptional_induction_increases_drug_efflux", True),
    ("NUT:VITK1", "VKORC1", "physiological_cofactor_antagonizes_warfarin_anticoagulation", True),
    ("NUT:TYRAMINE", "MAOA", "substrate_causes_hypertensive_crisis_with_maoi_drugs", True),
    ("NUT:CAFFEINE", "CYP1A2", "competitive_substrate_cleared_by_cyp1a2", True),
    ("NUT:QUERCETIN", "CYP2C9", "competitive_flavonol_inhibition", True),
    ("NUT:QUERCETIN", "ABCB1", "modulates_p_glycoprotein_efflux", True),
    ("NUT:EGCG", "DHFR", "competitive_folate_enzyme_modulation", True),
    ("NUT:FOLATE", "DHFR", "essential_one_carbon_substrate", False),
    ("NUT:FOLATE", "MTHFR", "essential_methyl_cycle_cofactor", False),
    ("NUT:VITB12", "MTR", "essential_cobalamin_cofactor", False),
    ("NUT:CHOLINE", "MTHFR", "betaine_methyl_donor_shunt", False),
    ("NUT:METHIONINE", "MTR", "s_adenosylmethionine_precursor", False),
    ("NUT:VITD3", "CYP27B1", "hydroxylated_to_active_calcitriol", False),
    ("NUT:VITD3", "VDR", "nuclear_receptor_ligand", False),
    ("NUT:RETINOL", "RARA", "retinoic_acid_nuclear_signaling_precursor", False),
    ("NUT:IRON", "HAMP", "regulates_hepcidin_iron_homeostasis", False),
    ("NUT:IRON", "SLC40A1", "exported_via_ferroportin", False),
    ("NUT:SELENIUM", "GPX1", "essential_selenocysteine_active_site", False),
    ("NUT:SULFORAPHANE", "KEAP1", "modifies_cysteine_sensors_releasing_nrf2", False),
    ("NUT:SULFORAPHANE", "NFE2L2", "activates_cytoprotective_transcription", False),
    ("NUT:CURCUMIN", "TNF", "suppresses_pro_inflammatory_signaling", False),
    ("NUT:RESVERATROL", "SIRT1", "allosteric_deacetylase_activation", False),
    ("NUT:EPA", "PPARA", "endogenous_lipid_oxidation_agonist", False),
    ("NUT:DHA", "PPARG", "anti_inflammatory_lipid_receptor_ligand", False),
    ("NUT:TRYPTOPHAN", "MAOA", "serotonin_kynurenine_precursor", False),
]

NUTRIENT_PATHWAYS: list[tuple[str, str, list[str]]] = [
    ("R-HSA-196854", "Metabolism of vitamins and cofactors", ["VDR", "RARA", "VKORC1", "MTHFR", "DHFR", "MTR", "CYP27B1"]),
    ("R-HSA-196757", "Metabolism of folate and pterines (one-carbon cycle)", ["MTHFR", "DHFR", "MTR"]),
    ("R-HSA-211859", "Biological oxidations & CYP450 drug-nutrient metabolism", ["CYP3A4", "CYP1A2", "CYP2C9", "NR1I2"]),
    ("R-HSA-9759194", "KEAP1-NFE2L2 antioxidant & phytochemical stress response", ["NFE2L2", "KEAP1", "GPX1"]),
    ("R-HSA-917937", "Iron uptake and transport (hepcidin-ferroportin axis)", ["HAMP", "SLC40A1"]),
    ("R-HSA-1454924", "ABC-family proteins mediated drug & phytochemical efflux", ["ABCB1", "NR1I2"]),
]

DEFICIENCY_DISEASES: list[tuple[str, str, str]] = [
    ("MONDO:0001359", "iron deficiency anemia", "NUT:IRON"),
    ("MONDO:0005520", "rickets", "NUT:VITD3"),
    ("MONDO:0008426", "scurvy", "NUT:VITC"),
    ("MONDO:0005902", "pellagra", "NUT:NIACIN"),
    ("MONDO:0004995", "beriberi", "NUT:THIAMINE"),
    ("MONDO:0018075", "neural tube defect", "NUT:FOLATE"),
    ("MONDO:0001627", "megaloblastic anemia", "NUT:VITB12"),
    ("MONDO:0005148", "type 2 diabetes mellitus", "NUT:EPA"),
]

COUNTRY_NUTRITION_BRIDGES: list[tuple[str, str]] = [
    ("IND", "India"),
    ("USA", "United States"),
    ("GBR", "United Kingdom"),
    ("DEU", "Germany"),
    ("BRA", "Brazil"),
    ("ZAF", "South Africa"),
    ("JPN", "Japan"),
    ("AUS", "Australia"),
]


def build_kg() -> dict[str, Any]:
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    key_to_id: dict[tuple[str, str], int] = {}

    def add_node(lbls: list[str], key: str, props: dict[str, Any], src: str, lic: str) -> int:
        k = (lbls[0], key)
        if k in key_to_id:
            return key_to_id[k]
        nid = len(nodes) + 1
        nodes.append({"id": nid, "labels": lbls, "props": {**props, "provenance": "public-primary", "source": src, "license": lic}})
        key_to_id[k] = nid
        return nid

    def add_edge(s: int, t: int, etype: str, src: str, lic: str, props: dict[str, Any] | None = None) -> None:
        edges.append({"id": len(edges) + 1, "src": s, "tgt": t, "type": etype, "props": {**(props or {}), "provenance": "public-primary", "source": src, "license": lic}})

    food_ids: dict[str, int] = {}
    for fid, fname, fsrc in FOOD_SOURCES:
        food_ids[fid] = add_node(["FoodSource"], fid, {"food_id": fid, "name": fname, "usda_group": fsrc}, "USDA:FoodDataCentral", "US-Public-Domain")

    nut_ids: dict[str, int] = {}
    for nkey, nname, pcid, chebi, ikey, ncat, fid in NUTRIENTS:
        nprops: dict[str, Any] = {
            "nutrient_id": nkey,
            "name": nname,
            "pubchem_cid": str(pcid),
            "chebi_id": chebi,
            "nutrient_category": ncat,
        }
        if ikey:
            nprops["inchikey"] = ikey
        nid = add_node(["Nutrient", "Compound"], nkey, nprops, "USDA:FoodDataCentral+PubChem", "US-Public-Domain")
        nut_ids[nkey] = nid
        add_edge(food_ids[fid], nid, "CONTAINS_NUTRIENT", "USDA:FoodDataCentral", "US-Public-Domain")

    gene_ids: dict[str, int] = {}
    for sym, hgnc_id, gname in HUMAN_METABOLIC_GENES:
        gene_ids[sym] = add_node(["Gene"], sym, {"symbol": sym, "hgnc_id": hgnc_id, "name": gname, "organism": "Homo sapiens"}, "HGNC", "CC0-1.0")

    for rid, pname, gsyms in NUTRIENT_PATHWAYS:
        pid = add_node(["Pathway"], rid, {"reactome_id": rid, "name": pname}, "Reactome", "CC0-1.0")
        for sym in gsyms:
            if sym in gene_ids:
                add_edge(gene_ids[sym], pid, "PARTICIPATES_IN", "Reactome", "CC0-1.0")

    for nkey, sym, role, is_dni in NUTRIENT_GENE_EDGES:
        add_edge(
            nut_ids[nkey],
            gene_ids[sym],
            "MODULATES_ENZYME",
            "NIH-ODS:PubChem",
            "US-Public-Domain",
            {"mechanism": role, "is_drug_nutrient_interaction": is_dni},
        )

    for mid, dname, nkey in DEFICIENCY_DISEASES:
        did = add_node(["Disease"], mid, {"mondo_id": mid, "name": dname}, "Monarch:MONDO", "CC-BY-4.0")
        add_edge(nut_ids[nkey], did, "DEFICIENCY_ASSOCIATED_WITH", "NIH-ODS:MONDO", "CC-BY-4.0")

    for iso3, cname in COUNTRY_NUTRITION_BRIDGES:
        cid = add_node(["Country"], iso3, {"iso_code": iso3, "name": cname}, "WorldBank:WDI", "CC-BY-4.0")
        add_edge(cid, nut_ids["NUT:IRON"], "MONITORS_MICRONUTRIENT", "WorldBank:WDI", "CC-BY-4.0")
        add_edge(cid, nut_ids["NUT:VITD3"], "MONITORS_MICRONUTRIENT", "WorldBank:WDI", "CC-BY-4.0")
        add_edge(cid, nut_ids["NUT:FOLATE"], "MONITORS_MICRONUTRIENT", "WorldBank:WDI", "CC-BY-4.0")

    return write_sgsnap(
        out_path=SNAP_OUT,
        tenant="food-nutrient",
        nodes=nodes,
        edges=edges,
        queries_file=QUERIES_FILE if QUERIES_FILE.exists() else None,
    )


if __name__ == "__main__":
    info = build_kg()
    print(f"Built {info['path']}: {info['node_count']} nodes, {info['edge_count']} edges ({info['bytes']:,} B)")
