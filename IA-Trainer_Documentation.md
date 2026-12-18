### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/controllers/training_controller.py
*Saved at: 18/12/2026, 18:09:35*

**[ADDED]**
```
15    from typing import List, Optional
```
**[REMOVED]**
```
(from line ~18)
from sklearn.linear_model import LogisticRegression

```
**[REMOVED]**
```
(from line ~28)
        metric_focus: str = "recall",

```
**[ADDED]**
```
28            metric_focus: str = "rmse",
```
**[ADDED]**
```
49            self.last_removed_features: Optional[List[str]] = None
```
**[REMOVED]**
```
(from line ~63)
        removed_features = ["MT PRE", "1RM-PRE", "MQ PRE"]

```
**[ADDED]**
```
63            removed_features = (
64                self.last_removed_features
65                if self.last_removed_features is not None
66                else ["MT PRE", "1RM-PRE", "MQ PRE"]
67            )
```
**[ADDED]**
```
133           self.last_removed_features = removed_features
```
**[ADDED]**
```
137           if hasattr(X_train, "columns") and hasattr(X_val, "columns"):
138               assert X_train.columns.equals(X_val.columns), "Colunas de X_train e X_val dessincronizadas após poda."
```

---

