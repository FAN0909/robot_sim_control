import tempfile
import unittest
from pathlib import Path

import pyvista as pv

from sim.loaders import load_urdf


class UrdfLoaderTests(unittest.TestCase):
    def test_paths_and_transforms_without_bundled_models(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            mesh = root / 'a mesh.stl'
            pv.Cube().save(mesh)
            urdf = root / 'test.urdf'
            for uri in ('a mesh.stl', mesh.as_uri(), 'package://example/a%20mesh.stl'):
                with self.subTest(uri=uri):
                    urdf.write_text(f'''<robot name="test">
                      <link name="tip"><visual><origin xyz="0 2 0"/>
                        <geometry><mesh filename="{uri}" scale="2 1 1"/></geometry>
                      </visual></link><link name="root"/>
                      <joint type="fixed" name="j"><parent link="root"/><child link="tip"/>
                        <origin xyz="1 0 0"/></joint></robot>''')
                    part, = load_urdf(str(urdf), package_dirs={'example': root})
                    self.assertEqual(tuple(part.bounds), (0, 2, 1.5, 2.5, -0.5, 0.5))

    def test_visual_colors(self):
        materials = ['<material name="global"/>', '<material name="inline"/>',
                     '<material name="inline"><color rgba="1 0 0 0.5"/></material>', '']
        visuals = ''.join(f'<visual><geometry><sphere radius="1"/></geometry>{m}</visual>'
                          for m in materials)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'colors.urdf'
            path.write_text(f'<robot name="r"><link name="base">{visuals}</link>'
                            '<material name="global"><color rgba="0 0 1 0"/></material></robot>')
            parts = load_urdf(path)
        self.assertEqual([tuple(m.field_data['urdf_rgba']) for m in parts[:3]],
                         [(0, 0, 1, 0), (1, 0, 0, 0.5), (1, 0, 0, 0.5)])
        self.assertNotIn('urdf_rgba', parts[3].field_data)
