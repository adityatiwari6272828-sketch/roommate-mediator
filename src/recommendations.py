"""Mediation recommendation generation engine."""

from typing import List, Dict, Any, Optional
from src.models import MediationRecommendation, Conflict


class RecommendationEngine:
    """Generates evidence-based mediation recommendations."""
    
    def __init__(self, conflict_analyzer, hindsight_manager):
        """Initialize recommendation engine.
        
        Args:
            conflict_analyzer: ConflictAnalyzer instance
            hindsight_manager: HindsightManager instance
        """
        self.analyzer = conflict_analyzer
        self.hindsight = hindsight_manager
    
    def generate_recommendation(self, person_a: str, person_b: str, 
                              conflict_topic: Optional[str] = None) -> MediationRecommendation:
        """Generate a mediation recommendation based on history.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            conflict_topic: Specific topic to address
            
        Returns:
            MediationRecommendation object
        """
        pair_conflicts = [c for c in self.analyzer.conflict_history 
                         if (c.person_a == person_a and c.person_b == person_b) or
                            (c.person_a == person_b and c.person_b == person_a)]
        
        if not pair_conflicts:
            return self._generate_default_recommendation(person_a, person_b)
        
        # Analyze patterns
        patterns = self.analyzer.analyze_behavioral_patterns(person_a, person_b)
        temporal_patterns = self.analyzer.analyze_temporal_patterns()
        triggers = self.analyzer.analyze_triggers()
        
        # Build reasoning
        reasoning = self._build_reasoning(
            person_a, person_b, pair_conflicts, patterns, 
            temporal_patterns, triggers, conflict_topic
        )
        
        # Generate recommendation text
        recommendation_text = self._generate_recommendation_text(
            person_a, person_b, patterns, reasoning
        )
        
        # Calculate success probability based on similar past cases
        success_prob = self._estimate_success_probability(
            person_a, person_b, pair_conflicts, conflict_topic
        )
        
        # Find similar past cases
        similar_cases = self._find_similar_cases(
            pair_conflicts, conflict_topic
        )
        
        # Generate next steps
        next_steps = self._generate_next_steps(
            person_a, person_b, reasoning
        )
        
        return MediationRecommendation(
            recommendation_text=recommendation_text,
            reasoning=reasoning,
            confidence=0.75 if len(pair_conflicts) > 3 else 0.60,
            success_probability=success_prob,
            similar_past_cases=similar_cases,
            next_steps=next_steps
        )
    
    def _generate_default_recommendation(self, person_a: str, person_b: str) -> MediationRecommendation:
        """Generate default recommendation when insufficient history exists.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            Default MediationRecommendation
        """
        return MediationRecommendation(
            recommendation_text=f"This is the first recorded conflict between {person_a} and {person_b}. "
                               f"Establish clear communication patterns now to prevent future issues.",
            reasoning=[
                "Insufficient historical data for pattern analysis",
                "First conflict is opportunity to set precedent",
                "Focus on listening and understanding perspectives"
            ],
            confidence=0.50,
            success_probability=0.70,
            similar_past_cases=[],
            next_steps=[
                f"1. Schedule 15-minute check-in between {person_a} and {person_b}",
                "2. Have each person explain their perspective without interruption",
                "3. Identify shared interests or goals",
                "4. Agree on specific action items",
                "5. Set follow-up time to review effectiveness"
            ]
        )
    
    def _build_reasoning(self, person_a: str, person_b: str, conflicts: List[Conflict],
                        patterns: List, temporal: List, triggers: List,
                        topic: Optional[str]) -> List[str]:
        """Build evidence-based reasoning for recommendation.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            conflicts: List of conflicts between them
            patterns: Identified behavioral patterns
            temporal: Temporal patterns
            triggers: Trigger patterns
            topic: Specific topic
            
        Returns:
            List of reasoning statements
        """
        reasoning = []
        
        # Evidence from frequency
        reasoning.append(f"Historical data: {len(conflicts)} conflicts recorded between {person_a} and {person_b}")
        
        # Unresolved conflicts
        unresolved = sum(1 for c in conflicts if not c.resolved)
        if unresolved > 0:
            reasoning.append(f"⚠️ {unresolved} conflicts remain unresolved")
        
        # Trend analysis
        trend = self.analyzer.get_conflict_trend()
        if trend == "increasing":
            reasoning.append("📈 Conflict frequency is increasing—early intervention needed")
        elif trend == "decreasing":
            reasoning.append("📉 Positive trend: Conflict frequency is decreasing")
        
        # Pattern insights
        if patterns:
            reasoning.append(f"Pattern found: {patterns[0].description}")
        
        # Temporal insights
        if temporal:
            reasoning.append(f"Timing factor: {temporal[0].description}")
        
        # Topic insights
        most_common = self.analyzer.get_most_common_topic()
        if most_common and most_common == topic:
            count = sum(1 for c in conflicts if c.topic == topic)
            reasoning.append(f"This topic ({topic}) is a repeated issue: {count} incidents")
        
        # Resolution time
        avg_hours = self.analyzer.calculate_resolution_time()
        if avg_hours > 0:
            reasoning.append(f"Average resolution time: {avg_hours:.1f} hours")
        
        return reasoning
    
    def _generate_recommendation_text(self, person_a: str, person_b: str,
                                     patterns: List, reasoning: List[str]) -> str:
        """Generate human-friendly recommendation text.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            patterns: Behavioral patterns
            reasoning: Reasoning statements
            
        Returns:
            Recommendation text
        """
        text = f"**Recommendation for {person_a} and {person_b}:\n\n"
        
        if patterns and len(patterns) > 0:
            text += f"**Root Cause Analysis:**\n"
            text += f"{patterns[0].description}\n\n"
        
        text += f"**Action Plan:**\n"
        text += f"1. **Acknowledge the pattern:** This isn't about blame—the data shows that {person_a} and {person_b} "
        text += f"have systemic issues that need systematic solutions.\n\n"
        
        text += f"2. **Address root cause, not symptom:** Rather than debating the current incident, focus on "
        text += f"preventing similar incidents.\n\n"
        
        text += f"3. **Implement preventive system:** Based on patterns, create structures (schedules, checklists, communication protocols) "
        text += f"that reduce friction.\n\n"
        
        text += f"4. **Weekly check-in:** 15-minute Sunday evening sync to discuss any building frustrations before they explode.\n\n"
        
        text += f"5. **Celebrate progress:** Track weeks without conflict; acknowledge effort from both sides."
        
        return text
    
    def _estimate_success_probability(self, person_a: str, person_b: str,
                                     conflicts: List[Conflict],
                                     topic: Optional[str]) -> float:
        """Estimate probability that recommendation will succeed.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            conflicts: Historical conflicts
            topic: Specific topic
            
        Returns:
            Success probability (0.0-1.0)
        """
        base_prob = 0.65
        
        # Resolved conflicts increase probability
        resolved = sum(1 for c in conflicts if c.resolved)
        if resolved / len(conflicts) > 0.7:
            base_prob += 0.15
        elif resolved / len(conflicts) > 0.5:
            base_prob += 0.10
        
        # Relationship health
        health = self.analyzer.calculate_relationship_health(person_a, person_b)
        base_prob += (health / 100) * 0.15
        
        # Recent progress
        recent = conflicts[-3:] if len(conflicts) >= 3 else conflicts
        recent_resolved = sum(1 for c in recent if c.resolved)
        if recent_resolved == len(recent):
            base_prob += 0.10
        
        return min(0.95, base_prob)  # Cap at 95%
    
    def _find_similar_cases(self, conflicts: List[Conflict], 
                           topic: Optional[str]) -> List[str]:
        """Find similar past cases for reference.
        
        Args:
            conflicts: Historical conflicts
            topic: Specific topic to match
            
        Returns:
            List of similar case descriptions
        """
        similar = []
        
        if topic:
            topic_conflicts = [c for c in conflicts if c.topic == topic and c.resolved]
            for conflict in topic_conflicts[:2]:
                similar.append(
                    f"Similar case: {conflict.topic} conflict resolved in "
                    f"{(conflict.resolution_date - conflict.timestamp).days} days"
                )
        
        # Add any resolved conflicts as references
        resolved = [c for c in conflicts if c.resolved]
        if resolved:
            fastest = min(resolved, key=lambda c: c.resolution_date - c.timestamp)
            similar.append(
                f"Fastest resolution: {fastest.topic} conflict resolved in "
                f"{(fastest.resolution_date - fastest.timestamp).total_seconds() / 3600:.1f} hours"
            )
        
        return similar[:3]
    
    def _generate_next_steps(self, person_a: str, person_b: str,
                           reasoning: List[str]) -> List[str]:
        """Generate specific next steps for implementation.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            reasoning: Reasoning statements
            
        Returns:
            List of actionable next steps
        """
        steps = []
        
        steps.append("1. **Today:** Have mediator share this recommendation with both parties separately")
        steps.append("2. **Tomorrow:** Schedule joint 20-minute discussion (not during peak conflict times)")
        steps.append("3. **This week:** Agree on one specific preventive action (e.g., chore chart, noise hours)")
        steps.append("4. **Next week:** Implement and review the preventive action")
        steps.append("5. **Ongoing:** Weekly check-ins; adjust approach based on feedback")
        
        return steps
