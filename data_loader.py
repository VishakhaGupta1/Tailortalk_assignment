import pandas as pd
import os

def load_titanic_dataset():
    """Load the Titanic dataset from the web or local cache."""
    url = "https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv"
    
    # Create data directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    local_path = 'data/titanic.csv'
    
    # Load from web or cache
    if os.path.exists(local_path):
        df = pd.read_csv(local_path)
    else:
        df = pd.read_csv(url)
        df.to_csv(local_path, index=False)
    
    # Clean and prepare data
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    df['Fare'] = pd.to_numeric(df['Fare'], errors='coerce')
    
    return df

def get_dataset_info():
    """Get basic information about the dataset."""
    df = load_titanic_dataset()
    return {
        'shape': df.shape,
        'columns': list(df.columns),
        'description': {
            'Survived': '0 = No, 1 = Yes',
            'Pclass': 'Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)',
            'Name': 'Passenger name',
            'Sex': 'Male or Female',
            'Age': 'Age in years',
            'Siblings/Spouses Aboard': 'Number of siblings/spouses aboard',
            'Parents/Children Aboard': 'Number of parents/children aboard',
            'Fare': 'Passenger fare'
        }
    }
