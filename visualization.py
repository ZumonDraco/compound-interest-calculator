import matplotlib.pyplot as plt
from tabulate import tabulate 

# functions that transforms pure data into readable info

def graph_scenarios_profit(resultados): # plots profits over time

    for scenario_name, data in resultados.items():
        years = [entry['year'] for entry in data]
        profits = [entry['profit'] for entry in data]
        plt.plot(years, profits, label=scenario_name)

    plt.xlabel('Year')
    plt.ylabel('Profit')
    plt.title('Scenario Comparison')
    plt.legend()
    plt.grid()
    plt.show()

def graph_scenarios_margin(resultados): # plots margin over time
    
    for scenario_name, data in resultados.items():
        years = [entry['year'] for entry in data]
        margin = [entry['margin'] for entry in data]
        plt.plot(years, margin, label=scenario_name)
    
    plt.xlabel('Year')
    plt.ylabel('Margin (%)')
    plt.title('Scenario Comparison')
    plt.legend()
    plt.grid()
    plt.show() 

# creates a doble entry table to compare final results form different scenarios 
def table_scenarios(resultados):
    headers = ['Scenario','Final capital ($)','Accumulated payments ($)','Profit ($)','Margin (%)']
    rows = []
    for scenario_name, data in resultados.items():
        arr = []
        arr.append(scenario_name)
        arr.append(data[-1]['total capital'])
        arr.append(data[-1]['accumulated payments'])
        arr.append(data[-1]['profit'])
        arr.append(data[-1]['margin'])
        rows.append(arr)
        
    print(tabulate(rows, headers=headers, tablefmt='simple', floatfmt=',.2f'))
        