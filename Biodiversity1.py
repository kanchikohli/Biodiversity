# Task 1

import math

def LineToList(Str): # Function that converts lines of input into Lists of  elements 
    Str = Str.rstrip()
    return Str.split("\t")

data = [] 
FIn = open("Mammal.txt", "r") # opening the Mammal file and reading it ONLY 

for Line in FIn: # for loop to make sure each line is read
    #Line = Line.rstrip()
    row = LineToList(Line) # calls the function to converts the data into lists 
    #print("Parsed row:", row)       
    data.append(row)

def LocationCount(data, Newcastle_Lat, Newcastle_Lon, max_distance): # Function to store the count of animals in a specified area
    count = 0
    for row in data:
            Lat2 = float(row[1])
            Lon2 = float(row[2])
            dist = CalculateDistance(Newcastle_Lat, Newcastle_Lon, Lat2, Lon2)
            if dist <= max_distance:
                count += 1
    return count

def CalculateDistance(Lat1, Lon1, Lat2, Lon2): #function

    Lat1 = float(Lat1)
    Lon1 = float(Lon1)# converting the location values to floats
    Lat2 = float(Lat2)
    Lon2 = float(Lon2)
  
    nDLat = (Lat1 - Lat2) * 0.017453293
    nDLon = (Lon1 - Lon2) * 0.017453293 

    Lat1 = Lat1 * 0.017453293 #convert the values from degrees to radians 
    Lat2 = Lat2 * 0.017453293

    nA = (math.sin(nDLat/2) ** 2) + math.cos(Lat1) * math.cos(Lat2) * (math.sin(nDLon/2) ** 2 )#herversine 
    nC = 2 * math.atan2(math.sqrt(nA),math.sqrt( 1 - nA ))
    nD = 6372.797 * nC

    return nD

count = LocationCount(data,54.988056,-1.619444,10)
print("animals in this distance are ",count)


Reading_Lat = 51.452884
Reading_Lon = -0.973906

# Function to print animals within a specified distance in a KML format
def PrintLocation(species, distance, lat, lon):

    # Prepare the KML file to write to
    kml_output = '''<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
  <name>Animal Locations</name>
'''
    for row in data:
            species = row[0]
            Lat2 = row[1]
            Lon2 = row[2]
            distance = CalculateDistance(Reading_Lat, Reading_Lon, Lat2, Lon2)
            if distance <= 15:
                kml_output += f'''
          <Placemark>
            <description>{species}</description>
                 <Point>
                     <coordinates>{Lat2},{Lon2}</coordinates>
                </Point>
          </Placemark>
'''

    # Close the KML document
    kml_output += '''
</Document>
</kml>'''

    # Write the KML output to a file
    with open('output2.kml', 'w') as output_file:
        output_file.write(kml_output)

# Call the function with the provided parameters
PrintLocation("Mammal.txt", 15.0, 51.452884, -0.973906)

def BiodiversityCount(data, London_Lat, London_Lon, max_distance): # Function to store the count of animals in a specified area
    Species = set()
    for row in data:
            Species_name = row[0]
            Lat2 = float(row[1])
            Lon2 = float(row[2])
            dist = CalculateDistance(London_Lat, London_Lon, Lat2, Lon2)
            if dist <= max_distance:
                Species.add(Species_name)
       
    return len(Species)

Species = BiodiversityCount(data,51.508129,-0.128005,25)
print("The numbers of unique species are :",Species)
