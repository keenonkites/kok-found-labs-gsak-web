# read_file_lines.py
import re
import csv
import pprint
import copy

# Specify the file name
filename = "src-files/AdventureFinds-complete.txt"
filename_csv = "src-files/FoundLabs.csv"

fn_unmatched_txt = "dst-files/unmatched_from_txt.csv"
fn_unmatched_csv = "dst-files/unmatched_from_csv.csv"

# Open and read the file
with open(filename, 'r', encoding='utf-8') as file:
    lines = file.readlines()  # Reads all lines into a list

# Read the txt export from the webpage
# ------------------------------------
# Loop through each line
lab_stations = []

for i, line in enumerate(lines, start=0):
    actual_lab_station = {}

    # Strip newline characters for cleaner output
    # print(f"Line {i}: {line.strip()}")

    if re.match("^    Completed locations(.*)", line):
        match_completed_stations = re.match("^    Completed locations(.*)", line)
        # print(match_completed_stations.group(1))

        # We got to new Lab Cache, in case we have something to save, do it now
        # if actual_lab_station != {}:
        #     lab_stations.append(actual_lab_station)
       
        # get Lab Name (one line above)
        match_lab_name = re.match("^    (.*)", lines[i-1])
        if match_lab_name:
            actual_lab_name = match_lab_name.group(1)
        else:
            actual_lab_name = ""

    elif re.match("^  *", line) and re.match("^    Completed: (.*)", lines[i+2]):
        # Station Name
        match_station_name = re.match("^    (.*)", lines[i+1])
        if match_station_name:
            actual_station_name = match_station_name.group(1)
        else:
            actual_station_name = ""
        # Completion Date
        match_station_completed = re.match("^    Completed: (.*)", lines[i+2])
        if match_station_completed:
            actual_station_completed = match_station_completed.group(1)
        else:
            actual_station_completed = ""
        
        actual_lab_station = { 'lab_name': actual_lab_name,
                               'station_name': actual_station_name,
                               'station_completed': actual_station_completed }
        lab_stations.append(actual_lab_station)
        # print(f"  -> Found Lab Station: {actual_lab_station}")


# Read the CSV export from the db
# ------------------------------------
csvdata = []
with open(filename_csv, "r", encoding='iso8859-1') as csvfile:
    csvreader = csv.DictReader(csvfile)
    for row in csvreader:
        csvdata.append(dict(row))
        # print(f"found CSV Row: {dict(row)}")

# Everything read, print out stuff
# --------------------------------
print()
print(f"Anzahl gefundene Stationen im Text File: {len(lab_stations)}")
print(f"Anzahl gefundene Stationen im Text File: {len(csvdata)}")
print()
print(lab_stations[1])
print(csvdata[1])
print()

# 

# Now compare both lists with normal text matching
# ------------------------------------------------
lab_stations_nexttry = []
for i, actual_station in enumerate(lab_stations, start=0):

    compiled_regex = re.compile(r"^" + re.escape(actual_station['lab_name']) + " .* " + re.escape(actual_station['station_name']) + "$")

    for j, csv_row in enumerate(csvdata, start=0):

        matched_names = compiled_regex.match(csv_row['Waypoint Name'])
        if matched_names:
            if actual_station['station_completed'] == csv_row['Found by me']:
                pass
            else:
                print(f"{csv_row['Waypoint Name']} - DATE PROBLEM! {actual_station['station_completed']} against wrong {csv_row['Found by me']}")
            # delete that one and start with next
            del csvdata[j]
            break                
    # Else for inner loop and no break
    else:
        lab_stations_nexttry.append(actual_station)

print("After exakt matching we have following remainings:")  
print(f"lab_stations: {len(lab_stations_nexttry)}")
print(f"csv_data:     {len(csvdata)}")

print()
print(lab_stations_nexttry[1])
print(csvdata[1])
print()

lab_stations = copy.deepcopy(lab_stations_nexttry)

# Now compare both lists with ascii-fiddled text matching
# -------------------------------------------------------
lab_stations_nexttry = []
for i, actual_station in enumerate(lab_stations, start=0):

    # prepare ascii version (with wildcards) of the put together name
    # actual_lab_name_ascii = re.sub(r'(?:\s*\.\*\s*)+', '.*', re.escape(actual_station['lab_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))
    # actual_station_name_ascii = re.sub(r'(?:\s*\.\*\s*)+', '.*', re.escape(actual_station['station_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))
    actual_lab_name_ascii = re.sub(r'(?:\.\*\s*)+', '.*', re.escape(actual_station['lab_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))
    actual_station_name_ascii = re.sub(r'(?:\.\*\s*)+', '.*', re.escape(actual_station['station_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))

    fiddled_waypoint_name_ascii = f"{actual_lab_name_ascii} .* {actual_station_name_ascii}"

    compiled_regex = re.compile(r"^" + fiddled_waypoint_name_ascii + "$")

    for j, csv_row in enumerate(csvdata, start=0):

        matched_names = compiled_regex.match(csv_row['Waypoint Name'])
        if matched_names:
            print(f"Matched: {csv_row['Waypoint Name']}  ==  {actual_station['lab_name']}")  
            if actual_station['station_completed'] == csv_row['Found by me']:
                pass
            else:
                print(f"{csv_row['Waypoint Name']} - DATE PROBLEM! {actual_station['station_completed']} against wrong {csv_row['Found by me']}")
            # delete that one and start with next
            del csvdata[j]
            break                
    # Else for inner loop and no break
    else:
        lab_stations_nexttry.append(actual_station)

print("After ascii matching we have following remainings:")  
print(f"lab_stations: {len(lab_stations_nexttry)}")
print(f"csv_data:     {len(csvdata)}")

print()
print(lab_stations_nexttry[1])
print(csvdata[1])
print()

lab_stations = copy.deepcopy(lab_stations_nexttry)

lab_stations_nexttry = []
for i, actual_station in enumerate(lab_stations, start=0):

    # prepare ascii version (with wildcards) of the put together name
    # actual_lab_name_ascii = re.sub(r'(?:\s*\.\*\s*)+', '.*', re.escape(actual_station['lab_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))
    # actual_station_name_ascii = re.sub(r'(?:\s*\.\*\s*)+', '.*', re.escape(actual_station['station_name']).encode('ascii', 'replace').decode('ascii').replace('?', '.*'))
    # actual_lab_name_ascii = re.escape(actual_station['lab_name']).encode('ascii', 'replace').decode('ascii').replace('?', '\.')
    # actual_station_name_ascii = re.escape(actual_station['station_name']).encode('ascii', 'replace').decode('ascii').replace('?', '\.')
    actual_lab_name_ascii = actual_station['lab_name'].encode('ascii', 'replace').decode('ascii').replace('?', '.').replace('"',".").replace("(",".").replace(")",".").replace("/",".").replace("-",".").replace("'",".").replace("-",".")
    actual_station_name_ascii = actual_station['station_name'].encode('ascii', 'replace').decode('ascii').replace('?', '.').replace('"',".").replace("(",".").replace(")",".").replace("'",".").replace("-",".")
    fiddled_waypoint_name_ascii = f"{actual_lab_name_ascii} .* {actual_station_name_ascii}"

    compiled_regex = re.compile("^" + fiddled_waypoint_name_ascii + "$")

    print(f"{fiddled_waypoint_name_ascii}||{actual_station['lab_name']}||{actual_station['station_name']}||{actual_station['station_completed']}")
    # print(f"{fiddled_waypoint_name_ascii} || {csv_row['Waypoint Name']}")

    for j, csv_row in enumerate(csvdata, start=0):

        matched_names = compiled_regex.match(csv_row['Waypoint Name'])
        if matched_names:
            print(f">>>MATCHED: {csv_row['Waypoint Name']}  ==  {actual_station['lab_name']}")  
            if actual_station['station_completed'] == csv_row['Found by me']:
                pass
            else:
                print(f"{csv_row['Waypoint Name']} - DATE PROBLEM! {actual_station['station_completed']} against wrong {csv_row['Found by me']}")
            # delete that one and start with next
            del csvdata[j]
            break                
    # Else for inner loop and no break
    else:
        lab_stations_nexttry.append(actual_station)

print("After ascii matching we have following remainings:")  
print(f"lab_stations: {len(lab_stations_nexttry)}")
print(f"csv_data:     {len(csvdata)}")

print()
print(lab_stations_nexttry[1])
print(csvdata[1])
print()

# Write out both results to csv files
with open(fn_unmatched_csv, "w", newline= "") as f:
    writer = csv.DictWriter(f, fieldnames=csvdata[0].keys())
    writer.writeheader()
    writer.writerows(csvdata)

with open(fn_unmatched_txt, "w", newline = "") as f:
    writer = csv.DictWriter(f, fieldnames=lab_stations_nexttry[0].keys())
    writer.writeheader()
    writer.writerows(lab_stations_nexttry)
