"""Cross-document mappings checked against named vault evidence."""

HANDOVER = "WS6_Inventory_Health_v2_DEV_Handover.md"
RESEARCH = "WS6_Inventory_Intelligence_Executive_Status_20261204.md"
PROJECT = "FIN_FinanceManagement_v1.2.0"

STOCK = "DWH_inventory_Datamart.dbo.StockOverviewAsOnToday"
GRN = "DWH_inventory_Datamart.dbo.tblGRNDetail"
MOVEMENT = "DWH_inventory_Datamart.dbo.StockMovement"
GDN = "DWH_inventory_Datamart.dbo.tblGDNDetail"
LEDGER = "DWH_Finance_Datamart.dbo.Fact_FALedgerBookList"

# In this catalog, a token must appear on the original row. Multiple tokens must
# appear together. If the row is edited or no longer unique, review it again.
MAPPINGS = (
    (("Stock Overview As on Today", "ui"), (STOCK, "dwh"),
     (HANDOVER, "| Stock Overview As on Today |", "\x60StockOverviewAsOnToday\x60"),
     (RESEARCH, "| DWH_inventory_Datamart | \x60dbo.StockOverviewAsOnToday\x60 |"),
     "The handover maps the business report to the DWH snapshot.",
     ("WFX screen object, operational backing column and WFX-to-DWH loader mapping are undocumented here.",)),
    (("GRN List", "ui"), (GRN, "dwh"),
     (HANDOVER, "| GRN List |", "\x60tblGRNDetail\x60"),
     (RESEARCH, "| DWH_inventory_Datamart | \x60dbo.tblGRNDetail\x60 |"),
     "The handover maps the business report to DWH GRN detail.",
     ("WFX operational table and WFX-to-DWH extraction rule are undocumented here.",)),
    ((STOCK, "dwh"), ("Stock Guard API stock grn_date", "integration"),
     (HANDOVER, "\x60grn_date\x60 của stock lấy \x60GRNDateDate\x60"),
     (HANDOVER, "| Stock Overview As on Today |", "\x60grn_date\x60"),
     "Stock grn_date is sourced from GRNDateDate. This is distinct from the GRN receipt field.",
     ("Intermediate sg_raw, sg_core and sg_metric column-level mappings are unspecified here.",)),
    ((GRN, "dwh"), ("Stock Guard API GRN receipt grn_date", "integration"),
     (HANDOVER, "GRN receipt \x60grn_date\x60 từ \x60DocDate\x60", "fallback \x60GlDate\x60"),
     (HANDOVER, "| GRN List |", "\x60grn_date\x60"),
     "GRN receipt grn_date uses DocDate and falls back to GlDate when missing.",
     ("Intermediate sg_raw, sg_core and sg_metric column-level mappings are unspecified here.",)),
    (("Stock Guard API stock grn_date", "integration"), ("FIN AI Inventory Health UI", "consumption"),
     (HANDOVER, "DWH SQL Server → sg_raw → sg_core → sg_metric → Stock Guard API → FIN AI UI"),
     (HANDOVER, "| Stock Overview As on Today |", "\x60grn_date\x60"),
     "Documented downstream API-to-UI contract. UI obtains stock data from the API.",
     ("Exact UI control displaying this field is unspecified in the cited contract.",)),
    ((MOVEMENT, "dwh"), (GDN, "dwh"),
     (RESEARCH, "| Movement → GDN |", "\x60DocNum = TranNum\x60", "SAMPLE_VERIFIED"),
     (RESEARCH, "| DWH_inventory_Datamart | \x60dbo.StockMovement\x60 |"),
     "DocNum = TranNum, choose the applicable version. Vault report labels the join SAMPLE_VERIFIED.",
     ("Full population and version-selection rule require separate verification.",)),
    ((GDN, "dwh"), (LEDGER, "dwh"),
     (RESEARCH, "| GDN → Ledger |", "\x60DocNo = VoucherNo\x60", "SAMPLE_VERIFIED"),
     (RESEARCH, "| DWH_Finance_Datamart | \x60dbo.Fact_FALedgerBookList\x60 |"),
     "DocNo = VoucherNo. Vault report labels the join SAMPLE_VERIFIED.",
     ("Full population and version selection require separate verification.",)),
)


def find_row(root, indexed_paths, anchor):
    path, *tokens = anchor
    if path not in indexed_paths:
        return None
    lines = (root / path).read_text(encoding="utf-8-sig").splitlines()
    matches = [(line_number, line) for line_number, line in enumerate(lines, 1)
               if all(token in line for token in tokens)]
    if len(matches) == 1:
        line_number, line = matches[0]
        return path, line_number, line
    return None


def load_rows(root, indexed_paths):
    for source, target, anchor, corroboration, rule, gaps in MAPPINGS:
        primary = find_row(root, indexed_paths, anchor)
        supporting = find_row(root, indexed_paths, corroboration)
        if not primary or not supporting:
            continue
        path, line_number, quote = primary
        supporting_path, supporting_line, _ = supporting
        yield {
            "path": path, "locator": f"L{line_number}", "line": line_number,
            "rel_type": "REVIEWED_MAPPING", "state": "documented_spec",
            "src": source[0], "src_layer": source[1], "tgt": target[0], "tgt_layer": target[1],
            "transform": rule, "gaps": gaps, "quote": quote,
            "corroboration": [f"{supporting_path} L{supporting_line}"], "project": PROJECT,
        }
