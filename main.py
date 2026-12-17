import numpy as np
import pandas as pd

# Simulate jurisdictional risk factors
jurisdictions = [f"State_{i}" for i in range(1, 31)]
df = pd.DataFrame({
    'jurisdiction': jurisdictions,
    'hiv_treatment_gap': np.random.uniform(0.1, 0.6, 30),
    'court_ruling_mentions': np.random.poisson(2, 30),
    'budget_equity_gap': np.random.beta(1.5, 3, 30),
    'civil_society_activity_index': np.random.uniform(0, 1, 30),
    'historical_litigation': np.random.binomial(1, 0.4, 30)
})

# Litigation risk score
df['litigation_risk_score'] = (
    df['hiv_treatment_gap'] * 0.3 +
    df['court_ruling_mentions'] * 0.2 +
    df['budget_equity_gap'] * 0.3 +
    df['civil_society_activity_index'] * 0.2
)

df['risk_level'] = pd.cut(df['litigation_risk_score'],
                          bins=[0, 0.3, 0.6, 1],
                          labels=['Low', 'Medium', 'High'])

print("Jurisdictions at High Litigation Risk:")
print(df[df['risk_level'] == 'High'][['jurisdiction', 'litigation_risk_score']])
