# Command-line program implementing multiple sorting algorithms

def bubble_sort(arr):
    """Bubble Sort for alphabetical sorting"""
    n = len(arr)
    sorted_arr = arr.copy()
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_arr[j].lower() > sorted_arr[j + 1].lower():
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr

def insertion_sort(arr):
    """Insertion Sort for numeric sorting"""
    sorted_arr = arr.copy()
    for i in range(1, len(sorted_arr)):
        key = sorted_arr[i]
        j = i - 1
        while j >= 0 and sorted_arr[j] > key:
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1
        sorted_arr[j + 1] = key
    return sorted_arr

def quick_sort(arr):
    """Quick Sort for numeric sorting"""
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

def main():
    # Hardcoded lists
    student_names = ["Dechen", "Wangmo", "Namkha", "Dorji", "Pema", "Yangki", "Yangzom", "Tenzin",
                     "Choki", "Deki", "Phuntsho", "Tshering", "Namgay", "Ugyen", "Jigme"]
    test_scores = [78, 45, 92, 67, 88, 54, 73, 81, 59, 94, 69, 85, 61, 77, 68, 90, 82, 75, 64, 87,100]
    book_prices = [12.99, 45.50, 23.45, 9.99, 34.75, 18.50, 27.90, 41.20, 5.99, 14.99,
                   39.80, 22.50, 31.25, 17.99, 29.95]
    
    while True:
        print("\n📋 Choose a sorting algorithm:")
        print("1️⃣  Bubble Sort - Student Names (Alphabetical)")
        print("2️⃣  Insertion Sort - Test Scores (Ascending)")
        print("3️⃣  Quick Sort - Book Prices (Ascending)")
        print("4️⃣  EXIT")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n📌 Original Student Names:")
            print(student_names)
            sorted_names = bubble_sort(student_names)
            print("\n✅ Sorted Student Names (Alphabetical):")
            print(sorted_names)
            
        elif choice == '2':
            print("\n📌 Original Test Scores:")
            print(test_scores)
            sorted_scores = insertion_sort(test_scores)
            print("\n✅ Sorted Test Scores (Ascending):")
            print(sorted_scores)
            top_5 = sorted_scores[-1:-6:-1]
            print("\n🏆 Top 5 Scores:")
            for i, score in enumerate(top_5, 1):
                print(f"{i}. {score}")
                
        elif choice == '3':
            print("\n📌 Original Book Prices:")
            print(book_prices)
            sorted_prices = quick_sort(book_prices)
            print("\n✅ Sorted Book Prices (Ascending):")
            print(sorted_prices)
            
        elif choice == '4':
            print("\n👋 Exiting program. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please enter a number from 1 to 4.")
        
         # Ask user if they want to perform another sort
        repeat = input("\n🔁 Do you want to perform another sorting operation? (y/n): ").strip().lower()
        if repeat != 'y':
            print("\n✅ Thank you for using the Sorting Program. Goodbye!\n")
            break

if __name__ == "__main__":
    main()
