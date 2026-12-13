import streamlit as st

st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚"
)

st.title("📚 Student Task Manager")
st.write("Manage your daily study tasks easily!")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.subheader("Add a New Task")

task = st.text_input("Enter your task")

if st.button("Add Task"):
    if task.strip():
        st.session_state.tasks.append({
            "name": task,
            "completed": False
        })
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

st.divider()

st.subheader("My Tasks")

for i, item in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([4, 1])

    with col1:
        done = st.checkbox(
            item["name"],
            value=item["completed"],
            key=f"task_{i}"
        )
        item["completed"] = done

    with col2:
        if st.button("Delete", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

total = len(st.session_state.tasks)
completed = sum(
    task["completed"]
    for task in st.session_state.tasks
)
pending = total - completed

st.divider()

st.subheader("📊 Task Progress")

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

if total > 0:
    progress = completed / total
    st.progress(progress)
    st.write(f"Completion: {progress * 100:.0f}%")
else:
    st.info("Add your first task to get started!")