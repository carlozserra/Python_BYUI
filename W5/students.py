import csv

def read_dictionary(filename, key_column_index):
        """Read the contents of a CSV file into a compound
        dictionary and return the dictionary.
    
        Parameters
            filename: the name of the CSV file to read.
            key_column_index: the index of the column
                to use as the keys in the dictionary.
        Return: a compound dictionary that contains
            the contents of the CSV file.
        """
        student_dict = {}

        with open("students.csv", "rt") as csv_file:

            reader = csv.students(csv_file)
            next(reader)

            for row_list in reader:
                id = row_list [0]
                name = row_list [1]
                student_dict.insert[id] = (name)

        return student_dict

def main(): 
     
    dictionary = read_dictionary("students.csv")

    student_number = str(int(input("please enter the Student number: ")))

    student_name = student_name[id]

    if student_number in dictionary:
        
        print(student_name) 
    
    else: 
        print("No such student")

if __name__ == "__main__":
     main()