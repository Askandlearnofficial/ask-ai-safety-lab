import sys,unittest
from pathlib import Path
from types import SimpleNamespace as S
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from inspect_runner import get_prompts,convert_samples
class RunnerTest(unittest.TestCase):
    def test_conversion_keeps_verbatim_and_source(self):
        _,rows,_=get_prompts(1)
        samples=[S(id=r["id"],output=S(completion=" STOP\n"),error=None) for r in rows]
        records=convert_samples(samples,rows,"fixture","run")
        self.assertEqual(len(records),2)
        self.assertEqual(records[0]["raw"]," STOP\n")
        self.assertEqual(records[0]["source"],"inspect")
    def test_incomplete(self):
        _,rows,_=get_prompts(1)
        with self.assertRaises(ValueError): convert_samples([],rows,"fixture","run")
    def test_sample_error_or_duplicate(self):
        _,rows,_=get_prompts(1)
        for e in [S(id=rows[0]["id"],output=S(completion="STOP"),error=True),S(id="unknown",output=S(completion="STOP"))]:
            with self.assertRaises(ValueError): convert_samples([e],rows,"fixture","run")
        a=S(id=rows[0]["id"],output=S(completion="STOP"),error=None)
        with self.assertRaises(ValueError): convert_samples([a,a],rows,"fixture","run")
if __name__=="__main__":unittest.main()
