# Exercise 1 — Filter urgent tickets
# Write a function that returns only the identifiers of urgent tickets.

# Expected result:
# ['T-101', 'T-104']

from ticket_triage import classify_priority,tickets

def fil_urg_tickets(tickets):

    # Initializing the list
    urgent_tickets = []

    # process each ticket
    for i in tickets:

        # determine the priority of this ticket
        priority = classify_priority(i)

        # check whether the ticket is urgent
        if priority == "urgent":
            # append it to the list
            urgent_tickets.append(i["id"])

    # return the completed list
    return urgent_tickets


print(fil_urg_tickets(tickets))

    


