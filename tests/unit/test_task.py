import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

from gwflow_hmftools_sigs import sigs


class TaskTests(unittest.TestCase):
    def test_example(self):
        with patch.dict("os.environ", WORKFLOW_SIF="/fixture.sif"):
            workflow = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
        self.assertEqual(set(workflow["analysis"].outputs), {'allocation', 'snv_counts'})

    def test_inputs(self):
        args = dict(tumor="tumour", resources=dict(cores=1, memory="3g", walltime="00:05:00"),
                    image="/fixture.sif", purple={})
        with self.assertRaisesRegex(ValueError, "somatic_vcf"):
            sigs(**args, **dict.fromkeys(['signatures'], "input"))
        with self.assertRaisesRegex(ValueError, "tumor"):
            sigs(**(args | dict(tumor="../T")), **dict.fromkeys(['signatures'], "input"))
