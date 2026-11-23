# Erstellt mit python 3.9.7
# Danke an https://github.com/SomethingWithComputers/pixoo er hat eine Library für das Pixoo64 Display geschrieben
from local_pixoo import  Pixoo
import time
import requests
import api_key
import local_ip


print(api_key.API_KEY)
print(local_ip.Local_ip)

import paho.mqtt.client as mqtt
import json


def on_connect_venus(client, userdata, flags, rc):
    print("Connected with Venus result code " + str(rc))

def on_message_venus(client, userdata, message):
    global venus_soc, venus_soc_timestamp
    global venus_current, venus_current_timestamp
    global venus_ac_from_grid

    print("venus message topic=",message.topic)
    print("venus message received [" ,str(message.payload.decode("utf-8")), ']')

    try:
        if ('N/c0619ab0909d/system/0/Dc/Battery/Soc') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                if 'value' in k:
                    venus_soc = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren
                    print('venus_soc:', venus_soc)
                    #now_time = time.strptime((str(time.localtime().tm_hour)+":"+str(time.localtime().tm_min)),"%H:%M")
                    venus_soc_timestamp = time.time()
    except:
        print('Mist 1')
        pass
    try:
        if ('N/c0619ab0909d/system/0/Dc/Battery/Current') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                if 'value' in k:
                    venus_current = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren
                    print('venus_current:', venus_current)
                    venus_current_timestamp = time.time()
    except:
        print('Mist 2')
        pass


    try:
        if ('N/c0619ab0909d/grid/40/Ac/Power') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                
                if 'value' in k:
                    venus_ac_from_grid = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren

    except:
        print('Mist 3')
        pass

##client_venus.subscribe('N/c0619ab0909d/pvinverter/41/Ac/Power')  # PV Leistung Growatt
##client_venus.subscribe('N/c0619ab0909d/solarcharger/274/Pv/0/P')  # PV Leistung Growatt
##Power_Growatt     = 0.0
##Power_MPPTRS0     = 0.0
    global Power_Growatt, Power_MPPTRS0 , Power_MPPTRS1
    try:
        if ('N/c0619ab0909d/pvinverter/41/Ac/Power') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                
                if 'value' in k:
                    Power_Growatt = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren

    except:
        print('Mist Power_Growatt')
        pass

    try:
        if ('N/c0619ab0909d/solarcharger/274/Pv/0/P') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                
                if 'value' in k:
                    Power_MPPTRS0 = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren

    except:
        print('Mist Power_MPPTRS0')
        pass

    try:
        if ('N/c0619ab0909d/solarcharger/274/Pv/1/P') in message.topic:
            data_dict = json.loads(message.payload.decode("utf-8"))  # JSON-Daten in ein Python-Wörterbuch umwandeln
            for k, v in data_dict.items():
                
                if 'value' in k:
                    Power_MPPTRS1 = data_dict["value"]  # Die Ganzzahl aus dem Wörterbuch extrahieren

    except:
        print('Mist Power_MPPTRS1')
        pass






def on_log_venus(client, userdata, level, buf):
    pass






def on_connect_ww(client, userdata, flags, rc):
    pass

##def on_message_ww(client, userdata, message):
##    global WarmWasserTemperatur
##    if True:
##        payloadjson = str(message.payload.decode("utf-8"))
##        payloadjsonLoad = json.loads(payloadjson)
##        #{'Time': '2023-11-09T00:04:57', 'DS18B20-1': {'Id': '00000609DB72', 'Temperature': 41.7}, 'DS18B20-2': {'Id': '03109779AE9E', 'Temperature': 18.6}, 'DS18B20-3': {'Id': '0310977965C2', 'Temperature': 18.5}, 'TempUnit': 'C'}
##        try:
##            WarmWasserTemperatur = str(((payloadjsonLoad['DS18B20-1']['Temperature'])))
##        except:
##            print('JSONLOADERROR: ' ,payloadjsonLoad)
##            pass
##        
##        return 
def on_message_ww(client, userdata, message):
    global WarmWasserTemperatur, Aussentemperatur, TibberTotalPrice
    global brauchwasser_wp_power, TibberEntscheidungsBrain_Ergebnis
    global TibberEntscheidungsBrain_timestamp


    global jeisha_main_Heatpump_State, jeisha_main_Compressor_Freq, jeisha_main_Heat_Power_Consumption, jeisha_main_Main_Outlet_Temp
    global jeisha_stat_read_timeouts, jeisha_stat_total_reads

    print("jeisha message topic=",message.topic)
    print("jeisha message received [" ,str(message.payload.decode("utf-8")), ']')


    heisha_monitor = '''

    Heisha monitor
    http://192.168.178.96/

    Wifi signal: 80%
    Memory free: 67%
    Correct received data: 100%
    MQTT reconnects: 7
    Uptime: 8 days 16 hours 29 minutes 26 seconds
    Current heatpump values
    Topic	Name	Value	Description
    TOP0	Heatpump_State	0	Off
    TOP1	Pump_Flow	0.13	l/min
    TOP2	Force_DHW_State	0	Disabled
    TOP3	Quiet_Mode_Schedule	1	Enabled
    TOP4	Operating_Mode_State	0	Heat
    TOP5	Main_Inlet_Temp	27.5	°C
    TOP6	Main_Outlet_Temp	28	°C
    TOP7	Main_Target_Temp	26	°C
    TOP8	Compressor_Freq	0	Hz
    TOP9	DHW_Target_Temp	52	°C
    TOP10	DHW_Temp	-128	°C
    TOP11	Operations_Hours	7488	hours
    TOP12	Operations_Counter	7941	count
    TOP13	Main_Schedule_State	1	Enabled
    TOP14	Outside_Temp	8	°C
    TOP15	Heat_Power_Production	0	Watt
    TOP16	Heat_Power_Consumption	0	Watt
    TOP17	Powerful_Mode_Time	0	Off
    TOP18	Quiet_Mode_Level	0	Off
    TOP19	Holiday_Mode_State	0	Off
    TOP20	ThreeWay_Valve_State	0	Room
    TOP21	Outside_Pipe_Temp	8	°C
    TOP22	DHW_Heat_Delta	-8	K
    TOP23	Heat_Delta	3	K
    TOP24	Cool_Delta	5	K
    TOP25	DHW_Holiday_Shift_Temp	-15	K
    TOP26	Defrosting_State	0	Disabled
    TOP27	Z1_Heat_Request_Temp	1	°C
    TOP28	Z1_Cool_Request_Temp	0	°C
    TOP29	Z1_Heat_Curve_Target_High_Temp	35	°C
    TOP30	Z1_Heat_Curve_Target_Low_Temp	24	°C
    TOP31	Z1_Heat_Curve_Outside_High_Temp	10	°C
    TOP32	Z1_Heat_Curve_Outside_Low_Temp	-20	°C
    TOP33	Room_Thermostat_Temp	24	°C
    TOP34	Z2_Heat_Request_Temp	1	°C
    TOP35	Z2_Cool_Request_Temp	0	°C
    TOP36	Z1_Water_Temp	24	°C
    TOP37	Z2_Water_Temp	24	°C
    TOP38	Cool_Power_Production	0	Watt
    TOP39	Cool_Power_Consumption	0	Watt
    TOP40	DHW_Power_Production	0	Watt
    TOP41	DHW_Power_Consumption	0	Watt
    TOP42	Z1_Water_Target_Temp	26	°C
    TOP43	Z2_Water_Target_Temp	32	°C
    TOP44	Error	No error	Error
    TOP45	Room_Holiday_Shift_Temp	-15	K
    TOP46	Buffer_Temp	20	°C
    TOP47	Solar_Temp	-78	°C
    TOP48	Pool_Temp	-78	°C
    TOP49	Main_Hex_Outlet_Temp	27	°C
    TOP50	Discharge_Temp	14	°C
    TOP51	Inside_Pipe_Temp	26	°C
    TOP52	Defrost_Temp	0	°C
    TOP53	Eva_Outlet_Temp	10	°C
    TOP54	Bypass_Outlet_Temp	0	°C
    TOP55	Ipm_Temp	11	°C
    TOP56	Z1_Temp	24	°C
    TOP57	Z2_Temp	24	°C
    TOP58	DHW_Heater_State	0	Blocked
    TOP59	Room_Heater_State	0	Blocked
    TOP60	Internal_Heater_State	0	Inactive
    TOP61	External_Heater_State	0	Inactive
    TOP62	Fan1_Motor_Speed	0	r/min
    TOP63	Fan2_Motor_Speed	0	r/min
    TOP64	High_Pressure	10.2	Kgf/cm2
    TOP65	Pump_Speed	0	r/min
    TOP66	Low_Pressure	0	Kgf/cm2
    TOP67	Compressor_Current	0	Ampere
    TOP68	Force_Heater_State	0	Inactive
    TOP69	Sterilization_State	0	Inactive
    TOP70	Sterilization_Temp	65	°C
    TOP71	Sterilization_Max_Time	10	Minutes
    TOP72	Z1_Cool_Curve_Target_High_Temp	15	°C
    TOP73	Z1_Cool_Curve_Target_Low_Temp	10	°C
    TOP74	Z1_Cool_Curve_Outside_High_Temp	30	°C
    TOP75	Z1_Cool_Curve_Outside_Low_Temp	20	°C
    TOP76	Heating_Mode	0	Comp. Curve
    TOP77	Heating_Off_Outdoor_Temp	15	°C
    TOP78	Heater_On_Outdoor_Temp	-7	°C
    TOP79	Heat_To_Cool_Temp	15	°C
    TOP80	Cool_To_Heat_Temp	10	°C
    TOP81	Cooling_Mode	0	Comp. Curve
    TOP82	Z2_Heat_Curve_Target_High_Temp	42	°C
    TOP83	Z2_Heat_Curve_Target_Low_Temp	29	°C
    TOP84	Z2_Heat_Curve_Outside_High_Temp	10	°C
    TOP85	Z2_Heat_Curve_Outside_Low_Temp	-10	°C
    TOP86	Z2_Cool_Curve_Target_High_Temp	15	°C
    TOP87	Z2_Cool_Curve_Target_Low_Temp	10	°C
    TOP88	Z2_Cool_Curve_Outside_High_Temp	30	°C
    TOP89	Z2_Cool_Curve_Outside_Low_Temp	20	°C
    TOP90	Room_Heater_Operations_Hours	2	hours
    TOP91	DHW_Heater_Operations_Hours	0	hours
    TOP92	Heat_Pump_Model	62 D2 0B 43 54 42 D2 0C 46 55	Model
    TOP93	Pump_Duty	0	Duty
    TOP94	Zones_State	2	Zone1 and zone2 active
    TOP95	Max_Pump_Duty	64	Duty
    TOP96	Heater_Delay_Time	30	Minutes
    TOP97	Heater_Start_Delta	-5	K
    TOP98	Heater_Stop_Delta	-2	K
    TOP99	Buffer_Installed	0	Disabled
    TOP100	DHW_Installed	0	Disabled
    TOP101	Solar_Mode	0	Disabled
    TOP102	Solar_On_Delta	10	K
    TOP103	Solar_Off_Delta	5	K
    TOP104	Solar_Frost_Protection	5	°C
    TOP105	Solar_High_Limit	80	°C
    TOP106	Pump_Flowrate_Mode	0	DeltaT
    TOP107	Liquid_Type	0	Water
    TOP108	Alt_External_Sensor	0	Disabled
    TOP109	Anti_Freeze_Mode	1	Enabled
    TOP110	Optional_PCB	1	Enabled
    TOP111	Z1_Sensor_Settings	0	Water Temperature
    TOP112	Z2_Sensor_Settings	0	Water Temperature
    TOP113	Buffer_Tank_Delta	2	K
    TOP114	External_Pad_Heater	1	Type-A
    TOP115	Water_Pressure	-0.02	Bar
    TOP116	Second_Inlet_Temp	-128	°C
    TOP117	Economizer_Outlet_Temp	-128	°C
    TOP118	Second_Room_Thermostat_Temp	-128	°C
    TOP119	External_Control	0	Disabled
    TOP120	External_Heat_Cool_Control	0	Disabled
    TOP121	External_Error_Signal	0	Disabled
    TOP122	External_Compressor_Control	0	Disabled
    TOP123	Z2_Pump_State	0	Off
    TOP124	Z1_Pump_State	0	Off
    TOP125	TwoWay_Valve_State	0	Cool
    TOP126	ThreeWay_Valve_State2	0	Room
    TOP127	Z1_Valve_PID	0	%
    TOP128	Z2_Valve_PID	0	%
    TOP129	Bivalent_Control	0	Disabled
    TOP130	Bivalent_Mode	0	Alternative
    TOP131	Bivalent_Start_Temp	-5	°C
    TOP132	Bivalent_Advanced_Heat	0	Disabled
    TOP133	Bivalent_Advanced_DHW	0	Disabled
    TOP134	Bivalent_Advanced_Start_Temp	-8	°C
    TOP135	Bivalent_Advanced_Stop_Temp	-2	°C
    TOP136	Bivalent_Advanced_Start_Delay	30	Minutes
    TOP137	Bivalent_Advanced_Stop_Delay	30	Minutes
    TOP138	Bivalent_Advanced_DHW_Delay	30	Minutes

'''




    
    try:
        if message.topic == "jeisha/main/Heatpump_State":
            jeisha_main_Heatpump_State = int(message.payload.decode("utf-8"))
    except:
        pass
    try:
        if message.topic == "jeisha/main/Compressor_Freq":
            jeisha_main_Compressor_Freq = int(message.payload.decode("utf-8"))
    except:
        pass
    try:
        if message.topic == "jeisha/main/Heat_Power_Consumption":
            jeisha_main_Heat_Power_Consumption = int(message.payload.decode("utf-8"))
            print(message.topic + ' | '+ message.payload)
    except:
        pass
    try:
        if message.topic == "jeisha/main/Main_Outlet_Temp":
            jeisha_main_Main_Outlet_Temp = float(message.payload.decode("utf-8"))
    except:
        pass


    try:
        if ('jeisha/stats') in message.topic:
            #print('receive jeisha/stats: ' + message.payload.decode('utf-8'))
            try:
                payload = message.payload.decode("utf-8")
                data = json.loads(payload)

                jeisha_stat_read_timeouts = data.get("timeout reads", 0)
                jeisha_stat_total_reads = data.get("total reads", 0)
                
                if jeisha_stat_read_timeouts > 0:
                    print(f"⚠️  Achtung: {jeisha_stat_read_timeouts} Timeout-Fehler beim Lesen!")
                    print(f"Zur Info: {jeisha_stat_total_reads} total_reads.")
                else:
                    print(f"✅ Keine Read Timeouts ({jeisha_stat_read_timeouts}) alles ok.")
                    print(f"Zur Info HeishaMon: {jeisha_stat_total_reads} total_reads.")
            except json.JSONDecodeError:
                print("❌ Ungültiges JSON empfangen.")
            except Exception as e:
                print(f"❗ Fehler beim Verarbeiten der Nachrichten, bitte HeishaMon rebooten und ggf. JEISHA selbst kurz stromlose machen. {e}")

    except:
        pass            



    try:
        if 'esp32c3/tibber/response' in message.topic:
            # JSON-String in ein Python Dictionary umwandeln
            data = json.loads(str(message.payload.decode("utf-8")))

            # Den aktuellen Gesamtpreis auslesen
            TibberTotalPrice = data["data"]["viewer"]["homes"][0]["currentSubscription"]["priceInfo"]["current"]["total"]


            return
    except:
        pass


    try:

        if 'python/TibberEntscheidungsBrain/Ergebnis' in message.topic:
            TibberEntscheidungsBrain_Ergebnis = str(message.payload.decode("utf-8"))
            TibberEntscheidungsBrain_timestamp = time.time()

    except:
        pass



    try:
        if 'tele/brauchwasser_wp/SENSOR' in message.topic:

            # JSON-Datensatz in ein Python-Dictionary konvertieren
            data_dict = json.loads(str(message.payload.decode("utf-8")))

            # Extrahieren Sie den Wert der Leistung
            power_value = data_dict.get('ENERGY', {}).get('Power')

            # Drucken Sie den extrahierten Wert
            print('Power:', power_value)

            brauchwasser_wp_power = power_value
    except:
        pass
    
 
    try:
        payloadjson = str(message.payload.decode("utf-8"))
        payloadjsonLoad = json.loads(payloadjson)

        for sensor in payloadjsonLoad:
            if 'DS18B20' in sensor :
                sensor_id = str(((payloadjsonLoad[sensor]['Id'])))
                sensor_value = str(((payloadjsonLoad[sensor]['Temperature'])))

                if '00000132F2CB' in sensor_id:
                    Aussentemperatur = sensor_value

                if '00000609DB72' in sensor_id:
                    WarmWasserTemperatur = sensor_value
                 
       
        return
    except:
        pass




def on_log_ww(client, userdata, level, buf):
    pass











# Funktion um den Strompreis von Tibber abzufragen und auf dem Pixoo64 Display anzuzeigen
def pixoo_tibber():


    global venus_soc, now_time, venus_soc_timestamp
    global venus_current, venus_current_timestamp
    global venus_ac_from_grid
    global WarmWasserTemperatur
    global TibberTotalPrice
    global Power_Growatt, Power_MPPTRS0 , Power_MPPTRS1
    global jeisha_main_Heatpump_State, jeisha_main_Compressor_Freq, jeisha_main_Heat_Power_Consumption, jeisha_main_Main_Outlet_Temp
    
##    
##    # Setzte die Api URL
##    url = "https://api.tibber.com/v1-beta/gql"
##
##    # Setze die Abfrage
##    query = """
##    {
##    viewer {
##        homes {
##        currentSubscription {
##            priceInfo {
##            current {
##                total
##                energy
##                tax
##                startsAt
##            }
##            }
##        }
##        }
##    }
##    }
##    """
##
##    # Trage hier deine  Authentifizierung ein
##    headers = {
##        "Authorization": 'Bearer ' + api_key.API_KEY,
##        "Content-Type": "application/json",
##    }
##
##    # Setze die Abfrage
##    data = {"query": query}
##
##    # Sende die Abfrage
##    response = requests.post(url, json=data, headers=headers)
##
##    # Drucke die Antwort
##    print(response.json())
##
##    # Schreibe die Antwort in eine Variable
##    response_data = response.json()
##
##    # Bilde den Strompreis aus der Antwort
##    homes = response_data["data"]["viewer"]["homes"]
##    total_price = None
##    for home in homes:
##        if home.get("currentSubscription") is not None:
##            total_price = home["currentSubscription"]["priceInfo"]["current"]["total"]
##            break
##    if total_price is None:
##        print("No current subscription found.")
##    else:
##        print("Total price:", total_price)


    try:
        total_price = float(TibberTotalPrice)
    except:
        total_price = 0.99

        
    # Drucke den Strompreis
    print(total_price)

    pix = Pixoo(local_ip.Local_ip, 64, True)

    # Zeige aktuelle Uhrzeit und gebe sie im deutschen Format aus
    now = time.localtime()
    print(time.strftime('%H:%M:%S', now))

    # Setze den Hintergrund auf schwarz    
    pix.fill((0, 0, 0))
##    # Bestimme das Hintergrundbild
##    # Ist der total_price kleiner als 0,3 dann zeige grüne Ampel
##    if total_price < 0.3:
##        pix.draw_image('images/ampel_gruen.png')
##    # Ist der total_price größer als 0,3 und kleiner als 0,4 dann zeige gelbe Ampel
##    elif total_price > 0.3 and total_price < 0.4:
##        pix.draw_image('images/ampel_gelb.png')
##    # Ist der total_price größer als 0,4 dann zeige rote Ampel
##    elif total_price > 0.4:
##        pix.draw_image('images/ampel_rot.png')
    
    # Schreibe die Texte auf dem Display
##    pix.draw_text('Tibber', (3,  3), (  0,  150, 255))
##    pix.draw_text('Strompreis', (3,  9), (255,   0,  130))

#    pix.draw_text(time.strftime('%d.%m.%Y', now), (3,  3), (152,253,254))
    pix.draw_text(time.strftime('%d.%m.%y', now), (3,  3), (152,253,254))
    pix.draw_text(time.strftime('%H:%M', now)   , (44,  3), (252,153,254))


    pix.draw_text('Aussen'                 , (3,  9), (150,0,0))
    pix.draw_text(str(Aussentemperatur) + '\'C', (38,  9), (250,0,0))



    pix.draw_text('Grid'                    , (3,  15), (125,125,125))
    pix.draw_text(str(venus_ac_from_grid)   , (19,  15), (255,255,255))


    pix.draw_text('PV'                     , (3,  21), (125,75, 0))
    pix.draw_text(str(round(Power_Growatt + Power_MPPTRS0 + Power_MPPTRS1, 1) ) , (15,  21), (255,150, 0))


##    total_price = 0.242
##    pix.draw_text('SP:' + str(round(total_price*100,1)) , (3,  27), (0,255,0))
##
##    if 'laden' == TibberEntscheidungsBrain_Ergebnis.lower():
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (36,  27), (200,200,0))
##    elif 'off' == TibberEntscheidungsBrain_Ergebnis.lower():
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (39,  27), (100,100,100))
##    elif 'entladen' == TibberEntscheidungsBrain_Ergebnis.lower():
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (36,  27), (0,200,0))
##    elif 'warten' in TibberEntscheidungsBrain_Ergebnis.lower():
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (36,  27), (0,0,200))
##    elif 'low' in TibberEntscheidungsBrain_Ergebnis.lower():
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (36,  27), (0,150,80))
##    else:
##        pix.draw_text('' + str(TibberEntscheidungsBrain_Ergebnis) + '', (36,  27), (120,80,80))
##        pass


    pix.draw_text('Soc:' + str( round(venus_soc,1) ) + '%', (3,  33), (220,255,0))
    #pix.draw_text('Soc:' + str( round(95.99,1) ) + '%', (3,  33), (220,255,0))
    
    if venus_current < 0:
        ##venus_current = -55.55
        pix.draw_text('' + str(round(venus_current, 1)) + 'A', (40,  33), (220,0,0))
    else:
        pix.draw_text('' + str(round(venus_current, 1)) + 'A', (40,  33), (0,220,0))
    

    pix.draw_text('WWS'                            , (3,  39), (125,75,0))
    pix.draw_text(str(WarmWasserTemperatur) + '\'C', (15,  39), (250,155,0))

    pix.draw_text('' + str(brauchwasser_wp_power) + 'W', (46,  39), (250,155,150))


    

    if jeisha_main_Heatpump_State == 0:
        pix.draw_text('WP:' + 'O F F' , (3,  45), (250,0,22))
        pix.draw_text('HEAT:' + str(jeisha_main_Heat_Power_Consumption) , (3,  51), (70,0,2))
        pix.draw_text('OUTL:' + str(jeisha_main_Main_Outlet_Temp)        , (3,  57), (80,0,2))


    if jeisha_main_Heatpump_State == 1:
        pix.draw_text('COMP:' + str(jeisha_main_Compressor_Freq)         , (3,  45), (150,0,222))
        pix.draw_text('HEAT:' + str(jeisha_main_Heat_Power_Consumption) , (3,  51), (150,0,222))
        pix.draw_text('OUTL:' + str(jeisha_main_Main_Outlet_Temp)        , (3,  57), (150,0,222))


##    pix.draw_text('R' + str(jeisha_stat_total_reads%99) , (37,  45), (0,200,0))
##    pix.draw_text('T' + str(jeisha_stat_read_timeouts) , (51,  45), (255,0,0))


# jeisha_main_Heatpump_State
# jeisha_main_Compressor_Freq
# jeisha_main_Heat_Power_Consumption
# jeisha_main_Main_Outlet_Temp



    



##    pix.draw_text('Preis',         (3, 50), (252,   253,   254))
##    pix.draw_text('inkl. Abgaben', (3, 56), (252,   253,   254))
    # Zeige die Texte auf dem Display
    pix.push()
    
    # Schreibe die Laufschrift auf dem Display                                      Pos          Color           Font Breite    speed
    #pix.send_text( '    Jede Stunde wird der Preis angepasst                    ' , (0, 32), (  0,   255, 0), 0,   2,   46,      15)

    # Setze den Hintergrund auf schwarz    
    pix.fill((0, 0, 0))
    # Bestimme das Hintergrundbild
    # Ist der total_price kleiner als 0,3 dann zeige grüne Ampel
##    if total_price < 0.3:
##        pix.draw_image('images/ampel_gruen.png')
##    # Ist der total_price größer als 0,3 und kleiner als 0,4 dann zeige gelbe Ampel
##    elif total_price > 0.3 and total_price < 0.4:
##        pix.draw_image('images/ampel_gelb.png')
##    # Ist der total_price größer als 0,4 dann zeige rote Ampel
##    elif total_price > 0.4:
##        pix.draw_image('images/ampel_rot.png')


    #pix.push()

    # Starte die Funktion erneut

    return



########################################################################################################################
########################################################################################################################
########################################################################################################################
######    MAIN     #####################################################################################################
########################################################################################################################
########################################################################################################################
########################################################################################################################


client_driveloc = mqtt.Client()
client_driveloc.on_connect=on_connect_ww
client_driveloc.on_message=on_message_ww 
client_driveloc.on_log=on_log_ww
client_driveloc.connect("192.168.178.41", 1883, 60)
client_driveloc.subscribe('tele/warmwasser/SENSOR')
client_driveloc.subscribe('tele/tasmota_esp32c3_heizung/SENSOR')

client_driveloc.subscribe('esp32c3/tibber/response')
client_driveloc.subscribe('tele/brauchwasser_wp/SENSOR')
client_driveloc.subscribe('python/TibberEntscheidungsBrain/Ergebnis')




#client_driveloc.subscribe('python/+')
client_driveloc.loop_start()
WarmWasserTemperatur = 'init'
Aussentemperatur     = 'init'
TibberTotalPrice     = 0.99

brauchwasser_wp_power = 0.0
TibberEntscheidungsBrain_Ergebnis = 'OFF'
TibberEntscheidungsBrain_timestamp = 0.0 #  = time.time()
jeisha_main_Heatpump_State = 0
jeisha_main_Compressor_Freq = 0
jeisha_main_Heat_Power_Consumption = 0
jeisha_main_Main_Outlet_Temp = 0
jeisha_stat_read_timeouts = 0
jeisha_stat_total_reads = 0



client_venus = mqtt.Client()
client_venus.on_connect = on_connect_venus
client_venus.on_message = on_message_venus       #attach function to callback
client_venus.on_log = on_log_venus
client_venus.connect("192.168.178.57", 1883, 60)
#client_venus.subscribe('N/c0619ab0909d/system/0/Dc/Battery/Soc')    # State of Charge abfragen
client_venus.loop_start()

venus_soc = 0
venus_soc_timestamp = 0
venus_current = 0
venus_current_timestamp = 0
venus_ac_from_grid = 0

#global Power_Growatt, Power_MPPTRS0 , Power_MPPTRS1
Power_Growatt     = 0.0
Power_MPPTRS0     = 0.0
Power_MPPTRS1     = 0.0
client_venus.subscribe('N/c0619ab0909d/pvinverter/41/Ac/Power')  # PV Leistung Growatt
client_venus.subscribe('N/c0619ab0909d/solarcharger/274/Pv/0/P')  # PV Leistung MPPTRS0
client_venus.subscribe('N/c0619ab0909d/solarcharger/274/Pv/1/P')  # PV Leistung MPPTRS1



systemtime_lz_senden = time.time() + 0
lz_sendinterval = 10.0


start_time = time.time()  # Speichere den Startzeitpunkt
timeout = 15 * 60  # 15 Minuten in Sekunden

# Einmalig nur ausführen
entlade_schwellwert_ausgefuehrt = 0

while True:

    current_time = time.time()
    elapsed_time = current_time - start_time

    if elapsed_time >= timeout:
        print("Das Skript hat die maximale Laufzeit von 15 Minuten erreicht und wird jetzt beendet.")
        sys.exit()  # Beendet das Programm, Always Up wird es nachstarten, so bleibt nichts mehr hängen




    time.sleep(0.499)

    if (time.time() >= systemtime_lz_senden):

        # wenn der Timestamp älter ist als 20 Sekunden            
        if (TibberEntscheidungsBrain_timestamp + lz_sendinterval*2) < time.time():
            
            TibberEntscheidungsBrain_Ergebnis = 'OFF'
            print('TibberEntscheidungsBrain_Ergebnis ist veraltet.')


##            # Einmalig nur ausführen
##            # Voll aufladen AUSschalten und somit das ENTladen zulassen bis auf 10% herunter
##            if (entlade_schwellwert_ausgefuehrt == 0):
##                # Voll aufladen Ausschalten
##                client_venus.publish('W/c0619ab0909d/settings/0/Settings/CGwacs/BatteryLife/Schedule/Charge/0/Day', '{\"value\": -7}')
##                # Entladen erlauben, starten
##                client_venus.publish('W/c0619ab0909d/settings/0/Settings/CGwacs/BatteryLife/MinimumSocLimit', '{\"value\": 11}')
##                entlade_schwellwert_ausgefuehrt = 1
##            

        # MQTT Lebenszeichen muss aller paar Sekunden gesendet werden sonst leg sich victron wieder schlafen!
        client_venus.publish('R/c0619ab0909d/system/0/Serial', '')


        systemtime_lz_senden = time.time() + lz_sendinterval

        # muss aller paar Sekunden gezielt abgefragt werden
        client_venus.subscribe('N/c0619ab0909d/system/0/Dc/Battery/Soc')    # State of Charge abfragen
        #print('venus last read: ',  time.time() - venus_soc_timestamp)


        client_venus.subscribe('N/c0619ab0909d/system/0/Dc/Battery/Current')  # Batterie Strom abfragen
        client_venus.subscribe('N/c0619ab0909d/grid/40/Ac/Power')  # AC Strom abfragen

##        client_venus.subscribe('N/c0619ab0909d/pvinverter/41/Ac/Power')  # PV Leistung Growatt
##        client_venus.subscribe('N/c0619ab0909d/solarcharger/274/Pv/0/P')  # PV Leistung MPPTRS0
##        client_venus.subscribe('N/c0619ab0909d/solarcharger/274/Pv/1/P')  # PV Leistung MPPTRS1


        


        #time.sleep(0.5)
        client_driveloc.subscribe("jeisha/main/Heatpump_State")
        #time.sleep(0.5)
        client_driveloc.subscribe("jeisha/main/Compressor_Freq")
        #time.sleep(0.5)
        client_driveloc.subscribe("jeisha/main/Heat_Power_Consumption")
        #time.sleep(0.5)
        client_driveloc.subscribe("jeisha/main/Main_Outlet_Temp")
        #time.sleep(0.5)
        client_driveloc.subscribe("jeisha/stats")
        #time.sleep(0.5)

        import traceback

        try:
            pixoo_tibber()
        except Exception as e:
            print(f"Ein Fehler ist aufgetreten: {e}")
            traceback.print_exc()  # Gibt den gesamten Traceback aus

