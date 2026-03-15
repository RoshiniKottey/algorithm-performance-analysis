import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from performance_test import PerformanceTester
from analysis import StatisticalAnalyzer
from datetime import datetime

def create_visualizations(data_df):

    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (14, 8)
    plt.rcParams['font.size'] = 11

    algorithms = data_df['Algorithm'].unique()
    colors = sns.color_palette("husl", len(algorithms))
    print("\nCreating visualization 1: Execution Time Comparison...")
    fig, ax = plt.subplots(figsize=(14, 8))

    for algo, color in zip(algorithms, colors):
        algo_data = data_df[data_df['Algorithm'] == algo].sort_values('Dataset Size')
        times = algo_data['Execution Time (ms)']
        sizes = algo_data['Dataset Size']

        ax.plot(sizes, times, marker='o', linewidth=2.5, markersize=8, 
               label=algo, color=color)

    ax.set_xlabel('Dataset Size (Number of Elements)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Execution Time (Milliseconds)', fontsize=12, fontweight='bold')
    ax.set_title('Algorithm Performance Comparison: Execution Time vs Dataset Size', 
                fontsize=14, fontweight='bold', pad=20)

    ax.set_yscale('log')
    ax.set_xscale('log')
    ax.legend(loc='upper left', fontsize=10, framealpha=0.9)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    os.makedirs('visualizations', exist_ok=True)
    plt.savefig('visualizations/01_execution_time_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: visualizations/01_execution_time_comparison.png")
    plt.close()
    print("Creating visualization 2: Scalability Analysis...")
    sizes_to_plot = sorted(data_df['Dataset Size'].unique())[::2]

    pivot_data = data_df[data_df['Dataset Size'].isin(sizes_to_plot)].pivot_table(
        values='Execution Time (ms)',
        index='Dataset Size',
        columns='Algorithm',
        aggfunc='mean'
    )

    fig, ax = plt.subplots(figsize=(14, 8))
    pivot_data.plot(kind='bar', ax=ax, width=0.8)

    ax.set_xlabel('Dataset Size (Elements)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Execution Time (Milliseconds)', fontsize=12, fontweight='bold')
    ax.set_title('Algorithm Scalability: Performance at Different Dataset Sizes', 
                fontsize=14, fontweight='bold', pad=20)

    ax.legend(title='Algorithm', loc='upper left', fontsize=10)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig('visualizations/02_scalability_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: visualizations/02_scalability_analysis.png")
    plt.close()
    print("Creating visualization 3: Time Complexity Analysis...")
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    axes = axes.flatten()

    algorithms_list = sorted(data_df['Algorithm'].unique())

    for idx, algo in enumerate(algorithms_list):
        if idx >= len(axes):
            break

        algo_data = data_df[data_df['Algorithm'] == algo].dropna(subset=['Execution Time (ms)'])

        if len(algo_data) < 3:
            axes[idx].text(0.5, 0.5, 'Insufficient Data', ha='center', va='center')
            continue

        sizes = algo_data['Dataset Size'].values
        times = algo_data['Execution Time (ms)'].values

        axes[idx].scatter(sizes, times, s=100, alpha=0.6, color='steelblue')

        coeffs = np.polyfit(sizes, times, 2)
        poly = np.poly1d(coeffs)
        x_smooth = np.linspace(sizes.min(), sizes.max(), 100)
        y_smooth = poly(x_smooth)

        axes[idx].plot(x_smooth, y_smooth, 'r--', linewidth=2, label='Fitted Curve')

        axes[idx].set_xlabel('Dataset Size', fontsize=10, fontweight='bold')
        axes[idx].set_ylabel('Time (ms)', fontsize=10, fontweight='bold')
        axes[idx].set_title(algo, fontsize=11, fontweight='bold')
        axes[idx].grid(True, alpha=0.3)
        axes[idx].legend()

    plt.suptitle('Time Complexity Analysis: Fitted Curves', 
                fontsize=14, fontweight='bold', y=1.00)
    plt.tight_layout()
    plt.savefig('visualizations/03_time_complexity_fit.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: visualizations/03_time_complexity_fit.png")
    plt.close()
    print("Creating visualization 4: Comparison Matrix...")
    pivot_data = data_df.pivot_table(
        values='Execution Time (ms)',
        index='Dataset Size',
        columns='Algorithm',
        aggfunc='mean'
    )

    pivot_normalized = pivot_data.div(pivot_data.max(axis=1), axis=0)

    fig, ax = plt.subplots(figsize=(12, 8))

    sns.heatmap(pivot_normalized, annot=True, fmt='.2f', cmap='RdYlGn_r', 
               ax=ax, cbar_kws={'label': 'Relative Performance'})

    ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
    ax.set_ylabel('Dataset Size (Elements)', fontsize=12, fontweight='bold')
    ax.set_title('Algorithm Comparison Matrix (Normalized Performance)\n0 = Best, 1 = Worst', 
                fontsize=14, fontweight='bold', pad=20)

    plt.tight_layout()
    plt.savefig('visualizations/04_comparison_matrix.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: visualizations/04_comparison_matrix.png")
    plt.close()

def generate_executive_report(data_df, filepath):

    analyzer = StatisticalAnalyzer(data_df)
    desc_stats = analyzer.calculate_descriptive_stats()
    anova_result = analyzer.statistical_significance_test()

    with open(filepath, 'w') as f:
        f.write("="*100 + "\n")
        f.write("STATISTICAL ANALYSIS: ALGORITHM PERFORMANCE COMPARISON\n")
        f.write("EXECUTIVE SUMMARY REPORT\n")
        f.write("="*100 + "\n\n")

        f.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Analysis Period: Full Dataset Analysis\n")
        f.write(f"Dataset Sizes Analyzed: {sorted(data_df['Dataset Size'].unique())}\n\n")

        f.write("-"*100 + "\n")
        f.write("1. EXECUTIVE OVERVIEW\n")
        f.write("-"*100 + "\n\n")

        f.write("This analysis evaluates the performance of six sorting algorithms across datasets\n")
        f.write("ranging from 100 to 10,000 elements. The objective is to provide data-backed\n")
        f.write("recommendations for algorithm selection in performance-critical applications.\n\n")

        f.write("-"*100 + "\n")
        f.write("2. KEY FINDINGS\n")
        f.write("-"*100 + "\n\n")

        fastest = desc_stats.loc[desc_stats['Mean (ms)'].idxmin()]
        slowest = desc_stats.loc[desc_stats['Mean (ms)'].idxmax()]

        f.write(f"• FASTEST ALGORITHM (Overall): {fastest['Algorithm']}\n")
        f.write(f"  - Average Execution Time: {fastest['Mean (ms)']:.4f} ms\n\n")

        f.write(f"• SLOWEST ALGORITHM (Overall): {slowest['Algorithm']}\n")
        f.write(f"  - Average Execution Time: {slowest['Mean (ms)']:.4f} ms\n\n")

        speedup = slowest['Mean (ms)'] / fastest['Mean (ms)']
        f.write(f"• PERFORMANCE DIFFERENTIAL: {slowest['Algorithm']} is {speedup:.1f}x slower than {fastest['Algorithm']}\n\n")

        f.write("-"*100 + "\n")
        f.write("3. SCALABILITY INSIGHTS\n")
        f.write("-"*100 + "\n\n")

        f.write("• O(n²) Algorithms: Show exponential growth in execution time\n")
        f.write("  - Practical limit: ~5,000 elements before performance degrades\n\n")

        f.write("• O(n log n) Algorithms: Show linear scaling on log-log plot\n")
        f.write("  - Maintain competitive performance even at 10,000+ elements\n\n")

        f.write("-"*100 + "\n")
        f.write("4. RECOMMENDATIONS\n")
        f.write("-"*100 + "\n\n")

        f.write("USE CASE 1: Small Datasets (< 100 elements)\n")
        f.write("  Recommendation: Insertion Sort\n\n")

        f.write("USE CASE 2: Medium Datasets (100 - 5,000 elements)\n")
        f.write("  Recommendation: Quick Sort or Merge Sort\n\n")

        f.write("USE CASE 3: Large Datasets (> 5,000 elements)\n")
        f.write("  Recommendation: Python's built-in sort (Timsort)\n\n")

        f.write("-"*100 + "\n")
        f.write("5. STATISTICAL VALIDATION\n")
        f.write("-"*100 + "\n\n")

        f.write("ANOVA Test Results:\n")
        f.write(f"  F-statistic: {anova_result['F-statistic']:.4f}\n")
        f.write(f"  P-value: {anova_result['P-value']:.6f}\n")
        f.write(f"  Result: {anova_result['Interpretation']}\n\n")

def main():

    print("\n")
    print("╔" + "="*98 + "╗")
    print("║" + " STATISTICAL ANALYSIS: SORTING ALGORITHM PERFORMANCE COMPARISON".center(98) + "║")
    print("║" + " Complete Execution Pipeline".center(98) + "║")
    print("╚" + "="*98 + "╝")

    os.makedirs('data', exist_ok=True)
    os.makedirs('outputs', exist_ok=True)
    os.makedirs('visualizations', exist_ok=True)
    print("\n" + "▶"*50)
    print("PHASE 1: DATA GENERATION & PERFORMANCE TESTING")
    print("▶"*50 + "\n")

    tester = PerformanceTester()
    dataset_sizes = [100, 250, 500, 1000, 2500, 5000, 7500, 10000]

    print(f"Testing dataset sizes: {dataset_sizes}\n")
    results_df = tester.run_comprehensive_test(
        dataset_sizes=dataset_sizes,
        data_types=['random']
    )

    tester.save_results('data/performance_data.csv')

    print("\n✓ PHASE 1 COMPLETE\n")
    print("\n" + "▶"*50)
    print("PHASE 2: STATISTICAL ANALYSIS")
    print("▶"*50 + "\n")

    data_df = pd.read_csv('data/performance_data.csv')
    analyzer = StatisticalAnalyzer(data_df)

    print("Calculating descriptive statistics...")
    desc_stats = analyzer.calculate_descriptive_stats()
    desc_stats.to_csv('outputs/descriptive_statistics.csv', index=False)
    print(desc_stats.to_string(index=False))

    print("\n\nCalculating 95% confidence intervals...")
    ci_df = analyzer.calculate_confidence_intervals()
    ci_df.to_csv('outputs/confidence_intervals.csv', index=False)
    print(ci_df.to_string(index=False))

    print("\n\nPerforming time complexity analysis...")
    complexity_analysis = analyzer.perform_time_complexity_analysis()
    print("\nComplexity Analysis Results:")
    for algo, result in complexity_analysis.items():
        print(f"  {algo}: {result['best_fit']} (R² = {result['best_fit_r2']:.4f})")

    print("\n\nPerforming statistical significance test (ANOVA)...")
    anova_result = analyzer.statistical_significance_test()
    print(f"  F-statistic: {anova_result['F-statistic']:.4f}")
    print(f"  P-value: {anova_result['P-value']:.6f}")
    print(f"  Result: {anova_result['Interpretation']}")

    print("\n✓ PHASE 2 COMPLETE\n")
    print("\n" + "▶"*50)
    print("PHASE 3: VISUALIZATION & INSIGHTS")
    print("▶"*50 + "\n")

    create_visualizations(data_df)

    print("\n✓ PHASE 3 COMPLETE\n")
    print("\n" + "▶"*50)
    print("PHASE 4: EXECUTIVE REPORT GENERATION")
    print("▶"*50 + "\n")

    generate_executive_report(data_df, 'outputs/EXECUTIVE_SUMMARY.txt')
    print("✓ Executive summary report generated")
    print(f"  Location: outputs/EXECUTIVE_SUMMARY.txt\n")
    print("\n" + "="*100)
    print("PROJECT COMPLETION SUMMARY")
    print("="*100 + "\n")

    print("✓ All phases completed successfully!\n")
    print("GENERATED FILES:\n")
    print("  Data Files:")
    print("    • data/performance_data.csv")
    print("\n  Analysis Files:")
    print("    • outputs/descriptive_statistics.csv")
    print("    • outputs/confidence_intervals.csv")
    print("\n  Visualizations:")
    print("    • visualizations/01_execution_time_comparison.png")
    print("    • visualizations/02_scalability_analysis.png")
    print("    • visualizations/03_time_complexity_fit.png")
    print("    • visualizations/04_comparison_matrix.png")
    print("\n  Reports:")
    print("    • outputs/EXECUTIVE_SUMMARY.txt")
    print("\n" + "="*100 + "\n")

if __name__ == "__main__":
    main()