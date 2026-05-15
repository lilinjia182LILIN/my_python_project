import random
import time


def bubble_sort(arr):
    """冒泡排序算法"""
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


def fibonacci(n):
    """生成斐波那契数列"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib


def generate_random_numbers(count=10, min_val=1, max_val=100):
    """生成随机数列表"""
    return [random.randint(min_val, max_val) for _ in range(count)]


def main():
    print("=" * 50)
    print("       欢迎使用 Python 工具集")
    print("=" * 50)

    # 1. 斐波那契数列
    print("\n1. 斐波那契数列（前15项）：")
    fib_result = fibonacci(15)
    print(f"   {fib_result}")

    # 2. 冒泡排序
    print("\n2. 冒泡排序演示：")
    numbers = generate_random_numbers(10)
    print(f"   排序前: {numbers}")
    sorted_numbers = bubble_sort(numbers.copy())
    print(f"   排序后: {sorted_numbers}")

    # 3. 当前时间
    print("\n3. 当前时间：")
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    print(f"   {current_time}")

    print("\n" + "=" * 50)
    print("       程序执行完毕，感谢使用！")
    print("=" * 50)


if __name__ == "__main__":
    main()
