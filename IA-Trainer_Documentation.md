### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:12:55*

**[REMOVED]**
```
(from line ~84)
                "clf__n_estimators": [50, 55, 75, 100],

```
**[ADDED]**
```
84                    #"clf__n_estimators": [50, 55, 75, 100],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:12:52*

**[ADDED]**
```
82                {
83                    "clf": [RandomForestRegressor(random_state=42)],
84                    "clf__n_estimators": [50, 55, 75, 100],
85                    #"clf__max_depth": [None],
86                    #"clf__min_samples_split": [2, 4, 6],
87                    #"clf__criterion": ["squared_error", "poisson"],
88                    #"clf__ccp_alpha": [0.01],
89                    "scaler": [None],
90                    "reducao": reducoes,
91                },
```
**[REMOVED]**
```
(from line ~93)
            #    "clf": [RandomForestRegressor(random_state=42)],
            #    "clf__n_estimators": [50, 55, 75, 100],
            #    #"clf__max_depth": [None],
            #    #"clf__min_samples_split": [2, 4, 6],
            #    #"clf__criterion": ["squared_error", "poisson"],
            #    #"clf__ccp_alpha": [0.01],
            #    "scaler": [None],
            #    "reducao": reducoes,
            #},
            #{

```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:12:42*

**[REMOVED]**
```
(from line ~73)
            {
                "clf": [SVR()],
                "clf__C": [35, 40, 45, 1],
                "clf__kernel": ["rbf"],
                #"clf__coef0": [0.0, 0.1, 0.2],
                #"clf__gamma": ["scale", "auto"],
                "scaler": scalers,
                "reducao": reducoes,   
            },

```
**[ADDED]**
```
74                #    "clf": [SVR()],
75                #    "clf__C": [35, 40, 45, 1],
76                #    "clf__kernel": ["rbf"],
77                #    #"clf__coef0": [0.0, 0.1, 0.2],
78                #    #"clf__gamma": ["scale", "auto"],
79                #    "scaler": scalers,
80                #    "reducao": reducoes,   
81                #},
82                #{
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/best_configs/dados novos/Machine learning ganhos de forca (1RM-POS).md
*Saved at: 21/12/2026, 11:12:27*

**[REMOVED]**
```
(from line ~82)
        ====== MODELO 1 ======

```
**[ADDED]**
```
82             ====== MODELO 9 ======
```
**[REMOVED]**
```
(from line ~87)
Métrica (CV - R2 Score)      0.5448
Métrica (CV - MAE)           1.6503
Métrica (CV - MSE)           4.7630
Métrica (CV - RMSE)          2.0991
Desvio Padrão (CV - rmse)    0.5972

```
**[ADDED]**
```
87    Métrica (CV - R2 Score)      0.5134
88    Métrica (CV - MAE)           1.3965
89    Métrica (CV - MSE)           3.4340
90    Métrica (CV - RMSE)          1.8345
91    Desvio Padrão (CV - rmse)    0.2622
```
**[REMOVED]**
```
(from line ~94)
R2 Score : 0.6013
MAE      : 1.4821
MSE      : 3.8000
RMSE     : 1.9494

```
**[ADDED]**
```
94    R2 Score : 0.9109
95    MAE      : 0.9941
96    MSE      : 1.2708
97    RMSE     : 1.1273
```
**[REMOVED]**
```
(from line ~99)
Parâmetros: {'clf': SVR(), 'clf__kernel': 'rbf', 'reducao': PCA(n_components=0.9, random_state=31), 'scaler': MaxAbsScaler()}
Random State usado: 565

```
**[ADDED]**
```
99    Parâmetros: {'clf': SVR(), 'clf__C': 35, 'clf__kernel': 'rbf', 'reducao': PCA(n_components=0.9, random_state=31), 'scaler': MaxAbsScaler()}
100   Random State usado: 799
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:10:58*

**[REMOVED]**
```
(from line ~75)
                #"clf__C": [35, 40, 45],

```
**[ADDED]**
```
75                    "clf__C": [35, 40, 45, 1],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/best_configs/dados novos/Machine learning ganhos de forca (1RM-POS).md
*Saved at: 21/12/2026, 11:10:31*

**[REMOVED]**
```
(from line ~82)
        ====== MODELO 9 ======

```
**[ADDED]**
```
82            ====== MODELO 1 ======
```
**[REMOVED]**
```
(from line ~87)
Métrica (CV - R2 Score)      0.6618
Métrica (CV - MAE)           1.2947
Métrica (CV - MSE)           2.7233
Métrica (CV - RMSE)          1.6379
Desvio Padrão (CV - rmse)    0.2015

```
**[ADDED]**
```
87    Métrica (CV - R2 Score)      0.5448
88    Métrica (CV - MAE)           1.6503
89    Métrica (CV - MSE)           4.7630
90    Métrica (CV - RMSE)          2.0991
91    Desvio Padrão (CV - rmse)    0.5972
```
**[REMOVED]**
```
(from line ~94)
R2 Score : 0.8922
MAE      : 0.8402
MSE      : 1.2234
RMSE     : 1.1061

```
**[ADDED]**
```
94    R2 Score : 0.6013
95    MAE      : 1.4821
96    MSE      : 3.8000
97    RMSE     : 1.9494
```
**[REMOVED]**
```
(from line ~99)
Parâmetros: {'clf': SVR(), 'clf__C': 60, 'clf__gamma': 'auto', 'clf__kernel': 'rbf', 'reducao': PCA(n_components=0.97, random_state=31), 'scaler': MaxAbsScaler()}
Random State usado: 288

```
**[ADDED]**
```
99    Parâmetros: {'clf': SVR(), 'clf__kernel': 'rbf', 'reducao': PCA(n_components=0.9, random_state=31), 'scaler': MaxAbsScaler()}
100   Random State usado: 565
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:09:52*

**[REMOVED]**
```
(from line ~76)
                "clf__kernel": ["linear"],

```
**[ADDED]**
```
76                    "clf__kernel": ["rbf"],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/best_configs/dados novos/Machine learning ganhos de forca (1RM-POS).md
*Saved at: 21/12/2026, 11:09:44*

**[REMOVED]**
```
(from line ~61)
        ====== MODELO 6 ======

```
**[ADDED]**
```
61            ====== MODELO 9 ======
```
**[REMOVED]**
```
(from line ~66)
Métrica (CV - R2 Score)      0.0592
Métrica (CV - MAE)           1.4171
Métrica (CV - MSE)           3.3059
Métrica (CV - RMSE)          1.7877
Desvio Padrão (CV - rmse)    0.3318

```
**[ADDED]**
```
66    Métrica (CV - R2 Score)      0.6028
67    Métrica (CV - MAE)           1.4386
68    Métrica (CV - MSE)           3.2835
69    Métrica (CV - RMSE)          1.7985
70    Desvio Padrão (CV - rmse)    0.2208
```
**[REMOVED]**
```
(from line ~73)
R2 Score : 0.9042
MAE      : 1.0276
MSE      : 1.9417
RMSE     : 1.3935

```
**[ADDED]**
```
73    R2 Score : 0.9082
74    MAE      : 0.7183
75    MSE      : 0.9112
76    RMSE     : 0.9546
```
**[REMOVED]**
```
(from line ~78)
Parâmetros: {'clf': SVR(), 'clf__C': 60, 'clf__gamma': 'scale', 'clf__kernel': 'linear', 'reducao': PCA(n_components=0.97, random_state=31), 'scaler': StandardScaler()}
Random State usado: 781

```
**[ADDED]**
```
78    Parâmetros: {'clf': SVR(), 'clf__kernel': 'linear', 'reducao': PCA(n_components=0.9, random_state=31), 'scaler': StandardScaler()}
79    Random State usado: 850
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:08:28*

**[REMOVED]**
```
(from line ~75)
                "clf__C": [35, 40, 45],

```
**[ADDED]**
```
75                    #"clf__C": [35, 40, 45],
```
**[REMOVED]**
```
(from line ~77)
                "clf__coef0": [0.0, 0.1, 0.2],

```
**[ADDED]**
```
77                    #"clf__coef0": [0.0, 0.1, 0.2],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:08:24*

**[REMOVED]**
```
(from line ~76)
                "clf__kernel": ["rbf"],

```
**[ADDED]**
```
76                    "clf__kernel": ["linear"],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:08:11*

**[ADDED]**
```
73                {
74                    "clf": [SVR()],
75                    "clf__C": [35, 40, 45],
76                    "clf__kernel": ["rbf"],
77                    "clf__coef0": [0.0, 0.1, 0.2],
78                    #"clf__gamma": ["scale", "auto"],
79                    "scaler": scalers,
80                    "reducao": reducoes,   
81                },
```
**[REMOVED]**
```
(from line ~83)
            #    "clf": [SVR()],
            #    "clf__C": [35, 40, 45],
            #    "clf__kernel": ["rbf"],
            #    "clf__coef0": [0.0, 0.1, 0.2],
            #    #"clf__gamma": ["scale", "auto"],
            #    "scaler": scalers,
            #    "reducao": reducoes,   
            #},
            #{

```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:06:57*

**[REMOVED]**
```
(from line ~143)
            {
                "clf": [ElasticNet(random_state=42)],
                # Força total da penalidade (escala logarítmica recomendada)
                "clf__alpha": [0.001, 0.01],
                # Proporção entre L1 (Lasso) e L2 (Ridge)
                #"clf__l1_ratio": [0.625, 0.7, 0.725],
                #"clf__max_iter": [500, 1000, 2000],
                #"clf__selection": ["cyclic", "random"],
                #"clf__tol": [1e-4, 1e-3],
                #"clf__fit_intercept": [True, False],
                "scaler": scalers,
                "reducao": reducoes,
            },

```
**[ADDED]**
```
143               #{
144               #    "clf": [ElasticNet(random_state=42)],
145               #    # Força total da penalidade (escala logarítmica recomendada)
146               #    "clf__alpha": [0.001, 0.01],
147               #    # Proporção entre L1 (Lasso) e L2 (Ridge)
148               #    #"clf__l1_ratio": [0.625, 0.7, 0.725],
149               #    #"clf__max_iter": [500, 1000, 2000],
150               #    #"clf__selection": ["cyclic", "random"],
151               #    #"clf__tol": [1e-4, 1e-3],
152               #    #"clf__fit_intercept": [True, False],
153               #    "scaler": scalers,
154               #    "reducao": reducoes,
155               #},
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/best_configs/dados novos/Machine learning ganhos de forca (1RM-POS).md
*Saved at: 21/12/2026, 11:06:49*

**[REMOVED]**
```
(from line ~61)
        ====== MODELO 6 ======?????

```
**[ADDED]**
```
61            ====== MODELO 6 ======
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:06:07*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0.1, 0.01],

```
**[ADDED]**
```
146                   "clf__alpha": [0.001, 0.01],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:05:36*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0.1, 0.001],

```
**[ADDED]**
```
146                   "clf__alpha": [0.1, 0.01],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:05:06*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0.1, 0.01],

```
**[ADDED]**
```
146                   "clf__alpha": [0.1, 0.001],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:04:31*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0.1, 0.25],

```
**[ADDED]**
```
146                   "clf__alpha": [0.1, 0.01],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:04:01*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0,1, 0.25],

```
**[ADDED]**
```
146                   "clf__alpha": [0.1, 0.25],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 21/12/2026, 11:03:50*

**[REMOVED]**
```
(from line ~146)
                "clf__alpha": [0, 0.25],

```
**[ADDED]**
```
146                   "clf__alpha": [0,1, 0.25],
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/best_configs/dados novos/Machine learning ganhos de forca  (MT-POS).md
*Saved at: 20/12/2026, 18:13:33*

**[REMOVED]**
```
(from line ~1)
        ====== MODELO 6 ======

```
**[ADDED]**
```
1             ====== MODELO 2 ======
```
**[REMOVED]**
```
(from line ~6)
Métrica (CV - R2 Score)      0.6804
Métrica (CV - MAE)           1.3004
Métrica (CV - MSE)           2.7361
Métrica (CV - RMSE)          1.6247
Desvio Padrão (CV - rmse)    0.3105

```
**[ADDED]**
```
6     Métrica (CV - R2 Score)      0.1932
7     Métrica (CV - MAE)           2.1782
8     Métrica (CV - MSE)           8.0801
9     Métrica (CV - RMSE)          2.7058
10    Desvio Padrão (CV - rmse)    0.8709
```
**[REMOVED]**
```
(from line ~13)
R2 Score : 0.9079
MAE      : 0.8283
MSE      : 0.8685
RMSE     : 0.9320

```
**[ADDED]**
```
13    R2 Score : 0.5947
14    MAE      : 1.5195
15    MSE      : 4.4034
16    RMSE     : 2.0984
```
**[REMOVED]**
```
(from line ~18)
Parâmetros: {'clf': LinearRegression(), 'clf__fit_intercept': True, 'clf__positive': False, 'reducao': PCA(n_components=0.99, random_state=31), 'scaler': MinMaxScaler()}
Random State usado: 704

```
**[ADDED]**
```
18    Parâmetros: {'clf': LinearRegression(), 'clf__fit_intercept': True, 'clf__positive': False, 'reducao': 'passthrough', 'scaler': PowerTransformer()}
19    Random State usado: 214
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:13:15*

**[REMOVED]**
```
(from line ~39)
            MaxAbsScaler(),
            QuantileTransformer(output_distribution="uniform", random_state=42),

```
**[ADDED]**
```
39                #MaxAbsScaler(),
40                #QuantileTransformer(output_distribution="uniform", random_state=42),
```
**[REMOVED]**
```
(from line ~43)
            Normalizer(norm="l2"),

```
**[ADDED]**
```
43                #Normalizer(norm="l2"),
```
**[REMOVED]**
```
(from line ~53)
            PCA(n_components=0.90, random_state=31),
            PCA(n_components=0.95, random_state=31),

```
**[ADDED]**
```
53                #PCA(n_components=0.90, random_state=31),
54                #PCA(n_components=0.95, random_state=31),
```
**[REMOVED]**
```
(from line ~57)
            PCA(n_components=0.99, random_state=31),

```
**[ADDED]**
```
57                #PCA(n_components=0.99, random_state=31),
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/main.py
*Saved at: 20/12/2026, 18:12:02*

**[REMOVED]**
```
(from line ~17)
    #dict_params = None

```
**[ADDED]**
```
17        dict_params = None
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/main.py
*Saved at: 20/12/2026, 18:11:58*

**[REMOVED]**
```
(from line ~18)
    dict_params = {'clf': [Ridge()], 'clf__alpha': [0.9], 'clf__fit_intercept': [True], 'reducao': ['passthrough'], 'scaler': [RobustScaler(quantile_range=(30, 70))]}

```
**[ADDED]**
```
18        #dict_params = {'clf': [Ridge()], 'clf__alpha': [0.9], 'clf__fit_intercept': [True], 'reducao': ['passthrough'], 'scaler': [RobustScaler(quantile_range=(30, 70))]}
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:11:35*

**[REMOVED]**
```
(from line ~43)
            #Normalizer(norm="l2"),

```
**[ADDED]**
```
43                Normalizer(norm="l2"),
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:11:31*

**[REMOVED]**
```
(from line ~40)
            #QuantileTransformer(output_distribution="uniform", random_state=42),

```
**[ADDED]**
```
40                QuantileTransformer(output_distribution="uniform", random_state=42),
```
**[REMOVED]**
```
(from line ~42)
            #PowerTransformer(method="yeo-johnson"),

```
**[ADDED]**
```
42                PowerTransformer(method="yeo-johnson"),
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:11:24*

**[REMOVED]**
```
(from line ~53)
            #PCA(n_components=0.90, random_state=31),
            #PCA(n_components=0.95, random_state=31),
            PCA(n_components=0.97, random_state=31),
            PCA(n_components=0.98, random_state=31),

```
**[ADDED]**
```
53                PCA(n_components=0.90, random_state=31),
54                PCA(n_components=0.95, random_state=31),
55                #PCA(n_components=0.97, random_state=31),
56                #PCA(n_components=0.98, random_state=31),
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:11:00*

**[ADDED]**
```
117               {
118                   "clf": [LinearRegression()],
119                   "clf__fit_intercept": [True, False],
120                   "clf__positive": [False, True],
121                   "scaler": scalers,
122                   "reducao": reducoes,
123               },
```
**[REMOVED]**
```
(from line ~125)
            #    "clf": [LinearRegression()],
            #    "clf__fit_intercept": [True, False],
            #    "clf__positive": [False, True],
            #    "scaler": scalers,
            #    "reducao": reducoes,
            #},
            #{

```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/models/model_config.py
*Saved at: 20/12/2026, 18:10:54*

**[REMOVED]**
```
(from line ~73)
            {
                "clf": [SVR()],
                "clf__C": [40, 60, 50,],
                "clf__kernel": ["linear"],
                "clf__gamma": ["scale", "auto"],
                "scaler": scalers,
                "reducao": reducoes,   
            },

```
**[ADDED]**
```
74                #    "clf": [SVR()],
75                #    "clf__C": [40, 60, 50,],
76                #    "clf__kernel": ["linear"],
77                #    "clf__gamma": ["scale", "auto"],
78                #    "scaler": scalers,
79                #    "reducao": reducoes,   
80                #},
81                #{
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/controllers/training_controller.py
*Saved at: 20/12/2026, 18:09:23*

**[REMOVED]**
```
(from line ~95)
        #random_states = [random.randint(1, 1000) for _ in range(self.iterations)]
        random_states = [202]

```
**[ADDED]**
```
95            random_states = [random.randint(1, 1000) for _ in range(self.iterations)]
96            #random_states = [202]
```

---

### 📄 /home/piva/Documentos/Programação/Python/IA-Trainer/src/main.py
*Saved at: 20/12/2026, 12:59:58*

**[REMOVED]**
```
(from line ~32)
        dict_params=dict_params

```
**[ADDED]**
```
32            dict_params=dict_params,
```
**[REMOVED]**
```
(from line ~36)
    controller.run()

```
**[ADDED]**
```
36        #controller.run()
```

---

