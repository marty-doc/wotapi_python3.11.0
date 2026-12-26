import unittest

from include.model_editor import _validated_vertex_position


class VertexEditValidationTests(unittest.TestCase):
    def test_accepts_finite_three_dimensional_coordinates(self):
        self.assertEqual(
            _validated_vertex_position(("1.25", "-2", "0")),
            [1.25, -2.0, 0.0],
        )

    def test_rejects_nan_and_infinite_coordinates(self):
        for value in ("nan", "inf", "-inf"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "finite"):
                    _validated_vertex_position(("0", value, "1"))

    def test_rejects_invalid_coordinate_text(self):
        with self.assertRaisesRegex(ValueError, "valid numbers"):
            _validated_vertex_position(("0", "not-a-number", "1"))

    def test_rejects_wrong_coordinate_count(self):
        with self.assertRaisesRegex(ValueError, "exactly three"):
            _validated_vertex_position(("0", "1"))


if __name__ == "__main__":
    unittest.main()
