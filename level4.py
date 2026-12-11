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

def find_best_fit_table(table_capacities, table_customers, group_size):
    best_table = -1
    for i in range(len(table_capacities)):
        if table_capacities[i] == 2 and table_customers[i] == 0 and group_size in (1, 2):
            return i
        elif table_capacities[i] == 4 and table_customers[i] == 0 and group_size in (3, 4):
            return i
        elif table_capacities[i] == 6 and table_customers[i] == 0 and group_size in (5, 6):
            return i
        elif table_customers[i] == 0 and table_capacities[i] >= group_size:
            if best_table == -1 or table_capacities[i] < table_capacities[best_table]:
                best_table = i
    return best_table

def add_to_rear(array, length, value):
    if length < len(array):
        if array[length] == 0:
            array[length] = value
    count = 0
    for i in range(len(array)):
        if array[i] != 0:
            count += 1
    return count

def remove_at(array, length, index):
    if index >= 0 and index < length:
        for i in range(index, len(array) - 1):
            array[i] = array[i + 1]
        array[len(array) - 1] = 0
    length = 0
    for i in range(len(array)):
        if array[i] > 0:
            length += 1
    return length
    
def calculate_average_group_size(array, length):
    total = 0
    for i in range(length):
        total += array[i]
    if length != 0:
        average = total / length
    else:
        average = 0
    return average

def admit_front_group(table_capacities, table_customers, waiting_group_sizes, queue_length):
    if queue_length == 0:
        return 0
    group_size = waiting_group_sizes[0]
    best_table = find_best_fit_table(table_capacities, table_customers, group_size)
    if best_table == -1:
        return 0
    table_customers[best_table] = group_size
    remove_at(waiting_group_sizes, queue_length, 0)
    return group_size

def find_ticket_index(waiting_ticket_ids, length, ticket_id):
    for i in range(length):
        if waiting_ticket_ids[i] == ticket_id:
            return i
    return -1

def cancel_ticket(waiting_group_sizes, waiting_ticket_ids, queue_length, ticket_id):
    length = queue_length
    ticket = find_ticket_index(waiting_ticket_ids, length, ticket_id)
    if ticket == -1:
        return False
    remove_at(waiting_group_sizes, length, ticket)
    remove_at(waiting_ticket_ids, length, ticket)
    return True

def ask_group_presence(ticket_id):
    presence = read_integer_in_range("Ticket " + str(ticket_id) + " present? (1 yes / 0 no): ", 0, 1)
    if presence == 1:
        return True
    elif presence == 0:
        return False

def process_front_ticket(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids): 
    if queue_length == 0:
        return queue_length
    if waiting_group_sizes[0] > max(table_capacities):
        return queue_length
    if find_best_fit_table(table_capacities, table_customers, waiting_group_sizes[0]) == -1:
        return queue_length
    grpsize = waiting_group_sizes[0]
    Answer = ask_group_presence(waiting_ticket_ids[0])
    if Answer == True:
        admit_front_group(table_capacities, table_customers, waiting_group_sizes, queue_length)
        print("Admitted ticket " + str(waiting_ticket_ids[0]) + " - group size " + str(grpsize))
        remove_at(waiting_ticket_ids, queue_length, 0)
        queue_length -= 1
    elif Answer == False:
        missed_length = 0                                         
        for i in range(len(missed_ticket_ids)):                   
            if missed_ticket_ids[i] > 0:                          
                missed_length += 1                                
        if missed_length < len(missed_ticket_ids):                
            add_to_rear(missed_group_sizes, missed_length, grpsize)              
            add_to_rear(missed_ticket_ids, missed_length, waiting_ticket_ids[0]) 
            print("Missed ticket " + str(waiting_ticket_ids[0]) + " saved")   
        else:                                                    
            print("Missed list full. Ticket " + str(waiting_ticket_ids[0]) + " discarded")
        remove_at(waiting_group_sizes, queue_length, 0)
        remove_at(waiting_ticket_ids, queue_length, 0)
        queue_length -= 1
    return queue_length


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


def show_queue(waiting_group_sizes, waiting_ticket_ids, queue_length):
    print("Waiting groups:", queue_length)
    for i in range(queue_length):
        print("Position", i + 1, "- ticket", waiting_ticket_ids[i], "- group size", waiting_group_sizes[i])
    print("Waiting customers:", display_value(calculate_total_customers(waiting_group_sizes, queue_length)))
    print("Average group size:", display_value(calculate_average_group_size(waiting_group_sizes, queue_length)))


def process_waiting(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids): 
    while queue_length > 0:
        new_length = process_front_ticket(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids) 
        if new_length is None:
            print("Complete process_front_ticket to process the queue.")
            return queue_length
        if new_length == queue_length:
            print("Front ticket must wait; no skipping and no presence call.")
            return queue_length
        queue_length = new_length
    return queue_length


def main():
    table_capacities = [2, 4, 2, 6, 4, 2, 6, 4]
    table_customers = [0] * 8
    queue_capacity = 20
    waiting_group_sizes = [0] * queue_capacity
    waiting_ticket_ids = [0] * queue_capacity
    queue_length = 0
    missed_group_sizes = [0] * queue_capacity  
    missed_ticket_ids = [0] * queue_capacity   
    next_ticket = 1
    running = True

    while running:
        show_tables(table_capacities, table_customers)
        show_queue(waiting_group_sizes, waiting_ticket_ids, queue_length)

        missed_length = 0                                                                
        for i in range(len(missed_ticket_ids)):                                           
            if missed_ticket_ids[i] > 0:                                                  
                missed_length += 1                                                        
        print("Missed tickets:", missed_length)                                         
        for i in range(missed_length):                                                   
            print("Ticket", missed_ticket_ids[i], "- group size", missed_group_sizes[i]) 

        print("\n1 New group\n2 Release table\n3 Cancel waiting ticket\n4 Re-enter missed ticket\n0 Exit")  
        choice = read_integer_in_range("Choice: ", 0, 4) 
        if choice is None:
            print("Complete read_integer_in_range first, then run again.")
            return

        if choice == 0:
            running = False
        elif choice == 1:
            if queue_length == queue_capacity:
                print("Queue is full. Arrival rejected; no ticket issued.")
            else:
                group_size = read_integer_in_range("Group size (1-6): ", 1, 6)
                if group_size is None:
                    print("Input function is not completed.")
                    return
                new_length = add_to_rear(waiting_group_sizes, queue_length, group_size)
                if new_length is None:
                    print("Complete add_to_rear to join the queue.")
                elif new_length == queue_length:
                    print("Arrival could not join the queue.")
                else:
                    add_to_rear(waiting_ticket_ids, queue_length, next_ticket)
                    queue_length = new_length
                    print("Ticket issued:", next_ticket)
                    next_ticket = next_ticket + 1
                    queue_length = process_waiting(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids) 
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
                queue_length = process_waiting(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids) 
                print("That table is already empty.")
        elif choice == 3:
            if queue_length == 0:
                print("No waiting tickets to cancel.")
            else:
                ticket_id = read_integer_in_range("Waiting ticket ID: ", 1, next_ticket - 1)
                if ticket_id is None:
                    print("Input function is not completed.")
                    return
                cancelled = cancel_ticket(waiting_group_sizes, waiting_ticket_ids, queue_length, ticket_id)
                if cancelled is None:
                    print("Complete cancel_ticket to cancel a ticket.")
                elif cancelled:
                    queue_length = queue_length - 1
                    print("Cancelled ticket", ticket_id)
                    queue_length = process_waiting(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids)
                else:
                    print("Ticket is not in the active queue.")
        elif choice == 4:  # added block
            if missed_length == 0:
                print("No missed tickets to re-enter.")
            elif queue_length == queue_capacity:
                print("Queue is full. Cannot re-enter right now.")
            else:
                ticket_id = read_integer_in_range("Missed ticket ID: ", 1, next_ticket - 1)
                index = find_ticket_index(missed_ticket_ids, missed_length, ticket_id)
                if index == -1:
                    print("Ticket is not in the missed list.")
                else:
                    group_size = missed_group_sizes[index]
                    remove_at(missed_group_sizes, missed_length, index)
                    remove_at(missed_ticket_ids, missed_length, index)
                    new_length = add_to_rear(waiting_group_sizes, queue_length, group_size)
                    add_to_rear(waiting_ticket_ids, queue_length, ticket_id)
                    queue_length = new_length
                    print("Re-entered ticket:", ticket_id)
                    queue_length = process_waiting(table_capacities, table_customers, waiting_group_sizes, waiting_ticket_ids, queue_length, missed_group_sizes, missed_ticket_ids)

    print("Session ended.")

if __name__ == "__main__":
    main()
