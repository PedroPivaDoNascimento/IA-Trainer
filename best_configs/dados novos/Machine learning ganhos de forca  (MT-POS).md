         ====== MODELO 2 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.7072
Métrica (CV - MAE)           1.2287
Métrica (CV - MSE)           2.1782
Métrica (CV - RMSE)          1.4675
Desvio Padrão (CV - rmse)    0.1572
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8852
MAE      : 1.0688
MSE      : 1.8162
RMSE     : 1.3477

Parâmetros: {'clf': LinearRegression(), 'clf__fit_intercept': True, 'clf__positive': True, 'reducao': 'passthrough', 'scaler': MaxAbsScaler()}
Random State usado: 843

        ====== MODELO 10 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.8057
Métrica (CV - MAE)           1.1400
Métrica (CV - MSE)           1.9113
Métrica (CV - RMSE)          1.3567
Desvio Padrão (CV - rmse)    0.2658
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9045
MAE      : 0.7680
MSE      : 1.0608
RMSE     : 1.0300

Parâmetros: {'clf': Ridge(), 'clf__alpha': 0.55, 'reducao': PCA(n_components=0.99, random_state=31), 'scaler': StandardScaler()}
Random State usado: 735

        ====== MODELO 8 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.7805
Métrica (CV - MAE)           1.1964
Métrica (CV - MSE)           2.1520
Métrica (CV - RMSE)          1.4524
Desvio Padrão (CV - rmse)    0.2061
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9250
MAE      : 0.8226
MSE      : 0.8649
RMSE     : 0.9300

Parâmetros: {'clf': ElasticNet(random_state=42), 'clf__alpha': 0.01, 'clf__l1_ratio': 0.625, 'clf__max_iter': 500, 'reducao': 'passthrough', 'scaler': StandardScaler()}
Random State usado: 372

         ====== MODELO 2 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.7693
Métrica (CV - MAE)           1.1540
Métrica (CV - MSE)           2.0582
Métrica (CV - RMSE)          1.4207
Desvio Padrão (CV - rmse)    0.1994
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9095
MAE      : 0.8803
MSE      : 1.2761
RMSE     : 1.1296

Parâmetros: {'clf': SVR(), 'clf__C': 40, 'clf__kernel': 'linear', 'reducao': PCA(n_components=0.99, random_state=31), 'scaler': MinMaxScaler()}
Random State usado: 618

        ====== MODELO 3 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.5028
Métrica (CV - MAE)           1.7547
Métrica (CV - MSE)           5.0102
Métrica (CV - RMSE)          2.1030
Desvio Padrão (CV - rmse)    0.7665
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9390
MAE      : 0.6221
MSE      : 0.6424
RMSE     : 0.8015

Parâmetros: {'clf': SVR(), 'clf__C': 35, 'clf__coef0': 0.0, 'clf__kernel': 'rbf', 'reducao': 'passthrough', 'scaler': MaxAbsScaler()}
Random State usado: 750

        ====== MODELO 5 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.5777
Métrica (CV - MAE)           1.5402
Métrica (CV - MSE)           4.0640
Métrica (CV - RMSE)          1.9814
Desvio Padrão (CV - rmse)    0.3718
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8915
MAE      : 1.0126
MSE      : 1.5922
RMSE     : 1.2618

Parâmetros: {'clf': RandomForestRegressor(random_state=42), 'clf__criterion': 'poisson', 'clf__n_estimators': 55, 'reducao': 'passthrough', 'scaler': None}
Random State usado: 258

         ====== MODELO 4 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.5990
Métrica (CV - MAE)           1.4051
Métrica (CV - MSE)           3.3009
Métrica (CV - RMSE)          1.7925
Desvio Padrão (CV - rmse)    0.2966
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8843
MAE      : 1.0313
MSE      : 1.4530
RMSE     : 1.2054

Parâmetros: {'clf': GradientBoostingRegressor(random_state=42), 'clf__learning_rate': 0.1, 'reducao': 'passthrough', 'scaler': None}
Random State usado: 89