"""
Processamento de métricas e relatórios.
"""
import re
from typing import Dict, List, Tuple
import numpy as np
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    roc_auc_score,
    matthews_corrcoef,
    balanced_accuracy_score,
)
from config.settings import STD_MAP, CLASS_NAMES


class MetricsHandler:
    """Calcula e agrega métricas de desempenho do modelo."""

    def __init__(self, metric_focus: str) -> None:
        if metric_focus not in STD_MAP:
            raise ValueError(
                f"Métrica foco inválida: '{metric_focus}'. "
                f"Opções válidas: {sorted(STD_MAP.keys())}"
            )
        self.metric_focus = metric_focus
        self.std_key = STD_MAP[metric_focus]

    @staticmethod
    def format_confusion_matrix(cm: np.ndarray) -> str:
        """
        Formata matriz de confusão com rotulação clínica explícita.
        Estrutura sklearn:
        [[VN, FP],
         [FN, VP]]
        """
        vn, fp, fn, vp = cm.ravel()
        lines = [
            "\nMatriz de Confusão:",
            f"{'':>22} | {'Pred: Negativo (0)':>18} | {'Pred: Positivo (1)':>18}",
            f"{'-'*22}-|-{'-'*18}-|-{'-'*18}",
            f"{'Real: Negativo (0)':>22} | {f'{vn} (VN)':>18} | {f'{fp} (FP)':>18}",
            f"{'Real: Positivo (1)':>22} | {f'{fn} (FN)':>18} | {f'{vp} (VP)':>18}\n",
        ]
        return "\n".join(lines)

    @staticmethod
    def format_classification_report(raw_report: str) -> str:
        """
        Padroniza termos do classification_report usando regex.
        - 'CERTO (0)' -> 'Negativo (0)'
        - 'ERRADO (1)' -> 'Positivo (1)'
        - Cabeçalho de métricas: Precisão/PPV, Recall/Sensibilidade/TPR
        """
        report = raw_report
        # Substitui cabeçalho
        report = re.sub(
            r"(\s+)precision(\s+)recall(\s+)f1-score(\s+)support",
            r"\1Precisão (PPV)\2Recall (Sens./TPR)\3F1-Score\4Suporte",
            report,
            count=1,
        )
        # Substitui nomes das classes
        report = re.sub(r"\bCERTO \(0\)", "Negativo (0)", report)
        report = re.sub(r"\bERRADO \(1\)", "Positivo (1)", report)
        report = re.sub(r"\bmacro avg\b", "Macro avg", report)
        report = re.sub(r"\bweighted avg\b", "Ponderado/Weighted avg", report)
        report = re.sub(r"\baccuracy\b", "Acurácia", report)
        return report

    def evaluate(self, grid: any, X_test: np.ndarray, y_test: np.ndarray) -> Tuple[Dict[str, float], str]:
        """
        Avalia o melhor modelo encontrado no GridSearch.

        Args:
            grid: GridSearchCV treinado.
            X_test: Features de teste.
            y_test: Labels de teste.

        Returns:
            Tupla com (dicionário de métricas CV, string do classification_report).
        """
        best_model = grid.best_estimator_
        y_pred = best_model.predict(X_test)
        raw_report = classification_report( 
            y_test, y_pred, target_names=CLASS_NAMES, zero_division=0
        )
        report = self.format_classification_report(raw_report)

        cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
        report += self.format_confusion_matrix(cm)

        vn, fp, fn, vp = cm.ravel()
        precision = vp / (vp + fp) if (vp + fp) > 0 else 0.0
        npv = vn / (vn + fn) if (vn + fn) > 0 else 0.0
        sensitivity = vp / (vp + fn) if (vp + fn) > 0 else 0.0
        specificity = vn / (vn + fp) if (vn + fp) > 0 else 0.0
        f1_pos = (2 * precision * sensitivity) / (precision + sensitivity) if (precision + sensitivity) > 0 else 0.0

        f1_macro = f1_score(y_test, y_pred, average="macro", zero_division=0)
        f1_weighted = f1_score(y_test, y_pred, average="weighted", zero_division=0)

        report += "Métricas Detalhadas de Avaliação:\n"
        report += f"  - Precisão (Precision / PPV):        {precision:.4f} ({precision * 100:.2f}%)\n"
        report += f"  - Valor Preditivo Negativo (NPV):    {npv:.4f} ({npv * 100:.2f}%)\n"
        report += f"  - Recall (Sensibilidade / TPR):      {sensitivity:.4f} ({sensitivity * 100:.2f}%)\n"
        report += f"  - Especificidade (TNR):              {specificity:.4f} ({specificity * 100:.2f}%)\n"
        report += f"  - F1-Score (Classe Positiva 1):      {f1_pos:.4f} ({f1_pos * 100:.2f}%)\n"
        report += f"  - F1-Score (Macro):                  {f1_macro:.4f} ({f1_macro * 100:.2f}%)\n"
        report += f"  - F1-Score (Ponderado / Weighted):   {f1_weighted:.4f} ({f1_weighted * 100:.2f}%)\n"
        report += f"  - Balanced Accuracy:                 {balanced_accuracy_score(y_test, y_pred):.4f}\n"
        report += f"  - MCC:                               {matthews_corrcoef(y_test, y_pred):.4f}\n"
        report += f"  - ROC AUC:                           {roc_auc_score(y_test, y_pred):.4f}\n"

        idx = grid.best_index_
        cv_metrics = {
            "accuracy": grid.cv_results_["mean_test_accuracy"][idx] * 100,
            "balanced_accuracy": grid.cv_results_["mean_test_balanced_accuracy"][idx] * 100,
            "f1_score": grid.cv_results_["mean_test_f1"][idx] * 100,
            "precision": grid.cv_results_["mean_test_precision"][idx] * 100,
            "recall": grid.cv_results_["mean_test_recall"][idx] * 100,
            "roc_auc": grid.cv_results_["mean_test_roc_auc"][idx] * 100,
            "mcc": grid.cv_results_["mean_test_mcc"][idx] * 100,
            "std": grid.cv_results_[self.std_key][idx] * 100,
        }
        return cv_metrics, report

    @staticmethod
    def extract_last_numbers(line: str, count: int) -> List[float]:
        """
        Extrai os últimos `count` números de uma string.

        Args:
            line: Linha do relatório de classificação.
            count: Quantidade de números a retornar.

        Returns:
            Lista de floats encontrados.
        """
        nums = [float(x) if "." in x else int(x) for x in re.findall(r"\d+\.\d+|\d+", line)]
        return nums[-count:] if len(nums) >= count else []

    def compute_average_report(self, reports: List[str]) -> str:
        """
        Calcula a média das métricas de múltiplos relatórios.

        Args:
            reports: Lista de strings de relatórios.

        Returns:
            String formatada com a média das métricas.
        """
        if not reports:
            return "Nenhum relatório encontrado para calcular a média."

        class_keys = ["Negativo (0)", "Positivo (1)"]
        accumulator = {
            cls: {"p": [], "r": [], "f": [], "s": []} for cls in class_keys
        }

        accumulator.update({
            "accuracy": {"acc": [], "s": []},
            "macro avg": {"p": [], "r": [], "f": [], "s": []},
            "weighted avg": {"p": [], "r": [], "f": [], "s": []},
            "roc_auc": [],
            "mcc": [],
            "balanced_accuracy": [],
            "ppv": [],
            "npv": [],
            "tpr": [],
            "tnr": [],
            "f1_pos": [],
            "f1_macro": [],
            "f1_weighted": [],
            "cm_vn": [],
            "cm_fp": [],
            "cm_fn": [],
            "cm_vp": [],
        })

        for report in reports:
            for line in report.splitlines():
                for cls in class_keys:
                    if cls in line and not line.strip().startswith("Real:") and not line.strip().startswith("Pred:"):
                        nums = self.extract_last_numbers(line, 4)
                        if len(nums) == 4:
                            for k, v in zip(["p", "r", "f", "s"], nums):
                                accumulator[cls][k].append(v)

                if "Acurácia" in line or "accuracy" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if len(nums) == 2:
                        accumulator["accuracy"]["acc"].append(nums[0])
                        accumulator["accuracy"]["s"].append(nums[1])

                if "Macro avg" in line or "macro avg" in line:
                    nums = self.extract_last_numbers(line, 4)
                    if len(nums) == 4:
                        for k, v in zip(["p", "r", "f", "s"], nums):
                            accumulator["macro avg"][k].append(v)

                if "Ponderado/Weighted avg" in line or "weighted avg" in line:
                    nums = self.extract_last_numbers(line, 4)
                    if len(nums) == 4:
                        for k, v in zip(["p", "r", "f", "s"], nums):
                            accumulator["weighted avg"][k].append(v)

                if "Precisão (Precision / PPV):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["ppv"].append(nums[0])

                if "Valor Preditivo Negativo (NPV):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["npv"].append(nums[0])

                if "Recall (Sensibilidade / TPR):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["tpr"].append(nums[0])

                if "Especificidade (TNR):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["tnr"].append(nums[0])

                if "F1-Score (Classe Positiva 1):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["f1_pos"].append(nums[0])

                if "F1-Score (Macro):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["f1_macro"].append(nums[0])

                if "F1-Score (Ponderado / Weighted):" in line:
                    nums = self.extract_last_numbers(line, 2)
                    if nums:
                        accumulator["f1_weighted"].append(nums[0])

                if "ROC AUC:" in line:
                    nums = self.extract_last_numbers(line, 1)
                    if len(nums) == 1:
                        accumulator["roc_auc"].append(nums[0])

                if "MCC:" in line:
                    nums = self.extract_last_numbers(line, 1)
                    if len(nums) == 1:
                        accumulator["mcc"].append(nums[0])

                if "Balanced Accuracy:" in line:
                    nums = self.extract_last_numbers(line, 1)
                    if len(nums) == 1:
                        accumulator["balanced_accuracy"].append(nums[0])

                if "(VN)" in line and "(FP)" in line:
                    # Linha Real: Negativo (0) | vn (VN) | fp (FP)
                    nums = re.findall(r"(\d+)\s*\((VN|FP)\)", line)
                    for n, tag in nums:
                        if tag == "VN":
                            accumulator["cm_vn"].append(int(n))
                        elif tag == "FP":
                            accumulator["cm_fp"].append(int(n))

                if "(FN)" in line and "(VP)" in line:
                    # Linha Real: Positivo (1) | fn (FN) | vp (VP)
                    nums = re.findall(r"(\d+)\s*\((FN|VP)\)", line)
                    for n, tag in nums:
                        if tag == "FN":
                            accumulator["cm_fn"].append(int(n))
                        elif tag == "VP":
                            accumulator["cm_vp"].append(int(n))

        def safe_mean(lst: list) -> float:
            return sum(lst) / len(lst) if lst else 0.0

        output = [f"{'':>22} {'Precisão (PPV)':>15} {'Recall (Sens./TPR)':>18} {'F1-Score':>10} {'Suporte':>9}"]
        for cls in class_keys:
            output.append(
                f"{cls:>22} {safe_mean(accumulator[cls]['p']):>15.2f} "
                f"{safe_mean(accumulator[cls]['r']):>18.2f} "
                f"{safe_mean(accumulator[cls]['f']):>10.2f} "
                f"{round(safe_mean(accumulator[cls]['s'])):>9}"
            )

        output.append("")
        output.append(
            f"{'Acurácia':>22} {safe_mean(accumulator['accuracy']['acc']):>45.2f} "
            f"{round(safe_mean(accumulator['accuracy']['s'])):>9}"
        )

        for avg_label, avg_key in [("Macro avg", "macro avg"), ("Ponderado/Weighted avg", "weighted avg")]:
            output.append(
                f"{avg_label:>22} {safe_mean(accumulator[avg_key]['p']):>15.2f} "
                f"{safe_mean(accumulator[avg_key]['r']):>18.2f} "
                f"{safe_mean(accumulator[avg_key]['f']):>10.2f} "
                f"{round(safe_mean(accumulator[avg_key]['s'])):>9}"
            )

        if accumulator["cm_vn"] and accumulator["cm_vp"]:
            mean_cm = np.array([
                [round(safe_mean(accumulator["cm_vn"])), round(safe_mean(accumulator["cm_fp"]))],
                [round(safe_mean(accumulator["cm_fn"])), round(safe_mean(accumulator["cm_vp"]))],
            ])
            output.append(self.format_confusion_matrix(mean_cm))

        output.append("Métricas Detalhadas Médias:")
        if accumulator["ppv"]:
            output.append(f"  - Precisão (Precision / PPV):        {safe_mean(accumulator['ppv']):.4f}")
        if accumulator["npv"]:
            output.append(f"  - Valor Preditivo Negativo (NPV):    {safe_mean(accumulator['npv']):.4f}")
        if accumulator["tpr"]:
            output.append(f"  - Recall (Sensibilidade / TPR):      {safe_mean(accumulator['tpr']):.4f}")
        if accumulator["tnr"]:
            output.append(f"  - Especificidade (TNR):              {safe_mean(accumulator['tnr']):.4f}")
        if accumulator["f1_pos"]:
            output.append(f"  - F1-Score (Classe Positiva 1):      {safe_mean(accumulator['f1_pos']):.4f}")
        if accumulator["f1_macro"]:
            output.append(f"  - F1-Score (Macro):                  {safe_mean(accumulator['f1_macro']):.4f}")
        if accumulator["f1_weighted"]:
            output.append(f"  - F1-Score (Ponderado / Weighted):   {safe_mean(accumulator['f1_weighted']):.4f}")
        if accumulator["balanced_accuracy"]:
            output.append(f"  - Balanced Accuracy:                 {safe_mean(accumulator['balanced_accuracy']):.4f}")
        if accumulator["mcc"]:
            output.append(f"  - MCC:                               {safe_mean(accumulator['mcc']):.4f}")
        if accumulator["roc_auc"]:
            output.append(f"  - ROC AUC:                           {safe_mean(accumulator['roc_auc']):.4f}")

        return "\n".join(output)