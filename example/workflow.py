import os
import tomllib
from pathlib import Path

from gwflow import Workflow
from gwflow_hmftools_sigs import sigs


profile = tomllib.loads(Path(__file__).with_name("profile.toml").read_text())
gwf = Workflow()
analysis = gwf.task(
    sigs(
        tumor="tumour",
        purple={
            "somatic_vcf": "data/purple/tumour.purple.somatic.vcf.gz",
        },
        signatures="data/signatures.csv",
        resources=profile["resources"],
        image=os.environ.get("WORKFLOW_SIF"),
    ),
    key="pair",
    result_dir="sigs",
)
