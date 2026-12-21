from pathlib import Path
from typing import Optional, Union

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd


class DataReport:
    _COLOR_MAP = {
        "Importante (Mantém)": "green",
        "Neutra (Pode remover)": "gray",
        "Prejudicial (Remove)": "red",
    }

    @staticmethod
    def generate_report_balenceamento(y: np.ndarray) -> None:
        """Gera um relatório de balanceamento das classes."""
        unique, counts = np.unique(y, return_counts=True)
        plt.bar(unique, counts)
        plt.xlabel('Classes')
        plt.ylabel('Contagem')
        plt.title('Balanceamento das Classes')
        plt.xticks(unique)
        plt.show()

    @staticmethod
    def _sort_by_importance(importance_df: pd.DataFrame) -> pd.DataFrame:
        """Garante ordenação consistente pelo ranking de Importance_Drop sem mutar o original."""
        if "Importance_Drop" in importance_df.columns:
            return importance_df.sort_values(by="Importance_Drop", ascending=False).reset_index(drop=True)
        return importance_df.reset_index(drop=True)

    @staticmethod
    def _finalize_figure(
        fig: plt.Figure,
        ax: plt.Axes,
        title: str,
        xlabel: str,
        output_path: Optional[Path] = None,
        show: bool = True,
    ) -> None:
        """Aplica formatação comum, salva (se output_path fornecido) e exibe/fecha a figura."""
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel('Features')
        ax.invert_yaxis()
        ax.grid(axis='x', linestyle=':', alpha=0.6)
        fig.tight_layout()
        if output_path is not None:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(output_path, dpi=150, bbox_inches='tight')
        if show:
            plt.show()
        plt.close(fig)

    @classmethod
    def _plot_mean_importance(
        cls,
        df: pd.DataFrame,
        output_path: Optional[Path] = None,
        show: bool = True,
    ) -> None:
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = [cls._COLOR_MAP.get(crit, "steelblue") for crit in df['Classificacao']]
        ax.barh(df['Feature'], df['Importance_Drop'], color=colors)
        ax.axvline(x=0, color='black', linestyle='--')
        legend_elements = [Patch(facecolor=color, label=label) for label, color in cls._COLOR_MAP.items()]
        ax.legend(handles=legend_elements, loc='lower right')
        cls._finalize_figure(
            fig,
            ax,
            title='Impacto da Feature vs. Comportamento Estatístico',
            xlabel='Queda Média no R² (Importância por Permutação)',
            output_path=output_path,
            show=show,
        )

    @classmethod
    def _plot_sd_importance(
        cls,
        df: pd.DataFrame,
        output_path: Optional[Path] = None,
        show: bool = True,
    ) -> None:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(df['Feature'], df['Importance_SD'], color='steelblue')
        cls._finalize_figure(
            fig,
            ax,
            title='Estabilidade da Feature entre Folds (Desvio Padrão)',
            xlabel='Desvio Padrão da Importância (Importance_SD)',
            output_path=output_path,
            show=show,
        )

    @classmethod
    def _plot_frequency_importance(
        cls,
        df: pd.DataFrame,
        output_path: Optional[Path] = None,
        show: bool = True,
    ) -> None:
        fig, ax = plt.subplots(figsize=(10, 6))
        features = df['Feature']
        pos = df['Freq_Positive'].to_numpy(dtype=float)
        zero = df['Freq_Zero'].to_numpy(dtype=float)
        neg = df['Freq_Negative'].to_numpy(dtype=float)

        ax.barh(features, pos, color='green', label='> 0 (Positiva)')
        ax.barh(features, zero, left=pos, color='gray', label='== 0 (Neutra)')
        ax.barh(features, neg, left=pos + zero, color='red', label='< 0 (Negativa)')
        ax.legend(loc='lower right')
        cls._finalize_figure(
            fig,
            ax,
            title='Frequência de Sinal da Importância por Fold',
            xlabel='Contagem de Folds',
            output_path=output_path,
            show=show,
        )

    @classmethod
    def generate_report_importance(
        cls,
        importance_df: pd.DataFrame,
        output_dir: Optional[Union[str, Path]] = None,
        show: bool = True,
    ) -> list[Path]:
        """Gera 3 gráficos independentes: média, desvio padrão e frequência por fold."""
        df_sorted = cls._sort_by_importance(importance_df)
        base_dir = Path(output_dir) if output_dir is not None else None

        mean_path = base_dir / "importance_mean.png" if base_dir is not None else None
        sd_path = base_dir / "importance_sd.png" if base_dir is not None else None
        freq_path = base_dir / "importance_frequency.png" if base_dir is not None else None

        cls._plot_mean_importance(df_sorted, output_path=mean_path, show=show)
        cls._plot_sd_importance(df_sorted, output_path=sd_path, show=show)
        cls._plot_frequency_importance(df_sorted, output_path=freq_path, show=show)

        return [p for p in (mean_path, sd_path, freq_path) if p is not None]

