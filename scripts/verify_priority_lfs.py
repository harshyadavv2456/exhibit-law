#!/usr/bin/env python3
"""Verify materialized Git LFS PDF bytes for priority records before ingestion.

The Git tree stores LFS pointers; this check verifies both the committed pointer
and the actual materialized PDF bytes, first-page identity, size and SHA-256.
It never downloads PDFs itself; the workflow's git-lfs pull step does that.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "research" / "download-manifest.json"
QUEUE_PATH = ROOT / "research" / "download-queue.json"

TARGETS = {
    "mepco-industries-ltd-v-cit-2026-10-07": {
        "label": "Mepco Supreme Court Income Tax judgment",
        "official_hosts": ["sci.gov.in"],
        "groups": [["mepco"], ["incometax", "commissionerofincome"]],
    },
    "income-tax-notification-121-2026-fifth-amendment-rules": {
        "label": "CBDT Notification No. 121/2026, G.S.R. 830(E)",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["gsr830e"], ["fifthamendmentrules"]],
    },
    "dgit-systems-notification-3-2026-form-98-registration": {
        "label": "DGIT(Systems) Notification No. 3 of 2026, Form 98",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["notificationno3of2026", "notification3of2026"], ["formno98", "form98"]],
    },
    "incometax-notification-no-139-2026-4b14f8d1": {
        "label": "CBDT Notification No. 139/2026, G.S.R. 961(E), Income-tax (Eighth Amendment) Rules, 2026",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["961e"], ["eighthamendmentrules"]],
    },
    "cbic-hsns-notification-03-2026-gsr-381e-20260520": {
        "label": "Notification No. 03/2026-HSNS Cess, G.S.R. 381(E), Gazette ID 272740 — Second Amendment Rules, 2026",
        "official_hosts": ["cbic-gst.gov.in"],
        # This Gazette leaf is bilingual: page 1 is Hindi and exposes the issue ID;
        # the English notification number and rule identity are verified against
        # the full two-page PDF, never inferred from the catalogue title.
        "groups": [["272740"]],
        "document_groups": [["381e"], ["032026hsnscess"], ["secondamendmentrules2026"]],
        "document_mapping_required": True,
        "document_identity_note": "First page identifies Gazette issue 272740; full-document text must establish G.S.R. 381(E), Notification 03/2026-HSNS Cess and the Second Amendment Rules, 2026.",
    },
    "income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288": {
        "label": "Gazette ID CG-DL-E-19102026-277288, Rule 281A/Form 173A",
        "official_hosts": ["egazette.gov.in"],
        # The official Gazette PDF's first-page text extraction reliably exposes
        # its unique Gazette ID (277288) but not the English heading; require
        # that identifier plus the approved egazette.gov.in URL, LFS pointer,
        # PDF signature, actual size and SHA-256 rather than a brittle heading token.
        "groups": [["277288"]],
    },
    "cbdt-notification-so-5611e-2026-india-mauritius-protocol": {
        "label": "CBDT Notification S.O. 5611(E), India–Mauritius DTAA Protocol",
        "official_hosts": ["egazette.gov.in"],
        # Page 1 establishes the Gazette notification identity. A separate full-document
        # mapping is required before correcting the existing section 90 note or setting
        # the treaty commencement/effective date.
        "groups": [["5611e", "5611", "मॉरीशस", "मॉरिशस"], ["protocol", "प्रोटोकॉल"]],
        "document_mapping_required": True,
        "document_identity_note": "First-page identity is verified, but full-document text must confirm section 159(1), the 2024 Protocol, Article 27B and Article 3 commencement before legal metadata is promoted.",
        "document_groups": [
            ["sub-section (1) of section 159", "sub-section (1) of section 159 of the Income-tax Act, 2025"],
            ["Income-tax Act, 2025", "Income Tax Act, 2025"],
            ["Protocol amending the Convention"],
            ["Article 27B", "ENTITLEMENT TO BENEFITS"],
            ["10th day of August, 2026", "10 August 2026"],
            ["7th day of March in the year 2024", "7 March 2024"],
        ],
        "verified_metadata": {
            "title": "S.O. 5611(E), dated 13 October 2026 — India–Mauritius DTAA amending Protocol (Gazette 277118)",
            "document_type": "CBDT treaty-implementation notification under section 159(1) of the Income-tax Act, 2025",
            "legal_status_note": "S.O. 5611(E), dated 13 October 2026, issued under section 159(1) of the Income-tax Act, 2025, gives effect in India to the Protocol amending the India–Mauritius Convention signed at Port Louis on 7 March 2024. The Protocol entered into force on 10 August 2026; Article 3(2) provides that its provisions have effect from that date. It replaces the Convention preamble and inserts Article 27B (entitlement to benefits / principal purpose test). Gazette ID CG-DL-E-13102026-277118. Full-document identity mapping required; first-page identity and LFS media are separately verified.",
            "effective_date": "2026-08-10",
        },
    },
    "cbdt-notification-39-2026-india-brazil-protocol": {
        "label": "CBDT Notification No. 39/2026, S.O. 1647(E), India–Brazil DTAA Amending Protocol",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["1647e"], ["brazil"]],
        "document_mapping_required": True,
        "document_identity_note": "Full-document text must confirm Notification No. 39/2026, the 24 August 2022 signature, the 18 October 2025 entry into force, and Article 22(2)(a)'s effective-date rule before treaty metadata is promoted.",
        "document_groups": [
            ["No. 39/2026"],
            ["24th August, 2022"],
            ["18th October, 2025"],
            ["first day of April"],
            ["Article 22"],
            ["Protocol amending the Convention"]
        ],
        "verified_metadata": {
            "title": "CBDT Notification No. 39/2026, S.O. 1647(E), dated 30 March 2026 — India–Brazil DTAA Amending Protocol",
            "document_type": "CBDT treaty-implementation notification under section 90(1) of the Income-tax Act, 1961",
            "legal_status_note": "Notification No. 39/2026, S.O. 1647(E), dated 30 March 2026, gives effect in India to the Protocol signed at Brasilia on 24 August 2022. The Protocol entered into force on 18 October 2025. Article 22(2)(a) provides that its provisions have effect in India for income arising in any previous year on or after 1 April immediately following the calendar year in which the Protocol enters into force (1 April 2026).",
            "effective_date": "2026-04-01",
            "protocol_signed_date": "2022-08-24",
            "entry_into_force_date": "2025-10-18",
            "effective_date_basis": "Article 22(2)(a) of the Protocol, as notified by S.O. 1647(E).",
            "protocol_signed_date_basis": "Recital in Notification No. 39/2026, S.O. 1647(E).",
            "entry_into_force_date_basis": "Recital in Notification No. 39/2026, S.O. 1647(E), paragraph 2 of Article 22.",
            "effective_date_source_url": "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.39_2026.pdf"
        }
    },
    "income-tax-notification-136-2026-ndb-maharajah-inr-bonds": {
        "label": "CBDT Notification No. 136/2026, S.O. 5694(E), New Development Bank Maharajah INR Bonds",
        "official_hosts": ["egazette.gov.in"],
        # Keep identity anchored to page 1 while allowing Hindi OCR/transliteration
        # and OCR omission of the parenthesized Gazette suffix.
        "groups": [["5694e", "5694", "newdevelopmentbank", "न्यूडेवलपमेंटबैंक"], ["newdevelopmentbank", "न्यूडेवलपमेंटबैंक"], ["maharajah", "maharaja", "महाराजा"]],
    },
    "itat-practice-note-2026-09-30": {
        "label": "ITAT Practice Note dated 30 September 2026 for e-filing of appeals",
        "official_hosts": ["itat.gov.in"],
        "groups": [["practicenote", "practice", "प्रैक्टिसनोट"], ["efiling", "efile", "ईफाइलिंग"], ["appeal", "appeals", "अपील"]],
    },
    "egazette-cg-dl-e-15102026-277188": {
        "label": "Notification No. 85/2026-Customs (N.T.), G.S.R. 891(E), Gazette ID 277188",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["891e", "891"], ["852026"], ["772023"]],
    },
    "egazette-cg-dl-e-30102026-277530-tariff-value-candidate": {
        "label": "Gazette ID 277530 — issue-level first-page identity only; full-document check for Notification 89/2026-Customs (N.T.), S.O. 5914(E) and tariff-value content",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["277530"]],
        "document_groups": [
            ["Notification No. 89/2026-Customs (N.T.)", "89/2026-Customs"],
            ["S.O. 5914(E)", "5914(E)"],
            ["tariff value"],
        ],
        "verified_metadata": {
            "title": "Notification No. 89/2026-Customs (N.T.), S.O. 5914(E) — tariff-value notification (Official Gazette 277530)",
            "document_type": "Customs tariff-value notification (full-document identity verified within Gazette issue)",
            "legal_status_note": "Official Gazette issue 277530 first-page identity verified; full PDF text matched Notification No. 89/2026-Customs (N.T.), S.O. 5914(E), and tariff-value content. Actual PDF: 734,252 bytes; SHA-256 83b4c7554efde3453725784cdffe5277833ada14cf7e98263e01fd89eb4615c7; LFS pointer OID and size match. No effective date is asserted here."
        },
    },
    "egazette-cg-dl-e-28102026-277478-tds-tcs-exemption-candidate": {
        "label": "Gazette ID 277478 — issue-level first-page identity; Notification 138/2026, S.O. 5855(E), and IRRI mapping checked separately against full PDF text",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["277478"]],
        "document_groups": [
            ["Notification No. 138/2026", "138/2026"],
            ["S.O. 5855(E)", "5855(E)"],
            ["International Rice Research Institute", "IRRI"],
        ],
        "verified_metadata": {
            "title": "CBDT Notification No. 138/2026, S.O. 5855(E) — IRRI-related exemption (Official Gazette 277478)",
            "document_type": "CBDT notification (full-document identity verified within Gazette issue)",
            "legal_status_note": "Official Gazette issue 277478 first-page identity verified; full PDF text matched Notification No. 138/2026, S.O. 5855(E), and International Rice Research Institute (IRRI). Actual PDF: 393,005 bytes; SHA-256 9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6; LFS pointer OID and size match. No instrument issue date or effective date is asserted; standalone portal copy was not fetched."
        },
    },
    "egazette-cg-dl-e-31102026-277559-central-excise-notifications-candidate": {
        "label": "Gazette ID 277559 — Central Excise Notifications issue-level identity only; constituent notification mapping remains pending",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["277559"], ["centralexcise", "centralexcisenotifications", "केंद्रीयउत्पादशुल्क", "केन्द्रीयउत्पादशुल्क"]],
        "document_mapping_required": True,
        "document_identity_note": (
            "Gazette issue identity is verified, but the reported constituent Notifications 55/2026 and "
            "56/2026 have not been independently mapped to the full PDF text. Do not count either "
            "constituent instrument as verified from the issue-level first-page check."
        ),
        "issue_verified_metadata": {
            "title": "Official Gazette CG-DL-E-31102026-277559 — Central Excise Notifications (issue identity verified; constituent mapping pending)",
            "document_type": "Official Gazette issue — Central Excise notifications (constituent instruments not independently mapped)",
            "legal_status_note": "Official eGazette PDF issue 277559: first-page Gazette identity verified; actual PDF 1,294,625 bytes; SHA-256 71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572; LFS pointer OID and size match. This is issue-level verification only. Reported Notifications 55/2026 and 56/2026 have not been independently mapped and are not separately verified instruments."
        },
    },
    "income-tax-notification-133-2026-appeals-hierarchy": {
        "label": "CBDT Notification No. 133/2026, S.O. 5368(E), appeals hierarchy",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["5368e"], ["jointcommissionersofincometaxappeals", "additionalcommissionersofincometaxappeals"]],
    },
    "income-tax-notification-134-2026-sixth-amendment-rules-form-161": {
        "label": "CBDT Notification No. 134/2026, G.S.R. 871(E), Sixth Amendment Rules and Form 161",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["871e"], ["sixthamendmentrules"], ["formno161", "form161"]],
    },
    "itr4-validation-rules-ay2021-22-v1.0": {
        "label": "ITR-4 Validation Rules for AY 2021-22, Version 1.0",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr4", "itr_4"], ["validationrules", "validationrule"], ["ay2021-22", "assessmentyear2021-22"], ["v10", "version10", "version1.0"]],
    },
    "itr6-validation-rules-ay2021-22-v1.0": {
        "label": "ITR-6 Validation Rules for AY 2021-22, Version 1.0",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr6", "itr_6"], ["validationrules", "validationrule"], ["ay2021-22", "assessmentyear2021-22"], ["v10", "version10", "version1.0"]],
    },
    "itr2-schema-change-ay2024-25-v1.2": {
        "label": "ITR-2 Schema Change Document, AY 2024-25, Version 1.2",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr2", "itr_2"], ["schemachangedocument", "schemachange"], ["ay2024-25", "assessmentyear2024-25"], ["v12", "version12", "version1.2"]],
    },
    "itr1-schema-change-ay2023-24-v1.2": {
        "label": "ITR-1 Schema Change Document, AY 2023-24, Version 1.2",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr1", "itr_1"], ["schemachangedocument", "schemachange"], ["ay2023-24", "assessmentyear2023-24"], ["v12", "version12", "version1.2"]],
    },
    "itr3-schema-change-ay2023-24-v1.3": {
        "label": "ITR-3 Schema Change Document, AY 2023-24, Version 1.3",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr3", "itr_3"], ["schemachangedocument", "schemachange"], ["ay2023-24", "assessmentyear2023-24"], ["v13", "version13", "version1.3"]],
    },
    "itr5-schema-change-ay2023-24-v1.3": {
        "label": "ITR-5 Schema Change Document, AY 2023-24, Version 1.3",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr5", "itr_5"], ["schemachangedocument", "schemachange"], ["ay2023-24", "assessmentyear2023-24"], ["v13", "version13", "version1.3"]],
    },
    "itr6-schema-change-ay2023-24-v1.3": {
        "label": "ITR-6 Schema Change Document, AY 2023-24, Version 1.3",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr6", "itr_6"], ["schemachangedocument", "schemachange"], ["ay2023-24", "assessmentyear2023-24"], ["v13", "version13", "version1.3"]],
    },
    "itr7-schema-change-ay2023-24-v1.4": {
        "label": "ITR-7 Schema Change Document, AY 2023-24, Version 1.4",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr7", "itr_7"], ["schemachangedocument", "schemachange"], ["ay2023-24", "assessmentyear2023-24"], ["v14", "version14", "version1.4"]],
    },
    "itr4-schema-change-ay2024-25-v1.4": {
        "label": "ITR-4 Schema Change Document, AY 2024-25, Version 1.4",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr4", "itr_4"], ["schemachangedocument", "schemachange"], ["ay2024-25", "assessmentyear2024-25"], ["v14", "version14", "version1.4"]],
    },
    "itr6-schema-change-ay2024-25-v1.3": {
        "label": "ITR-6 Schema Change Document, AY 2024-25, Version 1.3",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr6", "itr_6"], ["schemachangedocument", "schemachange"], ["ay2024-25", "assessmentyear2024-25"], ["v13", "version13", "version1.3"]],
    },
    "finance-act-2025-enacted-gazette": {
        "label": "Finance Act, 2025 (Act No. 7 of 2025), enacted Gazette Act",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["finance act"], ["no. 7 of 2025"]],
    },
    "egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate": {
        "label": "Gazette ID 277401 — Titanium Dioxide ADD candidate; legal classification still requires source-content review",
        "official_hosts": ["egazette.gov.in"],
        "groups": [["titanium dioxide"], ["customs add", "anti-dumping", "antidumping"]],
    },
    "dgtr-final-findings-seamless-tubes-ssr-04-2026-2026-10-23": {
        "label": "DGTR final finding — Seamless Tubes, Case AD (SSR)-04/2026",
        "official_hosts": ["dgtr.gov.in"],
        "groups": [["adssr042026"], ["seamless"], ["tubes"]],
    },
    "dgtr-final-findings-axle-trailers-ssr-02-2026-2026-10-22": {
        "label": "DGTR final finding — Axle for Trailers, Case AD (SSR)-02/2026",
        "official_hosts": ["dgtr.gov.in"],
        "groups": [["adssr022026"], ["axle"], ["trailers"]],
    },
    "dgtr-final-findings-natural-mica-pearl-pigments-ssr-15-2025-2026-10-21": {
        "label": "DGTR final finding — Natural Mica Pearl Industrial Pigments, Case AD (SSR)-15/2025",
        "official_hosts": ["dgtr.gov.in"],
        "groups": [["adssr152025"], ["natural mica"], ["pearl industrial pigments"]],
    },
    "dtaa-croatia-agreement-2014-mea": {
        "label": "India–Croatia DTAA — official MEA treaty text",
        "official_hosts": ["mea.gov.in"],
        "groups": [["republic of india"], ["republic of croatia"], ["avoidance of double taxation"], ["taxes on income"]],
    },
    "dtaa-cyprus-agreement-2016-mea": {
        "label": "India–Cyprus DTAA and Protocol — official MEA treaty text",
        "official_hosts": ["mea.gov.in"],
        "groups": [["republic of india"], ["republic of cyprus"], ["avoidance of double taxation"], ["taxes on income"]],
    },
    "itr2-validation-rules-ay2021-22-v1.0": {
        "label": "ITR-2 Validation Rules for AY 2021-22, Version 1.0",
        "official_hosts": ["incometax.gov.in"],
        "groups": [["itr2", "itr_2"], ["validation rules", "validation rule"], ["ay2021-22", "assessmentyear2021-22"], ["v10", "version10", "version1.0"]],
    },
}


_DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def normalized(text: str) -> str:
    # Preserve Unicode letters for Hindi-first Gazette pages and normalize
    # Devanagari numerals so official instrument numbers remain searchable.
    text = text.translate(_DEVANAGARI_DIGITS).casefold()
    return re.sub(r"[^\w]+", "", text, flags=re.UNICODE)


def identity_group_matches(text: str, group: list[str]) -> bool:
    normalized_text = normalized(text)
    return any(normalized(term) in normalized_text for term in group)


def identity_matches(text: str, groups: list[list[str]]) -> bool:
    return all(identity_group_matches(text, group) for group in groups)


def ocr_first_page(path: Path) -> str:
    """OCR page 1 only when embedded PDF text cannot establish its identity."""
    with tempfile.TemporaryDirectory(prefix="neurotrom-first-page-") as temp_dir:
        prefix = Path(temp_dir) / "page1"
        subprocess.run(
            [
                "pdftoppm", "-f", "1", "-l", "1", "-r", "220",
                "-png", "-singlefile", str(path), str(prefix),
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        image_path = prefix.with_suffix(".png")
        if not image_path.is_file():
            raise ValueError("first-page OCR renderer produced no PNG")
        result = subprocess.run(
            ["tesseract", str(image_path), "stdout", "-l", "eng+hin", "--psm", "6"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        return result.stdout


def verify_pointer(path: str, record: dict) -> None:
    result = subprocess.run(
        ["git", "show", f"HEAD:{path}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    pointer = result.stdout
    oid = re.search(r"(?m)^oid sha256:([0-9a-f]{64})$", pointer)
    size = re.search(r"(?m)^size (\d+)$", pointer)
    if not pointer.startswith("version https://git-lfs.github.com/spec/v1"):
        raise ValueError("committed Git object is not an LFS pointer")
    if not oid or not size:
        raise ValueError("committed LFS pointer is malformed")
    if oid.group(1) != str(record.get("sha256") or "").lower():
        raise ValueError(f"LFS pointer SHA-256 {oid.group(1)} does not match manifest {record.get('sha256')}")
    if int(size.group(1)) != int(record.get("bytes") or 0):
        raise ValueError(f"LFS pointer size {size.group(1)} does not match manifest {record.get('bytes')}")


def document_identity_status(document_identity_verified: bool | None, config: dict) -> str:
    """Distinguish verified constituent identity from an explicitly required but unconfigured mapping."""
    if document_identity_verified is True:
        return "verified"
    if document_identity_verified is False:
        return "pending"
    if config.get("document_mapping_required"):
        return "pending_not_configured"
    return "not_configured"


def document_mapping_is_pending(document_identity_verified: bool | None, config: dict) -> bool:
    return document_identity_status(document_identity_verified, config) in {"pending", "pending_not_configured"}


def apply_verified_metadata_labels(record: dict, config: dict, document_identity_verified: bool | None) -> list[str]:
    """Normalize descriptive labels only after identity verification; never change legal classification."""
    if document_identity_verified is True:
        labels = config.get("verified_metadata") or {}
    elif config.get("document_mapping_required") and document_identity_verified is None:
        labels = config.get("issue_verified_metadata") or {}
    else:
        return []
    changed_fields = []
    for field in (
        "title", "document_type", "legal_status_note", "effective_date",
        "protocol_signed_date", "entry_into_force_date", "effective_date_basis",
        "protocol_signed_date_basis", "entry_into_force_date_basis", "effective_date_source_url",
    ):
        value = labels.get(field)
        if value and record.get(field) != value:
            record[field] = value
            changed_fields.append(field)
    return changed_fields


def verify_record(record: dict, config: dict) -> tuple[str, int, str, str, bool | None, str]:
    if record.get("status") != "downloaded":
        raise ValueError(f"manifest status is {record.get('status')!r}, not downloaded")
    for field in ("url", "final_url"):
        source_url = str(record.get(field) or "")
        if not source_url:
            raise ValueError(f"manifest {field} is missing")
        source_host = (urlparse(source_url).hostname or "").lower()
        if not any(source_host == domain or source_host.endswith("." + domain) for domain in config["official_hosts"]):
            raise ValueError(f"manifest {field} is not on an approved official domain: {source_url}")
    rel_path = str(record.get("path") or "")
    if not rel_path:
        raise ValueError("manifest path is missing")
    verify_pointer(rel_path, record)
    path = ROOT / rel_path
    if not path.is_file():
        raise ValueError(f"materialized LFS file is missing: {rel_path}")
    raw = path.read_bytes()
    if raw.startswith(b"version https://git-lfs.github.com/spec/v1"):
        raise ValueError("checkout still contains an LFS pointer, not materialized PDF media")
    if not raw.startswith(b"%PDF-"):
        raise ValueError("actual media does not start with %PDF-")
    actual_bytes = len(raw)
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_bytes != int(record.get("bytes") or 0):
        raise ValueError(f"actual byte count {actual_bytes} does not match manifest {record.get('bytes')}")
    if actual_sha != str(record.get("sha256") or "").lower():
        raise ValueError(f"actual SHA-256 {actual_sha} does not match manifest {record.get('sha256')}")
    reader = PdfReader(io.BytesIO(raw), strict=False)
    if not reader.pages:
        raise ValueError("PDF has zero pages")
    first_page_raw = reader.pages[0].extract_text() or ""
    first_page = normalized(first_page_raw)
    identity_method = "pypdf-text"
    if not identity_matches(first_page, config["groups"]):
        # Bilingual Gazette files can have a Hindi-only first page. OCR the same
        # first page (never later pages) with English and Hindi models. First-page
        # groups identify the archived Gazette issue/document; catalogue subjects
        # and constituent instruments are checked separately against full PDF text.
        ocr_text = ocr_first_page(path)
        first_page = normalized(first_page_raw + "\n" + ocr_text)
        identity_method = "pypdf-text+first-page-ocr(eng+hin)"
    if not identity_matches(first_page, config["groups"]):
        group_results = [identity_group_matches(first_page, group) for group in config["groups"]]
        raise ValueError(
            "first-page identity mismatch after embedded-text and first-page OCR; "
            f"matched_groups={group_results}; required groups={config['groups']}; "
            f"embedded_chars={len(first_page_raw)}"
        )

    document_groups = config.get("document_groups") or []
    document_identity_verified = None
    document_identity_note = str(
        config.get("document_identity_note")
        or "No separate constituent-instrument check configured; first-page identity is the verified archive identity."
    )
    if document_groups:
        full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
        document_identity_verified = identity_matches(full_text, document_groups)
        if document_identity_verified:
            document_identity_note = "Full PDF text matched all configured constituent-instrument identity groups."
        else:
            document_identity_note = (
                "Full PDF text did not establish every configured constituent-instrument identity group; "
                "the Gazette issue remains verified only at first-page issue-ID level."
            )
    return (
        rel_path,
        actual_bytes,
        actual_sha,
        identity_method,
        document_identity_verified,
        document_identity_note,
    )


def explicit_recheck_items(queue: dict) -> dict[str, dict]:
    """Map explicit queued rechecks by ID; these are pending, not verified media."""
    return {
        str(item.get("document_id")): item
        for item in queue.get("documents", [])
        if isinstance(item, dict) and item.get("recheck") is True and item.get("document_id")
    }


def demote_for_recheck(record: dict | None, item: dict, checked_at: str) -> bool:
    """Reconcile every explicit recheck to a truthful pending identity state."""
    if not isinstance(record, dict):
        return False
    changed = False
    if record.get("status") != "pending_identity_verification":
        record["status"] = "pending_identity_verification"
        changed = True
    if record.get("first_page_identity_verified") is not False:
        record["first_page_identity_verified"] = False
        changed = True
    if record.get("identity_verification_status") != "pending_identity_verification":
        record["identity_verification_status"] = "pending_identity_verification"
        changed = True
    if record.get("identity_recheck_required") is not True:
        record["identity_recheck_required"] = True
        changed = True
    if not record.get("identity_recheck_queued_at_utc"):
        record["identity_recheck_queued_at_utc"] = checked_at
        changed = True
    note = str(
        item.get("recheck_reason")
        or "An explicit strict-TLS recheck is queued; do not treat this record as verified until it passes."
    )
    if record.get("verification_note") != note:
        record["verification_note"] = note
        changed = True
    media = record.get("media_verification")
    if isinstance(media, dict) and media.get("status") not in {"pending", "superseded_pending_recheck"}:
        media["status"] = "superseded_pending_recheck"
        media["current_status"] = "pending_identity_verification"
        media["recheck_required"] = True
        media["failure_reason"] = note
        changed = True
    return changed



def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    queued_rechecks = explicit_recheck_items(queue)
    records = data.get("documents", [])
    by_id = {item.get("document_id"): item for item in records if isinstance(item, dict)}
    failures = []
    verified = []
    document_identity_pending = []
    pending = []
    changed = False
    changed_records = 0
    title_metadata_fixes = 0
    document_type_metadata_fixes = 0
    metadata_label_documents = []
    demoted_records = []
    checked_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    for document_id, config in TARGETS.items():
        record = by_id.get(document_id)
        recheck_item = queued_rechecks.get(document_id)
        if recheck_item is not None:
            if demote_for_recheck(record, recheck_item, checked_at):
                demoted_records.append(document_id)
            pending.append(document_id)
            print(f"PENDING PRIORITY LFS MEDIA: {config['label']} | explicit recheck queued; not counted as verified until fresh ingestion validates the binary.")
            continue
        if not record:
            failures.append(f"{config['label']}: missing manifest record {document_id} and no explicit recheck is queued")
            continue
        try:
            (
                rel_path,
                actual_bytes,
                actual_sha,
                identity_method,
                document_identity_verified,
                document_identity_note,
            ) = verify_record(record, config)
            print(f"VERIFIED PRIORITY LFS MEDIA: {rel_path} | bytes={actual_bytes} | sha256={actual_sha} | first-page identity={config['label']} | method={identity_method}")
            mapping_status = document_identity_status(document_identity_verified, config)
            metadata_changes = apply_verified_metadata_labels(record, config, document_identity_verified)
            if "title" in metadata_changes:
                title_metadata_fixes += 1
            if "document_type" in metadata_changes:
                document_type_metadata_fixes += 1
            if metadata_changes:
                changed = True
                metadata_label_documents.append(document_id)
                print("VERIFIED METADATA LABELS RECONCILED: " + str(config.get("label")) + " | fields=" + str(metadata_changes))
            if mapping_status == "verified":
                print(f"VERIFIED CONSTITUENT DOCUMENT IDENTITY: {config['label']} | full-document text matched {config['document_groups']}")
            elif document_mapping_is_pending(document_identity_verified, config):
                print(f"PENDING CONSTITUENT DOCUMENT MAPPING: {config['label']} | status={mapping_status} | {document_identity_note}")
                document_identity_pending.append(document_id)
            verified.append(document_id)
            verification = {
                "status": "verified",
                "method": "scheduled_git_lfs_materialized_binary_audit",
                "source_url": str(record.get("url") or ""),
                "final_url": str(record.get("final_url") or ""),
                "actual_pdf_signature": "%PDF-",
                "first_page_identity": config["label"],
                "first_page_identity_groups": config["groups"],
                "first_page_identity_method": identity_method,
                "document_identity_verified": document_identity_verified,
                "document_identity_status": mapping_status,
                "document_identity_mapping_required": bool(
                    config.get("document_mapping_required") or config.get("document_groups")
                ),
                "document_identity_groups": config.get("document_groups", []),
                "document_identity_note": document_identity_note,
                "actual_byte_count": actual_bytes,
                "sha256": actual_sha,
                "lfs_pointer_sha256": actual_sha,
                "lfs_pointer_size_bytes": actual_bytes,
            }
            old = record.get("media_verification")
            keys = list(verification.keys())
            if not isinstance(old, dict) or not old.get("verified_at_utc") or any(old.get(k) != verification.get(k) for k in keys):
                verification["verified_at_utc"] = checked_at
                record["media_verification"] = verification
                changed = True
                changed_records += 1
        except Exception as exc:
            failures.append(f"{config['label']}: {type(exc).__name__}: {exc}")

    if failures:
        if demoted_records:
            persisted = json.loads(MANIFEST.read_text(encoding="utf-8"))
            persisted_by_id = {item.get("document_id"): item for item in persisted.get("documents", []) if isinstance(item, dict)}
            for document_id in demoted_records:
                demote_for_recheck(persisted_by_id.get(document_id), queued_rechecks[document_id], checked_at)
            persisted["updated_at_utc"] = checked_at
            MANIFEST.write_text(json.dumps(persisted, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Reconciled {len(demoted_records)} queued recheck record(s) to pending identity verification; stale positive identity flags were cleared.")
        for failure in failures:
            print(f"::error::{failure}")
        raise SystemExit(f"{len(failures)} priority LFS media verification(s) failed.")

    if title_metadata_fixes or document_type_metadata_fixes:
        summary = data.get("last_run_summary")
        summary_is_current = False
        if isinstance(summary, dict) and summary.get("time_utc"):
            try:
                summary_time = datetime.fromisoformat(str(summary["time_utc"]).replace("Z", "+00:00"))
                checked_time = datetime.fromisoformat(checked_at.replace("Z", "+00:00"))
                summary_is_current = abs((summary_time - checked_time).total_seconds()) <= 900
            except (TypeError, ValueError):
                summary_is_current = False
        if summary_is_current:
            summary["verified_title_metadata_fixes"] = int(summary.get("verified_title_metadata_fixes", 0) or 0) + title_metadata_fixes
            summary["verified_document_type_metadata_fixes"] = int(summary.get("verified_document_type_metadata_fixes", 0) or 0) + document_type_metadata_fixes
            summary["verified_metadata_label_document_ids"] = sorted(set(summary.get("verified_metadata_label_document_ids", []) + metadata_label_documents))
        else:
            print("Metadata label fixes were not added to last_run_summary because its timestamp is not the current ingestion run.")
        print("VERIFIED METADATA LABEL SUMMARY: " + str(title_metadata_fixes) + " title fixes; " + str(document_type_metadata_fixes) + " document-type fixes; " + str(len(metadata_label_documents)) + " records.")

    if changed or demoted_records:
        data["updated_at_utc"] = checked_at
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if changed_records:
            print(f"Recorded or refreshed media_verification audit metadata for {changed_records} priority records.")
        if demoted_records:
            print(f"Reconciled {len(demoted_records)} queued recheck record(s) to pending identity verification; stale positive identity flags were cleared.")
    print(f"PRIORITY LFS AUDIT: {len(verified)} PDFs verified at first-page issue/document identity; {len(failures)} media/first-page failures; {len(document_identity_pending)} constituent-instrument mapping(s) pending; {len(pending)} explicit recheck(s) pending and not counted as verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
