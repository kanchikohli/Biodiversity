Project OverviewThis Python-based project provides an introduction to processing and analyzing large-scale biodiversity data. Utilizing geographical occurrence records from the Global Biodiversity Information Facility (GBIF) , the program filters, visualizes, and quantifies mammal and bird sightings across various locations in the UK.  The project is structured into three main progressive sections: 

**Animal Proximity Counting**: Counts occurrences within a specified radius of a location. 

**Geographical Visualization**: Generates standard KML files to map animal locations via Google Maps. 

**Biodiversity Assessment**: Identifies and counts unique species within a given region. 

**File Structure & Data FormatsCore FilesBiodiversity.py**:  

        Mammal.txt: Dataset containing 125,000 mammal sighting records. 
        Birds.txt: Dataset containing bird sighting records used for code validation and testing.  

Data FormatThe source .txt data files contain tab-separated fields formatted as follows:  
