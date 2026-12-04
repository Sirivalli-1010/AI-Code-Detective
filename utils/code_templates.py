CODE_TEMPLATES = {
    "Python": {
        "Hello World": '''print("Hello, World!")''',
        "Factorial": '''def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

number = 5
print("Factorial:", factorial(number))''',
        "Binary Search": '''def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

numbers = [2, 4, 6, 8, 10]
print(binary_search(numbers, 8))'''
    },

    "Java": {
        "Hello World": '''public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}''',
        "Factorial": '''public class Main {
    static int factorial(int n) {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(factorial(5));
    }
}''',
        "Binary Search": '''public class Main {
    static int binarySearch(int[] arr, int target) {
        int left = 0;
        int right = arr.length - 1;

        while (left <= right) {
            int mid = left + (right - left) / 2;

            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {2, 4, 6, 8, 10};
        System.out.println(binarySearch(arr, 8));
    }
}'''
    },

    "C": {
        "Hello World": '''#include <stdio.h>

int main() {
    printf("Hello, World!");
    return 0;
}''',
        "Factorial": '''#include <stdio.h>

int factorial(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

int main() {
    printf("%d", factorial(5));
    return 0;
}'''
    },

    "C++": {
        "Hello World": '''#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!";
    return 0;
}''',
        "Factorial": '''#include <iostream>
using namespace std;

int factorial(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

int main() {
    cout << factorial(5);
    return 0;
}'''
    },

    "JavaScript": {
        "Hello World": '''console.log("Hello, World!");''',
        "Factorial": '''function factorial(n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

console.log(factorial(5));'''
    }
}


def get_template(language, template_name):
    return CODE_TEMPLATES.get(language, {}).get(template_name, "")


def get_template_names(language):
    return list(CODE_TEMPLATES.get(language, {}).keys())