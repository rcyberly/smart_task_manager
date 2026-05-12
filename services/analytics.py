import pandas as pd
import numpy as np

def get_task_analytics(tasks_list):
    if not tasks_list:
        return {'total': 0, 'completed': 0, 'pending': 0, 'completion_rate': 0}

    # Create a list of dictionaries from the SQLAlchemy objects
    data = [{'status': t.status} for t in tasks_list]
    
    # 1. Use Pandas to create a DataFrame
    df = pd.DataFrame(data)

    # 2. Use NumPy for the calculations
    total = len(df)
    completed = np.sum(df['status'] == 'Completed')
    pending = total - completed
    
    # Calculate percentage
    rate = (completed / total) * 100 if total > 0 else 0

    return {
        'total': int(total),
        'completed': int(completed),
        'pending': int(pending),
        'completion_rate': round(float(rate), 2)
    }