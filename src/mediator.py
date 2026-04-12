"""Main Roommate Conflict Mediator agent."""

from typing import List, Dict, Optional, Tuple
from datetime import datetime
from src.models import Conflict, MediationRecommendation, HouseholdInsight
from src.hindsight_manager import HindsightManager
from src.conflict_analyzer import ConflictAnalyzer
from src.recommendations import RecommendationEngine


class RoommateMediator:
    """Main mediator agent for roommate conflict resolution."""
    
    def __init__(self, household_id: str, roommates: List[str] = None):
        """Initialize the roommate mediator.
        
        Args:
            household_id: Unique identifier for the household
            roommates: List of roommate names
        """
        self.household_id = household_id
        self.roommates = roommates or []
        
        # Initialize Hindsight memory bank
        self.hindsight = HindsightManager(household_id, self.roommates)
        
        # Initialize analysis engine
        self.analyzer = ConflictAnalyzer(self.hindsight)
        
        # Initialize recommendation engine
        self.recommender = RecommendationEngine(self.analyzer, self.hindsight)
        
        print(f"✅ Roommate Conflict Mediator initialized for {household_id}")
        print(f"   Roommates: {', '.join(self.roommates)}")
    
    def log_conflict(self, person_a: str, person_b: str, topic: str, 
                    severity: str, description: str, context: str = "") -> str:
        """Log a new conflict incident.
        
        This stores the conflict in Hindsight memory for future learning.
        
        Args:
            person_a: First person involved
            person_b: Second person involved
            topic: Topic of conflict
            severity: "low", "medium", "high", "critical"
            description: Description of the conflict
            context: Additional context (stress level, triggers, etc.)
            
        Returns:
            Conflict ID
        """
        timestamp = datetime.now()
        conflict = Conflict(
            person_a=person_a,
            person_b=person_b,
            topic=topic,
            severity=severity,
            timestamp=timestamp,
            description=description,
            context=context,
            id=f"conflict_{timestamp.timestamp()}"
        )
        
        # Store in local history
        self.analyzer.add_conflict(conflict)
        
        # Retain in Hindsight memory
        conflict_facts = conflict.to_hindsight_facts()
        conflict_id = self.hindsight.retain_conflict(conflict_facts)
        
        print(f"\n📝 Conflict logged:")
        print(f"   ID: {conflict_id}")
        print(f"   Between: {person_a} and {person_b}")
        print(f"   Topic: {topic}")
        print(f"   Severity: {severity}")
        print(f"   Time: {timestamp.strftime('%a, %I:%M %p')}")
        
        return conflict_id
    
    def resolve_conflict(self, conflict_id: str, person_a: str, person_b: str,
                        resolution_notes: str, success: bool = True) -> str:
        """Mark a conflict as resolved.
        
        Args:
            conflict_id: ID of the conflict
            person_a: First person
            person_b: Second person
            resolution_notes: How it was resolved
            success: Whether the resolution was successful
            
        Returns:
            Resolution ID
        """
        # Find the conflict in history
        conflict = next((c for c in self.analyzer.conflict_history 
                        if c.id == conflict_id), None)
        
        if conflict:
            conflict.resolved = True
            conflict.resolution_date = datetime.now()
            conflict.resolution_notes = resolution_notes
        
        # Store resolution in Hindsight
        resolution_data = {
            "person_a": person_a,
            "person_b": person_b,
            "resolution_notes": resolution_notes,
            "success": success,
            "resolution_date": datetime.now().isoformat(),
            "original_conflict_id": conflict_id
        }
        
        resolution_id = self.hindsight.retain_resolution(conflict_id, resolution_data)
        
        print(f"\n✅ Conflict resolved:")
        print(f"   Resolution: {resolution_notes}")
        print(f"   Status: {'Success' if success else 'Partial'}")
        
        return resolution_id
    
    def get_recommendations(self, person_a: str, person_b: str,
                           topic: Optional[str] = None) -> MediationRecommendation:
        """Get mediation recommendations for a roommate pair.
        
        Uses Hindsight reflection to generate findings based on:
        - Historical conflicts
        - Identified patterns
        - Mission, directives, and disposition
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            topic: Specific conflict topic (optional)
            
        Returns:
            MediationRecommendation with reasoning and next steps
        """
        print(f"\n🤔 Analyzing mediation for {person_a} and {person_b}...")
        
        # Get relationship context from Hindsight
        context = self.hindsight.get_relationship_context(person_a, person_b)
        
        # Generate recommendation using recommendation engine
        recommendation = self.recommender.generate_recommendation(
            person_a, person_b, topic
        )
        
        print(f"   Confidence: {recommendation.confidence:.0%}")
        print(f"   Success probability: {recommendation.success_probability:.0%}")
        
        return recommendation
    
    def see_recommendation(self, recommendation: MediationRecommendation):
        """Pretty print a recommendation.
        
        Args:
            recommendation: MediationRecommendation object
        """
        print("\n" + "="*60)
        print("MEDIATION RECOMMENDATION")
        print("="*60)
        
        print(f"\n{recommendation.recommendation_text}")
        
        print(f"\n**Evidence:**")
        for piece in recommendation.reasoning:
            print(f"  • {piece}")
        
        if recommendation.similar_past_cases:
            print(f"\n**Similar Past Cases:**")
            for case in recommendation.similar_past_cases:
                print(f"  • {case}")
        
        print(f"\n**Next Steps:**")
        for step in recommendation.next_steps:
            print(f"  {step}")
        
        print(f"\n**Confidence:** {recommendation.confidence:.0%}")
        print(f"**Success Probability:** {recommendation.success_probability:.0%}")
        print("="*60 + "\n")
    
    def get_insights(self) -> HouseholdInsight:
        """Get overall household insights.
        
        Returns:
            HouseholdInsight with trends and analytics
        """
        print(f"\n📊 Generating household insights...")
        
        total_conflicts = len(self.analyzer.conflict_history)
        trend = self.analyzer.get_conflict_trend()
        most_common_topic = self.analyzer.get_most_common_topic()
        most_common_day = self.analyzer.get_most_common_day()
        avg_resolution_time = self.analyzer.calculate_resolution_time()
        
        # Calculate relationship scores for all pairs
        relationship_scores = {}
        for i, person_a in enumerate(self.roommates):
            for person_b in self.roommates[i+1:]:
                score = self.analyzer.calculate_relationship_health(person_a, person_b)
                relationship_scores[f"{person_a}-{person_b}"] = score
        
        # Get key patterns
        patterns_temporal = self.analyzer.analyze_temporal_patterns()
        patterns_triggers = self.analyzer.analyze_triggers()
        key_patterns = [
            f"{p.description}" for p in patterns_temporal + patterns_triggers
        ][:5]
        
        insight = HouseholdInsight(
            total_conflicts=total_conflicts,
            conflict_trend=trend,
            most_common_topic=most_common_topic or "unknown",
            most_common_day=most_common_day or "unknown",
            average_resolution_time_hours=avg_resolution_time,
            relationship_health_scores=relationship_scores,
            key_patterns=key_patterns
        )
        
        return insight
    
    def see_insights(self, insight: HouseholdInsight):
        """Pretty print insights.
        
        Args:
            insight: HouseholdInsight object
        """
        print("\n" + "="*60)
        print("HOUSEHOLD CONFLICT INSIGHTS")
        print("="*60)
        
        print(f"\n**Overall Statistics:**")
        print(f"  • Total conflicts: {insight.total_conflicts}")
        print(f"  • Trend: {insight.conflict_trend}")
        print(f"  • Most common topic: {insight.most_common_topic}")
        print(f"  • Peak conflict day: {insight.most_common_day}")
        print(f"  • Avg resolution time: {insight.average_resolution_time_hours:.1f} hours")
        
        if insight.relationship_health_scores:
            print(f"\n**Relationship Health Scores (0-100):**")
            for pair, score in insight.relationship_health_scores.items():
                status = "🟢 Good" if score > 70 else "🟡 Fair" if score > 50 else "🔴 Poor"
                print(f"  • {pair}: {score:.0f} {status}")
        
        if insight.key_patterns:
            print(f"\n**Key Patterns Identified:**")
            for i, pattern in enumerate(insight.key_patterns, 1):
                print(f"  {i}. {pattern}")
        
        print("="*60 + "\n")
    
    def search_patterns(self, query: str) -> List[str]:
        """Search for patterns matching a query.
        
        Args:
            query: Search query (e.g., "Monday conflicts", "dish issues")
            
        Returns:
            List of matching patterns
        """
        print(f"\n🔍 Searching patterns for: '{query}'")
        
        results = self.hindsight.recall_patterns(
            pattern_type="all",
            confidence_min=0.6
        )
        
        return results or [f"No patterns found for '{query}'"]
    
    def get_intervention_strategies(self, person_a: str, person_b: str) -> List[str]:
        """Get intervention strategies for a roommate pair.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            List of intervention strategies
        """
        strategies = self.analyzer.identify_intervention_points(person_a, person_b)
        
        print(f"\n💡 Intervention strategies for {person_a} and {person_b}:")
        for i, strategy in enumerate(strategies, 1):
            print(f"   {i}. {strategy}")
        
        return strategies
    
    def get_memory_summary(self) -> Dict:
        """Get summary of memory stored in Hindsight.
        
        Returns:
            Memory statistics
        """
        stats = self.hindsight.get_stats()
        
        print(f"\n📦 Memory Bank Status:")
        print(f"   Memory Bank ID: {stats['memory_bank_id']}")
        print(f"   Total conflicts stored: {stats['total_conflicts']}")
        print(f"   Total resolutions: {stats['total_resolutions']}")
        print(f"   Observations consolidated: {stats['total_observations']}")
        print(f"   Memory size: {stats['memory_size_bytes']} bytes")
        
        return stats
    
    def print_dispute_timeline(self):
        """Print timeline of conflicts for visualization.
        
        Returns:
            None
        """
        if not self.analyzer.conflict_history:
            print("\n📅 No conflicts recorded yet.")
            return
        
        print("\n" + "="*60)
        print("CONFLICT TIMELINE")
        print("="*60)
        
        for conflict in sorted(self.analyzer.conflict_history, 
                              key=lambda x: x.timestamp, reverse=True)[:10]:
            status = "✅ Resolved" if conflict.resolved else "🔴 Unresolved"
            timestamp = conflict.timestamp.strftime("%a %I:%M %p")
            print(f"\n[{timestamp}] {conflict.person_a} ←→ {conflict.person_b}")
            print(f"  Topic: {conflict.topic}")
            print(f"  Severity: {conflict.severity}")
            print(f"  Status: {status}")
            if conflict.resolution_date:
                hours = (conflict.resolution_date - conflict.timestamp).total_seconds() / 3600
                print(f"  Resolved in: {hours:.1f} hours")
        
        print("\n" + "="*60 + "\n")
