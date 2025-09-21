import streamlit as st
import time
import random

class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

def visualize_stack(stack, operation="", value=""):
    """Create a visual representation of the stack"""
    st.markdown("### Stack Visualization")
    
    # Create a container for the stack
    container = st.container()
    
    if stack.is_empty():
        container.markdown("**Stack is empty**")
        return
    
    # Display stack from top to bottom
    with container:
        for i in range(len(stack.items) - 1, -1, -1):
            item = stack.items[i]
            is_top = (i == len(stack.items) - 1)
            
            # Different styling for top element
            if is_top:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 15px;
                    margin: 5px 0;
                    border-radius: 10px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 18px;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    border: 3px solid #4CAF50;
                ">
                    {item} ← TOP
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    color: white;
                    padding: 15px;
                    margin: 5px 0;
                    border-radius: 10px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 16px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                ">
                    {item}
                </div>
                """, unsafe_allow_html=True)

def main():
    st.set_page_config(
        page_title="Stack Visualizer",
        page_icon="📚",
        layout="wide"
    )
    
    st.title("📚 Stack Data Structure Visualizer")
    st.markdown("---")
    
    # Initialize session state
    if 'stack' not in st.session_state:
        st.session_state.stack = Stack()
    if 'operation_history' not in st.session_state:
        st.session_state.operation_history = []
    
    # Sidebar for operations
    with st.sidebar:
        st.header("🔧 Stack Operations")
        
        # Push operation
        st.subheader("Push Element")
        push_value = st.text_input("Enter value to push:", key="push_input")
        if st.button("Push", type="primary"):
            if push_value:
                st.session_state.stack.push(push_value)
                st.session_state.operation_history.append(f"Pushed: {push_value}")
                st.rerun()
            else:
                st.warning("Please enter a value to push")
        
        st.markdown("---")
        
        # Pop operation
        st.subheader("Pop Element")
        if st.button("Pop", type="secondary"):
            if not st.session_state.stack.is_empty():
                popped_value = st.session_state.stack.pop()
                st.session_state.operation_history.append(f"Popped: {popped_value}")
                st.rerun()
            else:
                st.warning("Stack is empty! Cannot pop.")
        
        st.markdown("---")
        
        # Peek operation
        st.subheader("Peek at Top")
        if st.button("Peek"):
            if not st.session_state.stack.is_empty():
                top_value = st.session_state.stack.peek()
                st.success(f"Top element: {top_value}")
            else:
                st.warning("Stack is empty!")
        
        st.markdown("---")
        
        # Clear stack
        st.subheader("Clear Stack")
        if st.button("Clear All", type="secondary"):
            st.session_state.stack = Stack()
            st.session_state.operation_history.append("Cleared stack")
            st.rerun()
        
        st.markdown("---")
        
        # Random operations
        st.subheader("Random Operations")
        if st.button("Add Random Number"):
            random_num = random.randint(1, 100)
            st.session_state.stack.push(str(random_num))
            st.session_state.operation_history.append(f"Pushed random: {random_num}")
            st.rerun()
        
        if st.button("Add Random Letter"):
            random_letter = random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            st.session_state.stack.push(random_letter)
            st.session_state.operation_history.append(f"Pushed random: {random_letter}")
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Stack visualization
        visualize_stack(st.session_state.stack)
        
        # Stack information
        st.markdown("---")
        st.subheader("📊 Stack Information")
        
        info_col1, info_col2, info_col3 = st.columns(3)
        
        with info_col1:
            st.metric("Size", st.session_state.stack.size())
        
        with info_col2:
            st.metric("Is Empty", "Yes" if st.session_state.stack.is_empty() else "No")
        
        with info_col3:
            if not st.session_state.stack.is_empty():
                st.metric("Top Element", st.session_state.stack.peek())
            else:
                st.metric("Top Element", "None")
    
    with col2:
        # Operation history
        st.subheader("📝 Operation History")
        
        if st.session_state.operation_history:
            # Show last 10 operations
            recent_operations = st.session_state.operation_history[-10:]
            for i, operation in enumerate(reversed(recent_operations)):
                st.text(f"{len(st.session_state.operation_history) - i}. {operation}")
        else:
            st.text("No operations yet")
        
        # Clear history button
        if st.button("Clear History"):
            st.session_state.operation_history = []
            st.rerun()
    
    # Educational content
    st.markdown("---")
    st.subheader("📖 About Stacks")
    
    with st.expander("What is a Stack?"):
        st.markdown("""
        A **stack** is a linear data structure that follows the **Last In, First Out (LIFO)** principle.
        
        **Key Characteristics:**
        - Elements are added and removed from the same end (called the "top")
        - The last element added is the first one to be removed
        - Think of it like a stack of plates - you can only add or remove plates from the top
        
        **Common Operations:**
        - **Push**: Add an element to the top of the stack
        - **Pop**: Remove the top element from the stack
        - **Peek/Top**: View the top element without removing it
        - **IsEmpty**: Check if the stack is empty
        - **Size**: Get the number of elements in the stack
        """)
    
    with st.expander("Real-world Applications"):
        st.markdown("""
        **Common Uses of Stacks:**
        - **Function calls** in programming (call stack)
        - **Undo operations** in text editors
        - **Expression evaluation** (infix to postfix conversion)
        - **Browser history** (back button functionality)
        - **Balanced parentheses** checking
        - **Memory management** in operating systems
        """)
    
    with st.expander("Time Complexity"):
        st.markdown("""
        **Stack Operations Complexity:**
        - **Push**: O(1) - Constant time
        - **Pop**: O(1) - Constant time
        - **Peek**: O(1) - Constant time
        - **IsEmpty**: O(1) - Constant time
        - **Size**: O(1) - Constant time
        
        All basic stack operations are very efficient!
        """)

if __name__ == "__main__":
    main()
