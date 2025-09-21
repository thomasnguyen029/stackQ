import streamlit as st
import time
import random
from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()  # Use deque for efficient queue operations
    
    def enqueue(self, item):
        """Add an item to the rear of the queue"""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return the front item from the queue"""
        if not self.is_empty():
            return self.items.popleft()  # Remove from left (front)
        return None
    
    def front(self):
        """Return the front item without removing it"""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def rear(self):
        """Return the rear item without removing it"""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def get_items_list(self):
        """Return a list representation for visualization"""
        return list(self.items)

def visualize_queue(queue, operation="", value=""):
    """Create a visual representation of the queue"""
    st.markdown("### Queue Visualization")
    
    # Create a container for the queue
    container = st.container()
    
    if queue.is_empty():
        container.markdown("**Queue is empty**")
        return
    
    # Get items as list for visualization
    items_list = queue.get_items_list()
    
    # Display queue from front to rear (left to right)
    with container:
        # Add direction arrows and labels
        st.markdown("""
        <div style="text-align: center; margin-bottom: 15px; padding: 10px; background: #f0f2f6; border-radius: 8px;">
            <div style="display: flex; justify-content: center; align-items: center; gap: 20px;">
                <div style="display: flex; align-items: center;">
                    <span style="color: #4CAF50; font-weight: bold; font-size: 16px;">FRONT</span>
                    <span style="margin-left: 5px; color: #4CAF50;">(Dequeue from here)</span>
                </div>
                <span style="font-size: 20px; color: #666;">→</span>
                <div style="display: flex; align-items: center;">
                    <span style="color: #FF5722; font-weight: bold; font-size: 16px;">REAR</span>
                    <span style="margin-left: 5px; color: #FF5722;">(Enqueue here)</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Create a horizontal layout for the queue
        cols = st.columns(len(items_list))
        
        for i, item in enumerate(items_list):
            with cols[i]:
                is_front = (i == 0)
                is_rear = (i == len(items_list) - 1)
                
                # Different styling for front and rear elements
                if is_front:
                    st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        padding: 15px;
                        margin: 5px;
                        border-radius: 10px;
                        text-align: center;
                        font-weight: bold;
                        font-size: 16px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                        border: 3px solid #4CAF50;
                        position: relative;
                    ">
                        {item}
                        <div style="position: absolute; top: -10px; left: 50%; transform: translateX(-50%); 
                                     background: #4CAF50; color: white; padding: 2px 8px; border-radius: 10px; 
                                     font-size: 12px; font-weight: bold;">
                            FRONT
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                elif is_rear:
                    st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                        color: white;
                        padding: 15px;
                        margin: 5px;
                        border-radius: 10px;
                        text-align: center;
                        font-weight: bold;
                        font-size: 16px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                        border: 3px solid #FF5722;
                        position: relative;
                    ">
                        {item}
                        <div style="position: absolute; top: -10px; left: 50%; transform: translateX(-50%); 
                                     background: #FF5722; color: white; padding: 2px 8px; border-radius: 10px; 
                                     font-size: 12px; font-weight: bold;">
                            REAR
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
                        color: #333;
                        padding: 15px;
                        margin: 5px;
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
        page_title="Queue Visualizer",
        page_icon="🚶‍♂️",
        layout="wide"
    )
    
    st.title("🚶‍♂️ Queue Data Structure Visualizer")
    st.markdown("---")
    
    # Initialize session state
    if 'queue' not in st.session_state:
        st.session_state.queue = Queue()
    if 'operation_history' not in st.session_state:
        st.session_state.operation_history = []
    
    # Sidebar for operations
    with st.sidebar:
        st.header("🔧 Queue Operations")
        
        # Enqueue operation
        st.subheader("Enqueue Element")
        enqueue_value = st.text_input("Enter value to enqueue:", key="enqueue_input")
        if st.button("Enqueue", type="primary"):
            if enqueue_value:
                st.session_state.queue.enqueue(enqueue_value)
                st.session_state.operation_history.append(f"Enqueued: {enqueue_value}")
                st.rerun()
            else:
                st.warning("Please enter a value to enqueue")
        
        st.markdown("---")
        
        # Dequeue operation
        st.subheader("Dequeue Element")
        if st.button("Dequeue", type="secondary"):
            if not st.session_state.queue.is_empty():
                dequeued_value = st.session_state.queue.dequeue()
                st.session_state.operation_history.append(f"Dequeued: {dequeued_value}")
                st.rerun()
            else:
                st.warning("Queue is empty! Cannot dequeue.")
        
        st.markdown("---")
        
        # Front operation
        st.subheader("Peek at Front")
        if st.button("Front"):
            if not st.session_state.queue.is_empty():
                front_value = st.session_state.queue.front()
                st.success(f"Front element: {front_value}")
            else:
                st.warning("Queue is empty!")
        
        # Rear operation
        st.subheader("Peek at Rear")
        if st.button("Rear"):
            if not st.session_state.queue.is_empty():
                rear_value = st.session_state.queue.rear()
                st.success(f"Rear element: {rear_value}")
            else:
                st.warning("Queue is empty!")
        
        st.markdown("---")
        
        # Clear queue
        st.subheader("Clear Queue")
        if st.button("Clear All", type="secondary"):
            st.session_state.queue = Queue()
            st.session_state.operation_history.append("Cleared queue")
            st.rerun()
        
        st.markdown("---")
        
        # Random operations
        st.subheader("Random Operations")
        if st.button("Add Random Number"):
            random_num = random.randint(1, 100)
            st.session_state.queue.enqueue(str(random_num))
            st.session_state.operation_history.append(f"Enqueued random: {random_num}")
            st.rerun()
        
        if st.button("Add Random Letter"):
            random_letter = random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            st.session_state.queue.enqueue(random_letter)
            st.session_state.operation_history.append(f"Enqueued random: {random_letter}")
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Queue visualization
        visualize_queue(st.session_state.queue)
        
        # Queue information
        st.markdown("---")
        st.subheader("📊 Queue Information")
        
        info_col1, info_col2, info_col3, info_col4 = st.columns(4)
        
        with info_col1:
            st.metric("Size", st.session_state.queue.size())
        
        with info_col2:
            st.metric("Is Empty", "Yes" if st.session_state.queue.is_empty() else "No")
        
        with info_col3:
            if not st.session_state.queue.is_empty():
                st.metric("Front Element", st.session_state.queue.front())
            else:
                st.metric("Front Element", "None")
        
        with info_col4:
            if not st.session_state.queue.is_empty():
                st.metric("Rear Element", st.session_state.queue.rear())
            else:
                st.metric("Rear Element", "None")
    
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
    st.subheader("📖 About Queues")
    
    with st.expander("What is a Queue?"):
        st.markdown("""
        A **queue** is a linear data structure that follows the **First In, First Out (FIFO)** principle.
        
        **Key Characteristics:**
        - Elements are added at one end (called the "rear") and removed from the other end (called the "front")
        - The first element added is the first one to be removed
        - Think of it like a line of people waiting for service - first come, first served
        
        **Common Operations:**
        - **Enqueue**: Add an element to the rear of the queue
        - **Dequeue**: Remove the front element from the queue
        - **Front**: View the front element without removing it
        - **Rear**: View the rear element without removing it
        - **IsEmpty**: Check if the queue is empty
        - **Size**: Get the number of elements in the queue
        """)
    
    with st.expander("Real-world Applications"):
        st.markdown("""
        **Common Uses of Queues:**
        - **Task scheduling** in operating systems
        - **Print spooling** - documents wait in line to be printed
        - **Web server request handling** - requests are processed in order
        - **Breadth-First Search (BFS)** algorithm
        - **Call center systems** - calls are answered in the order received
        - **Buffer for data streams** - data is processed in the order it arrives
        - **Event handling** in GUI applications
        """)
    
    with st.expander("Time Complexity"):
        st.markdown("""
        **Queue Operations Complexity (using collections.deque):**
        - **Enqueue**: O(1) - Constant time (adding to the rear)
        - **Dequeue**: O(1) - Constant time (removing from the front)
        - **Front**: O(1) - Constant time
        - **Rear**: O(1) - Constant time
        - **IsEmpty**: O(1) - Constant time
        - **Size**: O(1) - Constant time
        
        **Implementation Notes**: 
        This queue uses Python's `collections.deque` which provides efficient O(1) operations 
        for both adding and removing elements from either end. This is much more efficient 
        than using a regular list with `pop(0)` which would be O(n).
        """)
    
    with st.expander("Queue vs Stack Comparison"):
        st.markdown("""
        | Aspect | Queue | Stack |
        |--------|-------|-------|
        | **Principle** | FIFO (First In, First Out) | LIFO (Last In, First Out) |
        | **Access** | Front and Rear | Top only |
        | **Operations** | Enqueue (rear), Dequeue (front) | Push (top), Pop (top) |
        | **Use Cases** | Task scheduling, BFS | Function calls, Undo operations |
        | **Visualization** | Horizontal (left to right) | Vertical (top to bottom) |
        """)

if __name__ == "__main__":
    main()
