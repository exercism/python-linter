#Tisbury Treasure Hunt: TUPLES
#STEP 1: Extract Coordinates - Takes a (treasure, coordinate) pair from Azara's list
# and returns only the extracted map coordinate.
def get_coordinate(treasure_coordinate):
    return treasure_coordinate[1]


#STEP 2: Convert Coordinate: Takes a coordinate in the format "2A" and returns a tuple in the format ("2", "A").
def convert_coordinate(stringed_coordinate):
    return tuple(stringed_coordinate)


#STEP 3: Match Coordinates - takes a (treasure, coordinate) pair and a (location, coordinate, quadrant) record and
# compares coordinates from each. Return True if the coordinates "match", and return False if they do not.
def compare_records(treasure_record, location_record):
    
    return tuple(treasure_record[1]) == location_record[1]


#STEP 4: Combine Matched Records - Returns (treasure, coordinate, location, coordinate, quadrant) if the coordinates
# match. If the coordinates do not match, return the string "not a match".
def create_record(treasure_record, location_record):
    if compare_records(treasure_record, location_record):
        return treasure_record + location_record
    return "not a match"


#STEP 5: "Clean Up & Make a Report of All Records - takes a tuple of tuples (everything from both lists),
# looping through the outer tuple, dropping the unwanted coordinates from each inner tuple and
# adding each to a 'report'. Format and return the 'report' so that there is one cleaned record on each line.
def clean_up(records_tuple_of_tuples):
    report = []
    #records_count = 0

    for inner_records_tuple in records_tuple_of_tuples:
        tuple_records_to_list = list(inner_records_tuple)
        tuple_records_to_list.pop(1)

        report.append(tuple(tuple_records_to_list))

    final_report = ""
    for each_record in tuple(report):
        final_report += f'{each_record}\n'

    return final_report

