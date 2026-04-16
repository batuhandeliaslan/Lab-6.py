from data_package import (
    remove_duplicates,
    strip_whitespaces,
    calculate_mean,
    find_maximum,
    find_minimum
)

def main():
    user_input = input("Enter comma-separated numbers: ")

    try:
        str_list = user_input.split(",")
        str_list = strip_whitespaces(str_list)

        num_list = [float(x) for x in str_list]
        num_list = remove_duplicates(num_list)

        print("Cleaned data:", num_list)
        print("Mean:", calculate_mean(num_list))
        print("Maximum:", find_maximum(num_list))
        print("Minimum:", find_minimum(num_list))

    except:
        print("Data Error: Please enter only numbers separated by commas.")

if __name__ == "__main__":
    main()