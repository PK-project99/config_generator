# Network Config Generator

A Python script that automatically generates Cisco router configurations from a CSV file using Jinja2 templates.

## What it does
- Reads device data from a CSV file (hostname, IP, subnet mask, VLAN)
- Uses a Jinja2 template to generate configs for each device
- Saves each config as a separate `.txt` file ready for deployment
- Add a new row to the CSV and a new config is generated automatically — no code changes needed

## How to run

Install the required library:
```
pip install jinja2
```

Run the script:
```
python config_generator.py
```

## Sample output

A separate config file is generated for each device in the CSV:

```
hostname Router1
!
interface GigabitEthernet0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
!
vlan 10
!
end
```
![Output](Screenshot.png)




## Files
- `config_generator.py` — main script
- `devices.csv` — device data (edit this to add more devices)
- `router_template.j2` — Jinja2 config template

## Concepts used
- CSV file reading with `csv.DictReader`
- Jinja2 templating
- Writing output to files
- Separating data from logic
