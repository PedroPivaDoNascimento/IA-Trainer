"""
Controlador principal da aplicação.
"""
import time
import random
from models.data_handler import DataHandler
from config.settings import SCORING_PIPELINE_MAP
from models.trainer import Trainer
from evaluators.metrics_handler import MetricsHandler
from evaluators.shap_analysis import ShapAnalyzer
from views.report_view import ReportView
from models.excel_geter import preparar_dados_para_treino, pegar_nomes_das_features
from views.data_report import DataReport
from views.advanced_visualizations import AdvancedVisualizations, TrainingDiagnostic
from typing import List, Optional
from sklearn.preprocessing import RobustScaler, PowerTransformer
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import pandas as pd


class TrainingController:
    """Coordena o ciclo de vida do treinamento e avaliação."""

    def __init__(
        self,
        data_path: str,
        metric_focus: str = "rmse",
        iterations: int = 10,
        dict_params: dict = None,
        use_nested_cv: bool = False,
    ) -> None:
        """
        Inicializa as dependências do controlador.

        Args:
            data_path: Caminho para features.
            results_path: Caminho para labels.
            metric_focus: Métrica alvo.
            iterations: Número de execuções com random states diferentes.
            dict_params: Grade de hiperparâmetros customizada.
            use_nested_cv: Se True, usa nested cross-validation no treinamento.
        """
        self.data_handler = DataHandler(data_path)
        self.trainer = Trainer(metric_focus, dict_params=dict_params, use_nested_cv=use_nested_cv)
        self.metrics_handler = MetricsHandler(metric_focus)
        self.shap_analyzer = ShapAnalyzer()
        self.view = ReportView()
        self.metric_focus = metric_focus
        self.iterations = iterations
        self.last_removed_features: Optional[List[str]] = None



    def _print_nested_cv_results(self) -> None:
        """Exibe os resultados do Nested Cross-Validation quando disponíveis."""
        if not self.trainer.last_nested_cv_results:
            return
        print("\n--- Nested Cross-Validation (Outer Folds) ---")
        for metric, stats in self.trainer.last_nested_cv_results.items():
            print(f"  {metric}: {stats['mean']:.4f} ± {stats['std']:.4f}")

    def _run_nested_cv(self, X: pd.DataFrame, y: pd.Series, rs: int) -> None:
        """Executa o fluxo de Nested Cross-Validation usando toda a base."""
        self.trainer.train(X, y, random_state=rs)
        self._print_nested_cv_results()

    def _run_standard_cv(
        self,
        X: pd.DataFrame,
        y: pd.Series,
        rs: int,
        iteration_idx: int,
        all_metrics: list,
        all_reports: list,
        all_params: list,
    ) -> None:
        """Executa o fluxo padrão com split treino/teste, GridSearchCV e avaliação."""
        X_train, X_test, y_train, y_test = self.data_handler.load_and_split(
            random_state=rs, X=X, y=y
        )
        grid = self.trainer.train(X_train, y_train, random_state=rs)
        cv_metrics, report = self.metrics_handler.evaluate(grid, X_test, y_test)

        model_name = f"modelo_pe_frontal_esquerdo_{iteration_idx + 1}.pkl"
        self.view.save_model(grid, model_name)

        all_metrics.append(cv_metrics)
        all_reports.append(report)
        all_params.append(grid.best_params_)

    def run(self) -> None:
        """Executa o loop principal de treinamento, avaliação e relatório."""
        start_time = time.time()
        random_states = [random.randint(1, 1000) for _ in range(self.iterations)]
        #random_states = [202]
        
        all_metrics = []
        all_reports = []
        all_params = []

        removed_features = (
            self.last_removed_features
            if self.last_removed_features is not None
            else ["MT PRE", "1RM-PRE", "MQ PRE"]
        )

        for i, rs in enumerate(random_states):
            X, y = preparar_dados_para_treino(self.data_handler.data_path)
            #X = self.data_handler.remove_feature(X, removed_features=removed_features)

            if self.trainer.use_nested_cv:
                self._run_nested_cv(X, y, rs)
            else:
                self._run_standard_cv(X, y, rs, i, all_metrics, all_reports, all_params)

        total_minutes = (time.time() - start_time) / 60
        if not self.trainer.use_nested_cv:
            self.view.print_training_summary(
                all_metrics, all_reports, all_params, random_states, self.metric_focus
            )

            avg_report = self.metrics_handler.compute_average_report(all_reports)
            print(f"\n{'='*60}\nCLASSIFICATION REPORT (MÉDIA GERAL)\n{'='*60}")
            print(avg_report)
            print("=" * 60)

        print(f"Tempo gasto em minutos: {total_minutes:.2f}")

        return   
    
    def run_data_analysis(self) -> None:
        """Executa análises exploratórias nos dados."""
        start_time = time.time()

        #rs = random.randint(1, 1000)
        rs = 202

        X, y = preparar_dados_para_treino(self.data_handler.data_path)
        #X = self.data_handler.remove_feature(X, removed_features_knn)

        #DataReport.generate_report_balenceamento(y)

        feature_names = pegar_nomes_das_features(self.data_handler.data_path)
        scoring = SCORING_PIPELINE_MAP.get(self.metric_focus, "neg_root_mean_squared_error")

        n_repeats = getattr(self, "n_repeats", 30)
        if self.trainer.use_nested_cv:
            importance_df, selected_features, removed_features = self.data_handler.select_features_oof_permutation(
                trainer=self.trainer,
                X_train=X,
                y_train=y,
                feature_names=feature_names,
                scoring=scoring,
                n_repeats=n_repeats,
                random_state=rs,
            )
            print("\n--- Resultado da Análise de Features ---")
            print(importance_df.to_string(index=False))
            DataReport.generate_report_importance(importance_df)

            self.last_removed_features = removed_features
            if removed_features:
                X = self.data_handler.remove_feature(X, removed_features=removed_features)

            self.trainer.train(X, y, random_state=rs)
            self._print_nested_cv_results()
            return

        X_train, X_val, y_train, y_val = self.data_handler.load_and_split_analysis(
            random_state=rs, X=X, y=y
        )

        importance_df, selected_features, removed_features = self.data_handler.select_features_oof_permutation(
            trainer=self.trainer,
            X_train=X_train,
            y_train=y_train,
            feature_names=feature_names,
            scoring=scoring,
            n_repeats=n_repeats,
            random_state=rs,
        )
        print("\n--- Resultado da Análise de Features ---")
        print(importance_df.to_string(index=False))

        # Relatório de Importância de Features
        DataReport.generate_report_importance(importance_df)

        self.last_removed_features = removed_features
        if removed_features:
            X_train = self.data_handler.remove_feature(X_train, removed_features=removed_features)
            X_val = self.data_handler.remove_feature(X_val, removed_features=removed_features)
        if hasattr(X_train, "columns") and hasattr(X_val, "columns"):
            assert X_train.columns.equals(X_val.columns), "Colunas de X_train e X_val dessincronizadas após poda."

        model = self.trainer.train(X_train, y_train, random_state=rs)
        baseline_score = model.score(X_val, y_val)
        print(f"Acurácia inicial do modelo: {baseline_score:.4f}")

        # Diagnóstico de aprendizado (Overfitting/Underfitting)
        print("\n--- Diagnóstico de Aprendizado ---")
        TrainingDiagnostic.analisar_aprendizado(
            modelo=model.best_estimator_,
            X_treino=X_train,
            y_treino=y_train,
            X_teste=X_val,
            y_teste=y_val
        )

        #print("\n--- Análise SHAP ---")
        #shap_result = self.shap_analyzer.analyze(
        #    estimator=model.best_estimator_,
        #    X_train=X_train,
        #    X_test=X_val,
        #    feature_names=list(X_train.columns) if hasattr(X_train, "columns") else selected_features,
        #    run_name="data_analysis",
        #)
        #print(shap_result.importance_df.to_string(index=False))

        total_minutes = (time.time() - start_time) / 60
        print(f"Tempo gasto em minutos: {total_minutes:.2f}")




            



