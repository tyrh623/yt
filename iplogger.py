import requests
from dhooks import Webhook, Embed
from datetime import datetime

# Replace with your actual webhook URL
hook = Webhook("https://discord.com/api/webhooks/1436695377846992999/C7WZCMuZKkB2QmLNdGoXu78XC3sonEqTZeErRTceMlBv9b6lrPPbTyJIWZvsjzAGfOUt")

# Get the current time and the public IP
time = datetime.now().strftime("%H:%M %p")  
ip = requests.get('https://api.ipify.org/').text

# Make the API request to ipinfo.io for geolocation data
try:
    r = requests.get(f'http://ipinfo.io/{ip}/json')
    geo = r.json()

    if 'error' in geo:
        print(f"Error: {geo['error']}")
        geo = {}

except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
    geo = {}

# Create the Discord embed
embed = Embed(title="IP Information", description=f"Details for IP: {ip}", color=0x3498db)

# Fields with format Field || value ||
fields = [
    {'name': 'IP', 'value': f"IP || {geo.get('ip', 'N/A')} ||"},
    {'name': 'City', 'value': f"City || {geo.get('city', 'N/A')} ||"},
    {'name': 'IP Name', 'value': f"IP Name || {geo.get('hostname', 'N/A')} ||"},
    {'name': 'IP Type', 'value': f"IP Type || {geo.get('org', 'N/A').split(' ')[0]} ||"},
    {'name': 'Continent', 'value': f"Continent || {geo.get('country', 'N/A')} ||"},
    {'name': 'Longitude', 'value': f"Longitude || {geo.get('loc', '').split(',')[1] if geo.get('loc') else 'N/A'} ||"},
    {'name': 'Status', 'value': "Status || Success ||"},
    {'name': 'ISP', 'value': f"ISP || {geo.get('org', 'N/A')} ||"},
    {'name': 'Org', 'value': f"Org || {geo.get('org', 'N/A')} ||"},
    {'name': 'Country', 'value': f"Country || {geo.get('country', 'N/A')} ||"},
    {'name': 'Region', 'value': f"Region || {geo.get('region', 'N/A')} ||"},
    {'name': 'VPN', 'value': f"VPN || {'Yes' if 'VPN' in geo.get('org', '') else 'No'} ||"}
]

# Add fields to the embed
for field in fields:
    if field['value'] != 'N/A':
        embed.add_field(name=field['name'], value=field['value'], inline=True)

# Send the embed to Discord
try:
    hook.send(embed=embed)
except Exception as e:
    print(f"Failed to send webhook: {e}")
