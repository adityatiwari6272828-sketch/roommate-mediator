"""Conflict analysis and pattern detection engine."""

from typing import List, Dict, Any, Tuple, Optional
from datetime import datetime, timedelta
from collections import Counter, defaultdict
from src.models import Conflict, Observation, RoommateProfile
import json


class ConflictAnalyzer:
    """Analyzes conflicts to identify patterns and root causes."""
    
    def __init__(self, hindsight_manager):
        """Initialize analyzer.
        
        Args:
            hindsight_manager: HindsightManager instance for memory operations
        """
        self.hindsight = hindsight_manager
        self.conflict_history: List[Conflict] = []
    
    def add_conflict(self, conflict: Conflict):
        """Add conflict to history for analysis.
        
        Args:
            conflict: Conflict instance
        """
        self.conflict_history.append(conflict)
    
    def analyze_temporal_patterns(self) -> List[Observation]:
        """Analyze temporal patterns in conflicts.
        
        Returns observations like:
        - "70% of conflicts occur on Monday mornings"
        - "Conflict frequency spikes after 6 PM"
        - "Weekends have 50% fewer conflicts"
        
        Returns:
            List of temporal observations
        """
        if not self.conflict_history:
            return []
        
        patterns = []
        
        # Analyze by day of week
        day_counts = Counter()
        for conflict in self.conflict_history:
            day = conflict.timestamp.strftime("%A")
            day_counts[day] += 1
        
        total = len(self.conflict_history)
        if day_counts:
            max_day = day_counts.most_common(1)[0]
            percentage = (max_day[1] / total) * 100
            
            if percentage > 50:
                patterns.append(Observation(
                    title=f"Peak Conflict Day: {max_day[0]}",
                    description=f"{percentage:.1f}% of all conflicts occur on {max_day[0]}s",
                    confidence=0.75,
                    pattern_type="temporal",
                    evidence_count=max_day[1],
                    examples=[f"{conflict.topic} conflict on {conflict.timestamp.strftime('%A')}" 
                             for conflict in self.conflict_history if conflict.timestamp.strftime("%A") == max_day[0]][:3],
                    recommendation=f"Be extra mindful of stress and communication on {max_day[0]}s. "
                                 f"Schedule preventive check-ins before this day rolls around."
                ))
        
        # Analyze by hour
        hour_counts = Counter()
        for conflict in self.conflict_history:
            hour = conflict.timestamp.hour
            hour_counts[hour] += 1
        
        if hour_counts:
            peak_hour = hour_counts.most_common(1)[0]
            patterns.append(Observation(
                title=f"Peak Conflict Hour: {peak_hour[0]}:00",
                description=f"Most conflicts occur around {peak_hour[0]}:00",
                confidence=0.70,
                pattern_type="temporal",
                evidence_count=peak_hour[1],
                examples=[],
                recommendation=f"Buffer this time period with extra patience and communication."
            ))
        
        return patterns
    
    def analyze_behavioral_patterns(self, person_a: str, person_b: str) -> List[Observation]:
        """Analyze behavioral patterns between two roommates.
        
        Returns observations like:
        - "Person B becomes defensive when criticized about chores"
        - "Person A tends to escalate tone during conflicts"
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            List of behavioral observations
        """
        pair_conflicts = [c for c in self.conflict_history 
                         if (c.person_a == person_a and c.person_b == person_b) or
                            (c.person_a == person_b and c.person_b == person_a)]
        
        patterns = []
        
        if not pair_conflicts:
            return patterns
        
        # Analyze who initiates conflicts
        initiator_counts = Counter()
        for conflict in pair_conflicts:
            initiator_counts[conflict.person_a] += 1
        
        if initiator_counts:
            initiator = initiator_counts.most_common(1)[0]
            percentage = (initiator[1] / len(pair_conflicts)) * 100
            
            patterns.append(Observation(
                title=f"{initiator[0]} Often Initiates Conflicts",
                description=f"{initiator[0]} initiates {percentage:.1f}% of conflicts between them",
                confidence=0.65,
                pattern_type="behavioral",
                evidence_count=initiator[1],
                examples=[],
                recommendation=f"Consider whether {initiator[0]}'s concerns are being heard "
                             f"proactively, or if suppressed issues are building up."
            ))
        
        return patterns
    
    def analyze_triggers(self) -> List[Observation]:
        """Analyze what triggers conflicts.
        
        Returns observations like:
        - "Dishes are mentioned in 40% of all conflicts"
        - "Noise complaints spike after 8 PM"
        
        Returns:
            List of trigger observations
        """
        patterns = []
        
        topic_counts = Counter()
        for conflict in self.conflict_history:
            topic_counts[conflict.topic] += 1
        
        total = len(self.conflict_history)
        if topic_counts and total > 0:
            top_topics = topic_counts.most_common(3)
            
            for topic, count in top_topics:
                percentage = (count / total) * 100
                patterns.append(Observation(
                    title=f"Frequent Topic: {topic.title()}",
                    description=f"'{topic}' related conflicts account for {percentage:.1f}% of all disputes",
                    confidence=0.8,
                    pattern_type="trigger",
                    evidence_count=count,
                    examples=[conflict.description for conflict in self.conflict_history 
                             if conflict.topic == topic][:3],
                    recommendation=f"Focus conflict resolution efforts on {topic}. "
                                 f"Create preventive systems or agreements around this topic."
                ))
        
        return patterns
    
    def analyze_correlations(self) -> List[Observation]:
        """Analyze correlations between stressors and conflicts.
        
        Returns observations like:
        - "Conflicts spike 80% after person B has work meetings"
        - "Low sleep correlates with sensitivity to noise complaints"
        
        Returns:
            List of correlation observations
        """
        patterns = []
        
        # This is a simplified example; real implementation would use
        # external data sources (calendars, fitness trackers, etc.)
        
        severity_distribution = Counter()
        for conflict in self.conflict_history:
            severity_distribution[conflict.severity] += 1
        
        total = len(self.conflict_history)
        if total > 0:
            high_severity_pct = (severity_distribution.get("high", 0) + 
                               severity_distribution.get("critical", 0)) / total * 100
            
            if high_severity_pct > 20:
                patterns.append(Observation(
                    title="High Escalation Rate",
                    description=f"{high_severity_pct:.1f}% of conflicts reach high severity",
                    confidence=0.8,
                    pattern_type="correlation",
                    evidence_count=int(high_severity_pct / 100 * total),
                    examples=[],
                    recommendation="Implement early intervention strategies before conflicts escalate. "
                                 "Focus on preventing escalation rather than managing full conflicts."
                ))
        
        return patterns
    
    def get_conflict_trend(self) -> str:
        """Determine if conflicts are increasing, stable, or decreasing.
        
        Returns:
            Trend string: "increasing", "stable", "decreasing"
        """
        if len(self.conflict_history) < 2:
            return "insufficient_data"
        
        recent = self.conflict_history[-10:]
        older = self.conflict_history[:-10] if len(self.conflict_history) > 10 else self.conflict_history[:10]
        
        recent_count = len(recent)
        older_count = len(older)
        
        if not older_count:
            return "insufficient_data"
        
        trend_ratio = recent_count / older_count
        
        if trend_ratio > 1.2:
            return "increasing"
        elif trend_ratio < 0.8:
            return "decreasing"
        else:
            return "stable"
    
    def get_most_common_topic(self) -> Optional[str]:
        """Get the most frequently occurring conflict topic.
        
        Returns:
            Topic string or None
        """
        if not self.conflict_history:
            return None
        
        topics = Counter(c.topic for c in self.conflict_history)
        return topics.most_common(1)[0][0]
    
    def get_most_common_day(self) -> Optional[str]:
        """Get the day of week with most conflicts.
        
        Returns:
            Day name or None
        """
        if not self.conflict_history:
            return None
        
        days = Counter(c.timestamp.strftime("%A") for c in self.conflict_history)
        return days.most_common(1)[0][0]
    
    def calculate_resolution_time(self) -> float:
        """Calculate average time to resolve conflicts (in hours).
        
        Returns:
            Average hours to resolution
        """
        resolved = [c for c in self.conflict_history if c.resolved and c.resolution_date]
        
        if not resolved:
            return 0.0
        
        total_hours = sum((c.resolution_date - c.timestamp).total_seconds() / 3600 
                         for c in resolved)
        return total_hours / len(resolved)
    
    def calculate_relationship_health(self, person_a: str, person_b: str) -> float:
        """Calculate relationship health score (0-100).
        
        Lower conflict frequency and faster resolution = higher score.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            Health score (0-100)
        """
        pair_conflicts = [c for c in self.conflict_history 
                         if (c.person_a == person_a and c.person_b == person_b) or
                            (c.person_a == person_b and c.person_b == person_a)]
        
        if not pair_conflicts:
            return 100.0  # No conflicts = perfect
        
        # Base score
        score = 100.0
        
        # Deduct for frequency
        score -= min(len(pair_conflicts) * 2, 30)  # Max -30 for frequency
        
        # Deduct for unresolved conflicts
        unresolved = sum(1 for c in pair_conflicts if not c.resolved)
        score -= min(unresolved * 5, 20)  # Max -20 for unresolved
        
        # Add back for resolution patterns
        resolved = [c for c in pair_conflicts if c.resolved]
        if resolved:
            avg_resolution_hours = sum((c.resolution_date - c.timestamp).total_seconds() / 3600 
                                     for c in resolved) / len(resolved)
            if avg_resolution_hours < 24:
                score += 15  # Quick resolution bonus
            elif avg_resolution_hours < 72:
                score += 10
        
        return max(0, min(score, 100))  # Clamp 0-100
    
    def identify_intervention_points(self, person_a: str, person_b: str) -> List[str]:
        """Identify key points for conflict prevention.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            List of intervention recommendations
        """
        recommendations = []
        
        patterns = self.analyze_temporal_patterns()
        patterns.extend(self.analyze_triggers())
        patterns.extend(self.analyze_behavioral_patterns(person_a, person_b))
        
        for pattern in patterns:
            if pattern.pattern_type in ["temporal", "trigger"]:
                recommendations.append(pattern.recommendation)
        
        return recommendations[:5]  # Top 5
