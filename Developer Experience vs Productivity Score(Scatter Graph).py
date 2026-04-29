import matplotlib.pyplot as plt
import numpy as np

# Experience (years)
python_exp = [0,1,1,2,3,4,6,7,8]
python_score = [30,40,43,55,60,73,81,89,99]

java_exp = [0,2,4,4,5,6,8,9,11]
java_score = [30,40,53,55,70,83,88,92,99]

plt.scatter(python_exp, python_score,
            color='red',
            alpha=0.7,
            s=150,
            marker='o',
            label='Python Developers')

plt.scatter(java_exp, java_score,
            color='blue',
            alpha=0.7,
            s=150,
            marker='o',
            label='Java Developers')

plt.legend()

plt.title('Developer Experience vs Productivity Score',
          fontweight='bold')

plt.xlabel('Years of Experience',
           fontweight='bold')

plt.ylabel('Productivity Score (%)',
           fontweight='bold')

plt.grid(True, linestyle='--', alpha=0.5)

plt.show()