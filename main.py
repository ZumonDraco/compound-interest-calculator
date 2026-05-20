from simulador import portfolio_growth, historic_returns, scenario_comparison, npvs
from visualizador import graph_scenarios_margin, graph_scenarios_profit, table_scenarios
from exportador import export_to_json
from tabulate import tabulate

# interactable menu 
while True:
    print("\n1. Simulate a scenario")
    print("2. Compare multiple scenarios")
    print("3. Exit")
    option = input("\nChoose an option: ")
    
    if option == "1":
        
        # an option for testing how it works
        test = input('Do you want to use the default data? (y/n)') # 
        
        while True:
            if test == 'y':
                init_capital = 1000
                anual_interest = 0.15
                return_period = 12
                years = 5
                periodic_payments = 50
                discount_rate = 0.05
                break
            elif test == 'n':
                try:
                    init_capital = float(input('Your initial capital:'))
                    anual_interest = float(input('What is the yearly interest (writen in decimals for example 0.15) for this investment:'))
                    return_period = int(input('Times the investment capitalizes in a year:'))
                    years = int(input('How many years will you keep de investment:'))
                    periodic_payments = float(input('How much will you add periodically to your investment:'))
                    discount_rate = float(input('What is the discount rate (writen in decimals for example 0.15) for this investment:'))
                except ValueError:
                    print("Error: Input only numbers.")
                    exit()
                break
            else:
                print('Try again')
            
        
        headers = ['Year', 'w/ Initial capital ($)', 'IC + payments ($)', 'Acc payments ($)', 'Profit ($)']
        rows = []    
        
        # data for the comparison table
        data = historic_returns(init_capital,anual_interest,return_period,years)
        data2 = portfolio_growth(init_capital,anual_interest,return_period,years,periodic_payments)
        compared_data = scenario_comparison([{
            'name': 'Only initial capital',
            'capital': init_capital,
            'anual_interest': anual_interest,
            'return_period': return_period,
            'anual_time_frame': years,
            'periodic_payment': 0
        }, {
            'name': 'With payments',
            'capital': init_capital,
            'anual_interest': anual_interest,
            'return_period': return_period,
            'anual_time_frame': years,
            'periodic_payment': periodic_payments
        }
        ])
        
        #calculates npv and irr for every scenario   
        metrics = npvs(compared_data,discount_rate)
            
            
        # merges data from both scenarios
        for wo_pay, w_pay in zip(data, data2):
            arr = []
            arr.append(wo_pay['year'])
            arr.append(wo_pay['capital'])
            arr.append(w_pay['total capital'])
            arr.append(w_pay['accumulated payments'])
            arr.append(w_pay['profit'])
            rows.append(arr)
        
        # prints the table with the data and headers previously defined    
        print(tabulate(rows,headers=headers,tablefmt='simple',floatfmt=',.2f'))
            
        print("─" * 80)  
          
        for name, npv_value, irr_value in metrics:
            compared_data[name].append({'npv':npv_value, 'irr':irr_value})
            print(f"{name}: NPV = ${npv_value:,.2f}, IRR = {irr_value:.2%}")
        
        # if you want to save the data calculated it creates a .json file with everything         
        exp = input('Export data (y/n):')
        
        while True:  
            if exp == 'y':
                filename = input('Filename:')
                export_to_json(compared_data,filename)
                break
            elif exp == 'n':
                break
            else:
                exp = input('Invalid. Export data (y/n):')
            
        
    elif option == "2":
        
        test = input('Do you want to use the default data? (y/n)')
        
        while True:
            if test == 'y':
                test_scenarios = [
                {
                    'name': 'Test scenario 1',
                    'capital': 1000,
                    'anual_interest': 0.15,
                    'return_period': 365,
                    'anual_time_frame': 5,
                    'periodic_payment': 0.5
                },
                {
                    'name': 'Test scenario 2',
                    'capital': 2000,
                    'anual_interest': 0.10,
                    'return_period': 12,
                    'anual_time_frame': 5,
                    'periodic_payment': 100
                }]
                discount_rate = 0.03
                break
            
            elif test == 'n':
                
                #you can compare as many scenarios as you want
                scenarios_quantity = int(input("How many scenarios do you want to compare? "))
                test_scenarios = []
                
                for i in range(scenarios_quantity):
                    print(f"\nScenario {i+1}:")
                    
                    try:
                        scenario = {}
                        scenario['name'] = input("Name of the scenario: ")
                        scenario['capital'] = float(input('Your initial capital:'))
                        scenario['anual_interest'] = float(input('What is the yearly interest (writen in decimals for example 0.15) for this investment:'))
                        scenario['return_period'] = int(input('Times the investment capitalizes in a year:'))
                        scenario['anual_time_frame'] = int(input('How many years will you keep the investment:'))
                        scenario['periodic_payment'] = float(input('How much will you add periodically to your investment:'))
                        discount_rate = float(input('What is the discount rate (writen in decimals for example 0.15) for this investment:'))
                    
                    except ValueError:
                        print("Error: Input only numbers.")
                        exit()
                    test_scenarios.append(scenario)
                break
            else:
               print('Try again') 
        
        # does all the calculations and stores it    
        compared_data = scenario_comparison(test_scenarios)
        metrics = npvs(compared_data,discount_rate)
        
        # formats that data for easy analisis
        graph_scenarios_profit(compared_data)
        graph_scenarios_margin(compared_data)
        table_scenarios(compared_data)
        
        print("─" * 80)
        
        for name, npv_value, irr_value in metrics:
            compared_data[name].append({'npv':npv_value, 'irr':irr_value})
            print(f"{name}: NPV = ${npv_value:,.2f}, IRR = {irr_value:.2%}")
        
        
        exp = input('Export data (y/n):')
        
        while True:
            if exp == 'y':
                filename = input('Filename:')
                export_to_json(compared_data,filename)
                break
            elif exp == 'n':
                break
            else:
                exp = input('Invalid. Export data (y/n):')
    
    elif option == "3":
        break
    
    else:
        print("Invalid option.")  
    