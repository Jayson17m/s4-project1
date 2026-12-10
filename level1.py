def read_integer_in_range(prompt, lower, upper):
    while True:
        value = int(input(prompt))
        if lower <= value and upper >= value:
            return value
        print("Enter a value from " + str(lower) + " to " + str(upper))

def count_occupied_tables(table_customers):
    tables = 0
    for i in range(len(table_customers)):
        if table_customers[i] > 0:
            tables += 1 
    return tables

def calculate_total_customers(array, length):
    count = 0
    for i in range(length):
        count += array[i]
    return count

def calculate_unused_seats(table_capacities, table_customers):
    unused = 0
    for i in range(len(table_capacities)):
        if table_customers[i] != 0:
            unused += (table_capacities[i] - table_customers[i])
    return unused

def find_available_table(table_capacities, table_customers, group_size):
    if 0 in table_customers:
        for i in range(len(table_capacities)):
            if table_customers[i] == 0:
                if group_size <= table_capacities[i]:
                    return i
                elif (len(table_capacities) - 1) == i:
                    return -1
    else:
        return -1

def release_table(table_customers, table_index):
    if table_index >= 0 and table_index <= (len(table_customers) - 1):
        if table_customers[table_index] != 0:
            table_customers[table_index] = 0
            return True
        else:
            return False
    else:
        return False

def display_value(value):
    if value is None:
        return "not completed"
    return str(value)


def show_tables(table_capacities, table_customers):
    print("\nTable  Capacity  Seated")
    for i in range(len(table_capacities)):
        print(i + 1, "    ", table_capacities[i], "      ", table_customers[i])
    print("Occupied tables:", display_value(count_occupied_tables(table_customers)))
    print("Seated customers:", display_value(calculate_total_customers(table_customers, len(table_customers))))
    print("Unused seats at occupied tables:", display_value(calculate_unused_seats(table_capacities, table_customers)))


def main():
    table_capacities = [2, 4, 2, 6, 4, 2, 6, 4]
    table_customers = [0] * 8
    running = True

    while running:
        show_tables(table_capacities, table_customers)
        print("\n1 Admit group\n2 Release table\n0 Exit")
        choice = read_integer_in_range("Choice: ", 0, 2)
        if choice is None:
            print("Complete read_integer_in_range first, then run again.")
            return

        if choice == 0:
            running = False
        elif choice == 1:
            group_size = read_integer_in_range("Group size (1-6): ", 1, 6)
            if group_size is None:
                print("Input function is not completed.")
                return
            table_index = find_available_table(table_capacities, table_customers, group_size)
            if table_index is None:
                print("Complete find_available_table to admit a group.")
            elif table_index == -1:
                print("No suitable empty table.")
            else:
                table_customers[table_index] = group_size
                print("Admitted group at table", table_index + 1)
        elif choice == 2:
            table_id = read_integer_in_range("Table ID (1-8): ", 1, 8)
            if table_id is None:
                print("Input function is not completed.")
                return
            released = release_table(table_customers, table_id - 1)
            if released is None:
                print("Complete release_table to release a table.")
            elif released:
                print("Released table", table_id)
            else:
                print("That table is already empty.")

    print("Session ended.")


if __name__ == "__main__":
    main()
