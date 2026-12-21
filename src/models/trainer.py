"""
Treinamento de modelos com validação cruzada para REGRESSÃO.
"""
from typing import Any, Optional
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, KFold, StratifiedKFold, cross_validate
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.svm import SVR  # 2. Trocado SVC por SVR (Regressor)
from config.settings import METRIC_SCORING_MAP, SCORING_PIPELINE_MAP
from models.model_config import ModelConfig


class Trainer:
    """Orquestra o treinamento e a busca de hiperparâmetros para modelos de regressão."""

    def __init__(self, metric_focus: str, dict_params: dict = None, use_nested_cv: bool = False) -> None:
        """
        Inicializa o treinador.

        Args:
            metric_focus: Métrica alvo para otimização (ex: 'r2', 'mae', 'mse').
            dict_params: Grade de hiperparâmetros customizada.
            use_nested_cv: Se True, executa nested cross-validation antes do refit final.
        """
        self.metric_focus = metric_focus
        self.param_grid = dict_params if dict_params is not None else ModelConfig.get_param_grid()        
        self.refit_metric = METRIC_SCORING_MAP[metric_focus] # Métrica principal (ex: 'r2' ou 'neg_mean_squared_error')
        self.scoring = SCORING_PIPELINE_MAP # Dicionário com métricas válidas de regressão
        self.random_state = 31
        self.use_nested_cv = use_nested_cv
        self.last_nested_cv_results: Optional[dict] = None

    def _create_base_pipeline(self) -> Pipeline:
        """
        Cria o pipeline base. Os passos são sobrescritos dinamicamente pelo GridSearch.

        Returns:
            Pipeline configurado com placeholders.
        """
        return Pipeline([
            ("scaler", StandardScaler()),
            ("reducao", PCA()),
            ("clf", SVR())  
        ])

    def _build_cv(self, X_train: np.ndarray, n_splits: int = 5, random_state: int = 67, audit: bool = False) -> Any:
        """Constrói StratifiedKFold por 'Grupo' (quando viável) ou KFold."""
        use_stratified = (
            isinstance(X_train, pd.DataFrame)
            and "Grupo" in X_train.columns
            and X_train["Grupo"].nunique() > 1
            and int(X_train["Grupo"].value_counts().min()) >= n_splits
        )
        if use_stratified:
            skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
            cv = list(skf.split(X_train, X_train["Grupo"]))
            if audit:
                self.last_cv_balance_audit = [
                    {
                        "fold": idx,
                        "train_counts": X_train.iloc[tr]["Grupo"].value_counts().to_dict(),
                        "val_counts": X_train.iloc[va]["Grupo"].value_counts().to_dict(),
                    }
                    for idx, (tr, va) in enumerate(cv)
                ]
            return cv

        if audit:
            self.last_cv_balance_audit = []
        return KFold(n_splits=n_splits, shuffle=True, random_state=random_state)

    def train(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        random_state: int = 67,
        use_nested_cv: Optional[bool] = None,
    ) -> Any:
        """
        Executa GridSearchCV (normal ou nested) nos dados de treino.

        Args:
            X_train: Features do conjunto de treino.
            y_train: Labels/Valores contínuos do conjunto de treino.
            random_state: Semente para reprodutibilidade dos folds.
            use_nested_cv: Sobrescreve self.use_nested_cv quando informado.

        Returns:
            Objeto GridSearchCV treinado.
        """
        pipeline = self._create_base_pipeline()
        nested = self.use_nested_cv if use_nested_cv is None else use_nested_cv
        inner_cv = self._build_cv(X_train, n_splits=5, random_state=random_state, audit=True)

        grid = GridSearchCV(
            estimator=pipeline,
            param_grid=self.param_grid,
            cv=inner_cv,
            n_jobs=-2,
            scoring=self.scoring,
            refit=self.refit_metric,
            #verbose=2,
        )

        if nested:
            outer_cv = self._build_cv(X_train, n_splits=5, random_state=random_state + 1, audit=False)
            cv_res = cross_validate(
                grid,
                X_train,
                y_train,
                cv=outer_cv,
                scoring=self.scoring,
                n_jobs=1,
            )
            self.last_nested_cv_results = {
                metric: {
                    "mean": float(np.mean(cv_res[f"test_{metric}"])),
                    "std": float(np.std(cv_res[f"test_{metric}"])),
                    "scores": cv_res[f"test_{metric}"].tolist(),
                }
                for metric in self.scoring
                if f"test_{metric}" in cv_res
            }
            return None

        self.last_nested_cv_results = None
        grid.fit(X_train, y_train)
        return grid