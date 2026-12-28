# gwflow-hmftools-sigs

Fit mutational signatures to PURPLE somatic calls using SIGS 1.2.1. For research use only.

Supply a 96-row SNV signature matrix with signature names as CSV columns. The example uses two synthetic signatures and contains no somatic variants.

## Example

Run [the example](example/workflow.py) from its directory with Python 3.12,
gwflow 1.2.1 or later in the 1.x series, and Apptainer on x86-64 Linux.
Use an absolute `WORKFLOW_SIF` path for source builds. Released packages
default to the verified registry image. Start local workers in the same directory
with `gwflow -b local workers -n 2 --max-memory 4g`.

```bash
gwflow -b local run
gwflow -b local wait
ls results/sigs
```

The retained keys are `allocation`, `snv_counts`.
Set cores, memory, and walltime in [the job profile](example/profile.toml).
See [the release guide](docs/releasing.md) for installed tests and publication.
