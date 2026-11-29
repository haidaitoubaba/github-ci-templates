import pathlib, re, unittest
import yaml
ROOT = pathlib.Path(__file__).resolve().parents[1]
class Contract(unittest.TestCase):
    def test_all_workflows_parse_and_are_read_only(self):
        for p in (ROOT/'.github/workflows').glob('*.yml'):
            data=yaml.load(p.read_text(),Loader=yaml.BaseLoader)
            self.assertIn('on',data,p)
            self.assertEqual(data['permissions']['contents'],'read',p)
            self.assertNotIn('pull_request_target',data['on'],p)
            for action in re.findall(r'uses:\s*([^\s#]+)',p.read_text()):
                self.assertRegex(action,r'^actions/[\w-]+@[0-9a-f]{40}$')
    def test_reusable_contract(self):
        for name in ('python-quality','portable-package','native-package','release-validation'):
            p=ROOT/'.github/workflows'/f'{name}.yml'
            self.assertIn('workflow_call',yaml.load(p.read_text(),Loader=yaml.BaseLoader)['on'])
    def test_no_release_writer(self):
        for p in (ROOT/'.github/workflows').glob('*.yml'):
            self.assertNotIn('contents: write',p.read_text())
    def test_gate_fail_closed(self):
        data=yaml.load((ROOT/'.github/workflows/python-quality.yml').read_text(),Loader=yaml.BaseLoader)
        gate=data['jobs']['gate']
        self.assertEqual(gate['needs'],['quality'])
        self.assertIn('always()',gate['if'])
        self.assertIn('test "$QUALITY" = success',gate['steps'][0]['run'])
    def test_upload_opt_in(self):
        for name in ('portable-package','native-package'):
            data=yaml.load((ROOT/'.github/workflows'/f'{name}.yml').read_text(),Loader=yaml.BaseLoader)
            self.assertEqual(data['on']['workflow_call']['inputs']['upload-artifact']['default'],'false')
if __name__=='__main__': unittest.main()
