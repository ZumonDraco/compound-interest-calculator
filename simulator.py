#Compound interest function
def compound_interest(initial_capital, anual_intrest, return_period, anual_time_frame, periodic_payment=0):
    r = anual_intrest/return_period
    n = return_period*anual_time_frame
    c = initial_capital*(1 + r)**(n) + periodic_payment*((1 + r)**n - 1)/r
    return c

#Dictionaries with yearly returns
def historic_returns(initial_capital, anual_intrest, return_period, anual_time_frame):
    historic_data = []
    capital = initial_capital
    for i in range(anual_time_frame+1):
        if i == 0:
            data = {
                'year': i,
                'capital': capital,
                'profit': 0,
                'margin': 0
            }
            historic_data.append(data) 
        else:
            capital = compound_interest(capital, anual_intrest, return_period, 1)
            data = {
                'year': i,
                'capital': capital,
                'profit': capital-initial_capital,
                'margin': (capital-initial_capital)/initial_capital*100
            }
            historic_data.append(data)
    return historic_data
 
#compound interest with periodic input of capital, returns a list of dict with info from every year
def portfolio_growth(initial_capital, anual_intrest, return_period, anual_time_frame, periodic_payment):
    
    historic_data = []
    capital = initial_capital
    added_capital = 0
    
    for year in range(anual_time_frame+1):
        
        if year == 0: # adds the initial conditions 
            data = {
                'year': year,
                'total capital': initial_capital,
                'accumulated payments': 0,
                'profit': 0,
                'margin': 0
            }
            historic_data.append(data)
            
        else: # calculates for every year
            capital = compound_interest(capital, anual_intrest, return_period, 1, periodic_payment)
            added_capital = added_capital + periodic_payment*return_period
            data = {
                'year': year,
                'total capital': capital,
                'accumulated payments': added_capital,
                'profit': capital-initial_capital-added_capital,
                'margin': (capital-initial_capital-added_capital)/(initial_capital+added_capital)*100
            }
            historic_data.append(data)
    return historic_data   

#def portfolio_growth2(initial_capital, anual_intrest, return_period, anual_time_frame, periodic_payment):
#    historic_data = []
#    capital = initial_capital
#    added_capital = 0
#    r = anual_intrest / return_period
#
#    for year in range(anual_time_frame):
#        for periodo in range(return_period):
#            capital = capital * (1 + r) + periodic_payment   # interés primero, luego aporte
#            added_capital += periodic_payment
#
#        data = {
#            'year': year + 1,
#            'total capital': capital,
#            'accumulated payments': added_capital,
#            'profit': capital - initial_capital - added_capital,
#            'margin': (capital - initial_capital - added_capital) / (initial_capital + added_capital) * 100
#        }
#        historic_data.append(data)
#
#    return historic_data

# iterates over a number of scenarios and returns all of the data from each one
def scenario_comparison(scenarios):
    compiled_data = {}
    for scenario in scenarios:
        data = portfolio_growth(scenario['capital'],scenario['anual_interest'],scenario['return_period'],scenario['anual_time_frame'],scenario['periodic_payment'])
        compiled_data[scenario['name']] = data
    return compiled_data

# calculation of NPV
def npv(data, discount_rate):
    initial_capital = data[0]['total capital']   # lo que ponés al inicio
    npv_value = -initial_capital                 # salida en t=0, no se descuenta

    for i, entry in enumerate(data[1:], start=1):   # desde año 1
        aporte_anual = entry['accumulated payments'] - data[i-1]['accumulated payments']
        flujo_neto = entry['total capital'] if i == len(data) - 1 else 0
        flujo_neto -= aporte_anual               # cada año salís con los aportes
        npv_value += flujo_neto / (1 + discount_rate) ** i

    return npv_value

# finds the IRR for every specific set of data 
def irr(data,tol=1e-6, max_iter=1000):
    min_rate, max_rate = 0.0, 1.0
    
    if npv(data, min_rate) * npv(data, max_rate) > 0:
        return None  # la raíz no está en [0, 1]
    
    for _ in range(max_iter):
        mid_rate = (min_rate + max_rate) / 2
        npv_mid = npv(data, mid_rate)

        if abs(npv_mid) < tol:
            return mid_rate
        elif npv_mid > 0:
            min_rate = mid_rate
        else:
            max_rate = mid_rate

# func that calculates NPV & IRR for every scenario in the data       
def npvs(data,discount_rate):
    results = []
    for name, value in data.items():
        npv_value = npv(value, discount_rate)
        irr_value = irr(value)
        results.append((name, npv_value, irr_value))
    return results   

# only for testing
if __name__ == "__main__":
    test_scenarios = [
        {
            'name': 'Scenario 1',
            'capital': 1000,
            'anual_interest': 0.15,
            'return_period': 365,
            'anual_time_frame': 10,
            'periodic_payment': 0.5
        },
        {
            'name': 'Scenario 2',
            'capital': 2000,
            'anual_interest': 0.10,
            'return_period': 12,
            'anual_time_frame': 10,
            'periodic_payment': 100
        }
    ]
    print(npvs(scenario_comparison(test_scenarios),0.001))
    