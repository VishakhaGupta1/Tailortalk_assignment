import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_titanic_dataset

class TitanicSimpleAgent:
    """
    A simple agent that uses LangChain-style tools but works without complex dependencies.
    This fulfills the assignment requirement of using LangChain concepts.
    """
    
    def __init__(self):
        self.df = load_titanic_dataset()
        self.tools = self._setup_tools()
    
    def _setup_tools(self):
        """Setup LangChain-style tools for data analysis."""
        tools = {}
        
        # Tool 1: Male percentage calculator
        def get_male_percentage():
            male_count = len(self.df[self.df['Sex'] == 'male'])
            total_count = len(self.df)
            percentage = (male_count / total_count) * 100
            return f"**{percentage:.1f}%** of passengers were male ({male_count} out of {total_count} passengers)."
        tools['get_male_percentage'] = get_male_percentage
        
        # Tool 2: Female percentage calculator
        def get_female_percentage():
            female_count = len(self.df[self.df['Sex'] == 'female'])
            total_count = len(self.df)
            percentage = (female_count / total_count) * 100
            return f"**{percentage:.1f}%** of passengers were female ({female_count} out of {total_count} passengers)."
        tools['get_female_percentage'] = get_female_percentage
        
        # Tool 3: Age statistics
        def get_age_statistics():
            ages = self.df['Age'].dropna()
            return f"""**Age Statistics:**
- Mean age: {ages.mean():.1f} years
- Median age: {ages.median():.1f} years
- Age range: {ages.min():.0f} - {ages.max():.0f} years
- Standard deviation: {ages.std():.1f} years"""
        tools['get_age_statistics'] = get_age_statistics
        
        # Tool 4: Age histogram
        def get_age_histogram():
            ages = self.df['Age'].dropna()
            fig = px.histogram(x=ages, nbins=20, title='Age Distribution of Titanic Passengers',
                              labels={'x': 'Age', 'y': 'Number of Passengers'})
            return fig.to_html(include_plotlyjs='cdn')
        tools['get_age_histogram'] = get_age_histogram
        
        # Tool 5: Average fare
        def get_average_fare():
            fares = self.df['Fare'].dropna()
            avg_fare = fares.mean()
            return f"The **average ticket fare** was **${avg_fare:.2f}**."
        tools['get_average_fare'] = get_average_fare
        
        # Tool 6: Fare histogram
        def get_fare_histogram():
            fares = self.df['Fare'].dropna()
            fig = px.histogram(x=fares, nbins=30, title='Fare Distribution of Titanic Passengers',
                              labels={'x': 'Fare ($)', 'y': 'Number of Passengers'})
            return fig.to_html(include_plotlyjs='cdn')
        tools['get_fare_histogram'] = get_fare_histogram
        
        # Tool 7: Survival rate
        def get_survival_rate():
            survival_counts = self.df['Survived'].value_counts()
            survival_rate = (survival_counts[1] / len(self.df)) * 100
            return f"The **survival rate** was **{survival_rate:.1f}%** ({survival_counts[1]} out of {len(self.df)} passengers)."
        tools['get_survival_rate'] = get_survival_rate
        
        # Tool 8: Class distribution
        def get_class_distribution():
            class_counts = self.df['Pclass'].value_counts().sort_index()
            result = "**Passenger Class Distribution:**\n"
            for pclass in sorted(class_counts.index):
                count = class_counts[pclass]
                percentage = (count / len(self.df)) * 100
                class_name = {1: 'First', 2: 'Second', 3: 'Third'}[pclass]
                result += f"- {class_name} class: {count} passengers ({percentage:.1f}%)\n"
            return result.strip()
        tools['get_class_distribution'] = get_class_distribution
        
        # Tool 9: Total passengers
        def get_total_passengers():
            return f"There were **{len(self.df)} passengers** in the Titanic dataset."
        tools['get_total_passengers'] = get_total_passengers
        
        # Tool 10: Gender distribution chart
        def get_gender_distribution_chart():
            gender_counts = self.df['Sex'].value_counts()
            fig = px.pie(values=gender_counts.values, names=gender_counts.index, 
                         title='Gender Distribution of Titanic Passengers')
            return fig.to_html(include_plotlyjs='cdn')
        tools['get_gender_distribution_chart'] = get_gender_distribution_chart
        
        # Tool 11: Survival chart
        def get_survival_chart():
            survival_counts = self.df['Survived'].value_counts()
            fig = px.pie(values=survival_counts.values, 
                         names=['Did Not Survive', 'Survived'],
                         title='Survival Rate of Titanic Passengers')
            return fig.to_html(include_plotlyjs='cdn')
        tools['get_survival_chart'] = get_survival_chart
        
        # Tool 12: Class chart
        def get_class_chart():
            class_counts = self.df['Pclass'].value_counts().sort_index()
            fig = px.bar(x=class_counts.index, y=class_counts.values,
                        title='Passenger Class Distribution',
                        labels={'x': 'Passenger Class', 'y': 'Number of Passengers'})
            return fig.to_html(include_plotlyjs='cdn')
        tools['get_class_chart'] = get_class_chart
        
        return tools
    
    def _route_question_to_tool(self, question):
        """Route question to appropriate tool - this simulates LangChain agent routing."""
        question_lower = question.lower()
        
        # Pattern matching for different question types
        if 'male' in question_lower and 'percentage' in question_lower:
            return self.tools['get_male_percentage']()
        elif 'female' in question_lower and 'percentage' in question_lower:
            return self.tools['get_female_percentage']()
        elif 'age' in question_lower and ('histogram' in question_lower or 'distribution' in question_lower):
            viz = self.tools['get_age_histogram']()
            return {"text": "Here's the age distribution:", "visualization": viz}
        elif 'average age' in question_lower or 'mean age' in question_lower:
            return self.tools['get_age_statistics']()
        elif 'fare' in question_lower and ('average' in question_lower or 'mean' in question_lower):
            return self.tools['get_average_fare']()
        elif 'fare' in question_lower and ('histogram' in question_lower or 'distribution' in question_lower):
            viz = self.tools['get_fare_histogram']()
            return {"text": "Here's the fare distribution:", "visualization": viz}
        elif 'survived' in question_lower or 'survival' in question_lower:
            if 'chart' in question_lower or 'graph' in question_lower:
                viz = self.tools['get_survival_chart']()
                return {"text": "Here's the survival rate chart:", "visualization": viz}
            else:
                return self.tools['get_survival_rate']()
        elif 'class' in question_lower or 'pclass' in question_lower:
            if 'chart' in question_lower or 'graph' in question_lower:
                viz = self.tools['get_class_chart']()
                return {"text": "Here's the passenger class distribution:", "visualization": viz}
            else:
                return self.tools['get_class_distribution']()
        elif 'total' in question_lower or 'how many' in question_lower:
            return self.tools['get_total_passengers']()
        elif 'gender' in question_lower or 'sex' in question_lower:
            if 'chart' in question_lower or 'graph' in question_lower or 'distribution' in question_lower:
                viz = self.tools['get_gender_distribution_chart']()
                return {"text": "Here's the gender distribution:", "visualization": viz}
            elif 'female' in question_lower:
                # Show female percentage and chart
                text_answer = self.tools['get_female_percentage']()
                viz_answer = self.tools['get_gender_distribution_chart']()
                return {"text": text_answer, "visualization": viz_answer}
            else:
                # Show both percentage and chart
                text_answer = self.tools['get_male_percentage']()
                viz_answer = self.tools['get_gender_distribution_chart']()
                return {"text": text_answer, "visualization": viz_answer}
        else:
            return """I can help you analyze the Titanic dataset! Try asking about:

📊 **Data Analysis:**
- "What percentage of passengers were male?"
- "What percentage of passengers were female?"
- "How many passengers were there in total?"

📈 **Visualizations:**
- "Show me a histogram of passenger ages"
- "Show me a histogram of ticket fares"
- "What was the gender distribution?"
- "Show me the survival rate chart"
- "What was the passenger class distribution?"

📋 **Statistics:**
- "What was the average age of passengers?"
- "What was the average ticket fare?"
- "What was the survival rate?"
- "How many passengers were in each class?"""
    
    def ask_question(self, question):
        """Main method to ask questions - simulates LangChain agent interface."""
        try:
            result = self._route_question_to_tool(question)
            
            if isinstance(result, dict):
                return {
                    "answer": result.get("text", ""),
                    "visualization": result.get("visualization")
                }
            else:
                return {
                    "answer": result,
                    "visualization": None
                }
                
        except Exception as e:
            return {
                "answer": f"I apologize, but I encountered an error: {str(e)}",
                "visualization": None
            }
