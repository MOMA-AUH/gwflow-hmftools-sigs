import json
import shlex
from collections.abc import Mapping
from importlib.resources import files
from pathlib import Path

from gwflow import Task, task_template

from .inputs import stage_inputs
from .parameters import validate_sample
from .resources import job_budget


def _image(path):
    if path is not None:
        path = Path(path)
        if not path.is_absolute() or not path.name:
            raise ValueError("image must be an absolute path to a staged SIF")
        return path
    manifest = json.loads(files(__package__).joinpath("image-manifest.json").read_text())
    if not manifest:
        raise ValueError("This build has no published image. Pass image= with an absolute SIF path.")
    return manifest["runtime"]["registry_ref"]


@task_template
def sigs(
    *,
    tumor: str,
    purple: Mapping,
    signatures,
    resources: Mapping,
    image: str | Path | None = None,
) -> Task:
    """Fit mutational signatures to PURPLE somatic calls."""
    validate_sample(tumor)
    options, heap = job_budget(resources)
    staged = stage_inputs(tumor, purple, signatures)
    outputs = {
        "allocation": f"{tumor}.sig.allocation.tsv",
        "snv_counts": f"{tumor}.sig.snv_counts.csv",
    }
    task = Task(inputs=list(staged.values()))
    target = task.target("process", inputs=task.inputs, stage_as=staged,
                         outputs=list(outputs.values()), image=_image(image), **options)
    run = ["micromamba", "run", "-p", "/opt/conda/envs/runtime"]
    target << shlex.join([
        *run, "sigs", f"-Xmx{heap}m", "-sample", tumor,
        "-somatic_vcf_file", f"purple/{tumor}.purple.somatic.vcf.gz",
        "-signatures_file", "signatures.csv", "-output_dir", "./",
    ])
    for key, name in outputs.items():
        task.retain(key, source=target.output(name), path=name)
    return task
