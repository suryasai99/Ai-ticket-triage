# STEP 1: Prepare the input data
# --------------------------------------------------

# Each dictionary represents one customer support ticket.
# The list stores all tickets that need to be processed.

tickets = [
    {
        "id": "T-101",
        "subject": "Service unavailable",
        "hours_open": 1,
        "service_down": True
    },
    {
        "id": "T-102",
        "subject": "Invoice not received",
        "hours_open": 10,
        "service_down": False
    },
    {
        "id": "T-103",
        "subject": "Update profile",
        "hours_open": 2,
        "service_down": False
    },
    {
        "id": "T-104",
        "subject": "Password reset failed",
        "hours_open": 24,
        "service_down": False
    }
]

# --------------------------------------------------
# STEP 2: Classify an individual ticket
# --------------------------------------------------

def classify_priority(ticket):
    # Retrieve number of hours ticket has been open
    hours = ticket['hours_open']
    service_down = ticket['service_down']

    # So now we need to evaluate the priority of the ticket
    if service_down or hours>=24:
        return "urgent"
    elif hours>=8:
        return "high"
    else:
        return "normal"

# --------------------------------------------------
# STEP 3: Process all tickets
# --------------------------------------------------

def analyze_tickets(tickets):

    # create empty list for individual ticket results
    results = []

    # initialize the counters for each priority category
    counts = {
        "urgent" : 0,
        "high" : 0,
        "normal" : 0
    }

    #process each ticket individuallly
    for ticket in tickets:

        # call the classification function for the current ticket.
        priority = classify_priority(ticket)

        # Create a new dictionary containing the classification.
        # Append it to the results list.
        results.append({
            "id" : ticket['id'],
            "priority" : priority
        })

        # Increase the counter associated with this priority
        counts[priority] += 1

    # Return both individual results and aggregated counts.
    return results, counts


# --------------------------------------------------
# STEP 4: Display the results
# --------------------------------------------------

def print_report(results, counts):

    # Iterate through the processed ticket results
    for result in results:
        print(f"{result['id']} : {result['priority']}")

    # count total number of processed tickets
    total = len(results)

    # Calculate the urgent percentage when tickets exist.
    # If the collection is empty, use 0.0 to avoid division by zero.
    rate = counts["urgent"] / total * 100 if total else 0.0

    # Display the total processed tickets.
    print(f"Total: {total}")

    # Display the aggregated counts.
    print(
        f"Urgent: {counts['urgent']}, "
        f"High: {counts['high']}, "
        f"Normal: {counts['normal']}"
    )

    # Format the urgent percentage to one decimal place.
    print(f"Urgent rate: {rate:.1f}%")

# --------------------------------------------------
# STEP 5: Application entry point
# --------------------------------------------------

# This block runs when the file is executed directly.
# It does not run when another file imports the functions.

if __name__ == "__main__":

    # Analyze the sample tickets
    results, counts = analyze_tickets(tickets)

    # generate final report
    print_report(results, counts)