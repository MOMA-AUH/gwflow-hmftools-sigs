from collections.abc import Mapping


def required(name, value):
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValueError(f"Missing input {name}")
    return value


def stage_inputs(tumor, purple, signatures):
    if not isinstance(purple, Mapping):
        raise TypeError("purple must be a mapping")
    return {
        f"purple/{tumor}.purple.somatic.vcf.gz": required("purple.somatic_vcf", purple.get("somatic_vcf")),
        "signatures.csv": required("signatures", signatures),
    }
