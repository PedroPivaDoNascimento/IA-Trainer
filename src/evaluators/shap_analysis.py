"""
Módulo dedicado de interpretabilidade com SHAP para pipelines scikit-learn.

Calcula valores SHAP no espaço das features originais (pós-remoção de colunas),
mesmo quando o pipeline contém etapas de pré-processamento, redução de
dimensionalidade (ex.: PCA) ou estimadores não lineares (ex.: SVR com kernel RBF).
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional, Sequence

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

try:
    import shap
except ImportError as exc:
    raise ImportError(
        "A biblioteca 'shap' não está instalada no ambiente atual. "
        "Instale com: pip install shap"
    ) from exc


@dataclass(frozen=True)
class ShapAnalysisResult:
    """Resultado consolidado da análise SHAP."""

    importance_df: pd.DataFrame
    csv_path: Optional[Path]
    json_path: Optional[Path]
    bar_plot_path: Optional[Path]
    beeswarm_plot_path: Optional[Path]
    explanation_space: str


class ShapAnalyzer:
    """
    Analisador SHAP desacoplado para modelos e pipelines scikit-learn.

    Nota sobre espaço de explicação:
        Ao encapsular ``estimator.predict`` com ``shap.KernelExplainer`` e um
        background resumido (``shap.kmeans``/``shap.sample`` com ``random_state``
        fixo), todas as atribuições são calculadas no **espaço das features
        originais** fornecidas ao pipeline, preservando a interpretabilidade
        mesmo na presença de ``StandardScaler``, ``RobustScaler``,
        ``ColumnTransformer`` ou ``PCA``.
    """

    def __init__(
        self,
        output_dir: Optional[str | Path] = None,
        random_state: int = 42,
        background_size: int = 50,
        max_eval_samples: int = 200,
        show_plots: bool = True,
    ) -> None:
        self.output_dir = Path(output_dir) if output_dir is not None else None
        self.random_state = random_state
        self.background_size = background_size
        self.max_eval_samples = max_eval_samples
        self.show_plots = show_plots

    def analyze(
        self,
        estimator: Any,
        X_train: pd.DataFrame | np.ndarray,
        X_test: pd.DataFrame | np.ndarray,
        feature_names: Optional[Sequence[str]] = None,
        run_name: str = "model",
    ) -> ShapAnalysisResult:
        """
        Executa o cálculo de valores SHAP, exporta tabelas e gera gráficos.

        Args:
            estimator: Modelo ou ``Pipeline`` já treinado (ex.: ``grid.best_estimator_``).
            X_train: Conjunto de treino usado para construir o background.
            X_test: Conjunto de teste/avaliação a ser explicado.
            feature_names: Nomes explícitos das features (opcional).
            run_name: Prefixo dos arquivos de saída.

        Returns:
            ``ShapAnalysisResult`` com DataFrame de importâncias e caminhos salvos.
        """
        resolved_names = self._resolve_feature_names(estimator, X_train, feature_names)
        X_train_df = self._to_dataframe(X_train, resolved_names)
        X_test_df = self._to_dataframe(X_test, resolved_names)

        X_eval_df = self._sample_eval_data(X_test_df)
        background = self._build_background(X_train_df)

        predict_fn = self._build_predict_fn(estimator, resolved_names)
        explainer = shap.KernelExplainer(predict_fn, background)
        raw_shap_values = explainer.shap_values(X_eval_df.to_numpy(), silent=True)

        shap_matrix = self._normalize_shap_values(raw_shap_values)
        importance_df = self._compute_importance_table(shap_matrix, resolved_names)

        csv_path: Optional[Path] = None
        json_path: Optional[Path] = None
        bar_plot_path: Optional[Path] = None
        beeswarm_plot_path: Optional[Path] = None

        if self.output_dir is not None:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            csv_path = self.output_dir / f"{run_name}_shap_importance.csv"
            json_path = self.output_dir / f"{run_name}_shap_importance.json"
            bar_plot_path = self.output_dir / f"{run_name}_shap_bar.png"
            beeswarm_plot_path = self.output_dir / f"{run_name}_shap_beeswarm.png"

            importance_df.to_csv(csv_path, index=False)
            self._export_json(
                json_path=json_path,
                importance_df=importance_df,
                estimator=estimator,
                n_background=len(background),
                n_explained=len(X_eval_df),
            )

        self._save_bar_plot(importance_df, bar_plot_path, run_name)
        self._save_beeswarm_plot(shap_matrix, X_eval_df, beeswarm_plot_path, run_name)

        return ShapAnalysisResult(
            importance_df=importance_df,
            csv_path=csv_path,
            json_path=json_path,
            bar_plot_path=bar_plot_path,
            beeswarm_plot_path=beeswarm_plot_path,
            explanation_space="original_features",
        )

    def _resolve_feature_names(
        self,
        estimator: Any,
        X_train: pd.DataFrame | np.ndarray,
        feature_names: Optional[Sequence[str]],
    ) -> list[str]:
        if feature_names is not None:
            return [str(name) for name in feature_names]
        if isinstance(X_train, pd.DataFrame):
            return [str(col) for col in X_train.columns]
        if hasattr(estimator, "feature_names_in_"):
            return [str(col) for col in estimator.feature_names_in_]
        n_cols = X_train.shape[1]
        return [f"feature_{i}" for i in range(n_cols)]

    def _to_dataframe(
        self, data: pd.DataFrame | np.ndarray, feature_names: list[str]
    ) -> pd.DataFrame:
        if isinstance(data, pd.DataFrame):
            return data[feature_names].copy()
        return pd.DataFrame(data, columns=feature_names)

    def _sample_eval_data(self, X_test_df: pd.DataFrame) -> pd.DataFrame:
        if len(X_test_df) <= self.max_eval_samples:
            return X_test_df
        return X_test_df.sample(n=self.max_eval_samples, random_state=self.random_state)

    def _build_background(self, X_train_df: pd.DataFrame) -> np.ndarray:
        n_samples = min(self.background_size, len(X_train_df))
        if n_samples < len(X_train_df) and n_samples >= 2:
            try:
                summarized = shap.kmeans(X_train_df.to_numpy(), n_samples)
                return np.asarray(summarized.data)
            except Exception:
                pass
        sampled = shap.sample(
            X_train_df, nsamples=n_samples, random_state=self.random_state
        )
        return np.asarray(sampled)

    def _build_predict_fn(self, estimator: Any, feature_names: list[str]):
        def _predict(X_array: np.ndarray) -> np.ndarray:
            X_df = pd.DataFrame(X_array, columns=feature_names)
            return np.asarray(estimator.predict(X_df)).ravel()

        return _predict

    def _normalize_shap_values(self, raw_shap_values: Any) -> np.ndarray:
        if isinstance(raw_shap_values, list):
            arr = np.asarray(raw_shap_values[0])
        else:
            arr = np.asarray(raw_shap_values)
        if arr.ndim == 3:
            arr = arr[:, :, 0]
        return arr

    def _compute_importance_table(
        self, shap_matrix: np.ndarray, feature_names: list[str]
    ) -> pd.DataFrame:
        mean_abs = np.mean(np.abs(shap_matrix), axis=0)
        mean_dir = np.mean(shap_matrix, axis=0)
        std_val = np.std(shap_matrix, axis=0)

        df = pd.DataFrame(
            {
                "feature": feature_names,
                "mean_abs_shap": mean_abs,
                "mean_shap": mean_dir,
                "std_shap": std_val,
                "direction": np.where(
                    mean_dir > 0, "positive", np.where(mean_dir < 0, "negative", "neutral")
                ),
            }
        )
        return df.sort_values(by="mean_abs_shap", ascending=False).reset_index(drop=True)

    def _export_json(
        self,
        json_path: Path,
        importance_df: pd.DataFrame,
        estimator: Any,
        n_background: int,
        n_explained: int,
    ) -> None:
        pipeline_steps = (
            list(estimator.named_steps.keys())
            if hasattr(estimator, "named_steps")
            else [type(estimator).__name__]
        )
        payload = {
            "metadata": {
                "explanation_space": "original_features",
                "random_state": self.random_state,
                "n_features": len(importance_df),
                "n_background": n_background,
                "n_explained": n_explained,
                "estimator_type": type(estimator).__name__,
                "pipeline_steps": pipeline_steps,
            },
            "importances": importance_df.to_dict(orient="records"),
        }
        with json_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    def _save_bar_plot(
        self, importance_df: pd.DataFrame, output_path: Optional[Path], run_name: str
    ) -> None:
        ordered = importance_df.sort_values(by="mean_abs_shap", ascending=True)
        fig_height = max(4.5, 0.4 * len(ordered) + 1.5)
        fig, ax = plt.subplots(figsize=(9, fig_height))

        bars = ax.barh(
            ordered["feature"],
            ordered["mean_abs_shap"],
            color="#2b6cb0",
            edgecolor="#1a365d",
            linewidth=0.6,
        )
        ax.set_xlabel("Importância Global (mean(|SHAP|))", fontsize=11)
        ax.set_title(f"Peso das Features — {run_name}", fontsize=13, pad=12)
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)

        max_val = float(ordered["mean_abs_shap"].max()) if len(ordered) else 0.0
        for bar in bars:
            width = bar.get_width()
            ax.text(
                width + max_val * 0.015,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.4f}",
                va="center",
                ha="left",
                fontsize=9,
            )

        if max_val > 0:
            ax.set_xlim(0, max_val * 1.18)

        fig.tight_layout()
        if output_path is not None:
            fig.savefig(output_path, dpi=300, bbox_inches="tight")
        if self.show_plots:
            plt.show()
        plt.close(fig)

    def _save_beeswarm_plot(
        self,
        shap_matrix: np.ndarray,
        X_eval_df: pd.DataFrame,
        output_path: Optional[Path],
        run_name: str,
    ) -> None:
        plt.figure(figsize=(10, max(5.0, 0.4 * X_eval_df.shape[1] + 1.5)))
        shap.summary_plot(
            shap_matrix,
            X_eval_df,
            plot_type="dot",
            show=False,
        )
        plt.title(f"SHAP Summary (Beeswarm) — {run_name}", fontsize=13, pad=12)
        plt.tight_layout()
        if output_path is not None:
            plt.savefig(output_path, dpi=300, bbox_inches="tight")
        if self.show_plots:
            plt.show()
        plt.close("all")
