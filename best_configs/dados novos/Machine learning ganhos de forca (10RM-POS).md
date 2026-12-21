        ====== MODELO 5 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.6802
Métrica (CV - MAE)           1.0556
Métrica (CV - MSE)           1.7139
Métrica (CV - RMSE)          1.2854
Desvio Padrão (CV - rmse)    0.2484
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9045
MAE      : 0.8765
MSE      : 1.0316
RMSE     : 1.0157

Parâmetros: {'clf': LinearRegression(), 'clf__copy_X': True, 'clf__fit_intercept': True, 'clf__positive': False, 'reducao': PCA(n_components=0.95, random_state=31), 'scaler': QuantileTransformer(random_state=42)}
Random State usado: 642

         ====== MODELO 2 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.7061
Métrica (CV - MAE)           1.0917
Métrica (CV - MSE)           1.7614
Métrica (CV - RMSE)          1.3157
Desvio Padrão (CV - rmse)    0.1738
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9100
MAE      : 0.6994
MSE      : 0.7520
RMSE     : 0.8672

Parâmetros: {'clf': Ridge(), 'clf__alpha': 0.5, 'reducao': PCA(n_components=0.99, random_state=31), 'scaler': QuantileTransformer(random_state=42)}
Random State usado: 793

        ====== MODELO 5 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.6282
Métrica (CV - MAE)           1.1233
Métrica (CV - MSE)           2.0118
Métrica (CV - RMSE)          1.4050
Desvio Padrão (CV - rmse)    0.1940
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9487
MAE      : 0.5603
MSE      : 0.5541
RMSE     : 0.7444

Parâmetros: {'clf': ElasticNet(random_state=42), 'clf__alpha': 0.09, 'clf__l1_ratio': 0.5, 'reducao': PCA(n_components=0.95, random_state=31), 'scaler': PowerTransformer()}
Random State usado: 642


         ====== MODELO 5 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.7237
Métrica (CV - MAE)           0.9867
Métrica (CV - MSE)           1.6063
Métrica (CV - RMSE)          1.2666
Desvio Padrão (CV - rmse)    0.0460
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8942
MAE      : 0.7552
MSE      : 0.7476
RMSE     : 0.8646

Parâmetros: {'clf': SVR(), 'clf__C': 5, 'clf__kernel': 'linear', 'reducao': PCA(n_components=0.95, random_state=31), 'scaler': QuantileTransformer(random_state=42)}
Random State usado: 192

         ====== MODELO 4 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.6317
Métrica (CV - MAE)           1.1625
Métrica (CV - MSE)           1.9423
Métrica (CV - RMSE)          1.3728
Desvio Padrão (CV - rmse)    0.2404
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8962
MAE      : 0.7922
MSE      : 1.0633
RMSE     : 1.0312

Parâmetros: {'clf': SVR(), 'clf__C': 5, 'clf__kernel': 'rbf', 'reducao': PCA(n_components=0.92, random_state=31), 'scaler': QuantileTransformer(output_distribution='normal', random_state=42)}
Random State usado: 199

         ====== MODELO 10 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      0.5907
Métrica (CV - MAE)           1.3488
Métrica (CV - MSE)           2.6499
Métrica (CV - RMSE)          1.6053
Desvio Padrão (CV - rmse)    0.2700
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.8038
MAE      : 0.6214
MSE      : 0.6405
RMSE     : 0.8003

Parâmetros: {'clf': RandomForestRegressor(random_state=42), 'clf__n_estimators': 50, 'reducao': 'passthrough', 'scaler': None}
Random State usado: 321

         ====== MODELO 3 ======

============================================================
MELHOR MODELO — OTIMIZADO POR: RMSE
============================================================
Métrica (CV - R2 Score)      -0.0636
Métrica (CV - MAE)           1.4469
Métrica (CV - MSE)           3.5004
Métrica (CV - RMSE)          1.8342
Desvio Padrão (CV - rmse)    0.3689
------------------------------------------------------------
=== Relatório de Avaliação no Teste ===
R2 Score : 0.9373
MAE      : 0.5544
MSE      : 0.4732
RMSE     : 0.6879

Parâmetros: {'clf': GradientBoostingRegressor(random_state=42), 'clf__n_estimators': 50, 'reducao': 'passthrough', 'scaler': None}
Random State usado: 691
