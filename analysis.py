import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict

class StatisticalAnalyzer:

    def __init__(self, data_df: pd.DataFrame):
        self.data = data_df
        self.stats_results = {}

    def calculate_descriptive_stats(self) -> pd.DataFrame:

        stats_by_algo = []

        for algo in self.data['Algorithm'].unique():
            algo_data = self.data[self.data['Algorithm'] == algo]
            times = algo_data['Execution Time (ms)'].dropna()

            if len(times) == 0:
                continue

            stats_dict = {
                'Algorithm': algo,
                'Mean (ms)': times.mean(),
                'Median (ms)': times.median(),
                'Std Dev (ms)': times.std(),
                'Min (ms)': times.min(),
                'Max (ms)': times.max(),
                'CV (%)': (times.std() / times.mean() * 100) if times.mean() != 0 else 0,
                'Sample Size': len(times)
            }
            stats_by_algo.append(stats_dict)

        return pd.DataFrame(stats_by_algo)

    def calculate_confidence_intervals(self, confidence: float = 0.95) -> pd.DataFrame:

        ci_results = []

        for algo in self.data['Algorithm'].unique():
            algo_data = self.data[self.data['Algorithm'] == algo]
            times = algo_data['Execution Time (ms)'].dropna()

            if len(times) < 2:
                continue

            mean = times.mean()
            std_err = stats.sem(times)
            margin_of_error = std_err * stats.t.ppf((1 + confidence) / 2, len(times) - 1)

            ci_results.append({
                'Algorithm': algo,
                'Mean (ms)': mean,
                'Lower CI (ms)': mean - margin_of_error,
                'Upper CI (ms)': mean + margin_of_error,
                'Margin of Error (ms)': margin_of_error
            })

        return pd.DataFrame(ci_results)

    def perform_time_complexity_analysis(self) -> Dict:

        analysis_results = {}

        for algo in self.data['Algorithm'].unique():
            algo_data = self.data[self.data['Algorithm'] == algo]
            algo_data_clean = algo_data.dropna(subset=['Execution Time (ms)'])

            if len(algo_data_clean) < 3:
                continue

            sizes = algo_data_clean['Dataset Size'].values.astype(float)
            times = algo_data_clean['Execution Time (ms)'].values.astype(float)

            results = {}
            try:
                coeffs_linear = np.polyfit(sizes, times, 1)
                r2_linear = 1 - (np.sum((times - np.polyval(coeffs_linear, sizes))**2) / 
                               np.sum((times - times.mean())**2))
                results['Linear (O(n))'] = {'coefficient': coeffs_linear[0], 'R²': r2_linear}
            except:
                results['Linear (O(n))'] = {'coefficient': None, 'R²': 0}
            try:
                coeffs_quad = np.polyfit(sizes, times, 2)
                r2_quad = 1 - (np.sum((times - np.polyval(coeffs_quad, sizes))**2) / 
                             np.sum((times - times.mean())**2))
                results['Quadratic (O(n²))'] = {'coefficient': coeffs_quad[0], 'R²': r2_quad}
            except:
                results['Quadratic (O(n²))'] = {'coefficient': None, 'R²': 0}
            try:
                sizes_nlogn = sizes * np.log(sizes)
                coeffs_nlogn = np.polyfit(sizes_nlogn, times, 1)
                r2_nlogn = 1 - (np.sum((times - coeffs_nlogn[0] * sizes_nlogn - coeffs_nlogn[1])**2) / 
                              np.sum((times - times.mean())**2))
                results['Linearithmic (O(n log n))'] = {'coefficient': coeffs_nlogn[0], 'R²': r2_nlogn}
            except:
                results['Linearithmic (O(n log n))'] = {'coefficient': None, 'R²': 0}
            best_fit = max(results.items(), key=lambda x: x[1]['R²'])

            analysis_results[algo] = {
                'fits': results,
                'best_fit': best_fit[0],
                'best_fit_r2': best_fit[1]['R²']
            }

        return analysis_results

    def calculate_relative_performance(self) -> pd.DataFrame:

        pivot_data = self.data.pivot_table(
            values='Execution Time (ms)',
            index='Dataset Size',
            columns='Algorithm',
            aggfunc='mean'
        )

        baseline = pivot_data['Bubble Sort'] if 'Bubble Sort' in pivot_data.columns else pivot_data.iloc[:, 0]
        speedup_data = pivot_data.div(baseline, axis=0)
        speedup_data['Dataset Size'] = speedup_data.index

        return speedup_data

    def statistical_significance_test(self) -> Dict:

        algorithm_groups = []

        for algo in self.data['Algorithm'].unique():
            times = self.data[self.data['Algorithm'] == algo]['Execution Time (ms)'].dropna()
            if len(times) > 0:
                algorithm_groups.append(times.values)

        f_stat, p_value = stats.f_oneway(*algorithm_groups)

        return {
            'F-statistic': f_stat,
            'P-value': p_value,
            'Significant': p_value < 0.05,
            'Interpretation': 'Differences are statistically significant' if p_value < 0.05 
                            else 'No significant difference found'
        }