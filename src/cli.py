"""Command-line interface for the Roommate Mediator."""

import argparse
from datetime import datetime
from src.mediator import RoommateMediator


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Roommate Conflict Mediator using Hindsight"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Log conflict command
    log_cmd = subparsers.add_parser("log", help="Log a new conflict")
    log_cmd.add_argument("--person-a", required=True, help="First person")
    log_cmd.add_argument("--person-b", required=True, help="Second person")
    log_cmd.add_argument("--topic", required=True, help="Conflict topic")
    log_cmd.add_argument("--severity", required=True, 
                        choices=["low", "medium", "high", "critical"],
                        help="Conflict severity")
    log_cmd.add_argument("--description", required=True, help="Description")
    log_cmd.add_argument("--context", default="", help="Additional context")
    log_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    log_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # Get recommendations command
    rec_cmd = subparsers.add_parser("recommend", help="Get mediation recommendations")
    rec_cmd.add_argument("--person-a", required=True, help="First person")
    rec_cmd.add_argument("--person-b", required=True, help="Second person")
    rec_cmd.add_argument("--topic", default=None, help="Specific topic")
    rec_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    rec_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # Resolve conflict command
    resolve_cmd = subparsers.add_parser("resolve", help="Mark conflict as resolved")
    resolve_cmd.add_argument("--conflict-id", required=True, help="Conflict ID")
    resolve_cmd.add_argument("--person-a", required=True, help="First person")
    resolve_cmd.add_argument("--person-b", required=True, help="Second person")
    resolve_cmd.add_argument("--resolution", required=True, help="Resolution notes")
    resolve_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    resolve_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # Get insights command
    insights_cmd = subparsers.add_parser("insights", help="Get household insights")
    insights_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    insights_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # View history command
    history_cmd = subparsers.add_parser("history", help="View conflict history")
    history_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    history_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # Search patterns command
    search_cmd = subparsers.add_parser("search", help="Search for patterns")
    search_cmd.add_argument("query", help="Search query")
    search_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    search_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    # Intervention strategies command
    strategies_cmd = subparsers.add_parser("strategies", help="Get intervention strategies")
    strategies_cmd.add_argument("--person-a", required=True, help="First person")
    strategies_cmd.add_argument("--person-b", required=True, help="Second person")
    strategies_cmd.add_argument("--household", default="apartment_123", help="Household ID")
    strategies_cmd.add_argument("--roommates", default="Alice,Bob", help="Comma-separated roommate names")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Parse roommates
    roommates = [r.strip() for r in args.roommates.split(",")]
    
    # Initialize mediator
    mediator = RoommateMediator(args.household, roommates)
    
    # Execute command
    if args.command == "log":
        mediator.log_conflict(
            person_a=args.person_a,
            person_b=args.person_b,
            topic=args.topic,
            severity=args.severity,
            description=args.description,
            context=args.context
        )
    
    elif args.command == "recommend":
        recommendation = mediator.get_recommendations(
            person_a=args.person_a,
            person_b=args.person_b,
            topic=args.topic
        )
        mediator.see_recommendation(recommendation)
    
    elif args.command == "resolve":
        mediator.resolve_conflict(
            conflict_id=args.conflict_id,
            person_a=args.person_a,
            person_b=args.person_b,
            resolution_notes=args.resolution
        )
    
    elif args.command == "insights":
        insights = mediator.get_insights()
        mediator.see_insights(insights)
    
    elif args.command == "history":
        mediator.print_dispute_timeline()
    
    elif args.command == "search":
        results = mediator.search_patterns(args.query)
        print("\n🔍 Search Results:")
        for result in results:
            print(f"  • {result}")
    
    elif args.command == "strategies":
        mediator.get_intervention_strategies(
            person_a=args.person_a,
            person_b=args.person_b
        )


if __name__ == "__main__":
    main()
