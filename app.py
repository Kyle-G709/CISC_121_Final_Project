import time
import random
import streamlit as st
import pandas as pd
import altair as alt
from sorting_algorithms import bubble_sort, insertion_sort, selection_sort

st.set_page_config(
    page_title= "Algorithm Visualizer",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Quadratic Sorting Algorithm Visualizer")
st.caption("See how Bubble sort, Insertion sort, and Selection sort work!")
st.divider()

# Default values
if "arr" not in st.session_state:
    st.session_state.arr = [5, 3, 8, 1, 9]
    st.session_state.steps = None
    st.session_state.step_index = 0
    st.session_state.current = (st.session_state.arr, None, None, None)
    st.session_state.comparisons = 0
    st.session_state.swaps = 0

# The algorithms
sorts = {"Bubble Sort": bubble_sort, "Insertion Sort": insertion_sort, "Selection Sort": selection_sort}

# Reset helper function
def reset():
    st.session_state.steps = None
    st.session_state.step_index = 0
    st.session_state.current = (st.session_state.arr, None, None, None)
    st.session_state.comparisons = 0
    st.session_state.swaps = 0

# Next step helper function
def next_step():
    #At the first run, this runs the whole sort and saves each step
    if st.session_state.steps is None:
        sort_function = sorts[st.session_state.algo]
        st.session_state.steps = sort_function(st.session_state.arr.copy())
        st.session_state.step_index = 0

    # When there are no steps left this makes it stop
    if st.session_state.step_index >= len(st.session_state.steps):
        return

    step = st.session_state.steps[st.session_state.step_index]
    st.session_state.step_index += 1

    #increments compare and swap
    st.session_state.current = step
    action = step[3]
    if action == "compare":
        st.session_state.comparisons += 1
    elif action in ("swap", "shift"):
        st.session_state.swaps += 1

# Random array helper function
def make_random():
    new_arr = []
    for i in range(st.session_state.size):
        new_arr.append(random.randint(1, 50))
    st.session_state.arr = new_arr
    reset()

#The side bar for the custimization controls
with st.sidebar:
    st.header("Controls")
    st.selectbox("Algorithm", list(sorts), key="algo", on_change=reset)

    st.subheader("Array")
    st.slider("Array size", 2, 30, 10, key="size")
    st.button("Random", on_click=make_random, width="stretch")

    st.subheader("Playback")
    speed = st.slider("Speed (Adjust how fast it sorts when you press play)", 0.05, 1.0, 0.3)
    st.button("Next step", on_click=next_step, width="stretch")
    play = st.button("Play", width="stretch")
    st.button("Reset", on_click=reset, width="stretch")

# Colors the bars so that it displays the correct state it is at, and creates the chart
def draw_bars(arr, i = None, j = None, action = None):
    colors = []
    for k in range(len(arr)):
        if action == "done":
            colors.append("green")
        elif k in (i, j):
            if action == "swap" or action == "shift":
                colors.append("red")
            else:
                colors.append("gold")
        else:
            colors.append("steelblue")
    df = pd.DataFrame({"index": range(len(arr)), "value": arr, "color": colors})
    chart = alt.Chart(df).mark_bar().encode(
        x=alt.X("index:O", axis = None),
        y="value:Q",
        color=alt.Color("color:N", scale = None),
    )
    return chart

# Creates space for the chart and comparrison and swaps counter, and a legend so you know what the colours mean
chart_spot = st.empty()
st.caption("🟨 Comparing  🟥 Swapping  🟩 Sorted")
col1, col2 = st.columns(2)
comp_spot = col1.empty()
swap_spot = col2.empty()

# Displays the current bars and number of comparisons and swaps at each step
def show():
    chart_spot.altair_chart(draw_bars(*st.session_state.current), width="stretch")
    comp_spot.metric("Comparisons", st.session_state.comparisons)
    swap_spot.metric("Swaps", st.session_state.swaps)
show()

# Play to make it go automatically, Make sure to keep this at the end or it won't work properly
if play:
    while st.session_state.current[3] != "done":
        next_step()
        show()
        time.sleep(speed)
