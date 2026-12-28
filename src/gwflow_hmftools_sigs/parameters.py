import re


def validate_sample(tumor):
    if not isinstance(tumor, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", tumor):
        raise ValueError("Invalid tumor name")
    if len(tumor + ".purple.driver.catalog.somatic.tsv") > 255:
        raise ValueError("Tumor filename exceeds 255 bytes")
