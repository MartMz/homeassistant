from string import Template

# Sensordaten mit zugehörigem Raum
# AuGarage_Position
# UG_GarTorPosition
# EG_Treppenh_FensterR -> hmip_srh_0007e0c99d4afb
# OG_Treppenh_FensterR -> hmip_srh_0007e0c99d4852
# UG_Keller_Fenster    -> hmip_srh_0007e0c99d4851
# OG_Buero_Ost_FensterR -> hmip_srh_0007E0C99D4853
sensor_data = [
    {"sensor": "sensor.UG_Fe_Zi_Ost_Heizraum", "raum": "Heizraum", "stockwerk": "UG", "status": 3},
    {"sensor": "sensor.UG_Fe_Zi_Sued_Waschk", "raum": "Waschküche", "stockwerk": "UG", "status": 3},
    {"sensor": "sensor.hmip_srh_0007e0c99d4851", "raum": "Waschküche", "stockwerk": "UG", "status": 3},
    {"sensor": "sensor.hmip_srh_0007e0c99d4afb", "raum": "Treppenhaus", "stockwerk": "EG", "status": 3},
    {"sensor": "sensor.hmip_srh_0007e0c99d4852", "raum": "Treppenhaus", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_Bad_FensterL", "raum": "Bad", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_BaTuer_WoZi_Balkontuer", "raum": "Wohnzimmer/Balkon", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.hmip_srh_0007E0C99D4853", "raum": "Büro (Ost)", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_Fe_Kueche_Nord", "raum": "Küche", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_Fe_Zi_SuedOst_Buero_Sued", "raum": "Büro/Balkon", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_FeWe_EssZi", "raum": "Esszimmer(West)", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.OG_SchZi_FensterOst", "raum": "Schlafzimmer", "stockwerk": "OG", "status": 3},
    {"sensor": "sensor.DG_Bad_FensterR", "raum": "Bad", "stockwerk": "DG", "status": 3},
    {"sensor": "sensor.DG_Fe_KiZi_Ost_Jannik", "raum": "Jannik (Ost)", "stockwerk": "DG", "status": 3},
    {"sensor": "sensor.DG_Fe_KiZi_West_Niklas", "raum": "Niklas (west)", "stockwerk": "DG", "status": 3},
    {"sensor": "binary_sensor.DG_DaFe_KiZi_Ost_Jannik", "raum": "Jannik (DF)", "stockwerk": "DG", "status": 2},
    {"sensor": "binary_sensor.DG_DaFe_KiZi_West_Niklas", "raum": "Niklas (DF)", "stockwerk": "DG", "status": 2},
    {"sensor": "binary_sensor.DG_DaFe_Trempel", "raum": "Trempel", "stockwerk": "DG", "status": 2}
]

# Template für jede Karte
template_text = """
type: custom:mushroom-template-card
entity: $sensor
primary: |
  {% set s = states('$sensor') %}
  {% if s in ['closed', 'tilted', 'open'] %}
    $raum
  {% else %}
    Unbekannt
  {% endif %}
secondary: |
  {% set s = states('$sensor') %}
  {% if s == 'closed' %}
    geschlossen
  {% elif s == 'tilted' %}
    gekippt
  {% elif s == 'open' %}
    offen
  {% else %}
    Zustand: {{ s }}
  {% endif %}
icon: |
  {% set s = states('$sensor') %}
  {% if s == 'closed' %}
    mdi:window-closed
  {% elif s == 'tilted' %}
    mdi:window-open-variant
  {% elif s == 'open' %}
    mdi:window-open
  {% else %}
    mdi:help-circle
  {% endif %}
icon_color: |
  {% set s = states('$sensor') %}
  {% if s == 'closed' %}
    green
  {% elif s == 'tilted' %}
    yellow
  {% elif s == 'open' %}
    red
  {% else %}
    grey
  {% endif %}
tap_action:
  action: more-info
"""

template_text_binary = """
type: custom:mushroom-template-card
entity: $sensor
primary: |
  {% set s = states('$sensor') %}
  {% if s in ['on', 'open'] %}
    $raum
  {% else %}
    $raum
  {% endif %}
secondary: |
  {% set s = states('$sensor') %}
  {% if s in ['on', 'open'] %}
    offen
  {% elif s in ['off', 'closed'] %}
    geschlossen
  {% else %}
    Zustand: {{ s }}
  {% endif %}
icon: |
  {% set s = states('$sensor') %}
  {% if s in ['on', 'open'] %}
    mdi:window-open
  {% elif s in ['off', 'closed'] %}
    mdi:window-closed
  {% else %}
    mdi:help-circle
  {% endif %}
icon_color: |
  {% set s = states('$sensor') %}
  {% if s in ['on', 'open'] %}
    red
  {% elif s in ['off', 'closed'] %}
    green
  {% else %}
    grey
  {% endif %}
tap_action:
  action: more-info
"""

template = Template(template_text)
template_binary = Template(template_text_binary)

# Alle YAML-Abschnitte generieren
output = ""
for entry in sensor_data:
    if entry["status"] == 2:
        output += template_binary.substitute(sensor=entry["sensor"], raum=entry["raum"]) + "\n\n"
    if entry["status"] == 3:
        output += template.substitute(sensor=entry["sensor"], raum=entry["raum"]) + "\n\n"

# Ausgabe in Datei schreiben (optional)
with open("fensterkarten.yaml", "w", encoding="utf-8") as f:
    f.write(output)

# Ausgabe auch in Konsole
print(output)
