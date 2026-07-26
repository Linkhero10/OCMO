import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"


class VisualPrototypeContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = HTML.read_text(encoding="utf-8")
        cls.lower = cls.source.lower()

    def test_is_self_contained_and_offline(self):
        self.assertNotIn("https://", self.lower)
        self.assertNotIn("http://", self.lower)
        self.assertNotRegex(self.lower, r"<(script|link)[^>]+src=")

    def test_marks_all_demonstration_data_as_fictitious(self):
        self.assertGreaterEqual(
            self.source.count("SIMULACIÓN CON DATOS FICTICIOS"), 2
        )
        self.assertIn("no ejecuta ocmo", self.lower)

    def test_contains_all_layers_and_views(self):
        for layer in ("L0", "L1", "L2", "L3", "L4"):
            self.assertIn(f'data-layer="{layer}"', self.source)
        for view in ("pipeline", "outcome", "compare", "reality"):
            self.assertIn(f'data-view-target="{view}"', self.source)
            self.assertIn(f'data-view="{view}"', self.source)

    def test_compares_required_model_families(self):
        models = (
            "BERTopic", "FASTopic", "RollingBERT", "RollingLDA / TTTA",
            "OmegaRollingLDA v4", "OTVMF", "OmegaEvolve-F/S", "FTD",
            "HEBRA", "OCMO",
        )
        for model in models:
            self.assertIn(f'data-model="{model}"', self.source)

    def test_controls_are_explicitly_accessible(self):
        for control in ("play", "pause", "step", "reset"):
            pattern = rf'<button[^>]+data-control="{control}"[^>]+aria-label="[^"]+"'
            self.assertRegex(self.source, pattern)

    def test_actual_input_contract_is_named(self):
        for field in (
            "contenido_completo", "fecha_publicacion", "llm_project_name",
            "llm_conflict_type", "llm_main_conflict_place_name",
        ):
            self.assertIn(field, self.source)

    def test_no_claim_of_empirical_superiority(self):
        forbidden = ("ocmo supera", "ocmo es superior", "ganador: ocmo")
        for claim in forbidden:
            self.assertNotIn(claim, self.lower)

    def test_has_responsive_and_reduced_motion_contracts(self):
        self.assertIn("@media (max-width:", self.source)
        self.assertIn("prefers-reduced-motion: reduce", self.source)


if __name__ == "__main__":
    unittest.main()
