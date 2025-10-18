import random
from pulp import LpMaximize, LpProblem, LpVariable, lpSum

def generate_puzzle():
    assets = ["A", "B", "C"]
    returns = {a: random.randint(5, 20) for a in assets}
    risks = {a: random.randint(2, 8) for a in assets}
    max_risk = random.randint(10, 15)
    total_units = 10
    return assets, returns, risks, max_risk, total_units

def solve_puzzle(assets, returns, risks, max_risk, total_units):
    model = LpProblem("KOMA_Optimization", LpMaximize)
    x = {a: LpVariable(a, lowBound=0) for a in assets}
    
    # Objective: Maximize total return
    model += lpSum(returns[a] * x[a] for a in assets)
    
    # Constraints
    model += lpSum(x[a] for a in assets) <= total_units
    model += lpSum(risks[a] * x[a] for a in assets) <= max_risk
    
    model.solve()
    
    solution = {a: x[a].value() for a in assets}
    total_return = sum(returns[a] * solution[a] for a in assets)
    total_risk = sum(risks[a] * solution[a] for a in assets)
    
    return solution, total_return, total_risk

if __name__ == "__main__":
    assets, returns, risks, max_risk, total_units = generate_puzzle()
    print(f"Assets: {assets}")
    print(f"Returns: {returns}")
    print(f"Risks: {risks}")
    print(f"Max Risk Allowed: {max_risk}")
    print(f"Total Units: {total_units}")

    solution, total_return, total_risk = solve_puzzle(assets, returns, risks, max_risk, total_units)

    print("\n✅ Optimal Allocation:")
    for a in solution:
        print(f"  {a}: {solution[a]:.2f} units")
    print(f"\nTotal Return: {total_return:.2f}")
    print(f"Total Risk: {total_risk:.2f}")
