**Algorithm Performance Analysis**

A data science project that analyzes and compares the performance of six sorting algorithms across different dataset sizes using statistical methods and Python.

_Overview_

This project measures and analyzes how different sorting algorithms perform as the amount of data increases. It includes comprehensive statistical analysis to determine which algorithms work best in different scenarios.

The analysis shows that choosing the right algorithm can make a 10-15x difference in performance, with evidence provided through systematic testing and statistical validation.

_What This Project Does_

The project tests 6 sorting algorithms (Bubble Sort, Selection Sort, Insertion Sort, Quick Sort, Merge Sort, and Python's built-in Timsort) on datasets ranging from 100 to 10,000 elements. For each test, it measures execution time, calculates statistics, and generates visualizations to show how the algorithms scale.

The complete analysis includes:

- Performance measurements across 8 different dataset sizes
- Statistical analysis with confidence intervals and hypothesis testing
- Curve fitting to identify algorithm complexity patterns
- Professional visualizations showing performance trends
- Executive summary with recommendations for which algorithm to use

_Key Findings_

Bubble Sort is 10-15x slower than Python's Timsort for large datasets. The O(n squared) algorithms (Bubble, Selection, Insertion) show exponential growth and become impractical beyond 5,000 elements. The O(n log n) algorithms (Quick, Merge, Timsort) maintain consistent scaling even at 10,000 elements.

Statistical testing confirms these differences are significant with very high confidence (p-value < 0.001). Curve fitting shows the theoretical complexity predictions match the actual measurements with R squared values greater than 0.99.

Quick Start

Requirements:

- Python 3.7 or higher
- 2 GB of RAM
- 100 MB of disk space

_Installation:_

git clone https://github.com/RoshiniKottey/algorithm-performance-analysis.git
cd algorithm-performance-analysis

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

Running the Analysis:

python main.py

The analysis takes about 10 minutes to complete. Results are saved in three directories:

visualizations/ - Contains 4 charts showing performance trends
data/ - Contains the raw performance measurements in CSV format
outputs/ - Contains statistical summaries and the final report

_Project Structure_

algorithms.py - Implementation of the 6 sorting algorithms with documentation of their complexity characteristics

performance_test.py - Framework for testing algorithms and measuring execution time. Includes data generation for different dataset sizes and methods to ensure accurate timing

analysis.py - Statistical analysis functions including descriptive statistics, confidence intervals, curve fitting, and ANOVA hypothesis testing

main.py - Main execution script that orchestrates all four phases of the analysis (data generation, statistical analysis, visualization creation, and report generation)

requirements.txt - List of Python packages needed (pandas, numpy, matplotlib, scipy)

_Technologies Used_

Python 3.7+ - Core language
Pandas - Data manipulation and analysis
NumPy - Numerical computing
Matplotlib - Data visualization
SciPy - Statistical methods

_Skills Demonstrated_

Understanding of algorithm complexity (O notation and how it works in practice)
Experimental design and systematic performance testing
Statistical analysis including confidence intervals and hypothesis testing
Data visualization and clear presentation of findings
Professional code organization with modular, reusable components
Comprehensive documentation and error handling

_Results_

The analysis collects 48 performance measurements and generates:

Four visualizations showing execution times, scalability trends, complexity curve fitting, and algorithm comparison
Statistical summaries including mean, median, standard deviation, and 95% confidence intervals
Analysis of actual algorithm complexity against theoretical predictions
Test of statistical significance to confirm differences between algorithms
Executive summary with recommendations for algorithm selection

_What You Learn_

By studying this project, you can understand:

How sorting algorithms actually perform in practice vs theory
How to design and execute a proper performance experiment
Statistical methods for analyzing experimental data
How to create clear visualizations of technical information
How to communicate findings in a way that influences decisions
Professional approaches to organizing and documenting code

_Use Cases_

This type of analysis is relevant for:

Database performance optimization - selecting the right sorting approach
Real-time systems - choosing algorithms that meet timing requirements
Financial systems - selecting algorithms for high-frequency operations
Data processing pipelines - optimizing performance-critical components
Algorithm research and education

_How to Run and Modify_

The project is designed to be straightforward to run and modify. Change the dataset sizes in main.py to test different ranges, add new sorting algorithms to algorithms.py to compare them, or adjust the number of iterations for more or less detailed results.

The code is modular so each component (algorithms, testing, analysis, visualization) can be used independently or modified without affecting the others.

_Author_

Kottey Roshini
Student at Indian Institute of Engineering Science and Technology (IIEST), Shibpur
B.Tech Information Technology

Contact: kotteyroshini@gmail.com

License

This project is provided for educational and portfolio use.
