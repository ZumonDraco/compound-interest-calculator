import json
import os


def create_folder_if_not_exists(folder_name): # not necesary for this proyect but useful if need be in others
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

# function to save all data calculated in json format
def export_to_json(data, filename):
    create_folder_if_not_exists('data/')
    path = os.path.join('data/', filename + '.json')
    with open(path,"w") as f:
        json.dump(data,f,indent=4)
    print(f'File saved in: {path}')
    
# function to use the data stored in previous iterations  
def import_to_json(filename):
    path = os.path.join('data/', filename + '.json')
    
    with open(path, "r") as f:
        return json.load(f)
    