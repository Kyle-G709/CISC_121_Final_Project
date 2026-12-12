# Quadratic Sorting Algorithm Visualizer

**CISC-121 | Queen's University**

## 🎬 Demo Video

[Project Demo](https://drive.google.com/file/d/1kACxl67u2D288xD0PldSzFtA32_uFu4p/view?usp=sharing)

## Project Description

The Quadratic Sorting Algorithm Visualizer is a Python and Streamlit application that shows how Bubble Sort, Insertion Sort, and Selection Sort work, one step at a time. Each number in the list is drawn as a bar, and the bars change colour as the algorithm compares and swaps them.

## Screenshots

*Figure 1: Main application interface.*

![Main interface](screenshots/image.png)

*Figure 2: A sort in progress*

![Sort in progress](screenshots/image-1.png)

*Figure 3: A completed sort*
![Completed sort](screenshots/image-2.png)

## Features

- Choose between Bubble Sort, Insertion Sort, and Selection Sort.
- Adjust the size of a randomly generated array
- Go through the algorithms 1 step at a time
- Have it play through automatically with a time slider to adjust the speed
- Reset the array

## Technologies Used

- Python
- Streamlit
- Altair
- Pandas

## Installation and Running the Application

### Prerequisites

- Python 3

### Step 1: Clone the repository

`git clone https://github.com/Kyle-G709/CISC_121_Final_Project.git`

### Step 2: Install dependencies

`pip install -r requirements.txt`

### Step 3: Run the application

`streamlit run app.py`

The app should open in your web browser. If it does not, go to the link shown in the terminal, usually http://localhost:8501.

## Lessons Learned

While building this project, I learned how to break each sorting algorithm into individual steps. Instead of only returning the sorted list, each function records the list after every comparison and swap, so the app can replay the sort one step at a time.

I also learned how Streamlit works. Streamlit reruns the whole script every time a button is clicked, so any values I wanted to keep, like the current step and the counters, had to be stored in st.session_state. I also learned how to use pandas and altair to draw the bars and use them in conjuction with my sorting algorithms.

### Challenges and Bugs

- **The chart was one step behind.** At first, the bars were drawn before the Next step button's code ran, so every click showed the previous step. I fixed this by moving the button logic into an on_click function, which runs before the page redraws.
- **Understanding how to use session_state** In the beggining, I was confused on how to save each step after 1 run using session_state. I used AI to help me understand and give me examples on how it works which gave me an understanding on how to implement it in my program.
- **Drawing the bars with the algorithms** A very big challenge for me was drawing the bars and rearranging them with the sorting algorithms. I used AI here aswell to help me learn the required functions from the libraries and how to use them with examples, and it also helped me understand the structure of how the bars and algorithms work in conjuction. It took a while but I was able to implement them in my program.
- **Bubble Sort always did every pass,** Even on parts of the lists that were already sorted my bubble sort algorithm would go through the all of the list, so I added a swapped flag that breaks out early if it is sorted.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Sort a random array with each algorithm | Bars end in sorted order and turn green | Successful | Pass |
| Bubble Sort on an already sorted array | Stop after 1 pass and turn the bars green | Ran every pass | Fixed |
| Adjust size of array with slider | Add that amount of bars to the chart | Successful | Pass |

## Opportunities

In the future, I would like to extend this application by:

- Adding a side-by-side race between two algorithms to compare the speed of algorthims
- Adding more algorithms to showcase, such as Merge Sort and Quick Sort

## Wins

I am most proud of getting the bars to animate smoothly with the colours and using them properly with the sorting algorithms and getting the algorithms to save each step, as there was a lot more thought and structure that went into it than expected and building that out was very fun. Understanding the structure of the code and how all the functions work togethor was hard, but at the end when it worked was very rewarding. This was my first time building a project with a GUI so having a project with a working interface feels very good!

## About the Developer

**Kyle Garcia**

CISC-121 | Queen's University

## Acknowledgements

- Streamlit, Pandas, Altair library documentations
- Geeks4Geeks/Google for helping understanding python data structures and functions
- Claude for helping me learn how to properly use the libraries and understand how the structure of the code should work and explaing how different functions should be used together. (Was used to understand and learn)

