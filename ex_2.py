# Exercise 2 — Find the longest-waiting ticket
# Write a function that finds the ticket with the greatest number of waiting hours.

# Expected result:
# T-104

from ticket_triage import tickets
# take the time of 1st ticket and compare with the 2nd 
# if 1 is greater 1 will be same else 2nd will take the max position
# one continue the same until the end 

# Define a function that finds the longest-waiting ticket.
def longest_waiting_ticket(tickets):

    # Handle an empty list without accessing a missing element.
    if not tickets:
        return None
    
    # Initially assume the first ticket is the longest-waiting one.
    longest_waiting = tickets[0]

    # Iterate through all remaining tickets.
    for i in range(len(tickets)-1):

        # Compare the current ticket with the best ticket found so far.
        if longest_waiting['hours_open'] < tickets[i+1]['hours_open']:
            # Update the best ticket when a longer wait is found.
            longest_waiting = tickets[i+1]
            
    # Return the ticket identifier.    
    return longest_waiting['id']

print(longest_waiting_ticket(tickets))
