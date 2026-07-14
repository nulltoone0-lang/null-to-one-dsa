# 🔍 Binary Search Deep-Dive — Null to One

Welcome to the official repository for the **Null to One** YouTube video: **"How Binary Search Actually Works (Why 1 Billion Elements Only Takes 30 Steps)"**.

This repository contains the complete, production-ready implementation of the Binary Search algorithm, alongside the **Manim** source code used to generate the animations and the video thumbnail.

---

## 📺 Watch the Video
If you haven't seen the visual breakdown yet, watch it here to build a flawless mental model of how this algorithm works:

👉 **[Watch the video on YouTube](https://www.youtube.com/@Null2One)** 

---

## ⚡ The Algorithm

Binary Search is an $O(\log N)$ search algorithm that finds the position of a target value within a **sorted array**. By dividing the search interval in half with each step, it can search through 1 billion elements in **30 steps or fewer**.

### Python Implementation
```python
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        # Target found
        if arr[mid] == target:
            return mid
        # Target is in the right half
        elif arr[mid] < target:
            low = mid + 1
        # Target is in the left half
        else:
            high = mid - 1
            
    return -1  # Target not found
PHP Implementation (Bonus!)PHPfunction binarySearch(array $arr, int $target): int {$low = 0;
    $high = count($arr) - 1;

    while ($low <= $high) {$mid = intdiv($low +$high, 2);

        if ($arr[$mid] ===$target) {
            return $mid;
        } elseif ($arr[$mid] <$target) {
            $low =$mid + 1;
        } else {
            $high =$mid - 1;
        }
    }

    return -1;
}
🎨 How to Run the Animations (Manim)The animations in this video were built using Manim (Community Edition), the popular mathematical animation engine.PrerequisitesMake sure you have Python and Manim installed on your system.Bashpip install manim manim-voiceover
Rendering the Video ScenesTo render the high-quality video script with the voiceover tracks, run:Bashmanim -pqh binary_search_complete.py BinarySearchNullToOne
Rendering the ThumbnailTo render the exact thumbnail image generated for the video:Bashmanim -pqh -s binary_search_complete.py BinarySearchThumbnail
📈 ComplexityTime Complexity: $O(\log N)$ (Logarithmic)Space Complexity: $O(1)$ (Iterative approach)🔔 Subscribe for MoreIf you found this codebase and the animations helpful, consider subscribing to Null to One for more crystal-clear computer science breakdowns!👉 Subscribe to Null to One
