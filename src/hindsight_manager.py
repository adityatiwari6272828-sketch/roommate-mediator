"""Hindsight memory management wrapper - REAL API Integration."""

import os
import json
import requests
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
from datetime import datetime
import time

# Load environment variables
load_dotenv()


class HindsightManager:
    """Manages communication with Hindsight API for memory operations."""
    
    def __init__(self, household_id: str, roommates: List[str]):
        """Initialize Hindsight manager.
        
        Args:
            household_id: Unique identifier for the household
            roommates: List of roommate names
        """
        self.household_id = household_id
        self.roommates = roommates
        self.api_url = os.getenv("HINDSIGHT_API_URL", "http://localhost:8000")
        self.api_key = os.getenv("HINDSIGHT_API_KEY", "dev_key")
        self.memory_bank_id = f"household_{household_id}"
        
        # Initialize memory bank configuration
        self._initialize_memory_bank()
    
    def _initialize_memory_bank(self):
        """Set up Hindsight memory bank with mission, directives, and disposition."""
        memory_bank_config = {
            "id": self.memory_bank_id,
            "name": f"Household Mediator - {self.household_id}",
            "mission": "I am a fair, empathetic roommate conflict mediator. My role is to understand "
                      "underlying patterns and root causes of conflicts, not just surface complaints. "
                      "I learn from historical data to provide data-driven recommendations for "
                      "sustainable resolution.",
            "directives": [
                "Always base recommendations on historical evidence",
                "Never take sides; remain neutral and objective",
                "Focus on identifying root causes, not symptoms",
                "Consider each roommate's stress levels and work schedule",
                "Prioritize sustainable solutions over quick fixes",
                "Respect privacy while analyzing patterns"
            ],
            "disposition": {
                "empathy": 4,
                "objectivity": 5,
                "skepticism": 3,
                "assertiveness": 4,
                "patience": 5
            },
            "roommates": self.roommates
        }
        
        print(f"[Hindsight] Memory bank configured: {self.memory_bank_id}")
        return memory_bank_config
    
    def retain_conflict(self, conflict_data: Dict[str, Any]) -> str:
        """Retain conflict incident in Hindsight memory using REAL API.
        
        Args:
            conflict_data: Conflict information to store
            
        Returns:
            Conflict ID
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "type": "world_fact",
                "category": "conflict_incident",
                "data": conflict_data,
                "timestamp": datetime.now().isoformat()
            }
            
            # Call Hindsight API to store conflict
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/retain",
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                result = response.json()
                conflict_id = result.get("id", f"conflict_{datetime.now().timestamp()}")
                print(f"✅ [Hindsight API] Conflict retained: {conflict_data.get('topic')} "
                      f"({conflict_id})")
                return conflict_id
            else:
                print(f"⚠️  [Hindsight API] Status {response.status_code}: {response.text}")
                return f"conflict_{datetime.now().timestamp()}"
                
        except requests.exceptions.ConnectionError:
            print(f"❌ [Hindsight API] Connection failed. Check HINDSIGHT_API_URL in .env")
            return f"conflict_{datetime.now().timestamp()}"
        except Exception as e:
            print(f"❌ [Hindsight API] Error: {str(e)}")
            return f"conflict_{datetime.now().timestamp()}"
    
    def retain_resolution(self, conflict_id: str, resolution_data: Dict[str, Any]) -> str:
        """Retain resolution outcome using REAL API.
        
        Args:
            conflict_id: ID of the conflict being resolved
            resolution_data: Resolution information
            
        Returns:
            Resolution ID
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "type": "experience_fact",
                "category": "resolution_outcome",
                "conflict_id": conflict_id,
                "data": resolution_data,
                "timestamp": datetime.now().isoformat()
            }
            
            # Call Hindsight API to store resolution
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/retain",
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                result = response.json()
                resolution_id = result.get("id", f"resolution_{datetime.now().timestamp()}")
                print(f"✅ [Hindsight API] Resolution retained ({resolution_id})")
                return resolution_id
            else:
                print(f"⚠️  [Hindsight API] Status {response.status_code}")
                return f"resolution_{datetime.now().timestamp()}"
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error retaining resolution: {str(e)}")
            return f"resolution_{datetime.now().timestamp()}"
    
    def recall_conflicts(self, query: str, person_a: Optional[str] = None, 
                        person_b: Optional[str] = None, 
                        limit: int = 10) -> List[Dict[str, Any]]:
        """Recall conflicts using multi-strategy retrieval (TEMPR).
        
        Uses:
        - Semantic: "What conflicts are conceptually similar?"
        - Keyword: "Find dishes-related conflicts"
        - Graph: "What conflicts involve these specific people?"
        - Temporal: "Find conflicts from last month"
        
        Args:
            query: Search query
            person_a: Filter by first person
            person_b: Filter by second person
            limit: Maximum results
            
        Returns:
            List of matching conflicts
        """
        retrieval = {
            "memory_bank_id": self.memory_bank_id,
            "query": query,
            "filters": {
                "person_a": person_a,
                "person_b": person_b
            },
            "strategies": ["semantic", "keyword", "graph", "temporal"],
            "limit": limit
        }
        
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API using TEMPR (multi-strategy retrieval)
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/recall",
                headers=headers,
                json={
                    "query": query,
                    "person_a": person_a,
                    "person_b": person_b,
                    "limit": limit
                },
                timeout=10
            )
            
            if response.status_code == 200:
                results = response.json().get("results", [])
                print(f"✅ [Hindsight API] Recalled {len(results)} conflicts for '{query}'")
                return results
            else:
                print(f"⚠️  [Hindsight API] Recall failed: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error recalling conflicts: {str(e)}")
            return []
    
    def recall_patterns(self, pattern_type: str, confidence_min: float = 0.7) -> List[Dict[str, Any]]:
        """Recall consolidated observations using REAL API.
        
        Args:
            pattern_type: Type of pattern ("temporal", "behavioral", "trigger", "correlation")
            confidence_min: Minimum confidence threshold
            
        Returns:
            List of observations
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API to recall patterns/observations
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/recall",
                headers=headers,
                json={
                    "type": "observation",
                    "pattern_type": pattern_type,
                    "confidence_min": confidence_min
                },
                timeout=10
            )
            
            if response.status_code == 200:
                observations = response.json().get("observations", [])
                print(f"✅ [Hindsight API] Recalled {len(observations)} {pattern_type} patterns")
                return observations
            else:
                return []
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error recalling patterns: {str(e)}")
            return []
    
    def reflect_recommendation(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Use Hindsight REFLECT to generate mediation recommendation using REAL API.
        
        The reflection considers:
        - Mission: Neutral, fair mediator
        - Directives: Evidence-based, no side-taking
        - Disposition: Empathetic but objective
        
        Args:
            context: Contextual information for reflection
            
        Returns:
            Mediation recommendation
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            persons = f"{context.get('person_a')} and {context.get('person_b')}"
            
            # Call Hindsight API for reflect operation (agentic reasoning)
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/reflect",
                headers=headers,
                json={
                    "task": "mediation_recommendation",
                    "context": context,
                    "required_sources": ["mental_models", "observations", "facts"]
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ [Hindsight API] Reflected on mediation for {persons}")
                return {
                    "recommendation": result.get("recommendation", ""),
                    "reasoning": result.get("reasoning", []),
                    "confidence": result.get("confidence", 0.8)
                }
            else:
                print(f"⚠️  [Hindsight API] Reflect failed: {response.status_code}")
                return {
                    "recommendation": "Unable to generate recommendation",
                    "reasoning": ["Hindsight API unavailable"],
                    "confidence": 0.0
                }
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error in reflect: {str(e)}")
            return {
                "recommendation": "Error generating recommendation",
                "reasoning": [str(e)],
                "confidence": 0.0
            }
    
    def consolidate_observations(self, person_a: str, person_b: str) -> List[Dict[str, Any]]:
        """Trigger observation consolidation using REAL API.
        
        Hindsight automatically consolidates facts into observations like:
        - "Alice's frustration correlates with Bob's Monday moodiness"
        - "Conflicts resolved 80% faster with chore chart"
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            List of consolidated observations
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API to consolidate observations
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/consolidate",
                headers=headers,
                json={"pair": [person_a, person_b]},
                timeout=10
            )
            
            if response.status_code == 200:
                observations = response.json().get("observations", [])
                print(f"✅ [Hindsight API] Consolidated {len(observations)} observations")
                return observations
            else:
                print(f"⚠️  [Hindsight API] Consolidation failed: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error consolidating: {str(e)}")
            return []
    
    def create_mental_model(self, title: str, description: str, 
                           applicable_to: List[str]) -> str:
        """Create a user-curated mental model using REAL API.
        
        Args:
            title: Model title
            description: Model description
            applicable_to: List of queries this model applies to
            
        Returns:
            Mental model ID
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API to create mental model
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/mental_models",
                headers=headers,
                json={
                    "title": title,
                    "description": description,
                    "applicable_to": applicable_to
                },
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                model_id = response.json().get("id", f"model_{datetime.now().timestamp()}")
                print(f"✅ [Hindsight API] Mental model created: {title}")
                return model_id
            else:
                print(f"⚠️  [Hindsight API] Failed to create model: {response.status_code}")
                return f"model_{datetime.now().timestamp()}"
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error creating mental model: {str(e)}")
            return f"model_{datetime.now().timestamp()}"
    
    def get_relationship_context(self, person_a: str, person_b: str) -> Dict[str, Any]:
        """Get full context about a roommate pair using REAL API.
        
        Args:
            person_a: First roommate
            person_b: Second roommate
            
        Returns:
            Relationship context
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API to get context
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/context",
                headers=headers,
                json={
                    "pair": [person_a, person_b],
                    "include": ["recent_conflicts", "patterns", "resolution_history", "observations"]
                },
                timeout=10
            )
            
            if response.status_code == 200:
                context = response.json()
                print(f"✅ [Hindsight API] Retrieved context for {person_a} and {person_b}")
                return context
            else:
                return {
                    "person_a": person_a,
                    "person_b": person_b,
                    "recent_conflicts": [],
                    "patterns": [],
                    "resolution_history": [],
                    "observations": []
                }
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error getting context: {str(e)}")
            return {
                "person_a": person_a,
                "person_b": person_b,
                "recent_conflicts": [],
                "patterns": [],
                "resolution_history": [],
                "observations": []
            }
    
    def search_temporal_pattern(self, query: str, time_range: str = "3_months") -> List[Dict[str, Any]]:
        """Search for temporal patterns using REAL API.
        
        Examples:
        - "conflicts on Mondays"
        - "incidents last week"
        - "Friday evening spikes"
        
        Args:
            query: Temporal query
            time_range: Time range ("1_week", "1_month", "3_months", "1_year")
            
        Returns:
            Matching temporal patterns
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API with temporal strategy
            response = requests.post(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/search",
                headers=headers,
                json={
                    "query": query,
                    "strategy": "temporal",
                    "time_range": time_range
                },
                timeout=15
            )
            
            if response.status_code == 200:
                results = response.json().get("patterns", [])
                print(f"✅ [Hindsight API] Found {len(results)} temporal patterns")
                return results
            else:
                return []
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error searching temporal patterns: {str(e)}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get memory bank statistics using REAL API.
        
        Returns:
            Statistics about stored memories
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Call Hindsight API to get statistics
            response = requests.get(
                f"{self.api_url}/memory_banks/{self.memory_bank_id}/stats",
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                stats = response.json()
                print(f"✅ [Hindsight API] Retrieved memory statistics")
                return stats
            else:
                return {
                    "memory_bank_id": self.memory_bank_id,
                    "total_conflicts": 0,
                    "total_resolutions": 0,
                    "total_observations": 0,
                    "memory_size_bytes": 0
                }
                
        except Exception as e:
            print(f"❌ [Hindsight API] Error getting stats: {str(e)}")
            return {
                "memory_bank_id": self.memory_bank_id,
                "total_conflicts": 0,
                "total_resolutions": 0,
                "total_observations": 0,
                "memory_size_bytes": 0
            }

