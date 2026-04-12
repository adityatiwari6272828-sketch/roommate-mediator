"""Example usage and demo scenarios for Roommate Mediator."""

from datetime import datetime, timedelta
from src.mediator import RoommateMediator


def run_demo():
    """Run a complete demo scenario."""
    
    print("\n" + "="*70)
    print("ROOMMATE CONFLICT MEDIATOR - HINDSIGHT DEMO")
    print("="*70)
    
    # Initialize mediator for a household
    mediator = RoommateMediator(
        household_id="apartment_456",
        roommates=["Alice", "Bob"]
    )
    
    # Scenario: Alice and Bob's conflict history
    print("\n" + "="*70)
    print("📋 SCENARIO: Alice & Bob's Shared Apartment")
    print("="*70)
    print("\nAlice: Works 9-5, likes a clean kitchen")
    print("Bob: Works evening shifts (7-11 PM), late-night person")
    print("Main sources of conflict: dishes, noise, shared space cleanliness")
    
    # Simulate conflicts over time (Mondays tend to be worse)
    conflicts_to_log = [
        {
            "person_a": "Alice",
            "person_b": "Bob",
            "topic": "dishes",
            "severity": "medium",
            "description": "Dirty dishes left in sink for 3 days",
            "context": "Alice noticed this on Monday morning; Bob working late the past few days",
            "days_ago": 14
        },
        {
            "person_a": "Bob",
            "person_b": "Alice",
            "topic": "noise",
            "severity": "low",
            "description": "Alice's alarm woke me at 6 AM on Sunday",
            "context": "Bob had late shift Saturday",
            "days_ago": 10
        },
        {
            "person_a": "Alice",
            "person_b": "Bob",
            "topic": "dishes",
            "severity": "high",
            "description": "Kitchen is disgusting, I'm cleaning up after Bob again",
            "context": "Alice frustrated; Bob got promoted at work, extra stressed",
            "days_ago": 7
        },
        {
            "person_a": "Alice",
            "person_b": "Bob",
            "topic": "personal_space",
            "severity": "low",
            "description": "Bob's stuff is everywhere in the living room",
            "context": "Monday morning again",
            "days_ago": 4
        },
        {
            "person_a": "Bob",
            "person_b": "Alice",
            "topic": "noise",
            "severity": "medium",
            "description": "Alice vacuuming at 10 PM on a weeknight",
            "context": "Bob taking nap before late shift",
            "days_ago": 2
        }
    ]
    
    # Log conflicts
    print("\n" + "-"*70)
    print("📝 LOGGING CONFLICT HISTORY")
    print("-"*70)
    
    conflict_ids = []
    for conflict_data in conflicts_to_log:
        days_ago = conflict_data.pop("days_ago")
        timestamp = datetime.now() - timedelta(days=days_ago)
        
        # Manually set timestamp in analyzer
        cid = mediator.log_conflict(**conflict_data)
        
        # Adjust timestamp in history for demo
        if mediator.analyzer.conflict_history:
            mediator.analyzer.conflict_history[-1].timestamp = timestamp
        
        conflict_ids.append(cid)
    
    # Mark some as resolved
    print("\n" + "-"*70)
    print("✅ MARKING SOME CONFLICTS AS RESOLVED")
    print("-"*70)
    
    resolved_data = [
        {
            "conflict_id": conflict_ids[0],
            "person_a": "Alice",
            "person_b": "Bob",
            "resolution_notes": "Bob agreed to be more considerate with dishes",
            "hours_to_resolve": 8
        },
        {
            "conflict_id": conflict_ids[1],
            "person_a": "Bob",
            "person_b": "Alice",
            "resolution_notes": "Alice set alarm to vibrate only",
            "hours_to_resolve": 2
        }
    ]
    
    for res_data in resolved_data:
        conflict_id = res_data.pop("conflict_id")
        hours = res_data.pop("hours_to_resolve")
        
        mediator.resolve_conflict(conflict_id, **res_data)
        
        # Adjust resolution date for demo
        if mediator.analyzer.conflict_history:
            for conflict in mediator.analyzer.conflict_history:
                if conflict.id == conflict_id:
                    conflict.resolution_date = conflict.timestamp + timedelta(hours=hours)
    
    # Analyze and display timeline
    print("\n" + "-"*70)
    print("📅 CONFLICT TIMELINE")
    print("-"*70)
    mediator.print_dispute_timeline()
    
    # Get insights
    print("\n" + "-"*70)
    print("📊 HOUSEHOLD INSIGHTS")
    print("-"*70)
    insights = mediator.get_insights()
    mediator.see_insights(insights)
    
    # Get recommendations
    print("\n" + "-"*70)
    print("🤝 MEDIATION RECOMMENDATION FOR ALICE & BOB")
    print("-"*70)
    recommendation = mediator.get_recommendations(
        person_a="Alice",
        person_b="Bob",
        topic="dishes"
    )
    mediator.see_recommendation(recommendation)
    
    # Get intervention strategies
    print("\n" + "-"*70)
    print("💡 INTERVENTION STRATEGIES")
    print("-"*70)
    mediator.get_intervention_strategies(
        person_a="Alice",
        person_b="Bob"
    )
    
    print("\n" + "="*70)
    print("✅ DEMO COMPLETE")
    print("="*70)
    print("\nKey Hindsight Features Demonstrated:")
    print("  ✓ Retain: Stored all conflicts with temporal context")
    print("  ✓ Recall: Analyzed patterns using multi-strategy retrieval (TEMPR)")
    print("  ✓ Reflect: Generated mediation recommendations based on mission/directives")
    print("  ✓ Observations: Consolidated patterns like 'Monday conflicts spike'")
    print("  ✓ Graph Relations: Understood correlations (work stress → conflicts)")
    print("\n" + "="*70 + "\n")


def example_basic_usage():
    """Example of basic usage."""
    
    print("\n=== BASIC USAGE EXAMPLE ===\n")
    
    # Initialize
    mediator = RoommateMediator(
        household_id="apt_123",
        roommates=["Alice", "Bob"]
    )
    
    # Log a conflict
    conflict_id = mediator.log_conflict(
        person_a="Alice",
        person_b="Bob",
        topic="dishes",
        severity="medium",
        description="Dirty dishes left in sink overnight",
        context="Alice woke up to see them; Bob working late shifts"
    )
    
    # Get recommendations
    recommendation = mediator.get_recommendations(
        person_a="Alice",
        person_b="Bob",
        topic="dishes"
    )
    
    # Display
    mediator.see_recommendation(recommendation)
    
    # Mark as resolved
    mediator.resolve_conflict(
        conflict_id=conflict_id,
        person_a="Alice",
        person_b="Bob",
        resolution_notes="Created chore chart; Bob takes Tuesday/Thursday, Alice takes other days"
    )


def example_pattern_analysis():
    """Example of pattern analysis."""
    
    print("\n=== PATTERN ANALYSIS EXAMPLE ===\n")
    
    mediator = RoommateMediator(
        household_id="apt_789",
        roommates=["Charlie", "Diana"]
    )
    
    # Log multiple conflicts to build history
    topics = ["noise", "temperature", "guests"]
    severities = ["low", "medium", "high"]
    
    for i in range(6):
        mediator.log_conflict(
            person_a="Charlie",
            person_b="Diana",
            topic=topics[i % len(topics)],
            severity=severities[i % len(severities)],
            description=f"Conflict incident #{i+1}",
            context="Building conflict history for pattern analysis"
        )
    
    # Analyze patterns
    print("\nTemporal Patterns:")
    patterns = mediator.analyzer.analyze_temporal_patterns()
    for pattern in patterns:
        print(f"  • {pattern.description}")
    
    print("\nTrigger Analysis:")
    triggers = mediator.analyzer.analyze_triggers()
    for trigger in triggers:
        print(f"  • {trigger.description}")
    
    print(f"\nRelationship Health: {mediator.analyzer.calculate_relationship_health('Charlie', 'Diana'):.0f}/100")


if __name__ == "__main__":
    # Run the comprehensive demo
    run_demo()
    
    # Uncomment to run other examples:
    # example_basic_usage()
    # example_pattern_analysis()
