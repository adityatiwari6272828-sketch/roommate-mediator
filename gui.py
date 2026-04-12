"""Tkinter GUI for Roommate Conflict Mediator."""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime, timedelta
from src.mediator import RoommateMediator
from src.models import Conflict


class RoommateConflictGUI:
    """Tkinter GUI application for Roommate Conflict Mediator."""
    
    def __init__(self, root):
        """Initialize the GUI."""
        self.root = root
        self.root.title("Roommate Conflict Mediator")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Styling
        style = ttk.Style()
        style.theme_use('clam')
        
        self.mediator = None
        self.roommates = []
        self.conflict_ids = {}  # Map conflict to ID for tracking
        
        # Main container
        container = ttk.Frame(root)
        container.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        # Create all frames
        for F in (SetupFrame, LogConflictFrame, RecommendationsFrame, InsightsFrame, HistoryFrame):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame(SetupFrame)
    
    def show_frame(self, cont):
        """Show a specific frame."""
        frame = self.frames[cont]
        frame.tkraise()
        if hasattr(frame, 'refresh'):
            frame.refresh()


class SetupFrame(ttk.Frame):
    """Setup frame for household configuration."""
    
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller
        
        # Title
        title = ttk.Label(self, text="🏠 Roommate Conflict Mediator Setup", 
                         font=("Arial", 16, "bold"))
        title.pack(pady=20)
        
        # Household ID
        ttk.Label(self, text="Household ID:").pack(anchor=tk.W, padx=20)
        self.household_id = ttk.Entry(self, width=40)
        self.household_id.insert(0, "apartment_456")
        self.household_id.pack(padx=20, pady=5)
        
        # Roommates
        ttk.Label(self, text="Roommates (comma-separated):").pack(anchor=tk.W, padx=20)
        self.roommates_entry = ttk.Entry(self, width=40)
        self.roommates_entry.insert(0, "Alice,Bob")
        self.roommates_entry.pack(padx=20, pady=5)
        
        # Initialize button
        ttk.Button(self, text="Initialize Mediator", 
                  command=self.initialize).pack(pady=20)
        
        # Status
        self.status = ttk.Label(self, text="", foreground="green")
        self.status.pack(pady=10)
    
    def initialize(self):
        """Initialize the mediator with given household info."""
        household_id = self.household_id.get().strip()
        roommates_str = self.roommates_entry.get().strip()
        
        if not household_id or not roommates_str:
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        try:
            roommates = [r.strip() for r in roommates_str.split(",")]
            
            # Initialize mediator
            self.controller.mediator = RoommateMediator(household_id, roommates)
            self.controller.roommates = roommates
            
            self.status.config(text=f"✅ Initialized: {household_id} with {len(roommates)} roommates")
            
            # Show next frame after 1 second
            self.after(1000, lambda: self.controller.show_frame(LogConflictFrame))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize: {str(e)}")


class LogConflictFrame(ttk.Frame):
    """Frame for logging conflicts."""
    
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller
        
        # Navigation buttons
        nav_frame = ttk.Frame(self)
        nav_frame.pack(fill=tk.X, pady=5)
        ttk.Button(nav_frame, text="← Back", command=lambda: controller.show_frame(SetupFrame)).pack(side=tk.LEFT)
        ttk.Button(nav_frame, text="Show Recommendations →", 
                  command=lambda: controller.show_frame(RecommendationsFrame)).pack(side=tk.RIGHT)
        
        # Title
        title = ttk.Label(self, text="📝 Log a Conflict", font=("Arial", 14, "bold"))
        title.pack(pady=15)
        
        # Main container
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Person A
        ttk.Label(main_frame, text="Person A:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.person_a = ttk.Combobox(main_frame, state="readonly", width=25)
        self.person_a.grid(row=0, column=1, pady=5)
        
        # Person B
        ttk.Label(main_frame, text="Person B:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.person_b = ttk.Combobox(main_frame, state="readonly", width=25)
        self.person_b.grid(row=1, column=1, pady=5)
        
        # Topic
        ttk.Label(main_frame, text="Topic:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.topic = ttk.Combobox(main_frame, state="readonly", width=25,
                                 values=["dishes", "noise", "cleanliness", "personal_space", "cooking", "temperature", "guests", "other"])
        self.topic.grid(row=2, column=1, pady=5)
        
        # Severity
        ttk.Label(main_frame, text="Severity:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.severity = ttk.Combobox(main_frame, state="readonly", width=25,
                                     values=["low", "medium", "high", "critical"])
        self.severity.set("medium")
        self.severity.grid(row=3, column=1, pady=5)
        
        # Description
        ttk.Label(main_frame, text="Description:").grid(row=4, column=0, sticky=tk.NW, pady=5)
        self.description = tk.Text(main_frame, height=4, width=28)
        self.description.grid(row=4, column=1, pady=5)
        
        # Context
        ttk.Label(main_frame, text="Context (optional):").grid(row=5, column=0, sticky=tk.NW, pady=5)
        self.context = tk.Text(main_frame, height=3, width=28)
        self.context.grid(row=5, column=1, pady=5)
        
        # Log button
        ttk.Button(main_frame, text="Log Conflict", command=self.log_conflict).grid(row=6, column=1, pady=15, sticky=tk.E)
        
        # Status
        self.status = ttk.Label(self, text="", foreground="green")
        self.status.pack(pady=5)
    
    def refresh(self):
        """Refresh roommate options."""
        if self.controller.roommates:
            self.person_a['values'] = self.controller.roommates
            self.person_b['values'] = self.controller.roommates
    
    def log_conflict(self):
        """Log a conflict."""
        if not self.controller.mediator:
            messagebox.showerror("Error", "Please initialize mediator first")
            return
        
        person_a = self.person_a.get()
        person_b = self.person_b.get()
        topic = self.topic.get()
        severity = self.severity.get()
        description = self.description.get("1.0", tk.END).strip()
        context = self.context.get("1.0", tk.END).strip()
        
        if not all([person_a, person_b, topic, description]):
            messagebox.showerror("Error", "Please fill in all required fields")
            return
        
        if person_a == person_b:
            messagebox.showerror("Error", "Person A and Person B must be different")
            return
        
        try:
            conflict_id = self.controller.mediator.log_conflict(
                person_a=person_a,
                person_b=person_b,
                topic=topic,
                severity=severity,
                description=description,
                context=context
            )
            
            self.status.config(text=f"✅ Conflict logged: {conflict_id}", foreground="green")
            
            # Clear fields
            self.description.delete("1.0", tk.END)
            self.context.delete("1.0", tk.END)
            self.person_a.set("")
            self.person_b.set("")
            self.topic.set("")
            self.severity.set("medium")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to log conflict: {str(e)}")


class RecommendationsFrame(ttk.Frame):
    """Frame for showing recommendations."""
    
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller
        
        # Navigation
        nav_frame = ttk.Frame(self)
        nav_frame.pack(fill=tk.X, pady=5)
        ttk.Button(nav_frame, text="← Log Conflict", command=lambda: controller.show_frame(LogConflictFrame)).pack(side=tk.LEFT)
        ttk.Button(nav_frame, text="Show Insights →", 
                  command=lambda: controller.show_frame(InsightsFrame)).pack(side=tk.RIGHT)
        
        # Title
        title = ttk.Label(self, text="💡 Mediation Recommendations", font=("Arial", 14, "bold"))
        title.pack(pady=15)
        
        # Queries frame
        query_frame = ttk.LabelFrame(self, text="Get Recommendation")
        query_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Label(query_frame, text="Person A:").grid(row=0, column=0, padx=5, pady=5)
        self.query_a = ttk.Combobox(query_frame, state="readonly", width=15)
        self.query_a.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(query_frame, text="Person B:").grid(row=0, column=2, padx=5, pady=5)
        self.query_b = ttk.Combobox(query_frame, state="readonly", width=15)
        self.query_b.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Button(query_frame, text="Get Recommendation", 
                  command=self.get_recommendation).grid(row=0, column=4, padx=5, pady=5)
        
        # Results
        ttk.Label(self, text="Recommendation:").pack(anchor=tk.W, padx=20, pady=(10, 0))
        self.results = scrolledtext.ScrolledText(self, height=15, width=80, wrap=tk.WORD)
        self.results.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
    
    def refresh(self):
        """Refresh roommate options."""
        if self.controller.roommates:
            self.query_a['values'] = self.controller.roommates
            self.query_b['values'] = self.controller.roommates
    
    def get_recommendation(self):
        """Get mediation recommendation."""
        if not self.controller.mediator:
            messagebox.showerror("Error", "Please initialize mediator first")
            return
        
        person_a = self.query_a.get()
        person_b = self.query_b.get()
        
        if not person_a or not person_b:
            messagebox.showerror("Error", "Please select both people")
            return
        
        if person_a == person_b:
            messagebox.showerror("Error", "Must select different people")
            return
        
        try:
            rec = self.controller.mediator.get_recommendations(person_a, person_b)
            
            if rec:
                text = f"""
📋 MEDIATION RECOMMENDATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

• Between: {person_a} & {person_b}
• Confidence: {rec.confidence*100:.0f}%
• Success Probability: {rec.success_probability*100:.0f}%

🎯 RECOMMENDATION:
{rec.recommendation_text}

📊 REASONING:
"""
                for i, reason in enumerate(rec.reasoning, 1):
                    text += f"\n{i}. {reason}"
                
                text += "\n\n📚 SIMILAR PAST CASES:\n"
                if rec.similar_past_cases:
                    for i, case in enumerate(rec.similar_past_cases[:3], 1):
                        text += f"\n{i}. {case}"
                else:
                    text += "\nNo similar past cases found."
                
                text += "\n\n✅ NEXT STEPS:\n"
                for i, step in enumerate(rec.next_steps, 1):
                    text += f"\n{i}. {step}"
            else:
                text = "⚠️ No recommendation available yet. Log more conflicts first."
            
            self.results.delete("1.0", tk.END)
            self.results.insert(tk.END, text)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get recommendation: {str(e)}")


class InsightsFrame(ttk.Frame):
    """Frame for showing household insights."""
    
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller
        
        # Navigation
        nav_frame = ttk.Frame(self)
        nav_frame.pack(fill=tk.X, pady=5)
        ttk.Button(nav_frame, text="← Recommendations", 
                  command=lambda: controller.show_frame(RecommendationsFrame)).pack(side=tk.LEFT)
        ttk.Button(nav_frame, text="Show History →", 
                  command=lambda: controller.show_frame(HistoryFrame)).pack(side=tk.RIGHT)
        
        # Title
        title = ttk.Label(self, text="📊 Household Insights", font=("Arial", 14, "bold"))
        title.pack(pady=15)
        
        # Refresh button
        ttk.Button(self, text="Refresh Insights", command=self.refresh_insights).pack(pady=10)
        
        # Results
        self.results = scrolledtext.ScrolledText(self, height=20, width=80, wrap=tk.WORD)
        self.results.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
    
    def refresh_insights(self):
        """Get and display insights."""
        if not self.controller.mediator:
            messagebox.showerror("Error", "Please initialize mediator first")
            return
        
        try:
            insights = self.controller.mediator.get_insights()
            
            text = f"""
📊 HOUSEHOLD ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏠 Household: {self.controller.mediator.household_id}
👥 Roommates: {', '.join(self.controller.roommates)}

📈 CONFLICT STATISTICS
─────────────────────────
• Total Conflicts: {insights.total_conflicts}
• Conflict Trend: {insights.conflict_trend}
• Avg Resolution Time: {insights.average_resolution_time_hours:.1f} hours

🔴 RELATIONSHIP HEALTH SCORES
─────────────────────────
"""
            
            for pair, score in insights.relationship_health_scores.items():
                bar = "█" * int(score/10) + "░" * (10 - int(score/10))
                text += f"\n{pair}: {bar} {score:.0f}/100"
            
            text += "\n\n🎯 KEY PATTERNS DETECTED\n─────────────────────────\n"
            for i, pattern in enumerate(insights.key_patterns[:5], 1):
                text += f"\n{i}. {pattern}"
            
            text += f"\n\n⏰ MOST COMMON ISSUE TIME\n─────────────────────────\nMost conflicts occur on: {insights.most_common_day}"
            
            text += f"\n\n🔥 TOP CONFLICT TOPIC\n─────────────────────────\n{insights.most_common_topic}"
            
            self.results.delete("1.0", tk.END)
            self.results.insert(tk.END, text)
            
        except Exception as e:
            self.results.delete("1.0", tk.END)
            self.results.insert(tk.END, f"Error loading insights: {str(e)}")
    
    def refresh(self):
        """Auto-refresh when frame is shown."""
        self.refresh_insights()


class HistoryFrame(ttk.Frame):
    """Frame for viewing conflict history."""
    
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller
        
        # Navigation
        nav_frame = ttk.Frame(self)
        nav_frame.pack(fill=tk.X, pady=5)
        ttk.Button(nav_frame, text="← Insights", 
                  command=lambda: controller.show_frame(InsightsFrame)).pack(side=tk.LEFT)
        
        # Title
        title = ttk.Label(self, text="📜 Conflict History", font=("Arial", 14, "bold"))
        title.pack(pady=15)
        
        # Refresh button
        ttk.Button(self, text="Refresh History", command=self.load_history).pack(pady=10)
        
        # Results
        self.history_text = scrolledtext.ScrolledText(self, height=20, width=80, wrap=tk.WORD)
        self.history_text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
    
    def load_history(self):
        """Load and display conflict history."""
        if not self.controller.mediator:
            messagebox.showerror("Error", "Please initialize mediator first")
            return
        
        try:
            conflicts = self.controller.mediator.analyzer.conflict_history
            
            if not conflicts:
                text = "No conflicts recorded yet."
            else:
                text = f"📜 CONFLICT HISTORY ({len(conflicts)} total)\n"
                text += "━" * 60 + "\n\n"
                
                for i, conflict in enumerate(conflicts, 1):
                    resolved_status = "✅ RESOLVED" if conflict.resolved else "❌ OUTSTANDING"
                    
                    text += f"{i}. {conflict.person_a} ↔ {conflict.person_b}\n"
                    text += f"   Topic: {conflict.topic}\n"
                    text += f"   Severity: {conflict.severity}\n"
                    text += f"   Time: {conflict.timestamp.strftime('%b %d, %I:%M %p')}\n"
                    text += f"   Status: {resolved_status}\n"
                    text += f"   Description: {conflict.description}\n"
                    
                    if conflict.resolution_notes:
                        text += f"   Resolution: {conflict.resolution_notes}\n"
                    
                    text += "\n"
            
            self.history_text.delete("1.0", tk.END)
            self.history_text.insert(tk.END, text)
            
        except Exception as e:
            self.history_text.delete("1.0", tk.END)
            self.history_text.insert(tk.END, f"Error loading history: {str(e)}")
    
    def refresh(self):
        """Auto-refresh when frame is shown."""
        self.load_history()


def main():
    """Run the GUI application."""
    root = tk.Tk()
    app = RoommateConflictGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
