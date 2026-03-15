import time
import random
import pandas as pd
from typing import Dict, List, Callable

class SortingAlgorithms:

    @staticmethod
    def bubble_sort(arr: List[int]) -> List[int]:
        arr = arr.copy()
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr

    @staticmethod
    def selection_sort(arr: List[int]) -> List[int]:
        arr = arr.copy()
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    @staticmethod
    def insertion_sort(arr: List[int]) -> List[int]:
        arr = arr.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    @staticmethod
    def quick_sort(arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return SortingAlgorithms.quick_sort(left) + middle + SortingAlgorithms.quick_sort(right)

    @staticmethod
    def merge_sort(arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = SortingAlgorithms.merge_sort(arr[:mid])
        right = SortingAlgorithms.merge_sort(arr[mid:])
        return SortingAlgorithms._merge(left, right)

    @staticmethod
    def _merge(left: List[int], right: List[int]) -> List[int]:
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    @staticmethod
    def python_sort(arr: List[int]) -> List[int]:
        return sorted(arr)

def is_sorted(arr: List[int]) -> bool:
    return all(arr[i] <= arr[i+1] for i in range(len(arr)-1))

class PerformanceTester:

    def __init__(self):
        self.results = []
        self.algorithms = {
            'Bubble Sort': SortingAlgorithms.bubble_sort,
            'Selection Sort': SortingAlgorithms.selection_sort,
            'Insertion Sort': SortingAlgorithms.insertion_sort,
            'Quick Sort': SortingAlgorithms.quick_sort,
            'Merge Sort': SortingAlgorithms.merge_sort,
            'Python Sort (Timsort)': SortingAlgorithms.python_sort,
        }

    def generate_test_data(self, size: int, data_type: str = 'random') -> List[int]:

        if data_type == 'random':
            return [random.randint(1, 10000) for _ in range(size)]
        elif data_type == 'sorted':
            return list(range(size))
        elif data_type == 'reverse':
            return list(range(size, 0, -1))
        elif data_type == 'nearly_sorted':
            arr = list(range(size))
            for _ in range(size // 10):
                i, j = random.sample(range(size), 2)
                arr[i], arr[j] = arr[j], arr[i]
            return arr

    def measure_execution_time(self, algorithm: Callable, data: List[int], 
                               iterations: int = 3) -> float:

        times = []
        for _ in range(iterations):
            start = time.perf_counter()
            result = algorithm(data.copy())
            end = time.perf_counter()

            if not is_sorted(result):
                raise ValueError(f"Algorithm produced incorrect result!")

            times.append((end - start) * 1000)

        return sum(times) / len(times)

    def run_comprehensive_test(self, dataset_sizes: List[int], 
                              data_types: List[str] = None) -> pd.DataFrame:

        if data_types is None:
            data_types = ['random']

        print("=" * 80)
        print("ALGORITHM PERFORMANCE TESTING IN PROGRESS")
        print("=" * 80)

        for size in dataset_sizes:
            for data_type in data_types:
                print(f"\nTesting with {size} elements ({data_type} data)...")

                test_data = self.generate_test_data(size, data_type)

                for algo_name, algo_func in self.algorithms.items():
                    if algo_name == 'Bubble Sort' and size > 5000:
                        print(f"  ⏭️  Skipping {algo_name} (size > 5000)")
                        self.results.append({
                            'Algorithm': algo_name,
                            'Dataset Size': size,
                            'Data Type': data_type,
                            'Execution Time (ms)': None,
                            'Status': 'Skipped (too slow)'
                        })
                        continue

                    try:
                        exec_time = self.measure_execution_time(algo_func, test_data)
                        print(f"  ✓ {algo_name}: {exec_time:.4f} ms")
                        self.results.append({
                            'Algorithm': algo_name,
                            'Dataset Size': size,
                            'Data Type': data_type,
                            'Execution Time (ms)': exec_time,
                            'Status': 'Success'
                        })
                    except Exception as e:
                        print(f"  ✗ {algo_name}: Error - {str(e)}")
                        self.results.append({
                            'Algorithm': algo_name,
                            'Dataset Size': size,
                            'Data Type': data_type,
                            'Execution Time (ms)': None,
                            'Status': f'Error: {str(e)}'
                        })

        print("\n" + "=" * 80)
        print("TESTING COMPLETE")
        print("=" * 80)

        return pd.DataFrame(self.results)

    def save_results(self, filepath: str):

        df = pd.DataFrame(self.results)
        df.to_csv(filepath, index=False)
        print(f"✓ Results saved to {filepath}")