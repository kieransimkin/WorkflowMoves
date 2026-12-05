import json
from pathlib import Path
import tempfile
import unittest

from install import install


class GeneratedContainerInstallation(unittest.TestCase):
    def test_upgrade_preserves_surroundings_and_is_idempotent(self):
        package = Path(__file__).resolve().parents[1]
        manifest = 'generated-lyric-containers-routes.json'
        rows = json.loads((package/manifest).read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            originals = {}
            for row in rows:
                path = root/row['target']
                path.parent.mkdir(parents=True, exist_ok=True)
                if row['mode'] == 'insert':
                    originals[row['target']] = '# Existing\nPrivate surrounding prose\n\n'+row['anchor']+'\nKeep original details\n'
                    path.write_text(originals[row['target']], encoding='utf-8')
                elif row.get('previous_sources'):
                    path.write_bytes((package/row['previous_sources'][0]).read_bytes())
            preview = install(root, package, True, manifest)
            self.assertTrue(all(row['status'] == 'pending' for row in preview))
            install(root, package, False, manifest)
            self.assertTrue(all(row['status'] == 'current' for row in install(root, package, True, manifest)))
            snippet = (package/'rules/generated-lyric-containers.md').read_text(encoding='utf-8').rstrip()
            for target, before in originals.items():
                self.assertEqual((root/target).read_text(encoding='utf-8').replace(snippet+'\n\n', '', 1), before)
            # An edited managed file must fail the complete preflight without overwrites.
            changed = root/rows[0]['target']
            changed.write_text('User edited source\n', encoding='utf-8')
            snapshot = {row['target']: (root/row['target']).read_bytes() for row in rows}
            with self.assertRaises(ValueError):
                install(root, package, False, manifest)
            self.assertEqual(snapshot, {row['target']: (root/row['target']).read_bytes() for row in rows})
