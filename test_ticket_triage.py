# Import Python's standard testing framework.
import unittest

# Import the application functions and sample data.
from ticket_triage import(
    classify_priority,
    analyze_tickets,
    tickets
)

# Group related tests inside a test class
# TestCase supplies useful assertion methods
class TestTicketTriage(unittest.TestCase):

    # Verify that a service outage results in urgent priority.
    def test_outage(self):
        # Construct a ticket representing an immediate outage.
        ticket = {
            "hours_open": 0,
            "service_down": True
        }

        # Compare actual and expected function results.
        self.assertEqual(
            classify_priority(ticket),
            "urgent"
        )

    # Verify the exact boundary where urgent priority begins.
    def test_urgent_boundary(self):

        # The ticket has been waiting exactly 24 hours.
        ticket = {
            "hours_open": 24,
            "service_down": False
        }

        # The expected classification is urgent.
        self.assertEqual(
            classify_priority(ticket),
            "urgent"
        )

    # Verify the exact high-priority threshold.
    def test_high_boundary(self):

        # Eight hours satisfies the high-priority condition.
        ticket = {
            "hours_open": 8,
            "service_down": False
        }

        # Verify the returned classification.
        self.assertEqual(
            classify_priority(ticket),
            "high"
        )

    # Verify the normal-priority classification.
    def test_normal(self):

        # Seven hours is below the high-priority threshold.
        ticket = {
            "hours_open": 7,
            "service_down": False
        }

        # Verify that normal priority is returned.
        self.assertEqual(
            classify_priority(ticket),
            "normal"
        )

    # Verify that batch processing produces the correct counts.
    def test_batch(self):

        # Process all four sample tickets.
        results, counts = analyze_tickets(tickets)

        # Verify that all four records were processed.
        self.assertEqual(len(results), 4)

        # Verify the aggregation dictionary.
        self.assertEqual(
            counts,
            {
                "urgent": 2,
                "high": 1,
                "normal": 1
            }
        )

    # Verify behaviour when there are no tickets.
    def test_empty(self):

        # Pass an empty collection into the application.
        results, counts = analyze_tickets([])

        # No individual results should be produced.
        self.assertEqual(results, [])

        # All priority counters should remain zero.
        self.assertEqual(
            counts,
            {
                "urgent": 0,
                "high": 0,
                "normal": 0
            }
        )

# Run the tests when this file is executed directly.
if __name__ == "__main__":
    unittest.main()