"""
Manipulação de dados: carregamento, preparação e divisão treino/teste.
"""
from typing import Tuple, Any, List
import numpy as np
from sklearn.base import clone
from sklearn.model_selection import (
    train_test_split,
    RepeatedKFold,
    RepeatedStratifiedKFold,
)
from .excel_geter import preparar_dados_para_treino
import pandas as pd
from sklearn.inspection import permutation_importance


class DataHandler:
    """Gerencia o carregamento e a divisão estratificada dos dados."""

    def __init__(self, data_path: str) -> None:
        """
        Inicializa o manipulador de dados.

        Args:
            data_path: Caminho para o arquivo Excel com features.
            results_path: Caminho para o arquivo Excel com labels.
        """
        self.data_path = data_path

    def load_and_split(
        self, test_size: float = 0.2, random_state: int = 67, X: np.ndarray = None, y: np.ndarray = None
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Carrega os dados do Excel e realiza a divisão estratificada.

        Args:
            test_size: Proporção do conjunto de teste.
            random_state: Semente para reprodutibilidade.

        Returns:
            Tupla contendo (X_train, X_test, y_train, y_test).
        """
        stratify_col = None
        if isinstance(X, pd.DataFrame) and "Grupo" in X.columns:
            if X["Grupo"].nunique() > 1 and int(X["Grupo"].value_counts().min()) >= 2:
                stratify_col = X["Grupo"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=stratify_col
        )
        self.last_balance_audit = self._compute_balance_audit(X_train, X_test)
        return X_train, X_test, y_train, y_test
    
    def remove_feature(self, X: pd.DataFrame, removed_features: list) -> pd.DataFrame:
        """
        Remove uma ou mais features específicas do DataFrame de forma segura.

        Args:
            X: DataFrame de features.
            removed_features: Lista de nomes das features a serem removidas.

        Returns:
            DataFrame com as features removidas.
        """
        if not removed_features:
            return X
        missing = [col for col in removed_features if col not in X.columns]
        if missing:
            print(f"[Aviso] Colunas ausentes ignoradas em remove_feature: {missing}")
        return X.drop(columns=removed_features, errors="ignore")

    def load_and_split_analysis(
        self, test_size: float = 0.2, random_state: int = 67, X: pd.DataFrame = None, y: np.ndarray = None
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Carrega os dados do Excel e realiza a divisão estratificada.
    
        Args:
            test_size: Proporção do conjunto de teste.
            random_state: Semente para reprodutibilidade.

        Returns:
            Tupla contendo (X_train, X_test, y_train, y_test).
        """
        if X is None or y is None:
            X, y = preparar_dados_para_treino(self.data_path)
        return self.load_and_split(test_size=test_size, random_state=random_state, X=X, y=y)

    @staticmethod
    def _compute_balance_audit(X_train: Any, X_test: Any) -> dict:
        """Registra contagem e proporção dos grupos em treino e teste (em memória)."""
        audit = {"train_n": len(X_train), "test_n": len(X_test)}
        if isinstance(X_train, pd.DataFrame) and "Grupo" in X_train.columns:
            tr_counts = X_train["Grupo"].value_counts().to_dict()
            te_counts = X_test["Grupo"].value_counts().to_dict()
            tr_props = X_train["Grupo"].value_counts(normalize=True).round(4).to_dict()
            te_props = X_test["Grupo"].value_counts(normalize=True).round(4).to_dict()
            audit.update({
                "train_counts": tr_counts,
                "test_counts": te_counts,
                "train_props": tr_props,
                "test_props": te_props,
            })
        return audit
    
    
    def __calcular_ratio_variancia(self, X_data: pd.DataFrame, y_data: np.ndarray, feature_names: list = None) -> dict:
        """
        Calcula a razão de variância (Interclasse / Intraclasse).

        Valores muito baixos indicam alta variação interna sem separabilidade de labels
        e valores muito altos é alta variação externa.
        """

        if isinstance(X_data, np.ndarray):
            if feature_names is not None:
                X_data = pd.DataFrame(X_data, columns=feature_names)
            else:
                X_data = pd.DataFrame(X_data)

        y_arr = np.asarray(y_data)
        n_unique = len(np.unique(y_arr))
        if n_unique <= 1:
            return {col: 0.0 for col in X_data.columns}

        if np.issubdtype(y_arr.dtype, np.floating) or n_unique > 10:
            group_key = pd.qcut(y_arr, q=min(4, n_unique), labels=False, duplicates="drop")
        else:
            group_key = y_arr

        ratios = {}
        for col in X_data.columns:
            # Agrupando por faixa/label para calcular as métricas inter/intraclasse
            grouped = X_data[col].groupby(group_key)
            means = grouped.mean()
            variances = grouped.var().fillna(0.0)
            
            var_inter = np.var(means)       # Variância entre as médias das classes
            mean_var_intra = np.mean(variances)  # Média das variâncias internas das classes
            
            # Evita divisão por zero se a variância intraclasse for nula
            ratios[col] = var_inter / (mean_var_intra + 1e-9)
            
        return ratios
    
    def __classificar_feature(self,row):
        # Threshold estatístico: Se a variância interclasse for menor que 1% da intraclasse
        if row['Variance_Ratio'] < 0.01 or row['Importance_Drop'] < 0:
            return "Prejudicial (Remove)"
        if row['Importance_Drop'] > 0.01:
            return "Importante (Mantém)"
        return "Neutra (Pode remover)"
    
    def make_permutation_importance(
        self,
        model: Any,
        X_val: pd.DataFrame,
        y_val: np.ndarray,
        feature_names: list,
        n_repeats: int = 30,
        scoring: str = "neg_root_mean_squared_error",
    ) -> pd.DataFrame:
        """
        Aplica Permutation Importance para avaliar a importância das features.

        Args:
            model: Modelo treinado.
            X_val: Conjunto de validação (features).
            y_val: Conjunto de validação (labels).

        Returns:
            DataFrame com a importância das features.
        """

        # Calculamos o ratio com base nos dados de treino
        variance_ratios = self.__calcular_ratio_variancia(X_val, y_val, feature_names=feature_names)
        result = permutation_importance(
            model, X_val, y_val, scoring=scoring, n_repeats=n_repeats, random_state=42, n_jobs=-2
        )
        # Organizando os resultados iniciais
        importance_df = pd.DataFrame({
            'Feature': feature_names,
            'Importance_Drop': result.importances_mean,
            'Variance_Ratio': [variance_ratios[f] for f in feature_names]
        })

        importance_df['Classificacao'] = importance_df.apply(self.__classificar_feature, axis=1)
        importance_df = importance_df.sort_values(by='Importance_Drop', ascending=False)

        return importance_df

    @staticmethod
    def _compute_oof_importance_metrics(fold_importances: np.ndarray) -> dict[str, np.ndarray]:
        """Calcula média, desvio padrão e frequências (>0, ==0, <0) por feature entre folds."""
        arr = np.asarray(fold_importances, dtype=float)
        if arr.ndim != 2 or arr.shape[0] == 0:
            raise ValueError("fold_importances deve ser uma matriz 2D não vazia (n_folds x n_features).")

        n_folds = arr.shape[0]
        mean_imp = np.mean(arr, axis=0)
        sd_imp = np.std(arr, axis=0, ddof=1) if n_folds > 1 else np.zeros(arr.shape[1], dtype=float)

        freq_pos = np.sum(arr > 0, axis=0).astype(int)
        freq_zero = np.sum(arr == 0, axis=0).astype(int)
        freq_neg = np.sum(arr < 0, axis=0).astype(int)

        return {
            "Importance_Drop": mean_imp,
            "Importance_SD": sd_imp,
            "Freq_Positive": freq_pos,
            "Freq_Positive_Ratio": freq_pos / n_folds,
            "Freq_Zero": freq_zero,
            "Freq_Zero_Ratio": freq_zero / n_folds,
            "Freq_Negative": freq_neg,
            "Freq_Negative_Ratio": freq_neg / n_folds,
        }

    def select_features_oof_permutation(
        self,
        trainer: Any,
        X_train: pd.DataFrame,
        y_train: np.ndarray,
        feature_names: List[str],
        scoring: str = "neg_root_mean_squared_error",
        n_splits: int = 5,
        n_cv_repeats: int = 2,
        n_repeats: int = 30,
        random_state: int = 42,
    ) -> Tuple[pd.DataFrame, List[str], List[str]]:
        """
        Seleciona features via Permutation Importance out-of-fold estritamente em X_train/y_train.

        Usa RepeatedStratifiedKFold pela coluna 'Grupo' (quando presente e viável) ou
        RepeatedKFold. Poda features com importância média <= 0 (fallback: mantém todas).
        """
        if isinstance(X_train, pd.DataFrame):
            X_df = X_train.reset_index(drop=True)
        else:
            X_df = pd.DataFrame(X_train, columns=feature_names)
        cols = list(X_df.columns)
        if feature_names is not None and list(feature_names) != cols:
            print("[Aviso] feature_names difere de X_df.columns; usando X_df.columns como fonte única.")
        y_arr = np.asarray(y_train)

        use_stratified = (
            "Grupo" in X_df.columns
            and X_df["Grupo"].nunique() > 1
            and int(X_df["Grupo"].value_counts().min()) >= n_splits
        )
        if use_stratified:
            cv = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_cv_repeats, random_state=random_state)
            splits = list(cv.split(X_df, X_df["Grupo"]))
        else:
            cv = RepeatedKFold(n_splits=n_splits, n_repeats=n_cv_repeats, random_state=random_state)
            splits = list(cv.split(X_df, y_arr))

        fold_importances = []
        for fold_idx, (tr_idx, va_idx) in enumerate(splits):
            X_tr, X_va = X_df.iloc[tr_idx], X_df.iloc[va_idx]
            y_tr, y_va = y_arr[tr_idx], y_arr[va_idx]
            fold_model = trainer.train(X_tr, y_tr, random_state=random_state + fold_idx)
            perm = permutation_importance(
                fold_model.best_estimator_,
                X_va,
                y_va,
                scoring=scoring,
                n_repeats=n_repeats,
                random_state=random_state + fold_idx,
                n_jobs=-2,
            )
            fold_importances.append(perm.importances_mean)

        fold_importances_arr = np.asarray(fold_importances, dtype=float)
        metrics = self._compute_oof_importance_metrics(fold_importances_arr)
        mean_importances = metrics["Importance_Drop"]
        variance_ratios = self.__calcular_ratio_variancia(X_df, y_arr, feature_names=cols)

        importance_df = pd.DataFrame({
            "Feature": cols,
            "Importance_Drop": mean_importances,
            "Importance_SD": metrics["Importance_SD"],
            "Freq_Positive": metrics["Freq_Positive"],
            "Freq_Positive_Ratio": metrics["Freq_Positive_Ratio"],
            "Freq_Zero": metrics["Freq_Zero"],
            "Freq_Zero_Ratio": metrics["Freq_Zero_Ratio"],
            "Freq_Negative": metrics["Freq_Negative"],
            "Freq_Negative_Ratio": metrics["Freq_Negative_Ratio"],
            "Variance_Ratio": [variance_ratios[f] for f in cols],
        })
        importance_df["Classificacao"] = importance_df.apply(self.__classificar_feature, axis=1)
        importance_df = importance_df.sort_values(by="Importance_Drop", ascending=False)

        removed_features = [f for f, imp in zip(cols, mean_importances) if imp <= 0]
        selected_features = [f for f in cols if f not in removed_features]
        if not selected_features:
            selected_features = list(cols)
            removed_features = []

        return importance_df, selected_features, removed_features