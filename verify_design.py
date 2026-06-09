import os
import unittest
import numpy as np
import trimesh

class TestCADDesign(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace_dir = r"c:\Users\pc\Documents\Antigravity\NewSwitchConcept"
        cls.frame_stl_path = os.path.join(cls.workspace_dir, "cad", "englabs_modular_plate_frame.step")
        # Try loading STL if STEP is not supported, or check frame STL
        cls.stl_path = os.path.join(cls.workspace_dir, "cad", "englabs_modular_plate_frame.stl")
        
        print(f"\n--- TDD Verification Suite Starting ---")
        print(f"Loading Frame STL: {cls.stl_path}")
        cls.frame_mesh = trimesh.load(cls.stl_path)
            
    def test_1_plate_dimensions(self):
        """Assert outer plate bounding box size matches specification exactly"""
        print(f"\n[TEST 1] Verifying plate dimensions...")
        mins = self.frame_mesh.bounds[0]
        maxs = self.frame_mesh.bounds[1]
        dims = maxs - mins
        print(f"  CAD Dimensions: X={dims[0]:.2f} mm, Y={dims[1]:.2f} mm, Z={dims[2]:.2f} mm")
        
        # Target: 87.2 mm x 68.2 mm x 7.2 mm
        self.assertAlmostEqual(dims[0], 87.2, delta=0.5, msg="Plate length (X) is incorrect")
        self.assertAlmostEqual(dims[1], 68.2, delta=0.5, msg="Plate width (Y) is incorrect")
        self.assertAlmostEqual(dims[2], 7.2, delta=0.5, msg="Plate thickness (Z) is incorrect")

    def test_2_plate_centering(self):
        """Assert CAD model coordinate center is at (0,0)"""
        print(f"\n[TEST 2] Verifying plate centering...")
        mins = self.frame_mesh.bounds[0]
        maxs = self.frame_mesh.bounds[1]
        x_center = (maxs[0] + mins[0]) / 2.0
        y_center = (maxs[1] + mins[1]) / 2.0
        print(f"  Plate bounds center: X={x_center:.4f}, Y={y_center:.4f}")
        self.assertAlmostEqual(x_center, 0.0, delta=0.5, msg="Plate is not centered on the X-axis")
        self.assertAlmostEqual(y_center, 0.0, delta=0.5, msg="Plate is not centered on the Y-axis")

    def test_3_mesh_resolution(self):
        """Assert STL mesh quality is high (tessellation resolution)"""
        print(f"\n[TEST 3] Verifying mesh resolution...")
        facet_count = len(self.frame_mesh.faces)
        print(f"  Mesh Facet Count: {facet_count}")
        self.assertTrue(self.frame_mesh.is_watertight, msg="STL mesh is not watertight")
        self.assertGreater(facet_count, 1000, msg="Mesh resolution is too low")

if __name__ == '__main__':
    unittest.main()

