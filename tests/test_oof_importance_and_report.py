import tempfile
import unittest
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd

from src.models.data_handler import DataHandler
from src.views.data_report import DataReport


class TestOofImportanceAndReport(unittest.TestCase):
    def test_compute_oof_importance_metrics_multi_fold(self):
        fold_importances = np.array([
            [0.4, 0.0, -0.2],
            [0.2, 0.0, 0.1],
            [0.0, -0.1, -0.3],
            [-0.1, 0.2, 0.0],
        ])
        metrics = DataHandler._compute_oof_importance_metrics(fold_importances)

        np.testing.assert_allclose(metrics["Importance_Drop"], np.mean(fold_importances, axis=0))
        np.testing.assert_allclose(metrics["Importance_SD"], np.std(fold_importances, axis=0, ddof=1))

        np.testing.assert_array_equal(metrics["Freq_Positive"], [2, 1, 1])
        np.testing.assert_array_equal(metrics["Freq_Zero"], [1, 2, 1])
        np.testing.assert_array_equal(metrics["Freq_Negative"], [1, 1, 2])

        total = metrics["Freq_Positive"] + metrics["Freq_Zero"] + metrics["Freq_Negative"]
        np.testing.assert_array_equal(total, [4, 4, 4])

        np.testing.assert_allclose(metrics["Freq_Positive_Ratio"], [0.5, 0.25, 0.25])
        np.testing.assert_allclose(metrics["Freq_Zero_Ratio"], [0.25, 0.5, 0.25])
        np.testing.assert_allclose(metrics["Freq_Negative_Ratio"], [0.25, 0.25, 0.5])

    def test_compute_oof_importance_metrics_single_fold_sd_zero(self):
        fold_importances = np.array([[0.3, 0.0, -0.1]])
        metrics = DataHandler._compute_oof_importance_metrics(fold_importances)
        np.testing.assert_allclose(metrics["Importance_SD"], [0.0, 0.0, 0.0])
        total = metrics["Freq_Positive"] + metrics["Freq_Zero"] + metrics["Freq_Negative"]
        np.testing.assert_array_equal(total, [1, 1, 1])

    def test_generate_report_importance_creates_three_independent_charts(self):
        df = pd.DataFrame({
            "Feature": ["f_low", "f_high", "f_mid"],
            "Importance_Drop": [-0.05, 0.35, 0.10],
            "Importance_SD": [0.02, 0.08, 0.04],
            "Freq_Positive": [1, 5, 3],
            "Freq_Positive_Ratio": [0.2, 1.0, 0.6],
            "Freq_Zero": [1, 0, 1],
            "Freq_Zero_Ratio": [0.2, 0.0, 0.2],
            "Freq_Negative": [3, 0, 1],
            "Freq_Negative_Ratio": [0.6, 0.0, 0.2],
            "Variance_Ratio": [0.5, 2.0, 1.2],
            "Classificacao": [
                "Prejudicial (Remove)",
                "Importante (Mantém)",
                "Importante (Mantém)",
            ],
        })
        original_order = list(df["Feature"])

        with tempfile.TemporaryDirectory() as tmpdir:
            paths = DataReport.generate_report_importance(df, output_dir=tmpdir, show=False)
            self.assertEqual(len(paths), 3)
            for p in paths:
                self.assertTrue(Path(p).exists(), f"Arquivo não gerado: {p}")
                self.assertGreater(Path(p).stat().st_size, 0)

        # Garante que DataReport não mutou o DataFrame de entrada
        self.assertEqual(list(df["Feature"]), original_order)


if __name__ == "__main__":
    unittest.main()
