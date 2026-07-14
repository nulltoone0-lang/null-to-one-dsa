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
