import yaml
with open("data.yaml", encoding="utf-8") as f:
    data = yaml.safe_load(f)

print(data)



def convert_yaml_to_dict(yaml_string):
    '''
    [
    {"NassorM1997": {"name": "Nassor Malouf", "address": "17 Princess Ave", "birthday": "1997-03-21"}}
    ,
    {"NassorM1997": {"name": "Nassor Malouf", "address": "17 Princess Ave", "birthday": "1997-03-21"}}
    ]
    '''
    data  = yaml_string
    contacts = []
    for key, value in data.items():
        contact = {key: value}
        contacts.append(contact)
    return contacts

print(convert_yaml_to_dict(data))