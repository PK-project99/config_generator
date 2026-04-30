import csv
from jinja2 import Environment, FileSystemLoader


env = Environment(loader=FileSystemLoader('.'))
template = env.get_template('router_template.j2')


with open('device.csv', 'r') as f:
    reader = csv.DictReader(f)

    for row in reader:
        config=template.render(
            hostname = row['hostname'],
            ip_address = row['ip_address'],
            subnet_mask = row['subnet_mask'],
            vlan=row['vlan']

        )

        filename = f"{row['hostname']}_config.txt"
        with open(filename,'w')  as config_file:
            config_file.write(config)
        
        print(f"Generated config for {row['hostname']}")


