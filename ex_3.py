# Define a function that checks essential ticket fields.
def validate_ticket(ticket):

    # ensure that the input is a dictionary
    if not isinstance(ticket, dict):
        return False

    # Define the fields in the dict
    fields = [
        "id",
        "subject",
        "hours_open",
        "service_down"
    ]

    # make sure that the dict contains all the four fields
    for i in fields:
        if i not in ticket:
            return False
    if type(ticket['hours_open']) is not int:
        return False

    # negative waiting hours are invalid
    if ticket["hours_open"] < 0:
        return False

    # Ensure that seervice outage is boolean
    if not isinstance(ticket['service_down'], bool):
        return False

    # when all the checks are passes 
    return True

# Construct a valid example ticket.
example_ticket = {
    "id": "T-105",
    "subject": "Login failed",
    "hours_open": 5,
    "service_down": False
}

# Display whether the ticket passes validation.
print(validate_ticket(example_ticket))



